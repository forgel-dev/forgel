<!-- forgel:cancelled -->

> **Cancelled.** This task was cancelled. The runtime does not accept this requirements document for work.

# Task Spec: Forgel Code rewritten on the SDK

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code rewritten on the SDK |
| Project | — |
| Task | `20261220155441_forgel-code-rewritten-on-the-sdk` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T15:57:59+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code reached the engine by working the engine's command line and interpreting its text output, so every client capability was coupled to a command surface that a published daemon interface now replaces. Nothing on the real user surface has yet proven that the delivered interactive terminal client performs every operation through that documented interface and keeps its whole behaviour. This change must therefore declare and hold, on the engine side of the product, the real-terminal verification of the delivered client against a real locally running daemon, and it must fail the moment any part of that behaviour regresses.

**Outcome:** The engine side of the product declares a real-terminal end-to-end gate that drives the real interactive client against a real locally running daemon through the daemon's documented interface. Every client operation the terminal performs is served by that daemon, no observation shows the client invoking the engine's command line or interpreting its text output, all previously delivered terminal behaviour still holds — sending messages, streamed replies and live progress, single-select, multi-select and free-text answers to agent questions, interruption, both project modes, task and release views, and the whole terminal rendering — every scenario has a deterministic verifiable outcome with state fully reset between scenarios, and the run goes red on any regression.

## Product Intent

Forgel exposes one documented daemon interface as the single surface every client builds on. The interactive terminal client stops depending on the engine's command line and its textual output and speaks that versioned interface with live streaming, agent questions and interruption, keeping its current behaviour and staying a thin client on its own side of the product; the daemon's own life cycle stays a direct engine operation. Verification of the real user experience in a real terminal against a real daemon remains mandatory, deterministic and regression-failing.

## User Experience

The owner starts the installed Forgel Code in a real terminal while a daemon is running and notices no difference from today: messages are sent, replies stream in and live progress of the running work appears without asking, agent questions are answered by picking an option, by picking several options, or by typing free text, a running request can be interrupted and the session continues, a project can be selected explicitly or the session can run with no project at all, and the structured task list, the detailed view of a selected task and the release state are shown as before. The declared real-terminal gate re-runs these exact behaviours against a real daemon and turns red the moment any one of them stops working.

## Roadmap

—

## Goals

- Prove on the engine side of the product that the delivered interactive terminal client performs every client operation through the documented daemon interface and never through the engine's command line and its text output.
- Prove in a real terminal, against a real locally running daemon, that all previously delivered user-facing client behaviour is unchanged.
- Make the real-terminal gate deterministic per scenario, fully reset between scenarios with a proportionate reset cost, declared with individually selectable named scenarios, and red on regression.

## Non-Goals

- Changing the documented daemon interface, its versioning or its published form.
- Moving the daemon's own life-cycle operations away from direct engine operations.
- Delivering or changing the client software layer over the daemon interface or the standalone messaging bot, which belong to other releases.
- Adding new client features or redesigning the screen layout, colours, keyboard behaviour, startup history limit or command suggestions beyond keeping the delivered behaviour working.
- Adding new engine behaviour so that the verification passes; a capability the client needs that the interface does not express reopens the work that owns it.
- Automated checks that read documentation text.
- Performing versioning, publication or release steps as part of this change.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-114 / D-125: Forgel Code is rewritten on the software layer over the daemon interface instead of calling the command line and parsing output, keeping its current behaviour, and stays on its own side of the product. | Owner request, refactor item 4; user decision log |
| — | D-118 / D-127: the machine-readable parameterised commands are no longer the client's entry point; client operations go through the daemon interface, while the command line keeps the daemon's life-cycle operations. | Owner request, items 2 and 4; user decision log |
| — | D-112: the daemon's own life cycle (start, stop, status) stays a direct engine operation; all client operations work through the daemon interface. | Owner request, item 2; user decision log |
| — | D-119 / D-128: Forgel Code lives in its own public part of the organisation as a thin client that imports nothing from the engine. | Earlier owner messages on separating the client into a second public repository; user decision log |
| — | D-002: the client is a thin UI over the engine; model access, sandbox, independent QA, review and release approval stay in the engine. | Owner agreement on the split; user decision log |
| — | D-008, D-009, D-010, D-011: Forgel Code is a full interactive agent environment, not a one-stream console utility; non-linear input and output, keyboard handling, unlimited input length, highlighted formatting, visible actions, diffs and history. | Owner messages; user decision log |
| — | D-047 / D-052: exactly two project modes — an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, and no project, where every daemon message is shown unfiltered; inheritance of the engine's project is removed. | Owner messages and the recorded choice; user decision log |
| — | D-044, D-045, D-046: a universal agent question mechanism with options plus free text, a list of several questions rendered like a leading interactive environment, and a separate multi-select variant with a checkbox interface and a free-text form. | Owner message, item 3; user decision log |
| — | D-066, D-068, D-069, D-070: live visible progress of release and task work, limited startup history, a structured colour-coded task list with detail only for a selected task, and a persistent live indicator of the current action. | Owner messages; user decision log |
| — | D-073 / D-083: pressing Enter sends the typed message; the failure after the task-list command, where an empty list stayed on screen and intercepted input, was a defect to fix. | Owner messages; user decision log |
| — | D-043, D-049, D-067: pasted text with a line break only fills the input and never sends, command entry offers an arrow-navigable suggestion list accepted with Enter while hand typing also works, and resize leaves no frame artefacts. | Owner messages; user decision log |
| — | D-019, D-020, D-051, D-071: verification is a full end-to-end run in a real terminal covering the main usage scenarios and must fail on regression; verification on stubs or simulated input does not count. | Owner messages; user decision log |
| — | D-122: binding end-to-end rules — every scenario has a deterministic verifiable outcome (change the criterion or remove the scenario with recorded justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner message; user decision log and project instructions |
| — | D-123: automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | Owner messages; user decision log |
| — | D-129, D-130, D-131: any test at any stage runs through one shared entry point emitting structured real-time progress events, with an adapter per test environment and no presets. | Owner replan requests; user decision log |
| — | D-120: user messages and all forwardable commands are processed inside the daemon's single main loop; the command interface only forwards the call, and a user message preempts background work after one completed step for any agent. | Earlier owner message; user decision log |

## Functional Requirements

- **FR-1**: The delivered interactive terminal client performs every client operation through the daemon's documented interface — connecting to the daemon for messages, questions, interruption, project handling and state views — and no longer invokes the engine's command line or interprets its text output; the real-terminal run against a real locally running daemon observes that daemon serving each operation the terminal requests.
- **FR-2**: Sending a free-text message, receiving the reply in streamed form while it is still produced, and seeing live progress of the running work without asking all behave as before in a real terminal against a real locally running daemon.
- **FR-3**: Agent questions are answered from the terminal as before against the same running daemon: a question offering options is answered by choosing one, an answer may be typed as free text, a question that allows several answers at once is answered with several selections and optional free text, and a list of several questions is answered in sequence.
- **FR-4**: Interrupting a request that is in flight works from the terminal and the session continues afterwards; a project selected explicitly behaves as before, and a session with no project selected behaves as before, including the project-attributed scope of what the client shows.
- **FR-5**: The structured task list of the current release with the active task marked, the detailed structured view of a selected task, and the release state are shown as before in the real terminal.
- **FR-6**: The terminal rendering behaviour of the client is unchanged in the same real-terminal run: identity at start with the logo and both version displays, visually distinct regions with a bordered input window, limited startup history, the compact work-state section instead of the full completed-task history, a clean redraw after a window resize with no frame artefacts, highlighted formatting in replies and diffs, selection and copy of terminal text, scrolling, long multi-line input, pasted text with a line break that only fills the input, command suggestions navigable by arrows and accepted with Enter, and Enter sending the typed message including after a task-list command.
- **FR-7**: The same daemon serves the client's questions, interruption and project attribution; a client operation never starts a second daemon and never bypasses the running one, and the daemon's own life-cycle operations remain direct engine operations.
- **FR-8**: Every scenario of the real-terminal run has an outcome that is deterministic and can be verified reliably; where an outcome cannot be verified reliably the criterion is changed to one that can, and only when neither is possible is the scenario removed from the declared set together with a recorded justification, so nothing is dropped silently.
- **FR-9**: State is fully reset between scenarios, or between related groups of scenarios, so that the order in which the scenarios run cannot affect any outcome, and the cost of that reset stays proportionate to the goal it serves.
- **FR-10**: The declared real-terminal run goes red whenever any behaviour above regresses, including when the client stops reaching the daemon through the documented interface, and an absent expected observation is red rather than green or silently skipped.
- **FR-11**: The real-terminal run is declared as a program gate on the engine side of the product, and its named scenarios can be selected individually so that a later change runs only the scenarios it affects.
- **FR-12**: The real user experience is exercised through the product's own terminal interface against a real locally running daemon with its real storage; the only component answered by a deterministic stand-in is the external model service, and user behaviour is never substituted by a fake screen, a recorded transcript or a bypass of the terminal.
- **FR-13**: No automated check reads documentation text; the correctness of any documentation this work touches is established by review of the text.

## User Stories

- As the owner, I want Forgel Code to reach the daemon only through the documented interface so that the client never breaks because an engine command's text changed.
- As the owner, I want every behaviour I already use in the terminal — messages, streamed replies, live progress, questions with options and free text, interruption, project modes, task and release views — to work the same after the move to the documented interface, so that I notice no regression.
- As the owner, I want a real-terminal end-to-end gate that fails immediately when any of this regresses, so that a broken terminal experience cannot be released again.

## Acceptance Criteria

- **AC-1**: Running the declared real-terminal gate against a real locally running daemon, every client operation the terminal performs is served by that daemon, and no observation shows the client invoking the engine's command line or interpreting its text output.
- **AC-2**: The declared real-terminal run finishes green, and each observed terminal state matches the expected outcome for sending a free-text message, for replies arriving in streamed form while they are produced, and for live progress of the running work appearing without the owner asking.
- **AC-3**: In the same run an agent question with options is answered by choosing one, an answer is typed as free text, a question allowing several answers is answered with several selections and optional free text, and several questions presented as a list are answered in sequence, with each answer reaching the running daemon.
- **AC-4**: In the same run an in-flight request is interrupted from the terminal and the session continues afterwards, and both an explicitly selected project and a session with no project selected display and attribute work as before.
- **AC-5**: In the same run the structured task list of the current release, the detailed view of a selected task and the release state are displayed as before.
- **AC-6**: In the same run the terminal rendering criteria hold: identity at start with the logo and both version displays, distinct regions with a bordered input window, limited startup history, the compact work-state section, a clean redraw after resize with no artefacts, highlighted formatting in replies and diffs, selection and copy, scrolling, multi-line input, paste with a line break that does not send the message, arrow-navigable command suggestions, and Enter sending the typed message including after a task-list command.
- **AC-7**: The declared run is red when any listed behaviour is broken, and its outcome is red rather than green or silently skipped when an expected terminal observation is absent.
- **AC-8**: Every scenario starts from freshly reset state, and running the declared scenarios in a different order yields the same outcome for each; the accumulated cost of the reset stays proportionate to the goal it serves.
- **AC-9**: Every declared scenario has a deterministic, reliably verifiable outcome, any scenario removed from the declared set is recorded with its justification, and no existing behaviour check is deleted or weakened to make the real-terminal run pass.
- **AC-10**: The named scenarios of the real-terminal run can be selected individually, and a chosen subset reports only those scenarios.
- **AC-11**: No acceptance step reads documentation text; the documentation associated with this work is accepted or returned by review of its text.

## Work Packages

### 1. Client operations served through the documented interface with live work visibility
- The delivered interactive terminal client performs every client operation through the daemon's documented interface — connecting to the daemon for messages, questions, interruption, project handling and state views — and no longer invokes the engine's command line or interprets its text output; the real-terminal run against a real locally running daemon observes that daemon serving each operation the terminal requests.
- Sending a free-text message, receiving the reply in streamed form while it is still produced, and seeing live progress of the running work without asking all behave as before in a real terminal against a real locally running daemon.
- The same daemon serves the client's questions, interruption and project attribution; a client operation never starts a second daemon and never bypasses the running one, and the daemon's own life-cycle operations remain direct engine operations.
- Running the declared real-terminal gate against a real locally running daemon, every client operation the terminal performs is served by that daemon, and no observation shows the client invoking the engine's command line or interpreting its text output.
- The declared real-terminal run finishes green, and each observed terminal state matches the expected outcome for sending a free-text message, for replies arriving in streamed form while they are produced, and for live progress of the running work appearing without the owner asking.

### 2. Questions, interruption, project modes and state views at the terminal
- Agent questions are answered from the terminal as before against the same running daemon: a question offering options is answered by choosing one, an answer may be typed as free text, a question that allows several answers at once is answered with several selections and optional free text, and a list of several questions is answered in sequence.
- Interrupting a request that is in flight works from the terminal and the session continues afterwards; a project selected explicitly behaves as before, and a session with no project selected behaves as before, including the project-attributed scope of what the client shows.
- The structured task list of the current release with the active task marked, the detailed structured view of a selected task, and the release state are shown as before in the real terminal.
- In the same run an agent question with options is answered by choosing one, an answer is typed as free text, a question allowing several answers is answered with several selections and optional free text, and several questions presented as a list are answered in sequence, with each answer reaching the running daemon.
- In the same run an in-flight request is interrupted from the terminal and the session continues afterwards, and both an explicitly selected project and a session with no project selected display and attribute work as before.
- In the same run the structured task list of the current release, the detailed view of a selected task and the release state are displayed as before.

### 3. Terminal rendering and interaction behaviour exercised on the real surface
- The terminal rendering behaviour of the client is unchanged in the same real-terminal run: identity at start with the logo and both version displays, visually distinct regions with a bordered input window, limited startup history, the compact work-state section instead of the full completed-task history, a clean redraw after a window resize with no frame artefacts, highlighted formatting in replies and diffs, selection and copy of terminal text, scrolling, long multi-line input, pasted text with a line break that only fills the input, command suggestions navigable by arrows and accepted with Enter, and Enter sending the typed message including after a task-list command.
- The real user experience is exercised through the product's own terminal interface against a real locally running daemon with its real storage; the only component answered by a deterministic stand-in is the external model service, and user behaviour is never substituted by a fake screen, a recorded transcript or a bypass of the terminal.
- In the same run the terminal rendering criteria hold: identity at start with the logo and both version displays, distinct regions with a bordered input window, limited startup history, the compact work-state section, a clean redraw after resize with no artefacts, highlighted formatting in replies and diffs, selection and copy, scrolling, multi-line input, paste with a line break that does not send the message, arrow-navigable command suggestions, and Enter sending the typed message including after a task-list command.

### 4. Deterministic, isolated and regression-failing scenarios
- Every scenario of the real-terminal run has an outcome that is deterministic and can be verified reliably; where an outcome cannot be verified reliably the criterion is changed to one that can, and only when neither is possible is the scenario removed from the declared set together with a recorded justification, so nothing is dropped silently.
- State is fully reset between scenarios, or between related groups of scenarios, so that the order in which the scenarios run cannot affect any outcome, and the cost of that reset stays proportionate to the goal it serves.
- The declared real-terminal run goes red whenever any behaviour above regresses, including when the client stops reaching the daemon through the documented interface, and an absent expected observation is red rather than green or silently skipped.
- The declared run is red when any listed behaviour is broken, and its outcome is red rather than green or silently skipped when an expected terminal observation is absent.
- Every scenario starts from freshly reset state, and running the declared scenarios in a different order yields the same outcome for each; the accumulated cost of the reset stays proportionate to the goal it serves.
- Every declared scenario has a deterministic, reliably verifiable outcome, any scenario removed from the declared set is recorded with its justification, and no existing behaviour check is deleted or weakened to make the real-terminal run pass.

### 5. Selectable declared gate and human-reviewed documentation
- The real-terminal run is declared as a program gate on the engine side of the product, and its named scenarios can be selected individually so that a later change runs only the scenarios it affects.
- No automated check reads documentation text; the correctness of any documentation this work touches is established by review of the text.
- The named scenarios of the real-terminal run can be selected individually, and a chosen subset reports only those scenarios.
- No acceptance step reads documentation text; the documentation associated with this work is accepted or returned by review of its text.

## End-to-end Scope

—

## Scope Boundaries

- The real-terminal end-to-end verification of the delivered interactive terminal client against a real locally running daemon through the daemon's documented interface, declared and held on the engine side of the product.
- Every client operation exercised on that surface: sending a message, streamed replies and live progress, answering agent questions with one option, several options at once and free text, a list of several questions, interrupting an in-flight request, selecting a project explicitly, running with no project, and viewing task and release state.
- The full terminal rendering behaviour of the client as exercised in the same real-terminal run.
- Deterministic, reliably verifiable outcomes for every declared scenario, full state reset between scenarios or related groups with a proportionate reset cost, individual selectability of the named scenarios, and a red outcome on any regression.
- Changing the documented daemon interface, its versioning or its published form.
- Moving the daemon's own life-cycle operations away from direct engine operations.
- Delivering or changing the client software layer over the daemon interface or the standalone messaging bot, which belong to other releases.
- Adding new client features or redesigning the screen layout, colours, keyboard behaviour, startup history limit or command suggestions beyond keeping the delivered behaviour working.
- Adding new engine behaviour so that the verification passes; a capability the client needs that the interface does not express reopens the work that owns it.
- Automated checks that read documentation text.
- Performing versioning, publication or release steps as part of this change.

## Risks

- If the client's move to the documented interface has not actually landed on the client side, this real-terminal proof cannot go green, and the gap must be routed back to the work that owns it instead of being worked around here.
- A capability the client needs that the documented interface does not express would force a detour around the interface, which this verification forbids; such a gap reopens the interface work rather than being absorbed.
- Real-terminal interaction is frequently intermittent: keystroke timing, screen redraw and clipboard behaviour are common sources of non-determinism, and determinism must come from deterministic observation points rather than fixed waits.
- The no-project behaviour has been repeatedly unstable across recent terminal runs; leaving such a scenario intermittent would violate the deterministic-outcome rule, so it must become deterministic or be removed with a recorded justification.
- Version drift between client and engine surfaces as a clear incompatibility message rather than as a behaviour failure, which can mask the real defect behind a version statement.
- Resetting all state for every scenario can lengthen the run substantially if the reset is done expensively; the approach must change instead of the cost being accepted.
- If the client's use of the software layer over the daemon interface needs that layer to be fetched at run time, the offline gate fails for a reason unrelated to behaviour; the layer must be available without reaching the network during the run.
- Verifying only at unit level or against a stand-in daemon would repeat the earlier defect where real terminal handling was never exercised, so any weakening of the real-terminal path invalidates this work.

## Open Questions

- None.

## Assumptions

- The documented daemon interface and the daemon side that serves it are delivered by the earlier work of this release and are present on the engine side; this change's visible outcome is the real-terminal proof that the delivered client uses them.
- The delivered client already performs its operations through the software layer over the daemon interface; this work observes and proves that path rather than re-implementing the client on the engine side.
- The client is present as an integral part of the same product stack at run time and is not edited here, so the client and the engine are expected to agree on the interface version when the run executes.
- The external model service is the only genuinely external component, so it is answered deterministically in the run while the daemon, its storage and the real terminal session are the production ones.
- Starting each scenario from fresh engine state is an acceptable reset cost for this gate.
- The client's screen layout, keyboard handling, startup history limit and command suggestions are the delivered ones and are not redesigned here.

## Related Documents

- docs/daemon-api.md
- docs/program/decisions.md
- docs/program/state.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification for the task 'Forgel Code rewritten on the SDK' on the engine side of the product: real-terminal verification of the delivered client against a real locally running daemon.
- 1.1.0 — requirements and acceptance grouped into five cohesive work packages of at most four acceptance criteria each; implementation detail, commands, paths and identifiers removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; documentation correctness stated as review-only.
- 1.2.0 — every work package now carries an explicit title; wording further stripped of implementation references while behaviour and acceptance remain unchanged.
- 1.3.0 — remaining implementation reference removed from the language constraint, and the test-progress constraint restated as observable behaviour without naming a tool or entry point.
