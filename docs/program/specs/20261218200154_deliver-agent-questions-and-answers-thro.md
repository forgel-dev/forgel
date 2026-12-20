# Task Spec: Deliver agent questions and answers through the daemon API

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver agent questions and answers through the daemon API |
| Project | — |
| Task | `20261218200154_deliver-agent-questions-and-answers-thro` |
| Plan | `20261218194220_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T20:01:55+00:00 |
| Source | Plan `20261218194220_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Agent questions and answers already exist inside the engine, but the question-and-answer exchange is not part of the daemon's client-facing surface: a connected client cannot reliably learn that a question is pending or whether it is single-select, multi-select or allows free text, cannot submit a chosen answer through the daemon, and cannot distinguish a refusal for a question that is no longer pending from other failures. This task makes that exchange an explicit, documented part of the daemon's client-facing surface, and requires the exchange to be observed in the real end-to-end observation of the daemon with a real connected client, without changing the universal question mechanism agents use.

**Outcome:** A pending question raised by an agent that has access to the universal question mechanism becomes visible to connected clients together with its options, free-text possibility and single- or multi-select nature. A client submits the answer through the daemon and the waiting work resumes with exactly what was supplied. Several pending questions are presented in the order they were raised and answered in order; answers to questions that are no longer pending, answers that do not fit the question, and repeated attempts receive clearly identified refusals and change nothing. The standalone documented daemon API describes this behaviour, the existing question mechanism and its access rules keep working unchanged, and the question exchange is observed against a really running daemon with a real connected client.

## Product Intent

Forgel exposes one stable, documented daemon API as the single surface every client builds on. For this task the question-and-answer interaction belongs to that documented surface: live visibility of pending questions, structured options and free-text answers, single- and multi-select, ordered pending questions, resuming waiting work and clearly identified refusals. The universal question mechanism inside the engine remains the one mechanism agents use; only the client-facing exchange is specified here.

## User Experience

A client connected to a running daemon sees each pending agent question as a structured question with its available options, a free-text possibility where offered, and whether one or several answers may be selected. When several questions are pending the client sees them in the order they were raised and answers them in order. Submitting an answer resumes the waiting work; submitting an answer for a question that is no longer pending, or an answer that does not fit the question, produces a clear, identified refusal instead of silently succeeding or changing unrelated work. The same exchange is observed against a really running daemon by a real connected client. A third-party client author can implement the same interaction from the standalone documented daemon API alone.

## Roadmap

—

## Goals

- Make pending agent questions visible to connected clients with enough information to present options, free text and single- or multi-select behaviour.
- Let a client answer pending questions through the daemon and resume the waiting work exactly once with exactly what was supplied.
- Present several pending questions in the order they were raised and keep each one pending until its own answer arrives.
- Refuse answers to questions that are no longer pending, answers that do not fit the question and repeated attempts with clearly identified, documented outcomes.
- Describe the question-and-answer behaviour as part of the standalone documented daemon API.
- Keep the existing universal question mechanism and its access rules unchanged.
- Observe the question exchange against a really running daemon with a real connected client.

## Non-Goals

- Changing which agents may ask questions through the universal question mechanism.
- Adding a new question mechanism or replacing the universal question mechanism.
- Building or changing the interactive terminal client's rendering of questions and its terminal user experience, which belong to later work.
- Delivering the future SDK or the future Telegram bot.
- Redefining how the daemon itself is started, stopped or reported on.
- Changing the release, planning or review process.
- Adding a further client surface beyond the documented daemon API.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A universal agent question mechanism exists: options plus a free-text answer, several questions presented as a list, and access granted only to agents that need it. | D-044 |
| — | Forgel Code renders agent questions as options with choose-or-type-your-own, like Claude Code. | D-045 |
| — | A separate multi-select variant with a checkbox interface and a free-text form is required. | D-046 |
| — | A separate documented daemon API layer is created from the current client-engine interaction implementation, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | D-111 |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | D-112 |
| — | All commands the command-line interface carries live in one thread inside the daemon: direct processing happens inside the daemon's main loop, and the command interface only forwards the call to it. | D-109 |
| — | Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023 |
| — | Real end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | D-071 |

## Functional Requirements

- **FR-1**: Pending questions visible to clients: When an agent that has access to the universal question mechanism waits for an owner decision, the daemon announces the pending question to connected clients, carrying the question text, the offered options where options exist, whether a free-text answer is allowed, and whether one or several answers may be selected.
- **FR-2**: Pending questions visible to clients: A client that connects while one or more questions are already pending learns those questions without waiting for a further agent action; each pending question is reported to that client once and in the order the questions were raised.
- **FR-3**: Pending questions visible to clients: When a question is answered, withdrawn or otherwise stops being pending, the daemon announces that change so connected clients can drop it from their pending view.
- **FR-4**: Pending questions visible to clients: A question raised by an agent that does not have access to the universal question mechanism is never presented to clients as pending and cannot be answered by a client.
- **FR-5**: Answering and resuming waiting work: A client submits an answer to a pending question through the daemon; the answer names the question it answers and carries the chosen option or options and/or free text consistent with that question's declared nature. An accepted answer resolves only that question and records exactly what the client supplied.
- **FR-6**: Answering and resuming waiting work: For a single-select question an accepted answer carries exactly one offered option, or free text when free text is allowed. For a multi-select question an accepted answer carries one or more offered options and/or free text when free text is allowed. Choosing an option that was not offered, supplying free text when it is not allowed, or omitting a required answer is not accepted.
- **FR-7**: Answering and resuming waiting work: When a waiting agent requires a set of questions, that agent's work resumes only after every question of the set has an accepted answer; it then resumes and the agent receives the answers in the order the questions were presented.
- **FR-8**: Answering and resuming waiting work: Answering one pending question never answers another; every other pending question remains pending and keeps its place until its own accepted answer arrives.
- **FR-9**: Refused answers: An answer for a question that is no longer pending — already answered, withdrawn, expired or unknown — is refused with a clearly identified no-longer-pending outcome, distinguishable from every other refusal, and neither the pending set nor the waiting work changes.
- **FR-10**: Refused answers: An answer that does not match the pending question's declared nature — too many or too few selections, an option that was not offered, free text when free text is not allowed, or missing required content — is refused with a clearly identified invalid-answer outcome; the question stays pending and answerable, and no waiting work resumes.
- **FR-11**: Refused answers: Two attempts to answer the same pending question produce exactly one accepted answer; any later attempt for that question receives the no-longer-pending outcome, and the waiting work resumes at most once.
- **FR-12**: Preserved mechanism and documented API: The existing universal question mechanism stays the single mechanism agents use and its access rules are unchanged; this work exposes existing questions to clients and accepts their answers without creating a second mechanism, changing which agents may ask, or altering existing question semantics.
- **FR-13**: Preserved mechanism and documented API: The question-and-answer behaviour is described in the standalone documented daemon API: how a pending question is announced, what it exposes about options, free text and single- or multi-select, how several pending questions are listed and answered in order, how an accepted answer resumes waiting work, and the identified outcomes for answers to questions no longer pending and for answers that do not fit the question. The written description is read by a person; no automated check of that text is required.
- **FR-14**: Preserved mechanism and documented API: Against a really running daemon in the declared real end-to-end observation of the daemon, a real connected client sees an agent's pending question, submits an answer, and the daemon accepts it and resumes the waiting work, with no substitute for the daemon or for the client's path into it.

## User Stories

- As a client author, I want pending agent questions to be announced to my client with their options, free-text capability and single- or multi-select nature, so that I can present the question without reading engine internals.
- As the owner, I want to answer a pending agent question and have the waiting work resume with exactly my answer, so that the agent can continue without ambiguity.
- As the owner, I want several pending questions shown and answered in the order they were raised, so that no answer is applied to the wrong question.
- As a client author, I want clearly identified refusals for answers to questions that are no longer pending and for answers that do not fit the question, so that my client can recover without corrupting work.
- As a third-party client author, I want the question-and-answer exchange described in one standalone documented daemon API, so that I can implement it without reading engine internals.

## Acceptance Criteria

- **AC-1**: Pending questions visible to clients: A client connected to a running daemon receives the pending question raised by a waiting agent, and that presentation carries the question text, all offered options, the free-text possibility and the single- or multi-select nature.
- **AC-2**: Pending questions visible to clients: A client that connects after a question has become pending learns that question without any further agent action; with several pending questions each appears once and in the order they were raised.
- **AC-3**: Pending questions visible to clients: After a question is answered or withdrawn, the connected client is told that it is no longer pending and can drop it from its pending view.
- **AC-4**: Pending questions visible to clients: An agent without access to the universal question mechanism produces no pending question for clients, and a client's attempt to answer such a question is refused with the identified no-longer-pending outcome.
- **AC-5**: Answering and resuming waiting work: Submitting one offered option for a single-select pending question through the daemon is accepted, the question is resolved, and the waiting work receives exactly that option.
- **AC-6**: Answering and resuming waiting work: Submitting several offered options together with free text for a multi-select question that allows free text is accepted, and the waiting work receives every selected option together with the supplied free text.
- **AC-7**: Answering and resuming waiting work: When an agent waits on two questions, its work does not resume after only the first accepted answer; after the second accepted answer the work resumes and the agent receives both answers in the order the questions were presented.
- **AC-8**: Answering and resuming waiting work: Answering the first of several pending questions leaves every other pending question pending and in its original place until its own answer arrives.
- **AC-9**: Refused answers: An answer for a question that was already answered, withdrawn, expired or unknown is refused with the identified no-longer-pending outcome, and neither the pending set nor the waiting work changes.
- **AC-10**: Refused answers: An answer with too many or too few selections, an option that was not offered, free text where free text is not allowed, or missing required content is refused with the identified invalid-answer outcome; the question remains pending and a later valid answer is accepted.
- **AC-11**: Refused answers: Two answer attempts for the same pending question yield exactly one accepted answer and one identified no-longer-pending refusal, and the waiting work resumes exactly once.
- **AC-12**: Preserved mechanism and documented API: The observable behaviour of the universal question mechanism is unchanged, the same agents keep access, no new agent gains access, and existing single-select, multi-select and free-text semantics stay as they were.
- **AC-13**: Preserved mechanism and documented API: Reading the standalone documented daemon API confirms that it describes pending-question visibility, options, free text, single- and multi-select, ordered pending questions, submitting an answer, resuming waiting work, and the identified outcomes for answers to questions no longer pending and for answers that do not fit the question.
- **AC-14**: Preserved mechanism and documented API: In the declared real end-to-end observation of the daemon, a question raised by an agent reaches the really running daemon's connected client, the client's answer is accepted by that daemon and the waiting work resumes with exactly the supplied answer, and the observation uses no substitute for the daemon or for the client's path into it; starting, stopping and reporting the daemon's status remain direct owner actions outside the client-facing interaction.

## Work Packages

### 1. Pending questions visible to clients
- Pending questions visible to clients: When an agent that has access to the universal question mechanism waits for an owner decision, the daemon announces the pending question to connected clients, carrying the question text, the offered options where options exist, whether a free-text answer is allowed, and whether one or several answers may be selected.
- Pending questions visible to clients: A client that connects while one or more questions are already pending learns those questions without waiting for a further agent action; each pending question is reported to that client once and in the order the questions were raised.
- Pending questions visible to clients: When a question is answered, withdrawn or otherwise stops being pending, the daemon announces that change so connected clients can drop it from their pending view.
- Pending questions visible to clients: A question raised by an agent that does not have access to the universal question mechanism is never presented to clients as pending and cannot be answered by a client.
- Pending questions visible to clients: A client connected to a running daemon receives the pending question raised by a waiting agent, and that presentation carries the question text, all offered options, the free-text possibility and the single- or multi-select nature.
- Pending questions visible to clients: A client that connects after a question has become pending learns that question without any further agent action; with several pending questions each appears once and in the order they were raised.
- Pending questions visible to clients: After a question is answered or withdrawn, the connected client is told that it is no longer pending and can drop it from its pending view.
- Pending questions visible to clients: An agent without access to the universal question mechanism produces no pending question for clients, and a client's attempt to answer such a question is refused with the identified no-longer-pending outcome.

### 2. Answering and resuming waiting work
- Answering and resuming waiting work: A client submits an answer to a pending question through the daemon; the answer names the question it answers and carries the chosen option or options and/or free text consistent with that question's declared nature. An accepted answer resolves only that question and records exactly what the client supplied.
- Answering and resuming waiting work: For a single-select question an accepted answer carries exactly one offered option, or free text when free text is allowed. For a multi-select question an accepted answer carries one or more offered options and/or free text when free text is allowed. Choosing an option that was not offered, supplying free text when it is not allowed, or omitting a required answer is not accepted.
- Answering and resuming waiting work: When a waiting agent requires a set of questions, that agent's work resumes only after every question of the set has an accepted answer; it then resumes and the agent receives the answers in the order the questions were presented.
- Answering and resuming waiting work: Answering one pending question never answers another; every other pending question remains pending and keeps its place until its own accepted answer arrives.
- Answering and resuming waiting work: Submitting one offered option for a single-select pending question through the daemon is accepted, the question is resolved, and the waiting work receives exactly that option.
- Answering and resuming waiting work: Submitting several offered options together with free text for a multi-select question that allows free text is accepted, and the waiting work receives every selected option together with the supplied free text.
- Answering and resuming waiting work: When an agent waits on two questions, its work does not resume after only the first accepted answer; after the second accepted answer the work resumes and the agent receives both answers in the order the questions were presented.
- Answering and resuming waiting work: Answering the first of several pending questions leaves every other pending question pending and in its original place until its own answer arrives.

### 3. Refused answers
- Refused answers: An answer for a question that is no longer pending — already answered, withdrawn, expired or unknown — is refused with a clearly identified no-longer-pending outcome, distinguishable from every other refusal, and neither the pending set nor the waiting work changes.
- Refused answers: An answer that does not match the pending question's declared nature — too many or too few selections, an option that was not offered, free text when free text is not allowed, or missing required content — is refused with a clearly identified invalid-answer outcome; the question stays pending and answerable, and no waiting work resumes.
- Refused answers: Two attempts to answer the same pending question produce exactly one accepted answer; any later attempt for that question receives the no-longer-pending outcome, and the waiting work resumes at most once.
- Refused answers: An answer for a question that was already answered, withdrawn, expired or unknown is refused with the identified no-longer-pending outcome, and neither the pending set nor the waiting work changes.
- Refused answers: An answer with too many or too few selections, an option that was not offered, free text where free text is not allowed, or missing required content is refused with the identified invalid-answer outcome; the question remains pending and a later valid answer is accepted.
- Refused answers: Two answer attempts for the same pending question yield exactly one accepted answer and one identified no-longer-pending refusal, and the waiting work resumes exactly once.

### 4. Preserved mechanism and documented daemon API
- Preserved mechanism and documented API: The existing universal question mechanism stays the single mechanism agents use and its access rules are unchanged; this work exposes existing questions to clients and accepts their answers without creating a second mechanism, changing which agents may ask, or altering existing question semantics.
- Preserved mechanism and documented API: The question-and-answer behaviour is described in the standalone documented daemon API: how a pending question is announced, what it exposes about options, free text and single- or multi-select, how several pending questions are listed and answered in order, how an accepted answer resumes waiting work, and the identified outcomes for answers to questions no longer pending and for answers that do not fit the question. The written description is read by a person; no automated check of that text is required.
- Preserved mechanism and documented API: Against a really running daemon in the declared real end-to-end observation of the daemon, a real connected client sees an agent's pending question, submits an answer, and the daemon accepts it and resumes the waiting work, with no substitute for the daemon or for the client's path into it.
- Preserved mechanism and documented API: The observable behaviour of the universal question mechanism is unchanged, the same agents keep access, no new agent gains access, and existing single-select, multi-select and free-text semantics stay as they were.
- Preserved mechanism and documented API: Reading the standalone documented daemon API confirms that it describes pending-question visibility, options, free text, single- and multi-select, ordered pending questions, submitting an answer, resuming waiting work, and the identified outcomes for answers to questions no longer pending and for answers that do not fit the question.
- Preserved mechanism and documented API: In the declared real end-to-end observation of the daemon, a question raised by an agent reaches the really running daemon's connected client, the client's answer is accepted by that daemon and the waiting work resumes with exactly the supplied answer, and the observation uses no substitute for the daemon or for the client's path into it; starting, stopping and reporting the daemon's status remain direct owner actions outside the client-facing interaction.

## End-to-end Scope

—

## Scope Boundaries

- Presenting pending agent questions to connected clients with options, free-text capability and single- or multi-select nature.
- Presenting several pending questions in the order they were raised and handling their answers in order.
- Accepting a client's answer to a pending question through the daemon and resuming the waiting work with exactly what was supplied.
- Clearly identified refusals for answers to questions that are no longer pending, answers that do not fit the question, and repeated attempts for the same question.
- Describing the question-and-answer behaviour in the standalone documented daemon API.
- Keeping the existing universal question mechanism and its access rules unchanged.
- Observing the question exchange against a really running daemon with a real connected client in the declared real end-to-end observation of the daemon.
- Changing which agents may ask questions through the universal question mechanism.
- Adding a new question mechanism or replacing the universal question mechanism.
- Building or changing the interactive terminal client's rendering of questions and its terminal user experience, which belong to later work.
- Delivering the future SDK or the future Telegram bot.
- Redefining how the daemon itself is started, stopped or reported on.
- Changing the release, planning or review process.
- Adding a further client surface beyond the documented daemon API.

## Risks

- If connected clients are not told that a question is no longer pending, a client could keep showing a stale question or submit an answer twice; announcing the resolved state and the identified no-longer-pending refusal mitigate this.
- When questions from several agents are pending at the same time, an answer could be attributed to the wrong waiting work; every answer names its question and the order in which questions were raised is preserved.
- The client-facing surface could accidentally duplicate the universal question mechanism or loosen its access rules; the existing mechanism stays the single source and its behaviour must stay unchanged.
- The documented daemon API could drift from the delivered behaviour; the written description must state what is actually delivered.
- Resuming waiting work must happen exactly once when all required answers are accepted; accepting only one answer per question prevents duplicate resumption.
- This task defines the daemon-side exchange and its real observation through a connected client; it does not cover the interactive terminal client's own rendering of questions, which belongs to later work and must not be claimed as proven here.

## Open Questions

- None.

## Assumptions

- The daemon's client-facing surface, its streaming behaviour and its refusal conventions are established by the rest of the release; this work defines the question-and-answer behaviour within them.
- A question stops being pending when it has been answered once, withdrawn or expired, and an answer naming an unknown question is treated the same way.
- The order in which questions become pending is the order in which clients see them and answer them.
- A client that connects while questions are pending obtains them without an agent having to raise another question.
- A set of questions from one waiting agent is answered in full before that agent's work resumes; one accepted answer alone does not resume work while other required questions of the same set remain unanswered.
- Free text may be combined with selected options for a multi-select question when the question declares that free text is allowed, and may be supplied alone when it is allowed.
- The universal question mechanism already decides which agents may ask questions and how a question's answers are shaped; the daemon preserves those decisions and reports them consistently.
- The real observation of the question exchange uses the running daemon and a real client connected to it, rather than the interactive terminal client's interface, because that client's rendering of questions belongs to later work.
- Verification of the interactive terminal client's own rendering of questions belongs to the later client work and is not claimed by this task.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 - Initial specification for delivering agent questions and answers through the daemon.
- 1.1.0 - Grouped requirements and acceptance into cohesive titled work packages and restated them as observable behaviour.
- 1.2.0 - Titled work packages required by the review and removed remaining references to internal verification mechanics.
- 1.3.0 - Resolved the contradiction between acceptance and end-to-end scope: the declared real end-to-end observation of the daemon is now named as the verification of the question exchange, a requirement and acceptance criterion state the real daemon-plus-client observation, and the risk of conflating it with the interactive terminal client's rendering is recorded.
- 1.4.0 - Split the requirements and acceptance into four cohesive work packages of at most four acceptance criteria each, and restated requirements, acceptance, constraints, goals, user stories, risks and assumptions as observable product behaviour only, with no commands, files, automation or verification steps.
