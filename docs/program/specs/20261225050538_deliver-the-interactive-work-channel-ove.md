# Task Spec: Deliver the interactive work channel over HTTP in real time

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver the interactive work channel over HTTP in real time |
| Project | — |
| Task | `20261225050538_deliver-the-interactive-work-channel-ove` |
| Plan | `20261225005630_migrate-the-daemon-api-from-a-local-unix` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-25T05:05:38+00:00 |
| Source | Plan `20261225005630_migrate-the-daemon-api-from-a-local-unix` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive surface of the daemon must keep working as a real-time channel once the daemon API is served to clients over the network instead of a local socket. Without it the network API would only support one-shot operations: clients would have to poll for progress, questions and work events, an operation's outcome would only appear when it ends, an interruption or an answer sent from one client could not be taken up while another operation is still streaming, and long-running work could be cut off by a transport or inactivity limit.

**Outcome:** A client connected to the daemon's network API receives, as they appear and without polling, the output and progress of a running operation, that operation's request for owner input (including agent questions with offered options, multi-select and free text), its terminal structured outcome, and the daemon's live work-event stream. Owner answers, interruption of a named in-flight request and owner messages submitted while background work runs keep the observable semantics they have today, including step-level interruption, shared question and request state across clients, refusal of an unsupported contract version, and no cutting short of a long-running operation by a transport or inactivity limit. The real-time channel works for trusted clients on the same machine with no token configured, on the same trust boundary the local socket had.

## Product Intent

The daemon API becomes a documented, versioned surface reachable over the network by every client — the current Forgel Code, a future Telegram bot, a web interface, an SDK and third-party clients. The interactive behaviour clients already depend on — live progress, live work events, agent questions and answers, request interruption, step-level suspension of background work — must survive the move off the local socket unchanged and be delivered in real time, while the engine stays free of third-party runtime libraries and its core stays synchronous (recorded decisions D-111, D-117, D-124, D-137, D-140).

## User Experience

A client connected to the daemon's network API runs an operation and watches its output and progress arrive piece by piece, receives a request for the owner's input while the operation is still running, answers it, and sees the structured outcome at the end. In parallel, a subscribed client sees the daemon's work as it happens — model and runtime actions, task status changes, release stage changes — with no status request and no command output read. While one client's operation streams, another client can list pending questions, send an answer, ask to stop the named request or send an owner message, and the background work stops at the step boundary and resumes afterwards. A long-running operation is never closed or cut short because it has been silent for a while, and a slow or disconnected subscriber never slows the daemon or other clients.

## Roadmap

—

## Goals

- The output, progress, request for owner input and terminal outcome of a running operation reach the connected client over the daemon's network API as they appear, with no polling.
- The daemon's live work-event stream reaches subscribed clients over the network API in real time with all its existing guarantees.
- Owner answers, interruption of a named in-flight request and owner messages keep their existing observable semantics on the network surface, including step-level interruption and shared state across clients.
- A long-running operation is never cut short by a transport or inactivity limit.
- The real-time channel works for a trusted client on the same machine without the owner configuring a token, within the access model fixed by the recorded owner decisions, while the engine gains no third-party runtime library and its core stays synchronous.

## Non-Goals

- The network API surface itself and the one-shot client operations over it — delivered by an earlier task of this release
- Making the daemon reachable from another machine: explicit network exposure, remote access tokens and delivery through the encrypted transport — a separate task of this release; this task's live channel stays compatible with that access model and adds no access rule of its own
- Remote client connection handling and its clear failures when the address or token is not set — a separate task of this release
- Documenting the public network API contract — a separate task of this release
- Changing the contract version number, the operation set, the stable error codes or any existing contract semantics
- The later roadmap release on parallel work over several projects inside one daemon
- Rewriting Forgel Code, the SDK or the Telegram bot, or building a web interface
- Rewriting the engine to an asynchronous model or introducing third-party runtime libraries or web frameworks
- Adding new work-event kinds or new question features beyond what the contract already defines

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Trusted same-machine access is one HTTP listener on the loopback interface with an engine-generated per-user local credential stored where only the current OS user can read it and picked up by local clients automatically, so the owner configures no token. | Owner answer to question q-136e7a969092, recorded in the plan notes of this release |
| — | The protected channel for token transfer over the network is provided only behind a TLS-terminating reverse proxy: the daemon never terminates TLS, network mode binds the loopback interface and refuses any direct remote plaintext request. (Owned and verified by the network-exposure and token task of this release; this task adds no access rule.) | Owner answer to question q-054640e167b9, recorded in the plan notes of this release |
| — | The daemon's own start, stop and status stay direct command-line operations, and a missing daemon is started for a forwarded command on the same machine; this local auto-start is preserved and must not apply to a remote address. | Recorded decision q-8399274988fb cited in the plan notes of this release |
| — | The full access token secret is shown only when it is created; afterwards only its name, creation time and last use are listed and the secret cannot be retrieved again. | Owner answer to question q-a22cce43658b, recorded in the plan notes of this release (owned by the token task of this release, not engaged here) |
| — | A separate documented daemon API layer exists over the current client–engine interaction, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | D-111, D-117, D-124, D-137 |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | D-112, D-138 |
| — | User messages and commands are processed inside the daemon's single main loop; a user message preempts background work after one completed step — a step inside an agent's work, not the whole task — for any agent, and the chat agent decides where to route the request. | D-120, D-140 |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122, D-142 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123, D-143 |

## Functional Requirements

- **FR-1**: R0 — While a client operation runs through the daemon's network API, that operation's output and progress are delivered to the connected client as they are produced and in the order produced, for the whole lifetime of the operation, with no polling and no repeat of the request.
- **FR-2**: R1 — An operation's terminal outcome — success or structured failure — arrives on the same live delivery after all of that operation's output and progress; success and failure are distinguishable from the structured outcome alone, never by reading human-readable text.
- **FR-3**: R2 — Live delivery preserves the guarantees the contract places on an operation's output today: pieces of one operation arrive in the order produced, none is reordered or duplicated, and no further piece of that operation follows its terminal outcome.
- **FR-4**: R3 — A client can hold an operation's live delivery and a live work-event subscription at the same time; neither delivery's content, order or outcome depends on the other.
- **FR-5**: R4 — While one client's operation streams, the daemon keeps accepting and serving other client operations submitted by other connections — reading pending questions, recording an answer, asking to stop a request, sending an owner message, reading status, listing tasks — without waiting for the streaming operation to end, and the streaming delivery is not disturbed by them.
- **FR-6**: R5 — Several connected clients share one question state, one set of running requests and one live work-event stream: an answer, an interruption or an owner message from one client is observed and acted on by the others while the daemon keeps serving them all.
- **FR-7**: R6 — When a running operation needs the owner's input — the operation's own input request or an agent question — that request is delivered to the connected client while the operation is still running and without polling; an agent question carries the offered options in the order offered with their descriptions, whether several answers may be chosen, that the owner's own text is always accepted, and the project it belongs to; a group of questions asked together is delivered as one ordered list.
- **FR-8**: R7 — An owner answer or decline submitted while work waits has the same observable semantics as today: a single-select question takes exactly one offered option or the owner's own text and never both; a multi-select question takes any number of offered options, optionally together with the owner's own text; the owner's own text alone is accepted; a decline records a settled decline without a decision; the recorded decision is attached to the question and to the agent that asked it.
- **FR-9**: R8 — An answered question is closed: it leaves the pending list and any later answer or decline against it is refused with the recorded answer unchanged; a declined question cannot be declined again and stays answerable later; an invalid answer is refused with a structured failure naming the reason and leaves the question in its state.
- **FR-10**: R9 — An answer or decline reaches the asking agent exactly once; a group of questions asked together reaches it only once every question of the group is settled; a project given with an answer confines it to that project so another project's question is not found; a project naming no known project is reported as a structured failure, never as an empty result.
- **FR-11**: R10 — The daemon's live work-event stream is delivered to a subscribed client as the work happens — the actions of models and of the runtime at every work stage, task status changes and release stage changes — with no status request and no reading of command output.
- **FR-12**: R11 — A client subscribing while work is already running first receives the current state of the work in its scope, then the recorded recent actions marked as history and the stage the running work has already reached, and then live events; a client that disconnects and subscribes again recovers from that state and continues without a separate history request.
- **FR-13**: R12 — Events for one work item arrive in the order the daemon performed the work, and a transition is reported only after the work's own state already holds the state it names; the same work is reported to every subscriber, and subscribing or disconnecting never affects another client or the running work.
- **FR-14**: R13 — A subscriber that stops consuming, stalls or disconnects never blocks or slows the daemon, its work or another subscriber; it may miss events it fell behind on and missed events are not replayed to it; the stream stays available to the remaining and to later subscribers, each of whom first receives the current state.
- **FR-15**: R14 — A client can ask the daemon to stop a request it names while that request is in flight; the daemon takes the interruption up while the request is still running instead of queuing it behind that request; the interrupted request completes at most the step already in progress and starts no later step; other requests and other projects are unaffected.
- **FR-16**: R15 — An interrupted request ends with the structured interrupted outcome carrying the text already delivered, which is empty when none was delivered, and delivers no further text or step; the delivered part is recorded as an interrupted answer and stays the context of the next message.
- **FR-17**: R16 — Interruption never answers, declines, withdraws or removes a pending agent question and never accepts or rejects a pending file-change confirmation; an answer recorded afterwards settles its question normally and never restarts or resumes the interrupted request.
- **FR-18**: R17 — An owner message submitted while background work runs suspends that work after the step in progress — one model call or one action — while the message is handled, and the work resumes from the step it reached; neither the message nor the work is lost, reordered or duplicated, and the work is never interrupted beyond the step in progress.
- **FR-19**: R18 — Interruption reports the same outcomes as today: repeating an interruption of the same running request has no further effect; a request that finished naturally before the interruption keeps its natural outcome; an interruption of an unknown or non-running request succeeds reporting that nothing was interrupted; with a project given, only a running request of that project is visible and another project's request reads as unknown.
- **FR-20**: R19 — A client opening a live delivery or a subscription with a contract version this daemon does not support is refused with the structured version-mismatch outcome, and the daemon and its running work continue unaffected.
- **FR-21**: R20 — A long-running operation is never cut short by a transport or inactivity limit: its live delivery stays open for as long as its work takes, including long silent stretches with no output, and still delivers its output, input requests, interruption and outcome unchanged; only a listener that does not answer as the daemon is given up on, and that within a bounded time.

## User Stories

- As the owner running Forgel Code against the daemon over the network, I want an operation's output and progress to arrive while it runs, so that I see the work as it happens instead of waiting for the final outcome.
- As the owner, I want an agent's question — with its offered options, multi-select and free-text shape — to reach me while the work waits for it, so that I answer once and the work continues.
- As a client author, I want to subscribe and receive the daemon's work events, task status changes and release stage changes as they happen, so that my interface never polls.
- As the owner, I want to stop a request I started by naming it, and to send a message while background work runs, so that work stops or steps aside promptly at a step boundary without losing what was already done.
- As a user with several clients connected at once, I want an answer or an interruption from one client to be seen by the others, so that all my windows agree on the shared state.

## Acceptance Criteria

- **AC-1**: A0 — Connected over the daemon's network API, a client receives output and progress pieces of an operation that is still running — observed before that operation ends — while sending no polling request.
- **AC-2**: A1 — An operation's structured outcome arrives on the same live delivery after its output and progress, and a successful and a failed operation are distinguishable from the structured outcome alone.
- **AC-3**: A2 — In the declared interactive runs, delivered pieces arrive in the order the operation produced them and none is reordered or duplicated.
- **AC-4**: A3 — A client subscribed to the work-event stream while running an operation receives both the operation's live pieces and the work events, with neither withholding or delaying the other.
- **AC-5**: A4 — While one client's long-running operation streams, another client's operation over a separate connection completes and returns its result before the streaming operation ends.
- **AC-6**: A5 — An answer, an interruption or an owner message submitted by one connected client is observed by another connected client, and the daemon keeps serving both.
- **AC-7**: A6 — A running operation that needs owner input delivers its input request to the connected client before the operation ends, and the client's answer lets the operation continue and end with its normal structured outcome.
- **AC-8**: A7 — A pending agent question delivered to the client carries the offered options in the order offered with their descriptions, whether several answers may be chosen, that the owner's own text is accepted, and the project it belongs to; a group of questions asked together arrives as one ordered list.
- **AC-9**: A8 — A single-select question accepts exactly one option or the owner's own text, a multi-select accepts several options with or without own text, own text alone is accepted, a decline settles the question without a decision, and every invalid answer is refused with a structured failure naming the reason while the question keeps its state.
- **AC-10**: A9 — A waiting agent receives an answer exactly once and only after every question of a group is settled; another connected client sees the question as settled; an answer scoped to a project does not settle another project's question, and an unknown project is reported as a structured failure.
- **AC-11**: A10 — A subscribed client receives live work events while work runs — model and runtime actions, a task status change and a release stage change — with no status request and no reading of command output.
- **AC-12**: A11 — A subscription opened while work is already running receives the current state first, then the recorded history and the running work's stage, then live events; after a disconnect and a new subscription the client recovers and keeps receiving events.
- **AC-13**: A12 — Events for one work item are delivered in the order the work was performed, transitions follow the state change, and two subscribed clients receive the same work events.
- **AC-14**: A13 — A subscriber that stops consuming does not delay the daemon, the running work or another subscriber; missed events are not replayed to it; a later subscriber still receives the current state and the events after it.
- **AC-15**: A14 — A named long-running request is stopped by another client's interruption while the live delivery of that request stays open: it ends with the structured interrupted outcome carrying the text delivered so far, delivers no further step, and other requests and projects complete normally.
- **AC-16**: A15 — Repeating an interruption of the same running request, or addressing a request that already finished or is unknown, reports the structured outcome that nothing more was interrupted, and a naturally finished request keeps its natural outcome.
- **AC-17**: A16 — Interruption does not settle a pending question or a pending file-change confirmation, and answering the question afterwards settles it normally without restarting the stopped request.
- **AC-18**: A17 — An owner message submitted while background work runs suspends that work after the current step and resumes it afterwards, with neither the message nor the work lost, duplicated or reordered.
- **AC-19**: A18 — A live delivery or a subscription opened with an unsupported contract version is refused with the structured version-mismatch outcome, while the daemon and its running work continue and serve correct requests afterwards.
- **AC-20**: A19 — An operation that runs longer than any client inactivity limit, including a long silent stretch with no output, still delivers its output, input requests and structured outcome without being cut short.

## Work Packages

### 1. Live delivery of a running operation
- R0 — While a client operation runs through the daemon's network API, that operation's output and progress are delivered to the connected client as they are produced and in the order produced, for the whole lifetime of the operation, with no polling and no repeat of the request.
- R1 — An operation's terminal outcome — success or structured failure — arrives on the same live delivery after all of that operation's output and progress; success and failure are distinguishable from the structured outcome alone, never by reading human-readable text.
- R2 — Live delivery preserves the guarantees the contract places on an operation's output today: pieces of one operation arrive in the order produced, none is reordered or duplicated, and no further piece of that operation follows its terminal outcome.
- R3 — A client can hold an operation's live delivery and a live work-event subscription at the same time; neither delivery's content, order or outcome depends on the other.
- A0 — Connected over the daemon's network API, a client receives output and progress pieces of an operation that is still running — observed before that operation ends — while sending no polling request.
- A1 — An operation's structured outcome arrives on the same live delivery after its output and progress, and a successful and a failed operation are distinguishable from the structured outcome alone.
- A2 — In the declared interactive runs, delivered pieces arrive in the order the operation produced them and none is reordered or duplicated.
- A3 — A client subscribed to the work-event stream while running an operation receives both the operation's live pieces and the work events, with neither withholding or delaying the other.

### 2. Interactive operations served alongside a streaming client
- R4 — While one client's operation streams, the daemon keeps accepting and serving other client operations submitted by other connections — reading pending questions, recording an answer, asking to stop a request, sending an owner message, reading status, listing tasks — without waiting for the streaming operation to end, and the streaming delivery is not disturbed by them.
- R5 — Several connected clients share one question state, one set of running requests and one live work-event stream: an answer, an interruption or an owner message from one client is observed and acted on by the others while the daemon keeps serving them all.
- A4 — While one client's long-running operation streams, another client's operation over a separate connection completes and returns its result before the streaming operation ends.
- A5 — An answer, an interruption or an owner message submitted by one connected client is observed by another connected client, and the daemon keeps serving both.

### 3. Owner input requests and answers over the network channel
- R6 — When a running operation needs the owner's input — the operation's own input request or an agent question — that request is delivered to the connected client while the operation is still running and without polling; an agent question carries the offered options in the order offered with their descriptions, whether several answers may be chosen, that the owner's own text is always accepted, and the project it belongs to; a group of questions asked together is delivered as one ordered list.
- R7 — An owner answer or decline submitted while work waits has the same observable semantics as today: a single-select question takes exactly one offered option or the owner's own text and never both; a multi-select question takes any number of offered options, optionally together with the owner's own text; the owner's own text alone is accepted; a decline records a settled decline without a decision; the recorded decision is attached to the question and to the agent that asked it.
- R8 — An answered question is closed: it leaves the pending list and any later answer or decline against it is refused with the recorded answer unchanged; a declined question cannot be declined again and stays answerable later; an invalid answer is refused with a structured failure naming the reason and leaves the question in its state.
- R9 — An answer or decline reaches the asking agent exactly once; a group of questions asked together reaches it only once every question of the group is settled; a project given with an answer confines it to that project so another project's question is not found; a project naming no known project is reported as a structured failure, never as an empty result.
- A6 — A running operation that needs owner input delivers its input request to the connected client before the operation ends, and the client's answer lets the operation continue and end with its normal structured outcome.
- A7 — A pending agent question delivered to the client carries the offered options in the order offered with their descriptions, whether several answers may be chosen, that the owner's own text is accepted, and the project it belongs to; a group of questions asked together arrives as one ordered list.
- A8 — A single-select question accepts exactly one option or the owner's own text, a multi-select accepts several options with or without own text, own text alone is accepted, a decline settles the question without a decision, and every invalid answer is refused with a structured failure naming the reason while the question keeps its state.
- A9 — A waiting agent receives an answer exactly once and only after every question of a group is settled; another connected client sees the question as settled; an answer scoped to a project does not settle another project's question, and an unknown project is reported as a structured failure.

### 4. Live work-event stream over the network API
- R10 — The daemon's live work-event stream is delivered to a subscribed client as the work happens — the actions of models and of the runtime at every work stage, task status changes and release stage changes — with no status request and no reading of command output.
- R11 — A client subscribing while work is already running first receives the current state of the work in its scope, then the recorded recent actions marked as history and the stage the running work has already reached, and then live events; a client that disconnects and subscribes again recovers from that state and continues without a separate history request.
- R12 — Events for one work item arrive in the order the daemon performed the work, and a transition is reported only after the work's own state already holds the state it names; the same work is reported to every subscriber, and subscribing or disconnecting never affects another client or the running work.
- R13 — A subscriber that stops consuming, stalls or disconnects never blocks or slows the daemon, its work or another subscriber; it may miss events it fell behind on and missed events are not replayed to it; the stream stays available to the remaining and to later subscribers, each of whom first receives the current state.
- A10 — A subscribed client receives live work events while work runs — model and runtime actions, a task status change and a release stage change — with no status request and no reading of command output.
- A11 — A subscription opened while work is already running receives the current state first, then the recorded history and the running work's stage, then live events; after a disconnect and a new subscription the client recovers and keeps receiving events.
- A12 — Events for one work item are delivered in the order the work was performed, transitions follow the state change, and two subscribed clients receive the same work events.
- A13 — A subscriber that stops consuming does not delay the daemon, the running work or another subscriber; missed events are not replayed to it; a later subscriber still receives the current state and the events after it.

### 5. Interruption in flight and step-level suspension of background work
- R14 — A client can ask the daemon to stop a request it names while that request is in flight; the daemon takes the interruption up while the request is still running instead of queuing it behind that request; the interrupted request completes at most the step already in progress and starts no later step; other requests and other projects are unaffected.
- R15 — An interrupted request ends with the structured interrupted outcome carrying the text already delivered, which is empty when none was delivered, and delivers no further text or step; the delivered part is recorded as an interrupted answer and stays the context of the next message.
- R16 — Interruption never answers, declines, withdraws or removes a pending agent question and never accepts or rejects a pending file-change confirmation; an answer recorded afterwards settles its question normally and never restarts or resumes the interrupted request.
- R17 — An owner message submitted while background work runs suspends that work after the step in progress — one model call or one action — while the message is handled, and the work resumes from the step it reached; neither the message nor the work is lost, reordered or duplicated, and the work is never interrupted beyond the step in progress.
- R18 — Interruption reports the same outcomes as today: repeating an interruption of the same running request has no further effect; a request that finished naturally before the interruption keeps its natural outcome; an interruption of an unknown or non-running request succeeds reporting that nothing was interrupted; with a project given, only a running request of that project is visible and another project's request reads as unknown.
- A14 — A named long-running request is stopped by another client's interruption while the live delivery of that request stays open: it ends with the structured interrupted outcome carrying the text delivered so far, delivers no further step, and other requests and projects complete normally.
- A15 — Repeating an interruption of the same running request, or addressing a request that already finished or is unknown, reports the structured outcome that nothing more was interrupted, and a naturally finished request keeps its natural outcome.
- A16 — Interruption does not settle a pending question or a pending file-change confirmation, and answering the question afterwards settles it normally without restarting the stopped request.
- A17 — An owner message submitted while background work runs suspends that work after the current step and resumes it afterwards, with neither the message nor the work lost, duplicated or reordered.

### 6. Compatibility and resilience of the live channel
- R19 — A client opening a live delivery or a subscription with a contract version this daemon does not support is refused with the structured version-mismatch outcome, and the daemon and its running work continue unaffected.
- R20 — A long-running operation is never cut short by a transport or inactivity limit: its live delivery stays open for as long as its work takes, including long silent stretches with no output, and still delivers its output, input requests, interruption and outcome unchanged; only a listener that does not answer as the daemon is given up on, and that within a bounded time.
- A18 — A live delivery or a subscription opened with an unsupported contract version is refused with the structured version-mismatch outcome, while the daemon and its running work continue and serve correct requests afterwards.
- A19 — An operation that runs longer than any client inactivity limit, including a long silent stretch with no output, still delivers its output, input requests and structured outcome without being cut short.

## End-to-end Scope

—

## Scope Boundaries

- Real-time delivery over the daemon's network API of a running operation's output and progress, its request for owner input, and its structured terminal outcome, without polling
- Owner input requests and answers over the network channel with the contract's existing question semantics: offered options, multi-select, free text, decline, closing, exactly-once delivery to the asking agent, group settlement and project scoping
- The daemon's live work-event stream over the network API with its existing subscription, ordering, history, gap and disconnection guarantees
- Concurrent interactive operations over the network API: answers, interruption, owner messages, question listing, status and the other client operations are accepted and served while one operation streams
- Request interruption by name over the network channel, at step boundaries, with the existing interrupted outcome and its non-interference with pending questions and confirmations
- Step-level suspension of background work when an owner message arrives over the network channel, with resumption from the step reached
- Shared question state, request state and event stream across several clients connected over the network
- Refusal of an unsupported contract version on live deliveries and subscriptions while the daemon and its running work continue
- No cut-off of a long-running operation by a transport or inactivity limit
- The real-time channel working for a trusted client on the same machine with no token configured, on the access model fixed by the recorded owner decisions
- The network API surface itself and the one-shot client operations over it — delivered by an earlier task of this release
- Making the daemon reachable from another machine: explicit network exposure, remote access tokens and delivery through the encrypted transport — a separate task of this release; this task's live channel stays compatible with that access model and adds no access rule of its own
- Remote client connection handling and its clear failures when the address or token is not set — a separate task of this release
- Documenting the public network API contract — a separate task of this release
- Changing the contract version number, the operation set, the stable error codes or any existing contract semantics
- The later roadmap release on parallel work over several projects inside one daemon
- Rewriting Forgel Code, the SDK or the Telegram bot, or building a web interface
- Rewriting the engine to an asynchronous model or introducing third-party runtime libraries or web frameworks
- Adding new work-event kinds or new question features beyond what the contract already defines

## Risks

- The network path may hold a response back until it is complete, which would defeat real-time delivery; delivery must be observed while an operation is still running rather than assumed.
- Serving several live deliveries at once while the daemon stays sequential risks one stalled recipient freezing the daemon and its work.
- If answers, interruptions and owner messages are only taken up after a running operation ends, step-level interruption and preemption fail; concurrent interactive operations are the most likely failure point.
- A limit meant for an unresponsive listener must not become a limit on a served operation's duration, or long work is cut short.
- Keeping the existing local transport behaviour alongside the new surface could let the interactive guarantees drift apart if only one path is exercised.
- Existing checks and scenarios that assume the old local transport must be migrated rather than weakened, or coverage is lost.
- Real-time behaviour for a client on another machine is not proven by this task; it is verified by the task that delivers network exposure, remote tokens and the encrypted transport, which depends on the channel specified here, so a defect in that path would surface late.
- Other tasks of this release — the network exposure and revocable tokens, and the contract documentation — run alongside this one; this task must not depend on their artifacts to satisfy its own requirements.

## Open Questions

- None.

## Assumptions

- The network API surface and the one-shot client operations over it are delivered by an earlier task of this release; this task extends that same surface and keeps the operation set, the compatibility rule and the structured errors one-to-one with the existing contract.
- An operation's live output and a work subscription are held by a client as long-lived deliveries while it may submit answers, interruptions and owner messages in between; this is a reversible product detail.
- The daemon keeps serving other client operations while one live delivery is open, so answers, interruptions and owner messages are taken up while an operation streams rather than after it ends.
- The bounded wait that today protects a client from a listener that does not answer as the daemon is not applied as a limit on the duration of a served operation.
- Access control, the per-user local credential and the encrypted-transport requirement for remote access are fixed by the recorded owner decisions; this task only makes interactive delivery work under the existing access model and changes no access rule.
- Reachability from another machine, remote tokens and delivery through the encrypted transport are delivered and verified by a separate task of this release; this task proves the live channel for a trusted client on the same machine and leaves the remote path to that task, whose verifications build on the channel specified here.
- The interactive guarantees currently exercised against the local socket are carried over to the network surface rather than duplicated, so the same guarantees are proven on the new transport.
- The public contract document is updated by a separate documentation task of this release; the behaviour specified here is judged by the declared executable checks and by the contract semantics that already exist.

## Related Documents

- docs/daemon-api.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- PLAN.md
- src/forgel/runtime_model.py
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification for the interactive real-time channel task of the daemon API network-migration release.
- 1.0.1 — requirements, acceptance, constraints, goals, user stories, risks and assumptions restated as observable behaviour with no implementation detail; work packages titled and indexed with integer indices.
- 1.0.2 — re-cut to the same-machine live channel: the remote-through-proxy live requirement and its acceptance criterion were removed (they cannot exist before the task that delivers network exposure and tokens), along with the matching scope, goal, user story and outcome wording; reaching another machine, remote tokens and the encrypted transport are recorded as a non-goal and as the other task's verification, and the interactive channel is specified under the access model fixed by q-136e7a969092. Requirement and acceptance indices renumbered and the last work package narrowed to compatibility and resilience of the live channel.
