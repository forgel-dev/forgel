# Agent Run: Stream replies, agent questions, interruption and live progress through the SDK

- Task: `20261226223742_stream-replies-agent-questions-interrupt`
- Status: `done`
- Repository: `code`
- Steps: 139
- Finished: 2026-12-27T03:01:48+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Work-event snapshot and event fields are read flexibly from the daemon's structured state: project identity, tasks list and active work, and release stage from the release object; a snapshot updates activity baselines silently rather than reporting transitions.
- The end of answer input is stated for a request when its stream ends or is interrupted and no question or proposal of that request still waits, and after the last waiting question or proposal is delivered; it is not sent after each individual answer so sequential questions on the same request remain deliverable.
- With no project selected the feed subscribes without a project filter and aggregates every project's snapshot and events unfiltered; with a project selected it subscribes for that project only and ignores another project's state.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 139
- Estimated input tokens (all calls): 28308412
- Provider input/output tokens: 36019694 / 129788
- Provider cache hit/miss tokens: 35683200 / 336494
- Estimated prompt at the end: 346126 tokens
- State: not needed

## Specification (`docs/program/specs/20261226223742_stream-replies-agent-questions-interrupt.md`)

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


## Summary

Moved the client's live work display onto the daemon's documented live work-event feed through the SDK. Added a work-event feed reader that subscribes for the selected project or all projects, queues the daemon's acknowledgement, project snapshots and work events, and lets the session apply them on its own thread. Snapshots establish current state without being reported as transitions; a restored subscription starts from a fresh snapshot with nothing from the earlier subscription replayed; events update task and release-stage state, activity entries and the working-state section in real time without a request from the owner, preserving the two existing project scopes. The session starts and restarts the feed on request start, idle session start and project switch, and releases it on session end. Also stated the end of answer input for a running request through the daemon interface when the request finishes or is interrupted and no question or proposal still waits, and exposed the protocol version on the stand-in daemon so incompatible-version reporting can be tested. Added unit tests for snapshot-before-events, restoration, project scoping, quiet moments, owner answer input with its end stated, starting the local daemon through the engine life-cycle operation for a work request, unavailable daemon reporting and incompatible protocol version reporting with the session remaining usable. Extended the stand-in daemon with the documented work-event subscription endpoint, task/stage event delivery, recorded subscription scopes, input-end recording and configurable protocol version.

Tests run: python3 -m unittest tests.test_work_feed; plus the affected existing suites (live_work, live_activity, live_order, work_as_it_moves, work_section, in_flight_indicator, idle_session, questions, proposal, actions, session_stream, project, minimum_engine, engine_confirmation, no_daemon, stub_contract, interactive, conversation, enter_send, prompt_echo, startup_history, task_list_view, paste, localization, redact*, cli, cli_extra, display, packaging, packaging_types, retained_text, release_audit_session), all passing.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `forgel_code/daemon.py`
- `forgel_code/interactive.py`
- `forgel_code/stream.py`
- `forgel_code/work_feed.py`
- `tests/fake_daemon.py`
- `tests/test_work_feed.py`

## Commands

- `["python3", "-c", "import sdk; print(sdk.__file__); print(dir(sdk))"]` → exit 0
- `["wc", "-l", "forgel_code/daemon.py", "forgel_code/stream.py", "forgel_code/engine.py", "forgel_code/interactive.py", "forgel_code/session.py", "forgel_code/screen.py", "forgel_code/render.py", "forgel_code/commands.py", "tests/fake_daemon.py", "tests/stream_engine.py", "tests/delivery_engine.py", "tests/stub_engine.py", "tests/test_questions.py", "tests/test_session_stream.py", "tests/test_live_work.py", "tests/test_live_activity.py", "tests/test_in_flight_indicator.py"]` → exit 0
- `["python3", "-c", "import os,sdk; p=os.path.dirname(sdk.__file__); print(os.listdir(p)); [print(f, os.path.getsize(os.path.join(p,f))) for f in sorted(os.listdir(p)) if f.endswith('.py')]"]` → exit 0
- `["ls", "-la", "docs"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(inspect.getsource(sdk.events))"]` → exit 0
- `["python3", "-c", "import sdk.client as c, inspect; src=inspect.getsource(c); print(src[:26000])"]` → exit 0
- `["python3", "-c", "import sdk.client as c, inspect; print(inspect.getsource(c.OperationStream))"]` → exit 0
- `["python3", "-c", "import sdk.client as c, inspect; print(inspect.getsource(c.Client))"]` → exit 0
- `["python3", "-c", "import sdk.connection as c, inspect; print(inspect.getsource(c.Connection)[:12000])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_session_stream", "tests.test_actions"]` → exit 0
- `["python3", "-c", "import sdk.events as e, inspect; src=inspect.getsource(e); print(src[6500:16500])"]` → exit 0
- `["python3", "-c", "import sdk.client as c, inspect; print(inspect.getsource(c.OperationResult)); print(inspect.getsource(c.OutputPiece)); print(inspect.getsource(c.AnswerInputRequest)); print(inspect.getsource(c.VersionMismatchError))"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(sdk.__version__); print(inspect.getsource(sdk.connect))"]` → exit 0
- `["head", "-60", "CHANGELOG.md"]` → exit 0
- `["grep", "-ni", "sdk", "CHANGELOG.md"]` → exit 1
- `["head", "-30", "releases/0.13.0/release.md"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(inspect.getsource(sdk.connection.DaemonUnavailableFailure)); print(inspect.getsource(sdk.connection.ConnectionFailure)); import sdk.client as c; print([n for n in dir(c) if 'Failure' in n or 'Error' in n])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work.RunningWorkTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_section.OpeningScreenTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work.RunningWorkTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_activity", "tests.test_live_order"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_proposal", "tests.test_session_stream", "tests.test_actions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_in_flight_indicator"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_idle_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest", "-v"]` → exit 0
- `["python3", "-c", "import sdk.connection as c, inspect; src=inspect.getsource(c); i=src.find('def _establish_local'); print(src[i:i+7000])"]` → exit 0
- `["python3", "-c", "import sdk.connection as c, inspect; print(inspect.getsource(c._daemon_handshake))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_feed", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_feed", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_feed"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_feed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_live_work", "tests.test_work_section", "tests.test_in_flight_indicator"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_minimum_engine", "tests.test_engine_confirmation", "tests.test_no_daemon", "tests.test_stub_contract"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_conversation", "tests.test_idle_session", "tests.test_enter_send", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_task_list_view"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_activity", "tests.test_live_order", "tests.test_questions", "tests.test_proposal", "tests.test_actions", "tests.test_session_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_feed", "tests.test_packaging", "tests.test_packaging_types", "tests.test_retained_text"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "tests.test_localization", "tests.test_redact"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_cli", "tests.test_work_feed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli_extra", "tests.test_display"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_feed", "tests.test_live_work.RunningWorkTest", "tests.test_live_activity"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_feed"]` → exit 0

## Final Test Output

```
running tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated", "type": "test_start"}
passed tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085866, "status": "passed", "test": "tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running", "type": "test_start"}
running tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running
passed tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running (0.055s)
running tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only
FORGEL_TEST_EVENT {"duration": 0.054865, "status": "passed", "test": "tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only", "type": "test_start"}
passed tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only (0.613s)
FORGEL_TEST_EVENT {"duration": 0.612517, "status": "passed", "test": "tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered", "type": "test_start"}
running tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered
passed tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered (0.565s)
running tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues
FORGEL_TEST_EVENT {"duration": 0.564591, "status": "passed", "test": "tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues", "type": "test_start"}
passed tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues (0.073s)
running tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues
FORGEL_TEST_EVENT {"duration": 0.072537, "status": "passed", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues", "type": "test_start"}
passed tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues (0.121s)
FORGEL_TEST_EVENT {"duration": 0.120785, "status": "passed", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot", "type": "test_start"}
running tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot
passed tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot (0.377s)
FORGEL_TEST_EVENT {"duration": 0.377387, "status": "passed", "test": "tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it", "type": "test_start"}
running tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it
passed tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it (0.106s)

FORGEL_TEST_EVENT {"duration": 0.106348, "status": "passed", "test": "tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it", "type": "test_finish"}
----------------------------------------------------------------------
Ran 8 tests in 1.996s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 8, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- bash: wc -l forgel_code/*.py tests/*.py docs/engine-contract.md | tail -80 — Understand file sizes before reading
- read_file: docs/engine-contract.md — Read the daemon contract documentation
- read_file: docs/engine-contract.md — Continue reading engine contract
- read_file: docs/engine-contract.md — Read the rest of engine contract
- read_file: docs/engine-contract.md — Read events section of contract
- read_file: docs/engine-contract.md — Read end of contract
- bash: ls -la; ls -la tests; cat pyproject.toml — List repository root and tests, read pyproject
- search_files: sdk|http|daemon_api|DaemonClient|import forgel|api @ . *.py — Search for existing SDK or HTTP usage
- read_file: forgel_code/daemon.py — Read daemon client module
- bash: python3 -c "import sdk, inspect; print(sdk.__file__); print(dir(sdk))" — Locate the installed sdk package and its API
- run: ['python3', '-c', 'import sdk; print(sdk.__file__); print(dir(sdk))'] — Locate the installed SDK package and list its public API
- read_file: forgel_code/daemon.py — Read the rest of daemon.py
- run: ['wc', '-l', 'forgel_code/daemon.py', 'forgel_code/stream.py', 'forgel_code/engine.py', 'forgel_code/interactive.py', 'forgel_code/session.py', 'forgel_code/screen.py', 'forgel_code/render.py', 'forgel_code/commands.py', 'tests/fake_daemon.py', 'tests/stream_engine.py', 'tests/delivery_engine.py', 'tests/stub_engine.py', 'tests/test_questions.py', 'tests/test_session_stream.py', 'tests/test_live_work.py', 'tests/test_live_activity.py', 'tests/test_in_flight_indicator.py'] — Get sizes of relevant files
- read_file: forgel_code/stream.py — Read stream.py header
- read_file: forgel_code/stream.py — Read stream.py event parsing and classes
- read_file: forgel_code/stream.py — Read stream.py stream reading logic
- read_file: forgel_code/stream.py — Read stream reading loop
- read_file: forgel_code/stream.py — Read end of stream.py
- search_files: work_event|WorkEvent|subscribe|stream\.run|Runner|daemon\.stream|daemon\.call|live_work|live_progress|events\. @ forgel_code *.py — Find where the live work-event feed and streaming are used
- search_files: work_event|WorkEvent|WorkEventStream|subscribe @ . *.py — Find work event feed usage in tests and code
- search_files: def _poll|live|progress|status|task|refresh|schedule|after\(|tick|watch @ forgel_code/interactive.py *.py — Locate live progress logic in interactive client
- search_files: questions_in|fetch_questions|pending_questions|answer_question|ask @ forgel_code *.py — Locate question handling in client
- search_files: work_state|refresh_work|work_tick|poll|_tick|schedule|timer|self\.work|def .*work|def .*progress|subscription @ forgel_code/interactive.py *.py — Find live work logic in interactive.py
- search_files: work_event|subscribe|work-events|work_events|WorkEvent @ tests *.py — Check whether tests cover the work event feed
- search_files: work @ forgel_code/interactive.py *.py — Locate work display logic
- search_files: events @ tests/fake_daemon.py *.py — See fake daemon endpoints including work events
- search_files: work_event|WorkEvent|subscribe|events\. @ . *.py — Find work event feed references
- search_files: def .*work|refresh|snapshot|poll @ forgel_code interactive.py — Locate live work refresh logic in interactive.py
- run: ['python3', '-c', "import os,sdk; p=os.path.dirname(sdk.__file__); print(os.listdir(p)); [print(f, os.path.getsize(os.path.join(p,f))) for f in sorted(os.listdir(p)) if f.endswith('.py')]"] — List SDK modules and sizes
- read_file: forgel_code/engine.py — Read engine.py for daemon lifecycle and version
- search_files: \.run\(|engine\.command|subprocess|stream\.run|Runner\(|daemon\. @ forgel_code *.py — Find all engine-process usages and daemon calls in client code
- search_files: class .*Test|def test_ @ tests test_live_work.py — List tests in test_live_work.py
- read_file: tests/fake_daemon.py — Read fake daemon header and routing
- search_files: def |path ==|/v1/|operation|stream|subscribe|events @ tests fake_daemon.py — Inspect fake daemon endpoints
- read_file: forgel_code/interactive.py — Read session daemon sync and work reading
- read_file: forgel_code/interactive.py — Read daemon work reading and follow logic
- read_file: forgel_code/interactive.py — Read grouped work and show state
- read_file: forgel_code/interactive.py — Read follow work loop and refresh
- run: ['ls', '-la', 'docs'] — List docs directory
- run: ['python3', '-c', 'import sdk, inspect; print(inspect.getsource(sdk.events))'] — Read the SDK events contract
- run: ['python3', '-c', 'import sdk.client as c, inspect; src=inspect.getsource(c); print(src[:26000])'] — Read SDK client operations and streaming contract
- run: ['python3', '-c', 'import sdk.client as c, inspect; print(inspect.getsource(c.OperationStream))'] — Read SDK OperationStream contract
- run: ["python3", "-c", "import sdk.client as c, inspect; print(inspect.getsource(c.Client))"] — Read SDK Client methods contract
- run: ['python3', '-c', 'import sdk.client as c, inspect; print(inspect.getsource(c.Client))'] — Read the SDK Client method contract
- run: ['python3', '-c', 'import sdk.connection as c, inspect; print(inspect.getsource(c.Connection)[:12000])'] — Read SDK connection contract
- read_file: tests/fake_daemon.py — Read fake daemon live work handler
- read_file: tests/stream_engine.py — Read stream test fixture
- search_files: stream_engine|stub_engine|delivery_engine|STREAM_SCRIPT|FAKE_DAEMON|fake_daemon @ tests *.py — Find which tests still use engine stand-ins vs fake daemon
- search_files: work_events|work-event|WorkEvent|snapshot|subscribe @ tests *.py — Check for existing work-event feed test coverage
- run: ['python3', '-m', 'unittest', 'tests.test_live_work', '-v'] — Run live work unit tests to see current state
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_session_stream', 'tests.test_actions'] — Run question, stream and action tests
- search_files: self\.engine|Engine\(|subprocess|\.call\(|ensure_daemon|daemon_status|stop_daemon @ forgel_code *.py — Find all engine process usage in client
- search_files: def _run_engine|proc\.|Popen|stream\.run|Runner @ forgel_code *.py — Find subprocess and runner usages
- read_file: tests/test_live_work.py — Read live work tests setup and cases
- read_file: tests/test_live_work.py — Read remaining live work tests
- read_file: forgel_code/interactive.py — Read session initialization and state fields
- read_file: forgel_code/interactive.py — Read refresh and follow loop
- read_file: forgel_code/interactive.py — Read submit and stream request handling
- read_file: forgel_code/interactive.py — Read worker request flow, interrupt and run loop
- read_file: forgel_code/interactive.py — Read worker, interrupt and session run loop
- read_file: forgel_code/interactive.py — Read session fields for interrupts and timers
- read_file: forgel_code/interactive.py — Read end of session run loop
- search_files: LIVE_STATE_INTERVAL|IDLE_STATE_INTERVAL|MAX_SECTION_ROWS|SECTION_SEPARATOR @ forgel_code interactive.py — Find polling constants and section config
- run: ['python3', '-c', 'import sdk.events as e, inspect; src=inspect.getsource(e); print(src[6500:16500])'] — Read SDK work-event stream internals and frame handling
- run: ["python3", "-c", "import sdk.events as e, inspect; src=inspect.getsource(e); print(src[16500:])"] — Read remaining SDK events implementation
- run: ['python3', '-c', 'import sdk.client as c, inspect; print(inspect.getsource(c.OperationResult)); print(inspect.getsource(c.OutputPiece)); print(inspect.getsource(c.AnswerInputRequest)); print(inspect.getsource(c.VersionMismatchError))'] — Read SDK result and stream item contracts
- run: ["python3", "-c", "import sdk; print(sdk.__version__); import inspect; print(inspect.getsource(sdk.connect))"] — Read SDK connect contract and version
- run: ['python3', '-c', 'import sdk, inspect; print(sdk.__version__); print(inspect.getsource(sdk.connect))'] — Read SDK version and connect function
- read_file: tests/fake_daemon.py — Read fake daemon request dispatch routing
- read_file: tests/fake_daemon.py — Read fake daemon connection handling and dispatch
- read_file: forgel_code/cli.py — Read CLI daemon usage
- search_files: \.requests|WORK_LOG|LIVE_LOG|MOVING_STUB_LOG|SECTION_STUB_LOG|ACTIVITY_STUB_LOG|IDLE_STUB_LOG|wait_for|set_state @ tests test_work_section.py — Inspect work section test harness interactions
- read_file: tests/test_work_section.py — Read work section test setup and handlers
- read_file: tests/test_work_section.py — Read work section test harness and first tests
- read_file: tests/test_work_section.py — Read multi-project work section tests
- read_file: forgel_code/interactive.py — Read work_section composition
- read_file: forgel_code/interactive.py — Read read_work implementation for state reads and question handling
- read_file: tests/test_live_activity.py — Read live activity test harness
- read_file: tests/test_live_activity.py — Read live activity test cases
- read_file: tests/test_live_activity.py — Read idle activity and resize tests
- read_file: tests/test_live_order.py — Read live order tests
- search_files: ensure|work_events|snapshot|version_mismatch|refus|unavailable @ tests test_no_daemon.py — Read no-daemon tests coverage
- read_file: tests/test_no_daemon.py — Read no-daemon tests
- search_files: self\.calls\(\)|\.calls\(\)|requests\) @ tests *.py — Find tests asserting on recorded request calls
- read_file: tests/test_work_as_it_moves.py — Read work-as-it-moves test setup
- read_file: tests/test_work_as_it_moves.py — Read moving work test cases and assertions
- read_file: tests/test_work_as_it_moves.py — Read work-as-it-moves test harness
- read_file: releases/0.13.0/plan.md — Check previous release plan and scope
- run: ['head', '-60', 'CHANGELOG.md'] — Read recent changelog entries
- run: ['grep', '-ni', 'sdk', 'CHANGELOG.md'] — Find SDK-related changelog entries
- run: ["grep", "-ni", "work-event\|live work\|stream", "CHANGELOG.md"] — Find changelog entries about streaming and live work
- search_files: SDK|stream|daemon interface|live progress|work-event @ . CHANGELOG.md — Search changelog for SDK and streaming entries
- run: ['head', '-30', 'releases/0.13.0/release.md'] — Read previous release record
- search_files: follow_work|follow_project_work|read_reported_state|read_reported_beside_input|read_work\(|refresh\( @ tests *.py — Find tests calling session read/follow methods directly
- search_files: work_events|events|subscribe|snapshot @ forgel_code *.py — Confirm no existing work event subscription code
- run: ['python3', '-c', "import sdk, inspect; print(inspect.getsource(sdk.connection.DaemonUnavailableFailure)); print(inspect.getsource(sdk.connection.ConnectionFailure)); import sdk.client as c; print([n for n in dir(c) if 'Failure' in n or 'Error' in n])"] — Check SDK failure class hierarchy
- run: ["python3", "-c", "import sdk.client as c, inspect; src=inspect.getsource(c); i=src.find('def _stream'); print(src[i:i+6500])"] — Read SDK _stream and _invoke behavior
- search_files: state_lock|paint_lock|queue_lock @ forgel_code interactive.py — Check lock types in session
- read_file: forgel_code/interactive.py — Read lock initialization
- search_files: def read_keys|select\.select|timeout @ forgel_code interactive.py — Check run loop key read timeout
- read_file: forgel_code/interactive.py — Read key reading and paint helpers
- search_files: READ_TIMEOUT|LEAVING_GRACE @ forgel_code *.py — Check read timeout
- read_file: forgel_code/interactive.py — Read read_keys and dispatch handling
- read_file: tests/fake_daemon.py — Read close_session helper
- read_file: tests/fake_daemon.py — Read start_daemon helper
- search_files: def task_entries|def task_state|def task_name|TASK_WORKING_STATES|TASK_DONE_STATES|TASK_QUEUED_STATES|def project_key|def project_names @ forgel_code *.py — Locate task entry and project helpers
- read_file: forgel_code/interactive.py — Read task constants and state helpers
- read_file: forgel_code/interactive.py — Read task helpers
- read_file: forgel_code/interactive.py — Read observe_tasks, observe_stage and report_activity
- read_file: tests/test_idle_session.py — Read idle session tests for state reads
- read_file: tests/test_work_as_it_moves.py — Read remaining moving tests around assertions
- read_file: forgel_code/project.py — Read project helpers
- read_file: forgel_code/commands.py — Read listing entries helper
- read_file: tests/test_live_activity.py — Read activity test setup defaults
- read_file: tests/test_idle_session.py — Read idle session test setup and fixture
- read_file: tests/fake_daemon.py — Read conversation, idle, activity, indicator handlers
- read_file: tests/fake_daemon.py — Read indicator/live order handlers
- read_file: forgel_code/interactive.py — Read project switch handling
- search_files: def close_session|stop_work|stopped = True @ forgel_code *.py — Find session stop paths
- search_files: end_answer_input|answer_input|runner\.answer|waiting_for_answer @ forgel_code *.py — Inspect answer input delivery paths
- read_file: forgel_code/interactive.py — Read question answering and delivery logic
- read_file: forgel_code/interactive.py — Read answer delivery and submit/queue behavior
- search_files: awaiting_input|answer_input|end_answer_input|runner\.answer @ forgel_code *.py — Find answer input routing in session
- search_files: end_answer_input|stdin_eof|answer_input|AnswerInputRequest|need_input|need_stdin|input accepted|awaiting_input @ tests *.py — Find tests covering answer input and end of input
- search_files: Runner\(|answer\(|end_answer|AnswerInputRequest @ . *.py — Find all answer input handling and tests
- read_file: tests/test_questions.py — Read answer input delivery rule tests
- read_file: tests/fake_daemon.py — Read stream say fixture need_input behavior
- read_file: tests/fake_daemon.py — Read stream script answer fixture and questions kept
- read_file: tests/test_questions.py — Read question stream tests for answer input
- read_file: tests/test_questions.py — Read question test fixtures and scripts
- read_file: tests/test_proposal.py — Read proposal test fixture and answer flow
- read_file: forgel_code/interactive.py — Read question reporting and runner ownership
- search_files: def runner_waits|def question_owner|waiting_for_answer|settle\( @ forgel_code interactive.py — Locate runner waiting and settle methods
- read_file: forgel_code/interactive.py — Read runner_waits and question_owner
- read_file: forgel_code/interactive.py — Read settle result handling
- search_files: SHARED|MULTIPLE|await_answer @ tests test_questions.py — Inspect multi-question tests script
- read_file: tests/test_questions.py — Read question fixtures
- read_file: tests/test_live_work.py — Read settled outcome and terminal tests
- read_file: tests/test_in_flight_indicator.py — Read indicator test setup and live action test
- search_files: \.run\(\)|threading\.Thread\(.*run|target=.*run @ tests *.py — Find tests running InteractiveSession.run
- search_files: submit\( @ tests *.py — Find tests submitting requests directly
- read_file: tests/test_project.py — Read project session run tests
- read_file: tests/test_work_as_it_moves.py — Read moving session run tests
- read_file: tests/fake_daemon.py — Read place handler behavior
- read_file: tests/test_project.py — Read project tests using run_session
- read_file: tests/fake_daemon.py — Read activity/indicator handlers details
- read_file: tests/fake_daemon.py — Read task list/startup handlers and event derivation concerns
- write_file: forgel_code/work_feed.py — Add the live work-event feed reader over the SDK
- edit_file: forgel_code/daemon.py — Add threading lock for connection setup
- edit_file: forgel_code/daemon.py — Guard the shared connection from concurrent stream and feed setup
- edit_file: forgel_code/daemon.py — Make daemon connection setup safe across the answer stream and work feed
- edit_file: forgel_code/daemon.py — Expose the work-event subscription through the daemon channel
- read_file: forgel_code/interactive.py — Read imports of interactive.py
- edit_file: forgel_code/interactive.py — Import the live work-event feed reader
- edit_file: forgel_code/interactive.py — Keep the work-feed subscription state on the session
- edit_file: forgel_code/interactive.py — Add helpers that read the work state a snapshot or event carries
- edit_file: forgel_code/interactive.py — Apply the live work-event feed to the working-state section
- edit_file: forgel_code/interactive.py — Subscribe to live work events when a request starts
- edit_file: forgel_code/interactive.py — Apply the live work-event feed while the answer runs
- edit_file: forgel_code/interactive.py — Release the work-event feed when the session ends
- edit_file: forgel_code/interactive.py — Open the live work-event subscription for an open session
- edit_file: forgel_code/interactive.py — Apply live work events while the owner sits at the prompt
- edit_file: forgel_code/interactive.py — Restart the work-event feed for the newly selected project
- edit_file: forgel_code/interactive.py — Restart the work-event feed for the unfiltered scope
- search_files: "tasks"|tasks=|\"status\" @ tests test_project.py — Check project test state usage for tasks
- read_file: tests/test_project.py — Read project test state fixture
- edit_file: tests/fake_daemon.py — Parse the work-event subscription scope from the request
- edit_file: tests/fake_daemon.py — Support deriving event state from existing fixture handlers
- edit_file: tests/fake_daemon.py — Track event subscription connections for restoration tests
- edit_file: tests/fake_daemon.py — Track live work-event connections on the stand-in daemon
- edit_file: tests/fake_daemon.py — Serve the daemon's documented work-event subscription endpoint
- edit_file: tests/fake_daemon.py — Stream snapshots and change events from the stand-in daemon
- run: ['python3', '-m', 'unittest', 'tests.test_live_work.RunningWorkTest', '-v'] — Verify live work display through the new work-event feed
- run: ['python3', '-m', 'unittest', 'tests.test_work_section.OpeningScreenTest'] — Check existing working-state section tests still pass
- run: ['python3', '-c', "import json, os, tempfile, threading, time, sys\nfrom pathlib import Path\nsys.path.insert(0,'.')\nfrom tests.fake_daemon import start_daemon\nimport unittest\nclass T(unittest.TestCase):\n    def runTest(self): pass\nt=T()\ntmp=tempfile.TemporaryDirectory(); home=Path(tmp.name); state_file=home/'state.json'\nd=start_daemon(t, home/'eng', env={'LIVE_STUB_STATE':str(state_file),'LIVE_STUB_PROJECT':'acme'})\nos.environ['FORGEL_HOME']=str(d.home)\nimport sdk\nstate_file.write_text(json.dumps({'tasks':[{'id':'t-1','state':'running','title':'one'}],'stage':''}))\nc=sdk.connect(); s=c.work_events(project='acme')\nitems=[]\ndef rd():\n    try:\n        for it in s:\n            print('ITEM', type(it).__name__, it.to_dict() if hasattr(it,'to_dict') else it)\n            items.append(it)\n    except Exception as e:\n        print('ERR', type(e), e)\nth=threading.Thread(target=rd,daemon=True); th.start(); time.sleep(0.3)\nstate_file.write_text(json.dumps({'tasks':[{'id':'t-1','state':'done','title':'one'}],'stage':'audit'}))\ntime.sleep(0.5)\ns.stop(); th.join(1); d.close(); tmp.cleanup()"] — Verify the stand-in work-event stream directly
- edit_file: tests/fake_daemon.py — Temporarily trace frames sent by the stand-in event feed
- run: ['python3', '-m', 'unittest', 'tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives', '-v'] — Capture the event frames for a failing live-work test
- edit_file: tests/fake_daemon.py — Remove the temporary tracing from the stand-in event feed
- edit_file: forgel_code/interactive.py — Draw the section after the feed already recorded its new rows
- edit_file: forgel_code/interactive.py — Redraw the working-state section after applying feed updates
- edit_file: tests/fake_daemon.py — Remove the temporary tracing from the stand-in event feed
- edit_file: forgel_code/interactive.py — Redraw the working-state section after applying feed updates
- run: ['python3', '-m', 'unittest', 'tests.test_live_work.RunningWorkTest', '-v'] — Rerun live work tests after fixing the section redraw
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity', 'tests.test_live_order'] — Verify live activity and ordering tests still pass
- edit_file: forgel_code/stream.py — Track whether the end of answer input was stated for a request
- edit_file: forgel_code/stream.py — State the end of answer input when a request is interrupted
- edit_file: forgel_code/stream.py — State no more input follows once the answered request has ended
- edit_file: forgel_code/stream.py — State the end of answer input when a finished request awaits no decision
- edit_file: forgel_code/interactive.py — State the end of input after the last waiting decision is delivered
- edit_file: forgel_code/interactive.py — State the end of input after an answered question no longer holds its request
- edit_file: forgel_code/interactive.py — Keep a request alive while a proposal or question it asked still waits
- edit_file: tests/fake_daemon.py — Record the end-of-input statements the client sends to the daemon
- edit_file: tests/fake_daemon.py — Record the end-of-input marker on the stand-in daemon
- read_file: tests/test_questions.py — Read three-question scripts
- edit_file: tests/fake_daemon.py — Record the end-of-input statement even after the request finished
- edit_file: tests/fake_daemon.py — Remove the duplicate end-of-input record
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_proposal', 'tests.test_session_stream', 'tests.test_actions'] — Verify question, proposal, streaming and action tests after feed and input changes
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_work_section', 'tests.test_in_flight_indicator'] — Verify work area, section and indicator tests with the feed active
- run: ['python3', '-m', 'unittest', 'tests.test_idle_session'] — Verify idle session tests with the live work-event feed
- read_file: tests/test_work_as_it_moves.py — Read real terminal no-project test fixture
- search_files: def project_label @ forgel_code *.py — Read project_label formatting
- edit_file: forgel_code/interactive.py — Keep a project's readable name when an event does not name it
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest', '-v'] — Rerun the real-terminal no-project tests after retaining the project name
- read_file: tests/test_work_as_it_moves.py — Read the failing unfiltered listing test
- read_file: tests/test_work_as_it_moves.py — Read real terminal test helpers
- edit_file: forgel_code/interactive.py — Let a feed change refresh the daemon's own report without waiting for the interval
- edit_file: forgel_code/interactive.py — Never block the input loop on feed state while a request holds the session lock
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest', '-v'] — Verify the listing stays current with live feed changes
- search_files: version_mismatch|incompatible|api_version|unavailable|refused @ tests test_*.py — Find existing coverage of version mismatch, refusal and unavailable daemon
- read_file: tests/test_session_stream.py — Read stream failure and retry tests
- search_files: VersionMismatchError|incompatibility_text|api_version.*99|unsupported_api|protocol version @ tests *.py — Find protocol version mismatch tests
- read_file: tests/test_stub_contract.py — Read stub contract tests for daemon interface failures
- run: ['python3', '-c', "import sdk.connection as c, inspect; src=inspect.getsource(c); i=src.find('def _establish_local'); print(src[i:i+7000])"] — Read the SDK local connection handshake and version check
- run: ['python3', '-c', 'import sdk.connection as c, inspect; print(inspect.getsource(c._daemon_handshake))'] — Check handshake version validation
- edit_file: tests/fake_daemon.py — Let the stand-in daemon report a configurable protocol version
- edit_file: tests/fake_daemon.py — Carry the configured protocol version on every operation frame
- edit_file: tests/fake_daemon.py — Expose the configured protocol version and recorded subscriptions for tests
- edit_file: tests/fake_daemon.py — Record each work-event subscription and its project scope
- search_files: API_VERSION @ tests fake_daemon.py — Find remaining fixed protocol version references in the stand-in daemon
- read_file: tests/fake_daemon.py — Read event frame construction lines
- read_file: tests/fake_daemon.py — Read handshake and input response lines
- edit_file: tests/fake_daemon.py — Report the configured protocol version on snapshot frames
- edit_file: tests/fake_daemon.py — Report the configured protocol version on new-project snapshots
- edit_file: tests/fake_daemon.py — Report the configured protocol version on work events
- edit_file: tests/fake_daemon.py — Report the configured protocol version on stage events
- edit_file: tests/fake_daemon.py — Report the configured protocol version in the handshake
- edit_file: tests/fake_daemon.py — Use the configured protocol version on operation replies
- edit_file: tests/fake_daemon.py — Report the configured protocol version on unknown-path replies
- edit_file: tests/fake_daemon.py — Report the configured protocol version on input failures
- edit_file: tests/fake_daemon.py — Report the configured protocol version on malformed input
- edit_file: tests/fake_daemon.py — Report the configured protocol version on accepted input
- search_files: API_VERSION @ tests fake_daemon.py — Confirm only defaults reference the fixed protocol version
- write_file: tests/test_work_feed.py — Add unit coverage for the live work-event feed, input end, lifecycle and protocol failures
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed', '-v'] — Run the new work-feed and protocol tests
- edit_file: tests/test_work_feed.py — Test a continuing event against the fresh snapshot's state
- edit_file: tests/test_work_feed.py — Check the daemon's incompatibility report in its own wording
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed', '-v'] — Rerun the new work-feed tests
- edit_file: tests/test_work_feed.py — Compare the report case-insensitively
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed'] — Verify the new tests pass
- edit_file: tests/test_work_feed.py — Match the daemon's incompatibility wording exactly
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed'] — Verify all new work-feed tests pass
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_live_work', 'tests.test_work_section', 'tests.test_in_flight_indicator'] — Verify work-area, live-work, section and indicator suites
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_minimum_engine', 'tests.test_engine_confirmation', 'tests.test_no_daemon', 'tests.test_stub_contract'] — Verify project, engine confirmation and daemon lifecycle suites
- run: ["python3", "-m", "unittest", "tests.test_interactive", "tests.test_conversation", "tests.test_idle_session", "tests.test_enter_send", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_task_list_view"] — Run interactive, conversation and startup suites for regressions
- run: ["python3", "-m", "unittest", "tests.test_live_activity", "tests.test_live_order", "tests.test_questions", "tests.test_proposal", "tests.test_actions", "tests.test_session_stream"] — Rerun live, question, proposal, action and stream suites
- run: ['python3', '-m', 'unittest', 'tests.test_interactive', 'tests.test_conversation', 'tests.test_idle_session', 'tests.test_enter_send', 'tests.test_prompt_echo', 'tests.test_startup_history', 'tests.test_task_list_view'] — Run interactive, conversation and startup suites for regressions
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity', 'tests.test_live_order', 'tests.test_questions', 'tests.test_proposal', 'tests.test_actions', 'tests.test_session_stream'] — Rerun live, question, proposal, action and stream suites after final changes
- search_files: end_requests\( @ . *.py — Confirm end_requests is only used when ending a session
- read_file: tests/test_slash.py — Check explicit end_requests use in slash tests
- read_file: tests/test_task_list_view.py — Check explicit end_requests use in task list tests
- read_file: pyproject.toml — Check packaging includes new module automatically
- read_file: _build_backend.py — Check module list in build backend
- edit_file: forgel_code/interactive.py — Read the active work a snapshot carries beside its task list
- edit_file: forgel_code/interactive.py — Keep a project's name and active work across snapshots
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed', 'tests.test_packaging', 'tests.test_packaging_types', 'tests.test_retained_text'] — Verify feed tests, packaging and retained-text behavior
- run: ["python3", "-m", "unittest", "tests.test_paste", "tests.test_localization", "tests.test_redact", "tests.test_redact_descriptor"] — Verify paste, localization and redaction suites with the feed active
- run: ['python3', '-m', 'unittest', 'tests.test_paste', 'tests.test_localization', 'tests.test_redact'] — Run paste, localization and redaction suites
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Verify installed-session release audit tests with the live work-event feed
- run: ["python3", "-m", "unittest", "tests.test_cli", "tests.test_cli_extra", "tests.test_display", "tests.test_minimum_engine"] — Verify CLI, display and minimum-engine suites
- run: ['python3', '-m', 'unittest', 'tests.test_cli'] — Verify CLI suite
- read_file: tests/test_cli.py — Read the client import allowlist test
- edit_file: forgel_code/work_feed.py — Use only the standard modules the client already imports
- edit_file: forgel_code/work_feed.py — Keep delivered feed items in a guarded list
- edit_file: forgel_code/work_feed.py — Queue delivered feed items without adding a new module import
- run: ['python3', '-m', 'unittest', 'tests.test_cli', 'tests.test_work_feed'] — Verify CLI import rule and feed tests after using the guarded list
- search_files: start_daemon|DaemonServer|response_handler|handler= @ tests test_release_audit_installed.py — Check how installed session tests drive the stand-in daemon
- run: ["python3", "-m", "unittest", "tests.test_cli_extra", "tests.test_display", "tests.test_redact_french_joined", "tests.test_redact_french_spanish", "tests.test_redact_quoted_bare"] — Run remaining quick CLI, display and redaction suites
- read_file: tests/test_release_audit_installed.py — Read installed capability-unavailable test handler
- read_file: tests/test_release_audit_installed.py — Read installed session test setup
- search_files: EVENTFRAME|TODO|FIXME|print\( @ forgel_code *.py — Check for leftover debug code in product sources
- search_files: EVENTFRAME|Temp|debug @ tests fake_daemon.py — Check for leftover debug code in the stand-in daemon
- run: ['python3', '-m', 'unittest', 'tests.test_cli_extra', 'tests.test_display'] — Run CLI extra and display suites
- edit_file: tests/fake_daemon.py — Emit work events carrying the documented task attribution
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed', 'tests.test_live_work.RunningWorkTest', 'tests.test_live_activity'] — Verify task-attributed work events with the feed tests and live suites
