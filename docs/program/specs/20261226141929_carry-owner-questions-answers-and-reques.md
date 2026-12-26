# Task Spec: Carry owner questions, answers and request interruption over the SDK

## Document Information

| Field | Value |
|-------|-------|
| Feature | Carry owner questions, answers and request interruption over the SDK |
| Project | — |
| Task | `20261226141929_carry-owner-questions-answers-and-reques` |
| Plan | `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Repository | `sdk` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T14:19:29+00:00 |
| Source | Plan `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Python SDK for the Forgel daemon API contract has no way to carry the owner's side of the conversation with a running daemon: it cannot read the decisions agents wait for, cannot record the owner's answer or decline, cannot feed answer input to a running request that asks for it, and cannot interrupt an in-flight request and report what happened to it. Without these capabilities no client can settle an agent question or stop work that is already running.

**Outcome:** A client author using the library reads the pending owner questions for one project or, when no project is set, across every project with each question labelled by its project; records an answer as a single chosen option, a set of chosen options, the owner's own text or a decline, with the validation the published contract requires; delivers answer input to a running request that asks for it and states when no more input follows; interrupts an in-flight request by the identifier the caller supplied and receives the structured interruption outcome; and receives the interrupted request's own terminal outcome together with the answer text already delivered. Every failure of these capabilities reaches the caller as a structured error, every capability behaves the same over a local connection and over a remote one, and each behaviour is covered by the repository's own tests.

## Product Intent

The recorded owner request for the SDK release of the roadmap — 'owner questions and answers, and request interruption' delivered by a thin library that works only through the published daemon API contract, never calls the engine's own surface as an intermediary and has no runtime dependency beyond the Python standard library — makes the owner's side of the daemon conversation available to every future client instead of leaving it inside the engine.

## User Experience

A client author lists the questions agents are waiting on and sees them either confined to one project or as one ordered list across all projects, each question showing the asking agent, the offered options with their descriptions, whether several options may be chosen, that their own typed answer is always available, and the project it belongs to. They answer with one option, several options, their own words or a decline, and see the decision the asking agent receives; a refused answer leaves the question open and states the reason. While a request runs they can supply answer input to it and state that no more input follows, and they can stop it by the identifier they gave it, learning whether it was stopped and, if not, why; the stopped request reports the interruption together with the part of the answer already delivered. The same behaviour applies locally with automatic trusted access and remotely with an explicit address and access token.

## Roadmap

—

## Goals

- Let a caller read the waiting owner questions confined to one project, or across every project when no project is set, with each question fully described and labelled by its project, without changing anything.
- Let a caller record an answer as a single chosen option, a set of chosen options, the owner's own text or a decline, with the contract's refusals returned as structured failures that leave the question unchanged.
- Report to the caller the decision the asking agent receives and the question's state after the answer, including that an answered question is closed and a declined one stays answerable later.
- Let a caller supply answer input to a running request that asks for it and state that no more input follows, addressed by an identifier the caller supplied or the library named and exposed.
- Let a caller interrupt an in-flight request by the identifier it supplied and report the structured interruption outcome, including why nothing was stopped when nothing was.
- Report the interrupted request's terminal outcome together with the answer text already delivered, without affecting waiting questions or pending file-change confirmations.
- Keep these capabilities identical over local automatic access and remote address-and-token access, dependency-free beyond the standard library, and backed by structured errors and protocol version checking.
- Cover each behaviour with the repository's own tests.

## Non-Goals

- Packaging, installation and distribution of the library
- Automatic trusted local access and remote access by an explicit address and access token, including access-token administration
- Invocation of the other operations of the contract and protocol version checking in general
- The two streaming channels, their reconnection and their fresh subscription snapshot
- User documentation updates for these capabilities
- Proof of these capabilities against a real running daemon in a declared end-to-end scenario held outside this repository
- Any change to the engine, to the published daemon API contract, to the daemon's own life-cycle operations, to Forgel Code, to a Telegram bot or to a web interface
- Answering, declining, withdrawing or advancing a question on the caller's behalf other than by the explicit answer or decline the caller supplies

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A separate documented daemon API layer exists, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning; the SDK is a thin library in its own new repository that works only through this published contract. | User decision log: D-111, D-113, D-117, D-124 (owner refactor request, items 2 and 3) |
| — | Client operations go through the daemon API and the SDK; the machine-readable parameterised entry point is no longer the client's, and the daemon's own life cycle stays a direct engine operation. | User decision log: D-112, D-118, D-127, D-138, D-139 |
| — | Exactly two project modes: a project set explicitly, where everything is confined to that project, or no project set, where every daemon message is shown unfiltered and no project is attributed to another. | User decision log: D-047 and its replacement D-052 |
| — | User messages and operations are handled inside the daemon's main loop; a user message preempts background work only after one completed step, for any agent, and the chat agent decides where to route the request. | User decision log: D-107, D-108, D-120, D-140 |
| — | End-to-end rules are binding on every plan, specification, acceptance criterion, implementation, verification, review and audit: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or scenario groups with a proportionate cost. | User decision log: D-122, D-142 |
| — | Correctness of documentation is established by review of the text; automated checks that read documentation are forbidden. | User decision log: D-023, D-106, D-123, D-143 |
| — | Same-machine access is automatic over the loopback listener with a per-user local credential issued by the engine home, so the owner configures no token for local use and the trust boundary stays the current operating-system user only. | Owner answer recorded in the release plan notes, question q-136e7a969092 ("Loopback HTTP with an auto-issued local credential") |
| — | Remote access is an explicit secured address behind the owner's TLS-terminating reverse proxy, with the daemon never terminating TLS itself, so the peer is verified before the access token is sent and the token is never sent over plaintext. | Owner answer recorded in the release plan notes, question q-054640e167b9 ("Only behind a TLS-terminating reverse proxy") |
| — | The SDK never starts, stops or reports on the daemon and never depends on the engine's internals; access-token administration stays outside SDK scope. | Release plan notes citing D-112, D-138 and the owner's constraint in the recorded SDK request; owner answer q-a22cce43658b is engine-side token administration and out of SDK scope |

## Functional Requirements

- **FR-1**: Reading pending questions is confined to one named project when a project is given, and returns the waiting questions of every project together when no project is given, each question labelled with the project it belongs to; the daemon's active project is never used as the scope.
- **FR-2**: Pending questions are returned as one ordered list, oldest first, and each question carries its identifier, the agent that asked it, its session, its text, the offered options in the order offered with each option's label and description, whether several options may be chosen at once, that the owner's own typed answer is always available, when it was asked, its status, its answer while the question still waits, and the project it belongs to.
- **FR-3**: Reading pending questions changes nothing: it never answers, declines, withdraws or advances a question, and an engine approval or staging gate is never presented as an agent question.
- **FR-4**: A scope holding no waiting question succeeds and its outcome states in plain words that no decision is waiting, while a project that cannot be resolved is reported as a structured failure and never as an empty list.
- **FR-5**: The library records the owner's answer to one waiting question addressed by its identifier within a project scope: a question offering a single choice accepts exactly one offered option or the owner's own typed text and never both; a question allowing several choices accepts any number of offered options, optionally together with the owner's own text, and accepts the owner's own text alone; a decline is recorded as a settled decline instead of an answer.
- **FR-6**: A refused answer leaves the question unchanged and returns a structured failure whose message states the reason; refused are an answer with neither a chosen option nor own text, an unknown option, more than one option for a single-choice question, an offered option together with own text for a single-choice question, an identifier unknown in the scope, an answer to a question that already has an answer, and a decline of a question that is already settled; with a project set, answering is confined to that project so another project's question is not found.
- **FR-7**: The answer outcome reports the question as it stands after the answer and the decision the asking agent receives: the question, the asking agent, the question text, whether several choices were allowed, whether it was declined, the chosen options with each one's label and description in the order offered, the owner's text, and whether the answer was recorded in the owner's own words.
- **FR-8**: An answered question is closed and leaves the pending list, every further answer or decline against it is refused leaving the recorded answer unchanged, and a declined question leaves the pending list, cannot be declined again and stays answerable later; the recorded answer is the same settled question for every client of that daemon, reaches the asking agent exactly once and is never applied to another question, and recording it lets the waiting agent continue while the daemon keeps running.
- **FR-9**: The library lets the caller supply answer input to a running request that asks for it, addressed by the identifier that names that running request, and lets the caller state that no more answer input follows; each accepted piece of input is acknowledged.
- **FR-10**: The identifier naming a running request is the one the caller supplied when issuing the request; when the caller supplies none, the library names the request itself and makes that identifier readable from the request the caller holds, so the same identifier addresses the request for answer input and for interruption.
- **FR-11**: Supplying answer input does not disturb the running request: its streamed output and its terminal outcome still arrive in order while input is delivered, and an input addressed to an identifier that names no running request fails with a structured error.
- **FR-12**: The library asks the daemon to stop the request named by the identifier the caller supplied and reports the structured outcome: the identifier asked to stop, whether this call stopped the request, the reason when nothing was stopped (unknown request, already finished, not interruptible, already interrupted), the operation of the stopped request when known, and the project when a project is set.
- **FR-13**: An interruption that stops nothing still succeeds as an operation and states that nothing was interrupted; repeating an interruption of the same running request reports that it is already interrupted with no further effect, and a request that finished naturally before the interruption arrived keeps its own outcome and reads as finished.
- **FR-14**: The interruption takes effect while the request still runs instead of waiting behind it: the request completes at most the step already in progress and starts no later step, while other requests and other projects are unaffected; with a project set, only a running request of that project can be interrupted and a request of another project reads as unknown; a missing or empty request identifier is refused as an invalid parameter before any work changes.
- **FR-15**: The interrupted request's own terminal outcome reports the interruption as a failure carrying the interruption error, and its result reports the interrupted outcome together with the answer text already delivered, empty when none was delivered, stating that the request was interrupted; interruption never answers, declines, withdraws or removes a waiting question and never accepts or rejects a pending file-change confirmation, and an answer recorded afterwards settles its question normally without restarting or resuming the interrupted request.
- **FR-16**: Every capability above behaves identically over the library's local connection with automatic trusted access and over a remote connection made by an explicit address and access token; the library reaches the daemon only through the published daemon API contract, depends on nothing inside the engine, and adds no runtime dependency beyond the Python standard library.
- **FR-17**: Every failure of these capabilities reaches the caller as a structured error carrying the contract's failure kind and a message, the caller never has to read free-form text to tell success from failure, and a reply whose protocol version the library does not support is reported as a clear incompatibility error.
- **FR-18**: Each behaviour stated in this task is covered by the repository's own tests.

## User Stories

- As a client author I want to read the waiting owner questions either confined to one project or across every project so that the owner sees every decision a running daemon waits on.
- As a client author I want to answer a question with one option, several options, my own text or a decline so that the asking agent continues with the decision the owner actually made.
- As a client author I want a refused answer to leave the question as it was and tell me the reason so that the owner can correct the answer instead of losing the question.
- As a client author I want to supply answer input to a running request that asks for it so that an operation waiting for the owner can proceed without restarting.
- As a client author I want to interrupt a running request by the identifier I supplied and learn whether it stopped and why not so that long work can be stopped from a client.
- As a client author I want the stopped request to report the part of the answer already delivered so that the client keeps what the owner already saw.

## Acceptance Criteria

- **AC-1**: Asking for pending questions with a project set returns only that project's waiting questions, and asking with no project set returns every project's waiting questions as one oldest-first list with each question labelled by its project; no question of one project is ever attributed to another.
- **AC-2**: Each returned question shows its identifier, asking agent, session, text, offered options in the offered order with label and description, whether several choices are allowed, that the owner's own typed answer is always available, when it was asked, its status and its project, and a waiting question shows no answer.
- **AC-3**: Reading pending questions leaves every question exactly as it was — nothing answered, declined, withdrawn or advanced — and no engine approval or staging gate appears as an agent question.
- **AC-4**: A scope with no waiting question succeeds and states in plain words that no decision is waiting, while a project that cannot be resolved fails with a structured error and is never reported as an empty list.
- **AC-5**: Choosing one offered option on a single-choice question, choosing several options optionally with own text on a multiple-choice question, giving own text alone, and declining a question each record the expected settled state, and the answered or declined question no longer appears in the pending list.
- **AC-6**: Each refused answer leaves the question unchanged and returns a structured failure stating the reason: nothing chosen and no text, an unknown option, two options for a single-choice question, an option together with own text for a single-choice question, an unknown identifier, a second answer to an already answered question, and a second decline.
- **AC-7**: The answer outcome carries the asking agent, the question text, whether several choices were allowed, whether it was declined, the chosen options with their labels and descriptions in the offered order, the owner's text, and whether the text was the owner's own answer.
- **AC-8**: After an answer is recorded, a further answer or decline against that question is refused and the recorded answer stays unchanged, the settled question is the same for every client of that daemon, and a declined question becomes answerable again later.
- **AC-9**: The caller supplies answer input to a running request by that request's identifier and states when no more input follows, and each accepted piece of input is acknowledged.
- **AC-10**: When the caller supplied no identifier for a request it issued, the library names the request itself and makes that identifier readable to the caller, and the same identifier addresses the request for answer input and for interruption.
- **AC-11**: While answer input is supplied the running request's streamed output and terminal outcome still arrive in order, and an input addressed to an identifier that names no running request fails with a structured error.
- **AC-12**: An interruption names the identifier the caller supplied and reports whether the request was stopped, the reason when nothing was stopped, and the operation of the stopped request when known.
- **AC-13**: Interrupting a request that already finished, interrupting an unknown identifier and interrupting the same running request twice each succeed as an operation while stating why nothing was stopped, and no second stop takes effect.
- **AC-14**: An interrupted request reports its own interruption as a failure carrying the answer text already delivered, empty when none, and the interruption error, while a waiting question and a pending file-change confirmation stay untouched and a later answer still settles its question.
- **AC-15**: With a project set, a running request of another project is not interruptible and reads as unknown, a request scope that cannot be resolved fails with a structured error, and a missing or empty request identifier is refused before any work changes.
- **AC-16**: Each capability of this task behaves the same over a local connection with automatic trusted access and over a remote connection made by an explicit address and access token.
- **AC-17**: Every failure of these capabilities reaches the caller as a structured error with the contract's failure kind and message without relying on free-form text, and a protocol version the library does not support produces a clear incompatibility error.
- **AC-18**: The library adds no runtime dependency beyond the Python standard library and depends on nothing inside the engine.
- **AC-19**: The repository's own tests exercise each behaviour above through the library's public surface and pass.

## Work Packages

### 1. Read the pending owner questions in either project scope
- Reading pending questions is confined to one named project when a project is given, and returns the waiting questions of every project together when no project is given, each question labelled with the project it belongs to; the daemon's active project is never used as the scope.
- Pending questions are returned as one ordered list, oldest first, and each question carries its identifier, the agent that asked it, its session, its text, the offered options in the order offered with each option's label and description, whether several options may be chosen at once, that the owner's own typed answer is always available, when it was asked, its status, its answer while the question still waits, and the project it belongs to.
- Reading pending questions changes nothing: it never answers, declines, withdraws or advances a question, and an engine approval or staging gate is never presented as an agent question.
- A scope holding no waiting question succeeds and its outcome states in plain words that no decision is waiting, while a project that cannot be resolved is reported as a structured failure and never as an empty list.
- Asking for pending questions with a project set returns only that project's waiting questions, and asking with no project set returns every project's waiting questions as one oldest-first list with each question labelled by its project; no question of one project is ever attributed to another.
- Each returned question shows its identifier, asking agent, session, text, offered options in the offered order with label and description, whether several choices are allowed, that the owner's own typed answer is always available, when it was asked, its status and its project, and a waiting question shows no answer.
- Reading pending questions leaves every question exactly as it was — nothing answered, declined, withdrawn or advanced — and no engine approval or staging gate appears as an agent question.
- A scope with no waiting question succeeds and states in plain words that no decision is waiting, while a project that cannot be resolved fails with a structured error and is never reported as an empty list.

### 2. Record the owner's answer or decline and report the recorded decision
- The library records the owner's answer to one waiting question addressed by its identifier within a project scope: a question offering a single choice accepts exactly one offered option or the owner's own typed text and never both; a question allowing several choices accepts any number of offered options, optionally together with the owner's own text, and accepts the owner's own text alone; a decline is recorded as a settled decline instead of an answer.
- A refused answer leaves the question unchanged and returns a structured failure whose message states the reason; refused are an answer with neither a chosen option nor own text, an unknown option, more than one option for a single-choice question, an offered option together with own text for a single-choice question, an identifier unknown in the scope, an answer to a question that already has an answer, and a decline of a question that is already settled; with a project set, answering is confined to that project so another project's question is not found.
- The answer outcome reports the question as it stands after the answer and the decision the asking agent receives: the question, the asking agent, the question text, whether several choices were allowed, whether it was declined, the chosen options with each one's label and description in the order offered, the owner's text, and whether the answer was recorded in the owner's own words.
- An answered question is closed and leaves the pending list, every further answer or decline against it is refused leaving the recorded answer unchanged, and a declined question leaves the pending list, cannot be declined again and stays answerable later; the recorded answer is the same settled question for every client of that daemon, reaches the asking agent exactly once and is never applied to another question, and recording it lets the waiting agent continue while the daemon keeps running.
- Choosing one offered option on a single-choice question, choosing several options optionally with own text on a multiple-choice question, giving own text alone, and declining a question each record the expected settled state, and the answered or declined question no longer appears in the pending list.
- Each refused answer leaves the question unchanged and returns a structured failure stating the reason: nothing chosen and no text, an unknown option, two options for a single-choice question, an option together with own text for a single-choice question, an unknown identifier, a second answer to an already answered question, and a second decline.
- The answer outcome carries the asking agent, the question text, whether several choices were allowed, whether it was declined, the chosen options with their labels and descriptions in the offered order, the owner's text, and whether the text was the owner's own answer.
- After an answer is recorded, a further answer or decline against that question is refused and the recorded answer stays unchanged, the settled question is the same for every client of that daemon, and a declined question becomes answerable again later.

### 3. Deliver answer input to a running request that asks for it
- The library lets the caller supply answer input to a running request that asks for it, addressed by the identifier that names that running request, and lets the caller state that no more answer input follows; each accepted piece of input is acknowledged.
- The identifier naming a running request is the one the caller supplied when issuing the request; when the caller supplies none, the library names the request itself and makes that identifier readable from the request the caller holds, so the same identifier addresses the request for answer input and for interruption.
- Supplying answer input does not disturb the running request: its streamed output and its terminal outcome still arrive in order while input is delivered, and an input addressed to an identifier that names no running request fails with a structured error.
- The caller supplies answer input to a running request by that request's identifier and states when no more input follows, and each accepted piece of input is acknowledged.
- When the caller supplied no identifier for a request it issued, the library names the request itself and makes that identifier readable to the caller, and the same identifier addresses the request for answer input and for interruption.
- While answer input is supplied the running request's streamed output and terminal outcome still arrive in order, and an input addressed to an identifier that names no running request fails with a structured error.

### 4. Interrupt an in-flight request and report the interrupted outcome
- The library asks the daemon to stop the request named by the identifier the caller supplied and reports the structured outcome: the identifier asked to stop, whether this call stopped the request, the reason when nothing was stopped (unknown request, already finished, not interruptible, already interrupted), the operation of the stopped request when known, and the project when a project is set.
- An interruption that stops nothing still succeeds as an operation and states that nothing was interrupted; repeating an interruption of the same running request reports that it is already interrupted with no further effect, and a request that finished naturally before the interruption arrived keeps its own outcome and reads as finished.
- The interruption takes effect while the request still runs instead of waiting behind it: the request completes at most the step already in progress and starts no later step, while other requests and other projects are unaffected; with a project set, only a running request of that project can be interrupted and a request of another project reads as unknown; a missing or empty request identifier is refused as an invalid parameter before any work changes.
- The interrupted request's own terminal outcome reports the interruption as a failure carrying the interruption error, and its result reports the interrupted outcome together with the answer text already delivered, empty when none was delivered, stating that the request was interrupted; interruption never answers, declines, withdraws or removes a waiting question and never accepts or rejects a pending file-change confirmation, and an answer recorded afterwards settles its question normally without restarting or resuming the interrupted request.
- An interruption names the identifier the caller supplied and reports whether the request was stopped, the reason when nothing was stopped, and the operation of the stopped request when known.
- Interrupting a request that already finished, interrupting an unknown identifier and interrupting the same running request twice each succeed as an operation while stating why nothing was stopped, and no second stop takes effect.
- An interrupted request reports its own interruption as a failure carrying the answer text already delivered, empty when none, and the interruption error, while a waiting question and a pending file-change confirmation stay untouched and a later answer still settles its question.
- With a project set, a running request of another project is not interruptible and reads as unknown, a request scope that cannot be resolved fails with a structured error, and a missing or empty request identifier is refused before any work changes.

### 5. Same behaviour over both access modes, structured errors and test coverage
- Every capability above behaves identically over the library's local connection with automatic trusted access and over a remote connection made by an explicit address and access token; the library reaches the daemon only through the published daemon API contract, depends on nothing inside the engine, and adds no runtime dependency beyond the Python standard library.
- Every failure of these capabilities reaches the caller as a structured error carrying the contract's failure kind and a message, the caller never has to read free-form text to tell success from failure, and a reply whose protocol version the library does not support is reported as a clear incompatibility error.
- Each behaviour stated in this task is covered by the repository's own tests.
- Each capability of this task behaves the same over a local connection with automatic trusted access and over a remote connection made by an explicit address and access token.
- Every failure of these capabilities reaches the caller as a structured error with the contract's failure kind and message without relying on free-form text, and a protocol version the library does not support produces a clear incompatibility error.
- The library adds no runtime dependency beyond the Python standard library and depends on nothing inside the engine.
- The repository's own tests exercise each behaviour above through the library's public surface and pass.

## End-to-end Scope

—

## Scope Boundaries

- Reading pending owner questions confined to one named project, or across every project when no project is set, with each question labelled by its project
- Recording the owner's answer as one chosen option, several chosen options, the owner's own text or a decline, with the refusals the published contract defines
- Reporting the recorded decision the asking agent receives and the question's state after the answer
- Delivering answer input to a running request that asks for it, addressed by the identifier of that request, and stating that no more input follows
- Naming a request when the caller supplies no identifier, so the request can be addressed for answer input and for interruption
- Interrupting an in-flight request by the caller-supplied identifier and reporting the structured interruption outcome
- Reporting an interrupted request's terminal outcome with the answer text already delivered
- Structured errors and protocol version checking applied to these capabilities over both access modes
- The repository's own tests covering each capability of this task
- Packaging, installation and distribution of the library
- Automatic trusted local access and remote access by an explicit address and access token, including access-token administration
- Invocation of the other operations of the contract and protocol version checking in general
- The two streaming channels, their reconnection and their fresh subscription snapshot
- User documentation updates for these capabilities
- Proof of these capabilities against a real running daemon in a declared end-to-end scenario held outside this repository
- Any change to the engine, to the published daemon API contract, to the daemon's own life-cycle operations, to Forgel Code, to a Telegram bot or to a web interface
- Answering, declining, withdrawing or advancing a question on the caller's behalf other than by the explicit answer or decline the caller supplies

## Risks

- The real-daemon proof of these capabilities lives in a separate task of the same release; until it runs the capabilities are proven only against a locally served implementation of the contract, so a divergence from the real daemon could pass unnoticed — the release audit's declared real-daemon scenario is the compensating check.
- Answer input may be delivered while a running operation's output is still arriving; if the library serializes its work, one direction can block the other and the caller sees a stall instead of the contract's behaviour.
- Interruption is accepted at once but lets the request finish the step already in progress, so output may still arrive after the interruption was accepted; verification must assert the contract's stated outcomes rather than an instant stop.
- Scope mistakes across projects are easy: with no project set every project's waiting questions must appear unfiltered, and an unresolvable project must fail instead of returning an empty list, because an empty list would hide waiting decisions from the owner.
- A decline is not final in the contract: a declined question stays answerable later, so treating it as settled would refuse a valid later answer.
- Outcomes must be read from the contract's structured fields and failure kinds; falling back to matching words in a message would break on any wording change.
- These capabilities sit on the parts of the daemon that implement project scoping and step-level interruption; an ambiguity found here may call for work outside this repository, which must be reported rather than worked around.
- The binding end-to-end rules of the project require deterministic, reliably verifiable outcomes and full state reset between scenarios, so the later real-daemon scenario for questions, answer input and interruption must be built that way; a scenario that cannot be verified reliably must be changed or removed with a recorded justification.

## Open Questions

- None.

## Assumptions

- This task builds on the capabilities delivered by earlier tasks of the same release — the installable package, the local automatic trusted connection and the remote connection by an explicit address and access token, invocation of contract operations with structured results and errors plus protocol version checking, and the two streaming channels — which are assumed present and are not restated here.
- As recorded when this release was planned, the repository's tests exercise the library through its public surface against a locally served implementation of the published contract, while proof against a real running daemon is delivered by the separate declared end-to-end task of the same release held outside this repository.
- The contract targeted here is version 1 of the published daemon API contract, including its documented ordering and concurrency behaviour.
- The library is synchronous and standard-library-only; the caller may supply answer input and request an interruption while a running operation's output is still arriving, so neither direction may block the other.
- User documentation of these capabilities is delivered by a separate documentation task of the same release, so this task's acceptance does not judge documentation text.
- The daemon enforces the scope rules of the contract; the library passes the caller's chosen project scope through and reports the daemon's refusals as structured errors instead of second-guessing them.

## Related Documents

- README.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of owner questions, answers, answer-input delivery and request interruption over the SDK.
- 1.1.0 — grouped all requirements and acceptance criteria into five cohesive work packages of at most four acceptance criteria each, and restated requirements, acceptance, constraints, goals, user stories, risks and assumptions as observable behaviour only.
- 1.2.0 — gave every work package a title and removed the remaining implementation wording from requirements, acceptance, constraints and goals.
