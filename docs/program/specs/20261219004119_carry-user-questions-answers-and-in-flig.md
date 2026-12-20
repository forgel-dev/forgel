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
| Created | 2026-12-20T06:26:05+00:00 |
| Source | Plan `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Clients have no way to reach the agent question mechanism or to stop running work through the documented daemon API: a pending agent question, the owner's answer and the interruption of an in-flight request are only reachable through the engine's own command surface. Without them the contract is incomplete and no client built on it can present a question, deliver an answer or cancel running work.

**Outcome:** A running daemon, through its documented API, reports which agent questions are pending, accepts the owner's answer in exactly the forms the engine's established question behaviour accepts, and stops a named in-flight request with an outcome that says whether anything was stopped and why not. The waiting agent resumes from the recorded answer, an interrupted request ends as interrupted while keeping the answer text already delivered, invalid answers and impossible interruptions are refused with a stated reason and change nothing, the standalone contract describes all of this, and the engine's existing client-visible question behaviour is unchanged.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on: the interactive terminal client, an SDK and a standalone Telegram bot. User questions and answers and request interruption are part of that contract, so a client can present a pending question, answer it and cancel running work without touching the engine command line, while the daemon's own start, stop and status remain direct engine operations.

## User Experience

The owner is asked a question by an agent and the question appears to any client of the documented daemon API with its prompt, its offered options and whether it takes a single choice or several. The owner answers by choosing exactly one option or by writing their own text, or - for a question that allows several choices - by choosing any number of options, optionally together with their own text, or by declining; the agent continues from that answer. Holding the question and delivering the answer work inside one project, or across every project when none is set, and other projects' questions are not mixed in. While work runs the owner can ask for a named request to be stopped; it ends as interrupted while keeping the answer text already delivered, and when nothing could be stopped the outcome says plainly why. Approval and staging gates never appear as questions.

## Roadmap

—

## Goals

- A client of the documented daemon API can observe a pending agent question, answer it in each accepted form, and see the waiting agent resume.
- The answer forms accepted and refused through the daemon API match the engine's established question behaviour exactly, with a single-choice question never accepting an offered option together with the owner's own text.
- A client of the documented daemon API can stop a named in-flight request and learn whether it was stopped and, when not, why.
- The daemon API documentation covers the pending-question listing, the answer forms and the interruption operation, including their refusals, reasons and protocol version.

## Non-Goals

- Approval and staging gates treated as questions or answerable through the question operations.
- Any change to the engine's established client-visible question semantics, including which answers are accepted or refused and how a declined question is settled.
- The separate client, the SDK and the replacement Telegram bot; they belong to later releases.
- Changing how the daemon itself is started, stopped or reported, and any other part of the contract owned by other tasks of the release.
- Revising, replacing or withdrawing an answer that was already recorded.
- A web interface or any client surface beyond the documented daemon API.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A universal agent question mechanism exists: options plus a free-text answer, several questions as a list, and access granted only to agents that need it. | D-044 |
| — | Forgel Code renders questions as options with choose-or-type-your-own, like Claude Code. | D-045 |
| — | A separate multi-select variant with a checkbox interface and a free-text form is required. | D-046 |
| — | The documented daemon API layer covers operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | D-111 |
| — | The daemon's own life cycle stays a direct command-line operation; all client operations work through the daemon API. | D-112 |
| — | Forgel Code keeps its current behaviour - messages, streamed replies, questions and answers, interruption, project handling - while moving onto the daemon API and SDK; this release delivers the engine side. | D-114 |
| — | The documented daemon API is created from the current client-engine interaction implementation and covers user questions and answers and request interruption. | D-117 |
| — | The machine-readable parameterised CLI commands are no longer the client's entry point; client operations go through the daemon API and the SDK, and the CLI keeps the daemon's life-cycle operations. | D-118 |
| — | A user message preempts background work after one completed step for any agent, and the chat agent decides where to route the request. | D-120 |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a proportionate reset cost. | D-122 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 |

## Functional Requirements

- **FR-1**: A client of the documented daemon API can ask a running daemon which agent questions are pending and receive, for each one, its prompt, the options it offers, whether it takes a single choice or several, and when it was asked, oldest first.
- **FR-2**: Question scope: when the caller has a project set for the request or for its session the listing contains only that project's pending questions; when no project is set the listing contains every project's pending questions as one ordered list, each entry naming the project it belongs to; the daemon's own active project is never used in place of the caller's scope.
- **FR-3**: An approval or staging gate is never reported as a pending question; listing changes no question and records no answer; a listing with nothing pending is a successful outcome saying there are no pending questions.
- **FR-4**: Answer delivery: a client can deliver the owner's answer to a named pending question over the documented daemon API; the waiting agent resumes from that answer and the question no longer appears among the pending ones afterwards.
- **FR-5**: Accepted answer forms: a single-choice question accepts exactly one offered option, or the owner's own text alone, and never an offered option together with the owner's own text; a multi-select question accepts any number of offered options, optionally together with the owner's own text, and accepts the owner's own text alone; declining a question is a separate settled decision and not an answer form.
- **FR-6**: Answer refusals: an answer is refused with a stated reason and nothing is changed when it carries no option and no text, names an option the question does not offer, names more than one offered option for a single-choice question, or combines an offered option with the owner's own text for a single-choice question; the refusal leaves the question pending and the daemon serving the next request normally.
- **FR-7**: Only pending questions can be answered: an answer to a question that is unknown or no longer pending is refused with a stated reason and records nothing further.
- **FR-8**: Interruption: a client can ask a running daemon to stop a named in-flight request; the stopped operation ends as interrupted, keeping the answer text already delivered, while the daemon stays running and serves the next request normally.
- **FR-9**: An interruption outcome reports whether anything was stopped and, when nothing was stopped, states why, telling apart an unknown request, a request that already ended, a request that cannot be interrupted and a request already being interrupted.
- **FR-10**: Interruption scope and repetition: with a project set a caller stops only requests of that project, and a request of another project reads as unknown and is not stopped; with no project set any in-flight request may be stopped; interrupting an already interrupted request changes nothing and reports that it is already being interrupted.
- **FR-11**: The standalone documentation of the daemon API describes the pending-question listing, every accepted and refused answer form including declining, the interruption operation with its reasons and its interrupted outcome, and the protocol version that carries them, so a client author can work from that text alone; the documentation is established correct by reading it.
- **FR-12**: The established client-visible question behaviour of the engine is unchanged: a single-choice question takes exactly one offered option or the owner's own text alone and never both, a multi-select question takes several options optionally with own text, declining settles a question as declined, and empty, unknown or several-for-a-single-choice answers are refused.

## User Stories

- As a client built on the documented daemon API I want to learn which agent questions are pending, so that I can present them to the owner with their options.
- As the owner I want to answer an agent question by choosing one option, or writing my own text, or - for a question that allows several choices - choosing several options optionally with my own text, or declining, so that the waiting agent continues from my decision.
- As a client I want an invalid answer refused with a clear reason, so that I can correct it without changing the agent's state.
- As the owner I want to stop a running request and be told plainly whether it was stopped and, if not, why.
- As a third-party client author I want the contract to describe the question and interruption operations completely, so that I can build a client from that text alone.

## Acceptance Criteria

- **AC-1**: A running daemon reports each pending question with its prompt, the offered options, whether it is single-choice or multi-select and when it was asked, oldest first; with nothing pending it reports a successful outcome that there are no pending questions.
- **AC-2**: With a project set the listing returns only that project's pending questions; with no project set it returns every project's pending questions each naming its project; the daemon's active project is never substituted; an approval or staging gate never appears; listing changes no question.
- **AC-3**: Delivering an accepted answer to a named pending question lets the waiting agent resume and removes the question from the pending list.
- **AC-4**: Single-choice answers naming exactly one offered option, single-choice answers carrying the owner's own text alone, multi-select answers naming one or several offered options with or without the owner's own text, and declining are each accepted, matching the engine's established question behaviour.
- **AC-5**: An answer that is empty, names an option the question does not offer, names more than one offered option for a single-choice question, or combines an offered option with the owner's own text for a single-choice question is refused with a stated reason and leaves the question pending.
- **AC-6**: An answer delivered to a question that is unknown or no longer pending is refused with a stated reason and nothing further is recorded.
- **AC-7**: A named in-flight request stops when interrupted, ends as interrupted while keeping the answer text already delivered, and the daemon serves the next request normally afterwards.
- **AC-8**: When nothing is stopped the interruption outcome states why, telling apart an unknown request, a request that already ended, a request that cannot be interrupted and a request already being interrupted; interrupting the same request a second time changes nothing.
- **AC-9**: With a project set a request of another project reads as unknown and is not stopped; with no project set any in-flight request may be stopped.
- **AC-10**: The standalone daemon API documentation covers the pending-question listing, the accepted and refused answer forms including declining, the interruption operation with its reasons and interrupted outcome, and the protocol version; the text is judged by reading it.
- **AC-11**: The engine's existing question behaviour is unchanged, and the terminal client's real-terminal experience of question listing, single-choice answering, typed answering, multi-select answering and interruption behaves as before and fails on a regression.

## Work Packages

### 1. Pending question listing and its scope
- A client of the documented daemon API can ask a running daemon which agent questions are pending and receive, for each one, its prompt, the options it offers, whether it takes a single choice or several, and when it was asked, oldest first.
- Question scope: when the caller has a project set for the request or for its session the listing contains only that project's pending questions; when no project is set the listing contains every project's pending questions as one ordered list, each entry naming the project it belongs to; the daemon's own active project is never used in place of the caller's scope.
- An approval or staging gate is never reported as a pending question; listing changes no question and records no answer; a listing with nothing pending is a successful outcome saying there are no pending questions.
- A running daemon reports each pending question with its prompt, the offered options, whether it is single-choice or multi-select and when it was asked, oldest first; with nothing pending it reports a successful outcome that there are no pending questions.
- With a project set the listing returns only that project's pending questions; with no project set it returns every project's pending questions each naming its project; the daemon's active project is never substituted; an approval or staging gate never appears; listing changes no question.

### 2. Answer delivery and accepted answer forms
- Answer delivery: a client can deliver the owner's answer to a named pending question over the documented daemon API; the waiting agent resumes from that answer and the question no longer appears among the pending ones afterwards.
- Accepted answer forms: a single-choice question accepts exactly one offered option, or the owner's own text alone, and never an offered option together with the owner's own text; a multi-select question accepts any number of offered options, optionally together with the owner's own text, and accepts the owner's own text alone; declining a question is a separate settled decision and not an answer form.
- Delivering an accepted answer to a named pending question lets the waiting agent resume and removes the question from the pending list.
- Single-choice answers naming exactly one offered option, single-choice answers carrying the owner's own text alone, multi-select answers naming one or several offered options with or without the owner's own text, and declining are each accepted, matching the engine's established question behaviour.

### 3. Refused answers and only pending questions answered
- Answer refusals: an answer is refused with a stated reason and nothing is changed when it carries no option and no text, names an option the question does not offer, names more than one offered option for a single-choice question, or combines an offered option with the owner's own text for a single-choice question; the refusal leaves the question pending and the daemon serving the next request normally.
- Only pending questions can be answered: an answer to a question that is unknown or no longer pending is refused with a stated reason and records nothing further.
- An answer that is empty, names an option the question does not offer, names more than one offered option for a single-choice question, or combines an offered option with the owner's own text for a single-choice question is refused with a stated reason and leaves the question pending.
- An answer delivered to a question that is unknown or no longer pending is refused with a stated reason and nothing further is recorded.

### 4. In-flight interruption and its outcome
- Interruption: a client can ask a running daemon to stop a named in-flight request; the stopped operation ends as interrupted, keeping the answer text already delivered, while the daemon stays running and serves the next request normally.
- An interruption outcome reports whether anything was stopped and, when nothing was stopped, states why, telling apart an unknown request, a request that already ended, a request that cannot be interrupted and a request already being interrupted.
- Interruption scope and repetition: with a project set a caller stops only requests of that project, and a request of another project reads as unknown and is not stopped; with no project set any in-flight request may be stopped; interrupting an already interrupted request changes nothing and reports that it is already being interrupted.
- A named in-flight request stops when interrupted, ends as interrupted while keeping the answer text already delivered, and the daemon serves the next request normally afterwards.
- When nothing is stopped the interruption outcome states why, telling apart an unknown request, a request that already ended, a request that cannot be interrupted and a request already being interrupted; interrupting the same request a second time changes nothing.
- With a project set a request of another project reads as unknown and is not stopped; with no project set any in-flight request may be stopped.

### 5. Contract documentation and preserved question behaviour
- The standalone documentation of the daemon API describes the pending-question listing, every accepted and refused answer form including declining, the interruption operation with its reasons and its interrupted outcome, and the protocol version that carries them, so a client author can work from that text alone; the documentation is established correct by reading it.
- The established client-visible question behaviour of the engine is unchanged: a single-choice question takes exactly one offered option or the owner's own text alone and never both, a multi-select question takes several options optionally with own text, declining settles a question as declined, and empty, unknown or several-for-a-single-choice answers are refused.
- The standalone daemon API documentation covers the pending-question listing, the accepted and refused answer forms including declining, the interruption operation with its reasons and interrupted outcome, and the protocol version; the text is judged by reading it.
- The engine's existing question behaviour is unchanged, and the terminal client's real-terminal experience of question listing, single-choice answering, typed answering, multi-select answering and interruption behaves as before and fails on a regression.

## End-to-end Scope

—

## Scope Boundaries

- A running daemon reports which agent questions are pending, with prompt, offered options, single-choice or multi-select kind, and when each was asked, oldest first.
- The question listing follows the caller's project scope, and a caller with no project sees every project's pending questions each naming its project; the daemon's own active project is never substituted for the caller's.
- The owner's answer is delivered to a named pending question in exactly the forms the engine's established question behaviour accepts, declining included, and the waiting agent resumes from it.
- Invalid answers are refused with a stated reason and change nothing.
- A named in-flight request can be interrupted, with an outcome that says whether anything was stopped and why not.
- The standalone daemon API contract describes the pending-question listing, the accepted and refused answer forms including declining, and the interruption operation with its reasons and its interrupted outcome, within its protocol version.
- Approval and staging gates treated as questions or answerable through the question operations.
- Any change to the engine's established client-visible question semantics, including which answers are accepted or refused and how a declined question is settled.
- The separate client, the SDK and the replacement Telegram bot; they belong to later releases.
- Changing how the daemon itself is started, stopped or reported, and any other part of the contract owned by other tasks of the release.
- Revising, replacing or withdrawing an answer that was already recorded.
- A web interface or any client surface beyond the documented daemon API.

## Risks

- If an answer form the engine's established behaviour refuses were accepted through the daemon API, a client could settle a question in a way the engine never allows; the accepted and refused forms must match the engine's existing behaviour exactly.
- A contract description that diverges from what the daemon actually does misleads a third-party client author; correctness must be confirmed by reading.
- This behaviour overlaps with the rest of the contract and its versioning; two divergent descriptions of the same question and interruption operations could drift.
- Interruption depends on running work reaching a step boundary; work that never reaches one must report itself as not interruptible rather than hang.
- Answering another project's question or stopping another project's request would cross project boundaries, so scoping must hold for both operations.
- Verification of questions and interruption in a real terminal depends on the engine being able to present a question and run a stoppable request deterministically.

## Open Questions

- None.

## Assumptions

- A pending question is reachable by an identity the listing reports, so a client can answer the question it was shown.
- Declining is recorded as a settled decision of the question, distinct from a delivered answer, and is not an answer form.
- Interruption is reported as unavailable for requests the daemon cannot stop, and as available for operations whose work reaches a step boundary.
- The delivered answer is recorded durably, so the waiting agent resumes from it even across a daemon restart.
- The pending-question listing and the interruption operation follow the same project scoping rule as the contract's other client operations.
- A question's kind and option details are carried by the contract rather than invented per client, because clients render single-choice, multi-select and free text differently.

## Related Documents

- docs/daemon-api.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of pending agent questions, answer delivery and in-flight interruption over the daemon API.
- 2.0.0 — restated the accepted answer forms to match the engine's established question behaviour exactly (a single-choice question takes exactly one offered option or the owner's own text alone, never both; a multi-select question takes any number of offered options optionally with the owner's own text; declining is a separate settled decision), grouped requirements and acceptance into cohesive work packages, and removed implementation detail and commands from the document.
- 2.1.0 — gave every work package a title and removed remaining implementation wording from the document.
