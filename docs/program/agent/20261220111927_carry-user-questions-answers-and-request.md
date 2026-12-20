# Agent Run: Carry user questions, answers and request interruption over the daemon API

- Task: `20261220111927_carry-user-questions-answers-and-request`
- Status: `done`
- Repository: `main`
- Steps: 69
- Finished: 2026-12-20T12:49:02+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A single-select question keeps refusing an offered option combined with free text, as the preserved existing question rules and the standalone document state; chosen options together with free text apply to multi-select questions.
- The declined-question reference keeps its existing settled record that the asking agent receives as no decision, while a later answer replaces it and settles the question, matching the established planner resumption behaviour.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 69
- Estimated input tokens (all calls): 8986188
- Provider input/output tokens: 10276999 / 58436
- Provider cache hit/miss tokens: 9965824 / 311175
- Estimated prompt at the end: 119441 tokens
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

Re-verified the question, answer, decline and interruption daemon API behaviour against the rewritten specification (R1–R18, A1–A16) and closed the remaining gaps. The engine already served these capabilities; this attempt (a) made the daemon API list every pending question with its project label in both scoped and unfiltered readings, (b) reconciled the standalone daemon API document with the rewritten semantics (empty-scope plain-words outcome, unresolvable project as a failed reading rather than an empty list, and the explicit decline/closed-question rules), and (c) extended the daemon API tests to prove the criteria that were not yet exercised: an empty reading succeeding with plain words (A4), a decline recording no decision and leaving the pending list while a later answer still settles it and resumes a declined planning question (A7), declines of unknown or out-of-scope questions failing without changing another project's question (A8), an identifier being reusable after its earlier request ended (A11), and the version-mismatch error naming the client version and the supported versions (A14). All 21 tests in the task module pass, and the related daemon API, question and command-forwarding suites (99 tests) remain green. No test reads documentation.; escalated unrelated changes for the planner: .env.deploy.example, .env.example, CONTRIBUTING.md, Makefile, PLAN.md, README.md, compose.yaml, deploy/compose.yaml, docs/deploy.md, docs/engine-behaviour.md

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `src/forgel/api_questions.py`
- `src/forgel/api_requests.py`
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

## Final Test Output

```
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it (0.812s)
FORGEL_TEST_EVENT {"duration": 0.812337, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted (0.356s)
FORGEL_TEST_EVENT {"duration": 0.355802, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused (0.348s)
FORGEL_TEST_EVENT {"duration": 0.348127, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session (0.393s)
FORGEL_TEST_EVENT {"duration": 0.392901, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing (1.008s)
FORGEL_TEST_EVENT {"duration": 1.008332, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes (0.623s)
FORGEL_TEST_EVENT {"duration": 0.623282, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022687, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing (0.091s)
FORGEL_TEST_EVENT {"duration": 0.09146, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered (0.156s)
FORGEL_TEST_EVENT {"duration": 0.156289, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108361, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once (0.127s)
FORGEL_TEST_EVENT {"duration": 0.127113, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue
FORGEL_TEST_EVENT {"duration": 0.073722, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_finish"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue (0.074s)
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open (0.178s)
FORGEL_TEST_EVENT {"duration": 0.17848, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics (0.131s)
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once
FORGEL_TEST_EVENT {"duration": 0.130777, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113395, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope
passed tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095123, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090555, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100457, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none (0.082s)
FORGEL_TEST_EVENT {"duration": 0.082422, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope (0.208s)
FORGEL_TEST_EVENT {"duration": 0.208459, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors (0.125s)
FORGEL_TEST_EVENT {"duration": 0.124698, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_finish"}

----------------------------------------------------------------------
Ran 21 tests in 5.247s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 21, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: src/forgel/api_questions.py
- read_file: src/forgel/api_requests.py
- read_file: docs/daemon-api.md
- read_file: tests/test_daemon_questions_interrupt.py
- read_file: src/forgel/daemon_api.py
- search_files: client_questions_none|client_questions_header|client_question_multi|client_question_free_text @ src/forgel
- search_files: def questions_command|"answer"|def cmd_answer|def answer|decline @ src/forgel/client_cli.py
- search_files: questions\.decision|declined|resume|answer @ src/forgel/planner.py
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/questions.py
- search_files: api_questions|api_requests|HANDLED_OPERATIONS|RequestConflict|interruptible @ src/forgel
- search_files: def envelope|def fail\(|def target\( @ src/forgel/client_cli.py
- search_files: def get_session_project @ src/forgel/session.py
- search_files: def test_.*declin|declin.*planner|planner.*declin @ tests
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/client_cli.py
- read_file: tests/test_questions.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/planner.py
- search_files: version_mismatch|daemon_version_mismatch|supported_versions @ tests/test_daemon_api.py
- read_file: tests/test_questions.py
- read_file: tests/test_questions.py
- read_file: tests/test_questions.py
- search_files: class ProjectCase @ tests
- read_file: src/forgel/client_cli.py
- search_files: def questions|questions= @ src/forgel/client_cli.py
- edit_file: src/forgel/api_questions.py — Label every listed question with its project in both scoped and unfiltered readings, as R2 requires.
- edit_file: docs/daemon-api.md — Make the empty-scope and unresolvable-project outcomes explicit for a client author, per R4 and R18.
- edit_file: docs/daemon-api.md — State the decline and closed-question rules explicitly, as R9 and R18 require.
- edit_file: tests/test_daemon_questions_interrupt.py — Cover A4: an empty scope succeeds and states in plain words that no question is pending.
- edit_file: tests/test_daemon_questions_interrupt.py — Cover A8 for declines of unknown and out-of-scope questions.
- edit_file: tests/test_daemon_questions_interrupt.py — Cover A7: a decline records no decision and leaves the pending list.
- edit_file: tests/test_daemon_questions_interrupt.py — Cover A7: a declined question is still settled by a later answer.
- edit_file: tests/test_daemon_questions_interrupt.py — Cover A7: a declined planning question answered later through the API resumes the plan with that answer.
- edit_file: tests/test_daemon_questions_interrupt.py — Cover A11: an identifier is accepted again once the earlier request ended.
- edit_file: tests/test_daemon_questions_interrupt.py — Cover A14: a version mismatch names the client version and the versions the daemon supports.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', '-v'] — Run the task's test module after the implementation and test edits.
- edit_file: tests/test_daemon_questions_interrupt.py — Release the held answer step of the follow-up say request so the test does not wait for its timeout.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', 'tests.test_daemon_api', 'tests.test_questions', 'tests.test_command_forwarding'] — Verify the task tests plus the related daemon API, question and forwarding suites remain green.
- bash: ruff check src/forgel/api_questions.py src/forgel/api_requests.py tests/test_daemon_questions_interrupt.py 2>&1 | tail -n 20 || true — Check the changed Python files for lint defects if the linter is available.
