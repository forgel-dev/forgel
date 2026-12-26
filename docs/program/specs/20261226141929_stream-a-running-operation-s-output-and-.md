# Task Spec: Stream a running operation's output and progress as it is produced

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream a running operation's output and progress as it is produced |
| Project | — |
| Task | `20261226141929_stream-a-running-operation-s-output-and-` |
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

The SDK can invoke daemon operations and return a single result at the end, but a long-running operation gives the caller nothing until it finishes. A script or client invoking an operation cannot follow its output and progress as the daemon produces them, and it has no way to stop following a running operation without risking a broken connection state for later calls. The SDK therefore needs a streaming invocation path for a running operation that delivers output and progress pieces incrementally, ends with exactly one terminal outcome, and stays correct when the caller stops reading early.

**Outcome:** The SDK offers a streaming invocation path for every operation of the published daemon API contract: each output and progress piece the daemon sends reaches the caller as it is produced and in production order, before the operation ends; each piece states which output channel it came from, and a piece carrying a structured progress record is readable as structured data without parsing free-form text; the stream ends with exactly one terminal structured result or structured error; the caller may stop reading at any moment without waiting for the operation to end and without impairing any later call through the same client; a lost connection, a refusal before the operation runs, a failed operation, an incompatible contract version and a daemon that is not answering each surface as a distinct, clear structured failure; a running operation is never cut short by the bounded wait that guards establishing a connection; and the behaviour is the same over automatic same-machine access and over an explicit remote address with a token.

## Product Intent

The SDK is a thin client library over the published daemon API contract, with no runtime dependency beyond the Python standard library, no dependence on the engine's internals, and never calling the engine command line. Its streaming capability gives clients and scripts the real-time partial output of a running operation instead of one final reply, which is the streaming half of the SDK capability recorded for this project: streaming the partial output of a running operation and the daemon's live work event stream in real time.

## User Experience

A caller invokes an operation in streaming mode and reads its pieces one after another as they arrive: normal output, error output and progress records appear while the work is still running instead of after it ends. When the caller is satisfied it stops reading immediately and its script continues, and the next call through the same client works normally. At the end of a completed operation the caller receives the same structured result or structured error it would have received without streaming. If a request is refused, the operation fails, the contract version is incompatible or the connection drops mid-stream, the caller gets a clear structured failure saying which of those happened instead of a silent truncation or a partial success. Streaming works the same for a caller on the daemon's machine, who configures no token, and for a caller addressing a remote daemon with an access token.

## Roadmap

—

## Goals

- Give callers real-time partial output and progress of a running operation instead of one reply at the end.
- Deliver every piece of a running operation in production order, before the operation ends, with its output channel known.
- End every stream with exactly one terminal structured outcome, identical to the outcome of the same operation invoked without streaming.
- Expose the daemon's structured progress records on the output stream as structured data without requiring the caller to parse free-form text.
- Allow the caller to stop reading a running operation at any moment without corrupting later calls and without leaving the library's own resources running.
- Report a lost connection, a refusal, a failed operation, an incompatible contract version and a non-answering daemon each as a distinct, clear structured failure.
- Keep a running operation's stream alive beyond the bounded wait that guards connection establishment.
- Provide the same streaming behaviour over automatic same-machine access and over explicit remote address and token access, never sending a token before peer verification.

## Non-Goals

- The daemon's live work-event stream: subscription, reconnection and a fresh subscription with a snapshot (a separate task of this release)
- The daemon-side implementation of the contract and any change to the engine (engine repository)
- Supplying answer input to a running operation, agent questions and answers, and interrupting an in-flight request (separate tasks of this release)
- Packaging, installation and documentation of the capability (separate tasks of this release)
- The real-daemon verification of the SDK (a separate task; changes here stay in the SDK repository)
- Starting, stopping or reporting on the daemon from the library
- Administration of remote access tokens
- An asynchronous API, third-party runtime dependencies, engine internals and the engine command line
- Changes to non-streaming invocation behaviour beyond reusing it

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Same-machine access is loopback HTTP with an auto-issued local credential: the SDK obtains the per-user local credential of the engine home automatically on the loopback listener, so the owner configures no token for local use and the trust boundary stays the current OS user only. | Recorded owner answer to question q-136e7a969092 (owner chose "Loopback HTTP with an auto-issued local credential"), cited in the plan notes of this release. |
| — | Remote access works only behind a TLS-terminating reverse proxy: the remote target is an explicit protected address and the daemon never terminates encrypted transport itself, so the SDK verifies the peer certificate before sending the token and never sends the token over plaintext. | Recorded owner answer to question q-054640e167b9 (owner chose "Only behind a TLS-terminating reverse proxy"), cited in the plan notes of this release. |
| — | Remote access token administration (secret shown once, metadata afterwards) is an engine-side operation and is out of SDK scope. | Recorded owner answer to question q-a22cce43658b, cited in the plan notes of this release. |
| — | The daemon's own life cycle (start, stop, status) remains a direct engine operation; all client operations go through the daemon API, and the machine-readable parameterised commands are no longer the client's entry point. | Product decisions D-112/D-138 and D-127/D-139 in the product description. |
| — | An SDK for the daemon API is delivered in a separate new repository of the project, with no runtime dependencies beyond the Python standard library and no dependence on the engine's internals, working only through the published contract and never calling the engine command line as an intermediary. | Product decisions D-113, D-117/D-124/D-137 and the recorded future release "Python SDK for the HTTP REST daemon API in its own new public repository". |
| — | With no daemon answering, the SDK reports a clear daemon-unavailable failure instead of starting one; starting, stopping and reporting on the daemon stay outside the SDK. | Plan notes of this release citing D-112/D-138 and the owner's constraint that the SDK never calls the engine command line and never depends on engine internals. |
| — | The SDK is a standard-library-only synchronous client, and its own verification exercises the published contract while the real daemon is confirmed by a separate task of this release. | Plan notes of this release (reversible details decided at planning). |

## Functional Requirements

- **FR-1**: Every operation of the published daemon API contract can be invoked in a streaming manner so that the caller receives the operation's output pieces as the daemon produces them, before the operation ends, rather than only a single reply at the end.
- **FR-2**: Every piece the daemon sends while the operation runs reaches the caller in the order the daemon produced it, with no piece dropped, duplicated, reordered or held back until the operation ends.
- **FR-3**: Each delivered piece tells the caller which output channel it belongs to, the operation's normal output or its error output, preserving the order between pieces of the two channels.
- **FR-4**: A streamed invocation ends with exactly one terminal outcome — the operation's structured result on success or its structured error on failure — nothing is delivered after it, and an operation that produces no output delivers its terminal outcome with no pieces.
- **FR-5**: A piece whose content is a structured progress record from the daemon reaches the caller as structured progress data alongside its textual content, so progress is read without parsing free-form text; a piece that is not a structured record is delivered in full as text and never fails the stream.
- **FR-6**: For text the daemon streams as it is written, the caller can tell a piece that arrived live as it was written from a piece that arrived whole, without parsing free-form text.
- **FR-7**: The caller consumes pieces incrementally and may stop reading at any moment, including while the operation is still running, returning without waiting for the operation to end.
- **FR-8**: After a stream is abandoned early, every later invocation through the same client succeeds and returns correct results; a partially read stream never causes a later reply to be misread and the caller is not required to build a new client.
- **FR-9**: Stopping early releases the library's own resources at once: nothing of the library keeps reading or keeps the host process alive after the caller has stopped, the daemon keeps serving other requests, and the abandoned operation is not cancelled on the daemon.
- **FR-10**: When the connection is lost before the terminal outcome, the caller receives a clear structured failure stating that the stream ended unexpectedly; this is never reported as a successful result or as the operation's own failure, and the client stays usable afterwards.
- **FR-11**: A request refused before the operation runs and an operation the daemon reports as failed each reach the caller as a structured error carrying the daemon's failure kind and message, never as a partial success.
- **FR-12**: A streaming invocation takes part in the contract version check like any other invocation: an incompatible version is reported as a clear incompatibility error naming the caller's version and the versions the daemon supports, and no output or outcome of that stream is treated as success.
- **FR-13**: While the operation keeps producing output or progress, the library keeps reading for as long as the operation runs; the bounded wait that guards establishing a connection and receiving a first answer never terminates a running operation's stream or turns it into a failure.
- **FR-14**: When no daemon answers at the target, a streaming invocation reports a clear daemon-unavailable failure, starts no daemon, and delivers neither output nor a terminal outcome.
- **FR-15**: Streaming behaves the same over a same-machine connection using the automatic local access and over an explicitly addressed remote connection with an access token: the same pieces, the same terminal outcome and the same structured errors.
- **FR-16**: On a remote connection the access token is sent only after the peer's identity has been verified over the protected channel and is never sent in the clear; a same-machine streaming call needs no token configured by the caller.

## User Stories

- As a script author I want to print an operation's output as the daemon produces it so that I can follow a long run instead of waiting for a single reply at the end.
- As a client author I want the daemon's progress records exposed as structured data so that I can render progress without parsing free-form text.
- As a caller I want to stop reading a running operation whenever I choose so that my program continues at once and later calls still work.
- As a caller I want a clear structured failure when a request is refused, the operation fails, the contract version is incompatible or the connection drops, so that I never mistake a partial stream for a completed operation.
- As an operator I want the same streaming behaviour on a same-machine connection without configuring a token and on a remote connection with an access token so that one client code path serves both.

## Acceptance Criteria

- **AC-1**: Against an endpoint that speaks the documented contract, the caller receives the first piece of a running operation before that endpoint sends the next piece and before the operation ends.
- **AC-2**: Every piece the endpoint produced reaches the caller in production order with none missing, duplicated or reordered, and each piece states whether it came from the normal output channel or the error output channel.
- **AC-3**: The stream ends with exactly one terminal outcome — the structured result on success, the structured error on failure — nothing follows it, and an operation that produces no output yields that outcome alone.
- **AC-4**: A streaming invocation and a non-streaming invocation of the same operation produce the same terminal structured result.
- **AC-5**: A piece carrying a structured progress record is readable as structured progress data with its text, while a piece of plain text arrives unchanged and does not fail the stream.
- **AC-6**: A caller can distinguish a piece of text that arrived live as it was written from one delivered whole, without parsing free-form text.
- **AC-7**: A caller that stops reading while an operation is still running returns without waiting for the operation to end.
- **AC-8**: After stopping early, the next invocation through the same client returns the correct result.
- **AC-9**: After stopping early, nothing of the library keeps reading or keeps the host process alive, and the endpoint keeps serving further requests.
- **AC-10**: A connection closed before the terminal outcome appears as a structured failure distinct from the operation's own failure, and a later invocation through the same client succeeds.
- **AC-11**: A refusal before the operation runs and a failed operation each appear as a structured error carrying the daemon's failure kind and message.
- **AC-12**: An incompatible contract version appears as a clear incompatibility error naming the caller's version and the versions the daemon supports, and no output of that stream is treated as success.
- **AC-13**: A stream that keeps producing pieces for longer than the bounded wait used to establish a connection still delivers every piece and its terminal outcome rather than a timeout failure.
- **AC-14**: With nothing answering at the target, the invocation reports a clear daemon-unavailable failure, starts no daemon, and delivers neither output nor a terminal outcome.
- **AC-15**: The same operation streamed over a same-machine connection with automatic local access and over an explicitly addressed remote connection with an access token yields the same pieces, terminal outcome and structured errors.
- **AC-16**: On the remote path the access token is never sent before the peer's identity is verified, and the same-machine path needs no token configured by the caller.

## Work Packages

### 1. Streaming delivery of a running operation's output and its single terminal outcome
- Every operation of the published daemon API contract can be invoked in a streaming manner so that the caller receives the operation's output pieces as the daemon produces them, before the operation ends, rather than only a single reply at the end.
- Every piece the daemon sends while the operation runs reaches the caller in the order the daemon produced it, with no piece dropped, duplicated, reordered or held back until the operation ends.
- Each delivered piece tells the caller which output channel it belongs to, the operation's normal output or its error output, preserving the order between pieces of the two channels.
- A streamed invocation ends with exactly one terminal outcome — the operation's structured result on success or its structured error on failure — nothing is delivered after it, and an operation that produces no output delivers its terminal outcome with no pieces.
- Against an endpoint that speaks the documented contract, the caller receives the first piece of a running operation before that endpoint sends the next piece and before the operation ends.
- Every piece the endpoint produced reaches the caller in production order with none missing, duplicated or reordered, and each piece states whether it came from the normal output channel or the error output channel.
- The stream ends with exactly one terminal outcome — the structured result on success, the structured error on failure — nothing follows it, and an operation that produces no output yields that outcome alone.
- A streaming invocation and a non-streaming invocation of the same operation produce the same terminal structured result.

### 2. Progress records and live-streamed text carried on the operation's output stream
- A piece whose content is a structured progress record from the daemon reaches the caller as structured progress data alongside its textual content, so progress is read without parsing free-form text; a piece that is not a structured record is delivered in full as text and never fails the stream.
- For text the daemon streams as it is written, the caller can tell a piece that arrived live as it was written from a piece that arrived whole, without parsing free-form text.
- A piece carrying a structured progress record is readable as structured progress data with its text, while a piece of plain text arrives unchanged and does not fail the stream.
- A caller can distinguish a piece of text that arrived live as it was written from one delivered whole, without parsing free-form text.

### 3. Caller-controlled early stop and the guarantees that follow from it
- The caller consumes pieces incrementally and may stop reading at any moment, including while the operation is still running, returning without waiting for the operation to end.
- After a stream is abandoned early, every later invocation through the same client succeeds and returns correct results; a partially read stream never causes a later reply to be misread and the caller is not required to build a new client.
- Stopping early releases the library's own resources at once: nothing of the library keeps reading or keeps the host process alive after the caller has stopped, the daemon keeps serving other requests, and the abandoned operation is not cancelled on the daemon.
- A caller that stops reading while an operation is still running returns without waiting for the operation to end.
- After stopping early, the next invocation through the same client returns the correct result.
- After stopping early, nothing of the library keeps reading or keeps the host process alive, and the endpoint keeps serving further requests.

### 4. Lost connection, refused requests and failed operations
- When the connection is lost before the terminal outcome, the caller receives a clear structured failure stating that the stream ended unexpectedly; this is never reported as a successful result or as the operation's own failure, and the client stays usable afterwards.
- A request refused before the operation runs and an operation the daemon reports as failed each reach the caller as a structured error carrying the daemon's failure kind and message, never as a partial success.
- A connection closed before the terminal outcome appears as a structured failure distinct from the operation's own failure, and a later invocation through the same client succeeds.
- A refusal before the operation runs and a failed operation each appear as a structured error carrying the daemon's failure kind and message.

### 5. Contract version check, long-running streams and an unavailable daemon
- A streaming invocation takes part in the contract version check like any other invocation: an incompatible version is reported as a clear incompatibility error naming the caller's version and the versions the daemon supports, and no output or outcome of that stream is treated as success.
- While the operation keeps producing output or progress, the library keeps reading for as long as the operation runs; the bounded wait that guards establishing a connection and receiving a first answer never terminates a running operation's stream or turns it into a failure.
- When no daemon answers at the target, a streaming invocation reports a clear daemon-unavailable failure, starts no daemon, and delivers neither output nor a terminal outcome.
- An incompatible contract version appears as a clear incompatibility error naming the caller's version and the versions the daemon supports, and no output of that stream is treated as success.
- A stream that keeps producing pieces for longer than the bounded wait used to establish a connection still delivers every piece and its terminal outcome rather than a timeout failure.
- With nothing answering at the target, the invocation reports a clear daemon-unavailable failure, starts no daemon, and delivers neither output nor a terminal outcome.

### 6. The same streaming behaviour over local and remote access
- Streaming behaves the same over a same-machine connection using the automatic local access and over an explicitly addressed remote connection with an access token: the same pieces, the same terminal outcome and the same structured errors.
- On a remote connection the access token is sent only after the peer's identity has been verified over the protected channel and is never sent in the clear; a same-machine streaming call needs no token configured by the caller.
- The same operation streamed over a same-machine connection with automatic local access and over an explicitly addressed remote connection with an access token yields the same pieces, terminal outcome and structured errors.
- On the remote path the access token is never sent before the peer's identity is verified, and the same-machine path needs no token configured by the caller.

## End-to-end Scope

—

## Scope Boundaries

- A streaming invocation path for operations of the published daemon API contract, delivering output and progress pieces incrementally to the caller before the operation ends
- The single terminal outcome of a streamed operation: the structured result on success and the structured error on failure, delivered exactly once at the end
- Structured reading of progress records the daemon carries on an operation's output stream, without the caller parsing free-form text
- Caller-controlled early stop of reading, and the resource and connection guarantees that follow from it
- Clear structured failures for a lost connection mid-stream, a request refused before the operation runs, a failed operation, an incompatible contract version and a daemon that is not answering
- The rule that the bounded wait used to establish a connection never terminates a running operation's stream
- The same streaming behaviour over automatic same-machine access and over an explicit remote address with an access token
- The daemon's live work-event stream: subscription, reconnection and a fresh subscription with a snapshot (a separate task of this release)
- The daemon-side implementation of the contract and any change to the engine (engine repository)
- Supplying answer input to a running operation, agent questions and answers, and interrupting an in-flight request (separate tasks of this release)
- Packaging, installation and documentation of the capability (separate tasks of this release)
- The real-daemon verification of the SDK (a separate task; changes here stay in the SDK repository)
- Starting, stopping or reporting on the daemon from the library
- Administration of remote access tokens
- An asynchronous API, third-party runtime dependencies, engine internals and the engine command line
- Changes to non-streaming invocation behaviour beyond reusing it

## Risks

- The bounded wait that guards connection establishment could be misapplied to the running stream, cutting long operations short; a long-running stream must still deliver all its pieces and its terminal outcome.
- Stopping early could leave the underlying connection in a desynchronised state, so a later reply is misread; the early-stop path must close or discard the stream cleanly so the next call is correct.
- An abandoned stream could leave a reader or socket alive and keep the host process running or keep reading from the daemon.
- Progress records arrive as structured content on the output stream; a mis-parse could drop output or fail an otherwise healthy stream, so content that is not a structured record must be delivered as text.
- Without answer-input support in this task, an operation that waits for client input keeps running after the caller stops reading; a caller may wrongly assume that stopping ends the work.
- A connection drop mid-stream could be mistaken for a completed operation unless the missing terminal outcome is reported clearly and distinctly from the operation's own failure.
- An endpoint used for the library's own verification can drift from the real daemon contract; only the separate real-daemon verification closes that gap.
- Mixing streamed and non-streamed calls through one client could expose shared connection state; a non-streaming call after a streamed one, and the reverse, must both stay correct.

## Open Questions

- None.

## Assumptions

- Connecting to a daemon (automatic same-machine access and remote access by explicit address and token) and invoking operations with structured results, structured errors and a contract version check are delivered by earlier tasks of this release; this task builds streaming on them and keeps their behaviour unchanged.
- The library is a synchronous, standard-library-only client distributed as one installable package, as decided when the SDK release was planned.
- Every operation of the contract may be invoked through the streaming path; an operation that produces no output produces no pieces and only its terminal outcome.
- The real-daemon confirmation of the SDK is delivered by a separate task; this task's evidence is the library's behaviour against an endpoint that speaks the documented contract.
- A stream that loses its connection is not resumed automatically, because the contract offers no resumption for an operation's own output stream; a caller learns the operation's eventual outcome by asking the daemon.
- Delivering answer input to a running operation belongs to the separate questions, answers and interruption task; an operation waiting for such input keeps its stream open with output and progress still delivered until the caller stops reading.
- Structured progress records arrive on the operation's output stream; the library exposes them as structured data without altering their content and treats any other content as plain text.
- Pieces of the two output channels are delivered as the daemon sends them; the contract defines no ordering between channels beyond arrival, and the library preserves arrival order.

## Related Documents

- README.md
- FORGEL.md
- AGENTS.md
- pyproject.toml

## Revision History

- 1.0.0 — Initial specification of the streaming invocation path for a running operation's output and progress in the SDK repository.
- 1.1.0 — Split requirements and acceptance criteria into cohesive work packages with integer indices; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.2.0 — Gave every work package a title; no other change.
