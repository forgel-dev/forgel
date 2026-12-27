# Task Spec: Stream replies, agent questions, interruption and live progress through the SDK

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream replies, agent questions, interruption and live progress through the SDK |
| Project | — |
| Task | `20261226223742_stream-replies-agent-questions-interrupt` |
| Plan | `20261226213635_forgel-code-in-its-existing-repository-c` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T22:37:42+00:00 |
| Source | Plan `20261226213635_forgel-code-in-its-existing-repository-c` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code still obtains its streamed answer, the agent's waiting questions, interruption of a running request and the live progress of running work by running the engine as a separate program and parsing what it prints. The daemon now exposes its own documented interface with real-time delivery — streamed output of a running request with answer input, waiting questions and their answers, request interruption, and a live work-event feed with a fresh snapshot and automatic restoration — so these client behaviours must move onto that channel while the owner keeps seeing exactly what they see today.

**Outcome:** In the client repository, the owner's typed message is submitted to the daemon through its documented interface and starts the request there; the answer text is displayed as it arrives; a running request that asks for the owner's input receives it as that request's answer input; the agent's waiting questions are shown with their offered options, multi-select choices and free-text answer and are answered through the daemon interface; the owner interrupts the running request through that interface and the shown text stays with the answer reported as interrupted; the live progress of running work and the indication that a request is being processed stay current from the progress the daemon delivers, including a fresh subscription's snapshot and automatic restoration after a lost connection; and a stream that fails, ends early, is refused, meets an unavailable daemon or an incompatible protocol version is reported the way it is reported today. The client uses the engine's own program only to start a local daemon when none is running, to stop it and to report its state, and to read the engine's version report, and for nothing else. Existing unit coverage of these behaviours is preserved and now proven over the daemon interface.

## Product Intent

The product keeps one stable documented daemon interface as the surface every client speaks, and the terminal client is a thin UI over the engine: it never calls a model, never reads project files, never runs checks and never parses the engine's printed output. Forgel Code therefore stops driving the engine's command surface for its conversational work — replies, questions, interruption and live progress — and takes them from the daemon's documented interface, so the same client behaviour is delivered from a versioned protocol with real-time delivery instead of from output of a separate process.

## User Experience

The owner works in the terminal exactly as today. They type a message and see the answer text accumulate while the request is still running, with the indication showing that the request is being processed. If the agent asks something, the questions appear as a list with their offered options and a free-text answer, with a separate checkbox-style choice when several answers are allowed, and the owner picks an option, several options or types their own answer; an answered question leaves the screen and a question that could not be answered stays put with the same notice. Pressing the interrupt key stops the running request at its step boundary, the text already on screen stays and is marked as interrupted, distinguishable from an answer that finished. While work runs, the current task, the stage the release reached, status changes and the activity of the work keep updating on their own, scoped to the selected project or unfiltered when no project is set. When the stream breaks, the request is refused, no daemon answers or the protocol versions do not match, the owner sees the same report as today and the session keeps accepting the next message.

## Roadmap

—

## Goals

- Submit the owner's typed message to the daemon so the request starts there, without running the engine as a separate program for it or reading its output.
- Display the answer text as it arrives from the daemon, keeping the processing indication and the final outcome as today.
- Display the agent's waiting questions as today and deliver the owner's answers — option, options, own text, or both — to the daemon, keeping undeliverable answers reported as today.
- Deliver the owner's input to a running request that asks for it as that request's answer input and state the end of input for it.
- Interrupt the running request through the daemon and leave the same outcome as today: shown text kept and the answer reported as interrupted.
- Keep the live progress of running work current from what the daemon delivers, including a fresh snapshot after restoration, with today's project scoping.
- Report stream failure, early end, refusal, unavailable daemon and incompatible protocol version as today, with the session still usable afterwards.
- Preserve all existing unit coverage of these behaviours and prove them over the daemon interface, keeping the client's use of the engine's program to the local daemon life cycle and the engine version report.

## Non-Goals

- Connecting the client to a remote daemon by an explicit address and access token — a later task of this release.
- Shipping the daemon's client library with the client's installer — a later task of this release.
- The client's documentation — a later task of this release.
- The client's one-shot operations, startup state reads, project selection, slash commands and their suggestions, task list view, history limit, markup rendering, colours, layout, resize handling and key handling — these keep today's behaviour and are covered by other tasks of this release.
- Changing the daemon or its documented interface: their already released surface is exactly what this task consumes.
- The real-terminal end-to-end verification: it lives with the engine's declared end-to-end set and is declared by the engine-side tasks of this release.
- Creating repositories, releases or publications.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Forgel Code is rewritten to work through the daemon's documented interface instead of calling the engine's command line directly and parsing output, keeping its current behaviour: messages, reply streaming, questions and answers, interruption, project handling and all other client capabilities; it stays in its existing repository. | User decision log D-114 (owner message, refactor request item 4); repeated as D-125. |
| — | Machine-readable parameterised command-line commands are no longer the client's entry point: client operations go through the daemon API and its client library, and the command line keeps the daemon's life-cycle operations. | User decision log D-118, D-127, D-139 (owner message, refactor request items 2 and 4). |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | User decision log D-112 and D-138 (owner message, refactor request item 2). |
| — | Recorded question q-24b0d1eda298: may the client still run the engine binary for starting a local daemon and for the engine version report? Owner's recorded answer: "Engine binary stays for life-cycle and version only" — the client may run the engine's direct life-cycle command for the local daemon's life cycle (starting a local daemon when none is running, stopping it and reporting its state) and read the engine's own version report, and every client operation goes through the SDK over the HTTP API with nothing else using the engine command line. | Recorded owner question q-24b0d1eda298 and the owner's recorded answer, cited in the plan notes of this release. |
| — | Recorded question q-136e7a969092: same-machine access works over loopback HTTP with an auto-issued per-user local credential and needs no configuration from the owner. | Recorded owner question q-136e7a969092 and the owner's recorded answer, cited in the plan notes of this release. |
| — | A universal agent question mechanism: offered options plus a free-text answer, several questions as a list, access granted only to agents that need it; the client renders questions as options with choose-or-type-your-own, like the reference interactive agent; a separate multi-select variant with a checkbox-style choice and a free-text form is required. | User decision log D-044, D-045, D-046 (owner message, item 3 of the client remarks). |
| — | Exactly two project modes: an explicitly set project (by command or from the folder), where only its messages are shown and everything is attributed to it; or no project, where every daemon message is shown unfiltered — project inheritance from the engine is dropped. | User decision log D-047, D-048 and D-052 (owner message item 4 and the owner's replacement decision superseding D-038). |
| — | The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transitions, continuously and without the owner asking; it must show a persistent, live-updating indicator of the current action while a request is processed. | User decision log D-039, D-066, D-070. |
| — | Real-terminal end-to-end verification remains mandatory, must fail on a regression, and does not accept a stub, fake screen, recorded transcript or simulated input as evidence. | User decision log D-018, D-019, D-020, D-051, D-071. |
| — | End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | User decision log D-122 and D-142. |
| — | Automated tests that read documentation files are forbidden; correctness of documentation is established by review of the text. | User decision log D-123 and D-143 (also D-023). |
| — | The client lives in its own public repository in the same organisation as the engine; it is a thin client that imports nothing from the engine and delivers a real interactive agent environment rather than a one-stream console utility. | User decision log D-004, D-008, D-009, D-010, D-011, D-013, D-014, D-119, D-128. |

## Functional Requirements

- **FR-1**: The message the owner types is submitted to the daemon and starts a request there, and the client neither runs the engine as a separate program to perform the request nor reads what the engine prints for it.
- **FR-2**: While the request runs, the answer text is displayed as it arrives, piece by piece and in the order the daemon produced it, without waiting for the request to finish.
- **FR-3**: The indication that a request is being processed stays visible and current while the answer arrives, and the outcome of a request that completed is displayed as it is today.
- **FR-4**: The owner's further input is still accepted while a request runs, as today.
- **FR-5**: Questions the daemon waits on reach the owner while a request runs and without the owner asking: the question's text, its offered options with their labels and descriptions, several questions as a list, a single-choice question, a multi-select question with selectable choices, and a free-text answer where one is accepted.
- **FR-6**: The owner's answer reaches the daemon as one chosen option, several chosen options, the owner's own text, or own text together with options where that is accepted; the answered question leaves the display and is not asked again; an answer that cannot be delivered leaves the question in place and is reported as not accepted, as today.
- **FR-7**: When the running request asks for the client's answer input, the owner's input is delivered to that same running request as its answer input and the end of input is stated for it, while that request keeps delivering its output and its outcome on the same channel.
- **FR-8**: The owner's interrupt action interrupts the running request at its step boundary; the text already shown stays on screen and the answer is reported as interrupted, distinguishable from an answer that completed.
- **FR-9**: An interrupt with no request running has nothing to interrupt: the session state is unchanged and nothing is reported as interrupted.
- **FR-10**: While work runs, the live progress of the project's work — the task being worked on, the stage the running release reached, status and stage transitions and the activity of the work — is displayed as it happens and without the owner asking, taken from what the daemon delivers and not from the engine's printed output.
- **FR-11**: A fresh subscription's snapshot establishes the current state before any further event; after a lost connection the feed restores itself and the display continues from the fresh snapshot with nothing from the earlier subscription replayed; a moment with nothing to report leaves the display as it stands, as today.
- **FR-12**: Progress follows today's project scope: with a project set, only that project's work is shown; with no project set, the daemon's work for every project is shown unfiltered.
- **FR-13**: When the answer stream fails, ends before the request reports its outcome, or the daemon refuses the request, the client reports the failure the way it does today, keeps the text already shown, and the session continues to accept the owner's next input.
- **FR-14**: When no daemon answers or the client's and the daemon's protocol versions are incompatible, the client reports it clearly, as today, instead of showing a misleading success or leaving the session unresponsive.
- **FR-15**: Existing unit coverage of streamed answers, questions and answers, interruption, live progress, the processing indication and failure reporting is preserved without deleting or weakening assertions and now proves those behaviours over the daemon interface rather than over output of a separate engine process.
- **FR-16**: The client uses the engine's own program only to start a local daemon when none is running, to stop it and to report its state, and to read the engine's version report, and for nothing else: submitting the message, displaying the stream, answering the agent, interrupting the request and showing live progress never do so.

## User Stories

- As the owner I want the answer to appear as it is written while the request runs, so that I see progress instead of waiting on a silent request.
- As the owner I want the agent's questions shown as a list of options with a free-text answer and a checkbox-style variant for several answers, so that I answer the way I would in a modern terminal agent.
- As the owner I want the interrupt key to stop the running request while the text already shown stays and is marked interrupted, so that I do not lose what was already produced.
- As the owner I want the current task, the release stage and the activity of the work to update on their own while work runs, so that I see progress without asking.
- As the owner I want a broken stream, a refused request, an unavailable daemon or a version mismatch reported the way it is reported now, so that the session stays usable and I know what happened.
- As a maintainer I want the client's conversational work to go through the daemon's documented interface rather than through output of a separate engine process, so that the client depends on one versioned protocol.

## Acceptance Criteria

- **AC-1**: Unit tests show that the message the owner types is submitted to the daemon and starts the request there, and that no engine program is run for the request and no engine output is read for it.
- **AC-2**: Unit tests show that answer text is displayed before the request ends, in the order it arrives, and that the outcome of a completed request is displayed as today.
- **AC-3**: Unit tests show that the processing indication stays current while the answer arrives and that further input is still accepted while a request runs.
- **AC-4**: Unit tests show that questions the daemon waits on are displayed as today — several questions as a list, offered options with labels and descriptions, single choice, multi-select with selectable choices, free text — without the owner asking.
- **AC-5**: Unit tests show that an answer reaches the daemon carrying the owner's chosen option or options or text, that the answered question leaves the display and is not asked again, and that an undeliverable answer keeps the question and reports the same as today.
- **AC-6**: Unit tests show that input given while the running request asks for it is delivered to that request as its answer input and its input end is stated for it, with the request's output and outcome still delivered on the same channel.
- **AC-7**: Unit tests show that the interrupt action reaches the daemon for the running request, that an interrupted request is reported as interrupted with the shown text kept, and that a request that completed is not reported as interrupted.
- **AC-8**: Unit tests show that an interrupt with nothing running leaves the session state unchanged and reports nothing as interrupted.
- **AC-9**: Unit tests show that progress the daemon delivers while work runs updates the work display in real time without a separate request from the owner and without reading the engine's printed output.
- **AC-10**: Unit tests show that a fresh subscription's snapshot is shown as the current state before further events, and that after a lost connection the display continues from the fresh snapshot with nothing from the earlier subscription replayed.
- **AC-11**: Unit tests show that the work display keeps today's project scoping — only the selected project, or every project when none is set — and that a moment with nothing to report keeps the display as it stands.
- **AC-12**: Unit tests show that a stream that fails or ends early is reported as today with the shown text kept, and that the session accepts the next message afterwards.
- **AC-13**: Unit tests show that a refused request, a daemon that does not answer and an incompatible protocol version each reach the owner as a clear report while the displayed text and the session state stay usable.
- **AC-14**: The repository's unit gate passes, assertions covering the behaviours in scope are neither deleted nor weakened, and no unit test of these behaviours relies on a separate engine process or on its output.
- **AC-15**: Unit tests show that when no local daemon is running a work request starts the local daemon through the engine's own life-cycle operation and then submits the request to the daemon, and that no other client operation in scope uses the engine's program.

## Work Packages

### 1. Streamed answer and message submission
- The message the owner types is submitted to the daemon and starts a request there, and the client neither runs the engine as a separate program to perform the request nor reads what the engine prints for it.
- While the request runs, the answer text is displayed as it arrives, piece by piece and in the order the daemon produced it, without waiting for the request to finish.
- The indication that a request is being processed stays visible and current while the answer arrives, and the outcome of a request that completed is displayed as it is today.
- The owner's further input is still accepted while a request runs, as today.
- Unit tests show that the message the owner types is submitted to the daemon and starts the request there, and that no engine program is run for the request and no engine output is read for it.
- Unit tests show that answer text is displayed before the request ends, in the order it arrives, and that the outcome of a completed request is displayed as today.
- Unit tests show that the processing indication stays current while the answer arrives and that further input is still accepted while a request runs.

### 2. Agent questions and the owner's answers
- Questions the daemon waits on reach the owner while a request runs and without the owner asking: the question's text, its offered options with their labels and descriptions, several questions as a list, a single-choice question, a multi-select question with selectable choices, and a free-text answer where one is accepted.
- The owner's answer reaches the daemon as one chosen option, several chosen options, the owner's own text, or own text together with options where that is accepted; the answered question leaves the display and is not asked again; an answer that cannot be delivered leaves the question in place and is reported as not accepted, as today.
- When the running request asks for the client's answer input, the owner's input is delivered to that same running request as its answer input and the end of input is stated for it, while that request keeps delivering its output and its outcome on the same channel.
- Unit tests show that questions the daemon waits on are displayed as today — several questions as a list, offered options with labels and descriptions, single choice, multi-select with selectable choices, free text — without the owner asking.
- Unit tests show that an answer reaches the daemon carrying the owner's chosen option or options or text, that the answered question leaves the display and is not asked again, and that an undeliverable answer keeps the question and reports the same as today.
- Unit tests show that input given while the running request asks for it is delivered to that request as its answer input and its input end is stated for it, with the request's output and outcome still delivered on the same channel.

### 3. Interruption of the running request
- The owner's interrupt action interrupts the running request at its step boundary; the text already shown stays on screen and the answer is reported as interrupted, distinguishable from an answer that completed.
- An interrupt with no request running has nothing to interrupt: the session state is unchanged and nothing is reported as interrupted.
- Unit tests show that the interrupt action reaches the daemon for the running request, that an interrupted request is reported as interrupted with the shown text kept, and that a request that completed is not reported as interrupted.
- Unit tests show that an interrupt with nothing running leaves the session state unchanged and reports nothing as interrupted.

### 4. Live progress of running work
- While work runs, the live progress of the project's work — the task being worked on, the stage the running release reached, status and stage transitions and the activity of the work — is displayed as it happens and without the owner asking, taken from what the daemon delivers and not from the engine's printed output.
- A fresh subscription's snapshot establishes the current state before any further event; after a lost connection the feed restores itself and the display continues from the fresh snapshot with nothing from the earlier subscription replayed; a moment with nothing to report leaves the display as it stands, as today.
- Progress follows today's project scope: with a project set, only that project's work is shown; with no project set, the daemon's work for every project is shown unfiltered.
- Unit tests show that progress the daemon delivers while work runs updates the work display in real time without a separate request from the owner and without reading the engine's printed output.
- Unit tests show that a fresh subscription's snapshot is shown as the current state before further events, and that after a lost connection the display continues from the fresh snapshot with nothing from the earlier subscription replayed.
- Unit tests show that the work display keeps today's project scoping — only the selected project, or every project when none is set — and that a moment with nothing to report keeps the display as it stands.

### 5. Failure, early end and refusals
- When the answer stream fails, ends before the request reports its outcome, or the daemon refuses the request, the client reports the failure the way it does today, keeps the text already shown, and the session continues to accept the owner's next input.
- When no daemon answers or the client's and the daemon's protocol versions are incompatible, the client reports it clearly, as today, instead of showing a misleading success or leaving the session unresponsive.
- Unit tests show that a stream that fails or ends early is reported as today with the shown text kept, and that the session accepts the next message afterwards.
- Unit tests show that a refused request, a daemon that does not answer and an incompatible protocol version each reach the owner as a clear report while the displayed text and the session state stay usable.

### 6. Preserved coverage and the engine-program boundary
- Existing unit coverage of streamed answers, questions and answers, interruption, live progress, the processing indication and failure reporting is preserved without deleting or weakening assertions and now proves those behaviours over the daemon interface rather than over output of a separate engine process.
- The client uses the engine's own program only to start a local daemon when none is running, to stop it and to report its state, and to read the engine's version report, and for nothing else: submitting the message, displaying the stream, answering the agent, interrupting the request and showing live progress never do so.
- The repository's unit gate passes, assertions covering the behaviours in scope are neither deleted nor weakened, and no unit test of these behaviours relies on a separate engine process or on its output.
- Unit tests show that when no local daemon is running a work request starts the local daemon through the engine's own life-cycle operation and then submits the request to the daemon, and that no other client operation in scope uses the engine's program.

## End-to-end Scope

—

## Scope Boundaries

- The message the owner types is submitted to the daemon and starts the request there.
- The answer of a running request is displayed piece by piece as it arrives from the daemon.
- The running request's terminal outcome, the indication that processing is under way, and the acceptance of further input while a request runs stay as today.
- Questions the daemon waits on are displayed as today — several questions as a list, offered options with labels and descriptions, single choice, multi-select with selectable choices, free-text answer — and are answered through the daemon interface.
- Answer input requested by a running request is delivered to that request, with the end of input stated for it.
- Interruption of a running request goes through the daemon's interruption operation and leaves the same outcome as today.
- Live progress of running work — active task, release stage, status and stage transitions, activity — is kept current from what the daemon delivers while a request runs and from the live work-event feed, including a fresh subscription's snapshot and automatic restoration after a lost connection.
- Failure, early end of the stream, daemon refusal, unavailable daemon and incompatible protocol version are reported as today.
- Unit coverage of these behaviours is preserved in full and proves them over the daemon interface.
- Connecting the client to a remote daemon by an explicit address and access token — a later task of this release.
- Shipping the daemon's client library with the client's installer — a later task of this release.
- The client's documentation — a later task of this release.
- The client's one-shot operations, startup state reads, project selection, slash commands and their suggestions, task list view, history limit, markup rendering, colours, layout, resize handling and key handling — these keep today's behaviour and are covered by other tasks of this release.
- Changing the daemon or its documented interface: their already released surface is exactly what this task consumes.
- The real-terminal end-to-end verification: it lives with the engine's declared end-to-end set and is declared by the engine-side tasks of this release.
- Creating repositories, releases or publications.

## Risks

- The running request's answer stream and the live work-event feed are two concurrent sources; reading both could delay typed input or the processing indication, which the owner already reported as unusable input lag in an earlier release.
- A restored feed subscription delivers a fresh snapshot; treating the snapshot as new events could double-report activity or transitions, so the display must take it as state rather than as events.
- Interruption must address the running request as the daemon names it and must not mark as interrupted an answer that completed just before the interrupt arrived.
- Questions today arrive through several reads; moving them to the daemon's waiting-question listing and the running request's input request must not drop a question the owner never answered or re-ask an answered one.
- Progress records delivered with the output may carry non-text fields; displaying such a record as raw text would change what the owner sees.
- The existing unit tests are written against a stand-in engine program and a parsed output stream; moving them to the daemon interface must not weaken or drop assertions, otherwise a regression in questions, interruption or progress reporting would pass unnoticed.
- Because the real-terminal end-to-end run belongs to the engine repository's declared set, a regression in terminal presentation caused by this channel change is caught by that set and the release audit, not by this task's own gate.
- Starting the local daemon through the engine's program can fail when the engine is missing or no daemon can start; the request must then still be reported the same way as today rather than failing with an unreadable message.
- The daemon and its documented interface are outside this task's change; if either stops delivering the progress or snapshot behaviour the client depends on, the client must report the failure rather than silently show stale progress.

## Open Questions

- None.

## Assumptions

- The daemon's already released interface offers exactly what the client needs and is consumed unchanged: streamed output of a running request with answer input, waiting questions and their answers, request interruption, a live work-event feed with a fresh snapshot and automatic restoration, protocol version checking, structured failures and automatic same-machine access without an owner-configured token.
- The daemon's interface never starts a daemon itself, so the client still starts a local daemon through the engine's own life-cycle operation when none is running before a work request, and reads the engine's own version report for its startup block; this follows the recorded owner answer about the engine's program.
- Same-machine access to the daemon needs no configuration from the owner, because the daemon issues a per-user local credential that the client obtains itself; connecting to a remote daemon by address and token is a later task and is out of scope here.
- With a project selected the live work-event feed is subscribed for that project; with no project selected it covers every project, which preserves today's two project modes.
- The client keeps reading the daemon's waiting questions for the project scope in force and delivers the owner's answer to the daemon when the asking request is no longer running, as it does today.
- Interruption is addressed to the running request as the daemon names it while it is in flight; the interrupt key keeps its current meaning when no request runs.
- The exact wording of client notices, the order in which displayed regions are laid out and the way a streamed piece is split remain reversible details for implementation, as long as the owner sees the same result as today.
- The client repository has no real-terminal end-to-end run of its own; the real terminal proof for these behaviours is declared by the engine repository's tasks of this release.

## Related Documents

- docs/engine-contract.md
- README.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for the client task that streams replies, agent questions, interruption and live progress over the daemon interface.
- 1.1.0 — requirements and acceptance grouped into six work packages of at most four acceptance criteria each; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions.
- 1.2.0 — every work package carries a title; work package indices remain JSON integers.
- 1.3.0 — removed the constraint about releases, tags, publications and commits; the specification carries functional behaviour only.
