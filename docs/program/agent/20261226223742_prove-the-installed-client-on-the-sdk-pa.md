# Agent Run: Prove the installed client on the SDK path in the real-terminal end-to-end run

- Task: `20261226223742_prove-the-installed-client-on-the-sdk-pa`
- Status: `done`
- Repository: `main`
- Steps: 205
- Finished: 2026-12-27T05:41:41+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Each scenario's client starts its local daemon through the engine's documented daemon --ensure life-cycle operation, with the engine version report allowed by the recorded owner answer.
- The run's own engine inspections read engine state directly or use an environment without the client call recorder, so they never appear as client invocations or start a daemon.
- The release-session client installer receives the real SDK repository through FORGEL_SDK_SOURCE so the installation runs offline instead of fetching the SDK from its default remote source.
- The two earlier removed no-project terminal scenarios stay out of the declared set and were not restored.

## Test Removals

- run_client_e2e: say reaches the engine through --text: replaced -> run_client_e2e: say reaches the daemon through the daemon API and returns its answer
- run_client_e2e: the engine receives --project on status: replaced -> run_client_e2e: the client used the engine executable only for the local daemon's life cycle and the engine's own version report
- run_client_e2e: say sends --text and --project: replaced -> run_client_e2e: the client used the engine executable only for the local daemon's life cycle and the engine's own version report

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 205
- Estimated input tokens (all calls): 58775792
- Provider input/output tokens: 78479100 / 212951
- Provider cache hit/miss tokens: 78060800 / 418300
- Estimated prompt at the end: 448265 tokens
- State: not needed

## Specification (`docs/program/specs/20261226223742_prove-the-installed-client-on-the-sdk-pa.md`)

# Task Spec: Prove the installed client on the SDK path in the real-terminal end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove the installed client on the SDK path in the real-terminal end-to-end run |
| Project | — |
| Task | `20261226223742_prove-the-installed-client-on-the-sdk-pa` |
| Plan | `20261226213635_forgel-code-in-its-existing-repository-c` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T22:37:42+00:00 |
| Source | Plan `20261226213635_forgel-code-in-its-existing-repository-c` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The declared end-to-end gates of this repository still prove Forgel Code through the engine's command line: the real-terminal run provisions only the client and lets it reach the engine as a command-line program, and the other declared gate that drives the client against the real engine asserts that command-line contract. Once the client performs every client operation through the project's client library over the daemon API, those gates no longer prove the delivered client, and nothing in this repository would notice a client that silently keeps using the engine command line, or a regression of the terminal behaviour on the new path.

**Outcome:** The declared end-to-end gates of this repository provision the installed Forgel Code client together with the project's real client library in their own isolated environment, drive the installed client on a real terminal against a real running daemon through the project's library over the daemon API, and keep proving every behaviour they proved before; the recorded engine invocations show that the client used the engine executable only for the local daemon's life cycle (starting a local daemon when none is running, stopping it and reporting its state) and for the engine's own version report; a run is red when a client operation falls back to the engine command line or when behaviour on the new path regresses; every scenario keeps a deterministic, freshly reset outcome; and the repository's description of these gates states the new path truthfully.

## Product Intent

Forgel Code is a thin terminal client over the Forgel daemon and must reach the daemon only through the documented daemon API by way of the project's client library, so that the engine's command line stays the engine's own interface and client and engine versions stay independent. The project's declared gates must prove that promise on the real product stack — the installed client on a real terminal against a real daemon — rather than on the superseded command-line contract, so the delivered client cannot quietly return to the old path.

## User Experience

For the owner the terminal experience is unchanged: the client draws its identity block with the text-art logo and both versions, its colour-distinct screen regions and bordered input window, its compact project-scoped work state, streams answers, asks its questions, accepts and sends back tasks, interrupts a running answer and offers slash commands with suggestions — while it now talks to a real daemon through the project's library with nothing to configure on the same machine. The owner's proof is a run that provisions the client together with the real library, opens a real terminal, and goes red when the client falls back to the engine command line or when any of those behaviours regresses.

## Roadmap

—

## Goals

- Prove the delivered, installed Forgel Code client on the new path in a real terminal against a real running daemon.
- Enforce in the recorded evidence that the client uses the engine executable only for the local daemon's life cycle and the engine's own version report.
- Keep every previously proven terminal and client behaviour proven on the new path, deterministically and from freshly reset state.
- Keep the declared gate that drives the client against the real engine proving the new path instead of the superseded engine command line.

## Non-Goals

- Changing the client repository or the library repository; both are consumed here as the project's real repositories and are delivered by other tasks of this release.
- Adding a remote-daemon terminal scenario to the real-terminal run and judging the protocol-version compatibility of a remote target.
- Changing the daemon's operation set, the daemon API or the engine's own behaviour.
- Adding any new client capability or any new product behaviour beyond proving on the new path what is already declared.
- Creating new repositories.
- Adding or restoring any automated check that reads a documentation file.
- Re-adding the two no-project real-terminal scenarios removed earlier for unreliable outcomes; that behaviour stays covered by unit tests.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Forgel Code is rewritten to use the project's library for the daemon API instead of calling the command line directly and parsing output, keeping its current behaviour: messages, reply streaming, questions and answers, interruption, project handling and all other client capabilities; it stays in its existing repository. | D-114 and D-125 (owner's refactor request, item 4) |
| — | The machine-readable parameterised CLI commands are no longer the client's entry point: client operations go through the daemon API and the library; the CLI keeps the daemon's life-cycle operations. | D-118 and D-127 (owner's refactor request, items 2 and 4) |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | D-112 and D-138 (owner's refactor request, item 2) |
| — | Engine binary stays for life-cycle and version only: the client may run the engine's direct life-cycle command for the local daemon (starting a local daemon when none is running, stopping it and reporting its state) and read the engine's version report for the startup block; every client operation goes through the library over the daemon API and nothing else uses the engine command line. | Planner question q-24b0d1eda298, owner's recorded answer 'Engine binary stays for life-cycle and version only' |
| — | Same-machine access works with nothing configured by the owner: loopback access with an automatically issued per-user local credential is the trusted local access. | Recorded owner answer q-136e7a969092, relied on by the plan notes for the same-machine access rule |
| — | Real-terminal end-to-end verification is mandatory, does not accept stand-in or simulated input as evidence, and must fail on a regression. | D-019, D-020, D-051, D-071 |
| — | End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122 and D-142 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 and D-143 |
| — | Forgel Code lives in its own public repository alongside the engine and is a thin client that imports nothing from the engine. | D-119 and D-128 |

## Functional Requirements

- **FR-1**: The declared real-terminal end-to-end run provisions, inside its own isolated environment, both the installed Forgel Code client from the client repository and the real client library of the project, built from the project's repositories with no network access and with no stand-in, copy or subset of either; the client it drives is the installed, versioned program; the run is red when the real client or the real library cannot be provisioned.
- **FR-2**: In that run every operation of the installed client is served by a real running daemon of this repository through the project's library over the daemon API; nothing stands in for the daemon or for the library, and only the answers of the external model service are supplied from outside the local stack.
- **FR-3**: The run's client reaches the daemon as a same-machine client with nothing configured for access — no address and no token supplied by the run; the run is red when the client needs a hand-set address or token for a same-machine run.
- **FR-4**: Every scenario of the real-terminal run begins with no daemon serving the run's home; the client's first operation starts exactly one local daemon through the engine's own direct life-cycle operation, that daemon serves the whole scenario, and a session started while a daemon already serves the run starts no second one; the run is red when the client cannot start its local daemon itself or when more than one daemon serves a scenario.
- **FR-5**: The run records and judges every invocation of the engine executable made on behalf of the client, per scenario; permitted are only the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and the engine's own version report; any other invocation made on behalf of the client, in particular a client operation carried out by running an engine command and reading its output, makes the scenario red; the run's own inspections of engine state are kept apart from the client's invocations, so they neither hide a fallback nor raise a false one.
- **FR-6**: In the same-machine real-terminal run the client's startup identity still shows the text-art logo, the installed client's own version and the engine's version taken from the engine's own version report; the protocol compatibility of a remote target is not judged by this run.
- **FR-7**: Every scenario the real-terminal run declares today keeps judging the same observable behaviour on the new path, on a real terminal, with no step weakened and no stand-in or simulated input substituted: the startup identity; the four screen regions drawn in distinct colours and the border around the input window; the compact project-scoped working-state area and its movement while the session stays open; a second project's own state; a project taken from the startup folder; no project inherited from the engine with every project's state shown unfiltered when no project is set; a project set by the owner's command; the task list; the bounded startup history; live progress, live activity and the persistent current-action indicator; a clean redraw on resize and a resize during an answer.
- **FR-8**: On the new path the run keeps judging: typing a message and a single Enter sending it; a further message sent after a task-list command whose result is empty; multi-line input; a genuine terminal paste waiting for Enter; in-place editing inside one line and inside a message of several lines; long wrapped lines navigated with Up and Down to their beginning and their end; slash commands entered through the suggestion list with arrows and Enter and typed by hand; ordinary arrows and Enter with no list open; free text reaching the model service even when it names a task identifier or reads like a former client action; an answer shown and a streamed answer; a continued conversation; the detailed activity view; markdown and code drawn as their constructs; a change drawn as a diff before it is decided and applied as shown; selection and copy over the identity block and across a section border; scrolling; an idle session; an answer longer than the window; an interruption with the session still usable; and a session-exit word ending the session locally without a request to the engine.
- **FR-9**: On the new path the run keeps judging: a single-select question answered by picking an option and by typing; a multi-select question; several pending questions shown as a list; a finished task accepted; and a finished task sent back with the stated reason readable afterwards in the engine's own record.
- **FR-10**: Every scenario of the real-terminal run and of the other declared gate that drives the client against the real engine starts from freshly reset engine, project and client state, gives the same outcome alone, repeatedly and in any order, and keeps the reset cost proportionate to the goal; a step that cannot be exercised and a missing capability the run needs are reported as failures and never skipped; one red step makes the run red; no scenario leaves the declared set without a recorded justification.
- **FR-11**: The declared end-to-end gate that drives the client against the real engine no longer asserts the client's use of the engine command line; it proves the client's operations against a real running daemon through the real library over the daemon API, keeping the same engine-executable boundary as the real-terminal run, and it is red when a client operation is carried out by running the engine command line or when the operations it proves no longer complete.
- **FR-12**: Every check of these runs states the expected observable outcome and the evidence it was judged on — what the terminal draws, what its selection and clipboard hold, what the engine's own record holds, and which engine invocations were recorded — and one red check makes the run red.
- **FR-13**: The repository's description of these declared gates states the new path — the installed client with the real library, the real running daemon over the daemon API, and the engine executable used only for the local daemon's life cycle and the engine's own version report — and no longer describes the client reaching the engine through its command line; that description is established as correct by review of the text, with no automated check reading documentation.

## User Stories

- As the owner, I want the real-terminal end-to-end run to provision the real client together with the project's real library and drive the installed client against a real running daemon, so that I can trust that the shipped client works on the new path.
- As the owner, I want the run to go red when a client operation quietly runs the engine command line again, so that the move to the library cannot regress unnoticed.
- As the owner, I want every declared scenario to keep proving the same terminal behaviour on the new path from freshly reset state, so that a red run names a real regression rather than an artefact of order or timing.
- As a maintainer, I want the repository's description of these gates to match what they prove, so that a reader is not told the client still talks to the engine through its command line.

## Acceptance Criteria

- **AC-1**: The declared real-terminal run is green with the installed client and the real library provisioned in its own isolated environment from the project's repositories, with nothing standing in for the library or the daemon; the run is red when the real library is absent or replaced by a stand-in. Judged by the run's own reported checks.
- **AC-2**: In the run's record of engine invocations made on behalf of the client, every invocation is a local daemon life-cycle operation (starting a daemon when none is running, stopping it, reporting its state) or the engine's own version report; the run is red when a client operation produces any other engine invocation. Judged by the run's own reported checks.
- **AC-3**: Each scenario begins with no daemon serving the run's home and the client's first operation starts exactly one local daemon that serves the scenario; the run is red when a second daemon starts or when the client cannot proceed without a daemon started outside it. Judged by the run's own reported checks.
- **AC-4**: The same-machine client reaches the daemon with nothing configured for access; the run is red when the client needs a hand-set address or token. Judged by the run's own reported checks.
- **AC-5**: The startup identity of the same-machine run shows the text-art logo, the installed client's version and the engine's version, both versions matching what each reports for itself. Judged by the run's own reported checks.
- **AC-6**: The terminal-interface scenarios — screen regions in distinct colours and the input border, the compact project-scoped work state and its movement, a second project's state, a folder-derived project, a command-set project, no project inherited with the unfiltered no-project view, the task list, the bounded startup history, live progress, live activity, the in-flight indicator, resize and resize cleanup — pass on the new path, judged on what the real terminal draws. Judged by the run's own reported checks.
- **AC-7**: The input scenarios — typing, Enter-send, sending again after an empty task list, ordinary arrows and Enter, slash suggestions and hand-typed commands, free text naming a task identifier or an exit word, multi-line input, paste waiting for Enter, in-place edits, long-line navigation — pass on the new path. Judged by the run's own reported checks.
- **AC-8**: The conversation scenarios — an answer shown, a streamed answer, a continued conversation, the detailed activity view, markdown and code, a diff before the decision and the decision applied as shown, selection and copy over the identity block and across a border, scrolling, an idle session, a long answer, interruption and continuation, session exit — pass on the new path. Judged by the run's own reported checks.
- **AC-9**: The question and decision scenarios — single-select answered by picking and by typing, multi-select, several pending questions as a list, task accept, task send back with the stated reason recorded by the engine — pass on the new path. Judged by the run's own reported checks.
- **AC-10**: The declared end-to-end gate that drives the client against the real engine is green on the new path, proving the client's operations against a real running daemon through the real library, and it is red when a client operation runs the engine command line or when the operations it proves no longer complete. Judged by that gate's own reported checks.
- **AC-11**: Every scenario of both declared runs yields the same outcome alone, repeatedly and in any order, from freshly reset state, with the reset cost proportionate to the goal; a step that cannot be exercised or a missing capability makes the run red and is never skipped; no scenario is removed from the declared set without a recorded justification. Judged by the runs' own reported checks.
- **AC-12**: Every check of these runs reports the expected outcome and the observed evidence it was judged on, and one red check makes the run red. Judged by the runs' own reported checks.
- **AC-13**: The repository's description of these declared gates states the new path and no longer describes the client reaching the engine through its command line; its correctness is judged by review of the text, and no automated check reads documentation.

## Work Packages

### 1. The installed client, provisioned with the project's real library, driven against a real daemon over the daemon API
- The declared real-terminal end-to-end run provisions, inside its own isolated environment, both the installed Forgel Code client from the client repository and the real client library of the project, built from the project's repositories with no network access and with no stand-in, copy or subset of either; the client it drives is the installed, versioned program; the run is red when the real client or the real library cannot be provisioned.
- In that run every operation of the installed client is served by a real running daemon of this repository through the project's library over the daemon API; nothing stands in for the daemon or for the library, and only the answers of the external model service are supplied from outside the local stack.
- The run's client reaches the daemon as a same-machine client with nothing configured for access — no address and no token supplied by the run; the run is red when the client needs a hand-set address or token for a same-machine run.
- Every scenario of the real-terminal run begins with no daemon serving the run's home; the client's first operation starts exactly one local daemon through the engine's own direct life-cycle operation, that daemon serves the whole scenario, and a session started while a daemon already serves the run starts no second one; the run is red when the client cannot start its local daemon itself or when more than one daemon serves a scenario.
- The run records and judges every invocation of the engine executable made on behalf of the client, per scenario; permitted are only the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and the engine's own version report; any other invocation made on behalf of the client, in particular a client operation carried out by running an engine command and reading its output, makes the scenario red; the run's own inspections of engine state are kept apart from the client's invocations, so they neither hide a fallback nor raise a false one.
- The declared real-terminal run is green with the installed client and the real library provisioned in its own isolated environment from the project's repositories, with nothing standing in for the library or the daemon; the run is red when the real library is absent or replaced by a stand-in. Judged by the run's own reported checks.
- In the run's record of engine invocations made on behalf of the client, every invocation is a local daemon life-cycle operation (starting a daemon when none is running, stopping it, reporting its state) or the engine's own version report; the run is red when a client operation produces any other engine invocation. Judged by the run's own reported checks.
- Each scenario begins with no daemon serving the run's home and the client's first operation starts exactly one local daemon that serves the scenario; the run is red when a second daemon starts or when the client cannot proceed without a daemon started outside it. Judged by the run's own reported checks.
- The same-machine client reaches the daemon with nothing configured for access; the run is red when the client needs a hand-set address or token. Judged by the run's own reported checks.

### 2. Startup identity and the terminal interface re-proven on the new path
- In the same-machine real-terminal run the client's startup identity still shows the text-art logo, the installed client's own version and the engine's version taken from the engine's own version report; the protocol compatibility of a remote target is not judged by this run.
- Every scenario the real-terminal run declares today keeps judging the same observable behaviour on the new path, on a real terminal, with no step weakened and no stand-in or simulated input substituted: the startup identity; the four screen regions drawn in distinct colours and the border around the input window; the compact project-scoped working-state area and its movement while the session stays open; a second project's own state; a project taken from the startup folder; no project inherited from the engine with every project's state shown unfiltered when no project is set; a project set by the owner's command; the task list; the bounded startup history; live progress, live activity and the persistent current-action indicator; a clean redraw on resize and a resize during an answer.
- The startup identity of the same-machine run shows the text-art logo, the installed client's version and the engine's version, both versions matching what each reports for itself. Judged by the run's own reported checks.
- The terminal-interface scenarios — screen regions in distinct colours and the input border, the compact project-scoped work state and its movement, a second project's state, a folder-derived project, a command-set project, no project inherited with the unfiltered no-project view, the task list, the bounded startup history, live progress, live activity, the in-flight indicator, resize and resize cleanup — pass on the new path, judged on what the real terminal draws. Judged by the run's own reported checks.

### 3. Input, conversation, agent questions and owner task decisions re-proven on the new path
- On the new path the run keeps judging: typing a message and a single Enter sending it; a further message sent after a task-list command whose result is empty; multi-line input; a genuine terminal paste waiting for Enter; in-place editing inside one line and inside a message of several lines; long wrapped lines navigated with Up and Down to their beginning and their end; slash commands entered through the suggestion list with arrows and Enter and typed by hand; ordinary arrows and Enter with no list open; free text reaching the model service even when it names a task identifier or reads like a former client action; an answer shown and a streamed answer; a continued conversation; the detailed activity view; markdown and code drawn as their constructs; a change drawn as a diff before it is decided and applied as shown; selection and copy over the identity block and across a section border; scrolling; an idle session; an answer longer than the window; an interruption with the session still usable; and a session-exit word ending the session locally without a request to the engine.
- On the new path the run keeps judging: a single-select question answered by picking an option and by typing; a multi-select question; several pending questions shown as a list; a finished task accepted; and a finished task sent back with the stated reason readable afterwards in the engine's own record.
- The input scenarios — typing, Enter-send, sending again after an empty task list, ordinary arrows and Enter, slash suggestions and hand-typed commands, free text naming a task identifier or an exit word, multi-line input, paste waiting for Enter, in-place edits, long-line navigation — pass on the new path. Judged by the run's own reported checks.
- The conversation scenarios — an answer shown, a streamed answer, a continued conversation, the detailed activity view, markdown and code, a diff before the decision and the decision applied as shown, selection and copy over the identity block and across a border, scrolling, an idle session, a long answer, interruption and continuation, session exit — pass on the new path. Judged by the run's own reported checks.
- The question and decision scenarios — single-select answered by picking and by typing, multi-select, several pending questions as a list, task accept, task send back with the stated reason recorded by the engine — pass on the new path. Judged by the run's own reported checks.

### 4. The gate that drives the client against the real engine proves the new path
- The declared end-to-end gate that drives the client against the real engine no longer asserts the client's use of the engine command line; it proves the client's operations against a real running daemon through the real library over the daemon API, keeping the same engine-executable boundary as the real-terminal run, and it is red when a client operation is carried out by running the engine command line or when the operations it proves no longer complete.
- The declared end-to-end gate that drives the client against the real engine is green on the new path, proving the client's operations against a real running daemon through the real library, and it is red when a client operation runs the engine command line or when the operations it proves no longer complete. Judged by that gate's own reported checks.

### 5. Deterministic outcomes, freshly reset state and named evidence
- Every scenario of the real-terminal run and of the other declared gate that drives the client against the real engine starts from freshly reset engine, project and client state, gives the same outcome alone, repeatedly and in any order, and keeps the reset cost proportionate to the goal; a step that cannot be exercised and a missing capability the run needs are reported as failures and never skipped; one red step makes the run red; no scenario leaves the declared set without a recorded justification.
- Every check of these runs states the expected observable outcome and the evidence it was judged on — what the terminal draws, what its selection and clipboard hold, what the engine's own record holds, and which engine invocations were recorded — and one red check makes the run red.
- Every scenario of both declared runs yields the same outcome alone, repeatedly and in any order, from freshly reset state, with the reset cost proportionate to the goal; a step that cannot be exercised or a missing capability makes the run red and is never skipped; no scenario is removed from the declared set without a recorded justification. Judged by the runs' own reported checks.
- Every check of these runs reports the expected outcome and the observed evidence it was judged on, and one red check makes the run red. Judged by the runs' own reported checks.

### 6. The repository's description of the declared gates tells the truth
- The repository's description of these declared gates states the new path — the installed client with the real library, the real running daemon over the daemon API, and the engine executable used only for the local daemon's life cycle and the engine's own version report — and no longer describes the client reaching the engine through its command line; that description is established as correct by review of the text, with no automated check reading documentation.
- The repository's description of these declared gates states the new path and no longer describes the client reaching the engine through its command line; its correctness is judged by review of the text, and no automated check reads documentation.

## End-to-end Scope

—

## Scope Boundaries

- The declared real-terminal end-to-end run of this repository: its provisioning step, its scenario set, its record of engine invocations, its evidence and its failure reporting.
- The other declared end-to-end gate of this repository that drives the client against the real engine.
- The repository's own description of these declared gates.
- Changing the client repository or the library repository; both are consumed here as the project's real repositories and are delivered by other tasks of this release.
- Adding a remote-daemon terminal scenario to the real-terminal run and judging the protocol-version compatibility of a remote target.
- Changing the daemon's operation set, the daemon API or the engine's own behaviour.
- Adding any new client capability or any new product behaviour beyond proving on the new path what is already declared.
- Creating new repositories.
- Adding or restoring any automated check that reads a documentation file.
- Re-adding the two no-project real-terminal scenarios removed earlier for unreliable outcomes; that behaviour stays covered by unit tests.

## Risks

- If the client's command surface is removed by the client task, the declared gate that drives the client against the real engine cannot simply be re-pointed: it must be reworked to drive the client on the new path, and a half-done change leaves it red on a correct client or green on a fallback.
- Separating the client's engine invocations from the run's own inspections of engine state is easy to get wrong; a wrong split either hides a fallback or flags a correct client.
- A provisioning step that forgets the real library before installing the client fails, because the client declares that library as its runtime requirement and the run cannot fetch anything from outside.
- Starting a daemon per scenario adds time; together with the other gate and library provisioning the runs may exceed their duration budget, and the reset-cost rule must be honoured rather than the budget raised.
- The run now depends on the real library repository being provisioned in its isolated environment, so a missing library repository must fail the run.
- The engine version in the startup identity is still read from the engine's own version report rather than from the daemon API; a change to that report breaks the identity check.
- Moving the client onto the daemon API changes the timing of streamed output and live events; scenarios that become order- or timing-dependent must be made deterministic or, failing that, removed with a recorded justification, never left unstable in the declared set.
- A scenario could pass while a single client operation fell back to the engine command line if invocations were judged only per run rather than per scenario.
- The other declared gate that runs the client's own installation against the installed engine may need the real library supplied to that installation once the installer ships it; if so, that gate needs the same provision and would otherwise be red on a correct client.

## Open Questions

- None.

## Assumptions

- The client repository already delivers the client on the new path with its installer shipping the project's library, through the earlier tasks of this release; this task consumes it as the real client.
- The client and library repositories of the project are available to the declared gates the same way the client repository is, and the library installs offline on a current Python runtime because its only requirement is the standard library.
- The daemon API, its same-machine automatic access with an automatically issued local credential, and the engine's direct daemon life-cycle operations are available as already delivered.
- The client starts its local daemon itself through the engine's direct life-cycle operation, because the library never starts a daemon.
- The run keeps its own inspections of engine state to judge outcomes, and those inspections are distinguishable from the invocations the client makes.
- A remote-daemon terminal scenario and the protocol-compatibility rule of a remote target belong to a separate task of this release and are not judged here.
- The two unstable no-project real-terminal scenarios stay out of the declared set and their behaviour stays covered by unit tests.

## Related Documents

- docs/daemon-api.md
- docs/engine-behaviour.md
- tests/e2e/README.md
- environment.yaml

## Revision History

- 1.0.0 — Initial specification: the declared real-terminal run and the gate that drives the client against the real engine prove the installed client on the project's library and the daemon API, record the engine-executable boundary per scenario, keep every existing scenario deterministic and freshly reset, and keep the repository's description of the gates truthful.
- 1.1.0 — Requirements and acceptance regrouped into cohesive work packages with integer indices; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Work packages given explicit titles.
- 1.3.0 — Repository-layout wording removed from the problem, scope, requirements, acceptance, goals and work package titles.


## Summary

Implemented the installed-client SDK path in the declared end-to-end gates. Added tests/e2e/client_path.py to provision the real client and real SDK offline in an isolated venv, verify both came from the project repositories, wrap the engine executable with per-scenario invocation recording, classify permitted lifecycle/version calls versus forbidden client operations, and judge one-daemon-per-scenario lifecycle and same-machine access. Reworked run_client_e2e.py to drive the installed client against a real daemon over the daemon API and assert the engine-executable boundary; reworked run_client_terminal_e2e.py to provision the real library, start with no daemon per scenario, start exactly one local daemon through the client, record and judge engine invocations per scenario, keep run inspections apart, and make streamed-answer and task-list checks deterministic; supplied the real SDK repository to the release-session client installation via FORGEL_SDK_SOURCE. Updated environment.yaml and tests/e2e/README.md to describe the new path. Added unit tests in tests/test_client_path_gate.py.

Verification: all 288 affected unit tests pass. run_client_e2e is green with the delivered client and library; release-session daemon_command_surface is green; the real-terminal gate provisions and drives the installed client correctly, but the delivered client 0.14.0-alpha.5 has concrete defects that keep real-terminal scenarios red (recorded in spec_issues). With only those client-side defects temporarily patched out-of-tree, the gate's checks pass on the scenarios exercised, isolating the remaining failures to the delivered client.

Files changed:
- tests/e2e/client_path.py (new)
- tests/e2e/run_client_e2e.py
- tests/e2e/run_client_terminal_e2e.py
- tests/e2e/run_release_session_e2e.py
- tests/test_client_path_gate.py (new)
- environment.yaml
- tests/e2e/README.md

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/client_path.py`
- `tests/e2e/run_client_e2e.py`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_client_path_gate.py`

## Commands

- `["ls", "-la", "/Users/okalistratov/Documents/sites"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["find", "/Users/okalistratov/Documents/sites/code", "-maxdepth", "3", "-type", "f", "-not", "-path", "*/.git/*"]` → exit 0
- `["find", "/Users/okalistratov/Documents/sites/sdk", "-maxdepth", "3", "-type", "f", "-not", "-path", "*/.git/*"]` → exit 0
- `["cat", "/Users/okalistratov/Documents/sites/code/pyproject.toml"]` → exit 0
- `["cat", "/Users/okalistratov/Documents/sites/sdk/pyproject.toml"]` → exit 0
- `["python3", "tests/e2e/run_client_e2e.py"]` → exit 1
- `["python3", "-c", "import subprocess,sys,os; env=dict(os.environ); env['PYTHONPATH']='/Users/okalistratov/Documents/sites/code:/Users/okalistratov/Documents/sites/sdk'; r=subprocess.run([sys.executable,'-m','forgel_code','--help'],env=env,capture_output=True,text=True); print(r.stdout); print(r.stderr)"]` → exit 0
- `["python3", "-c", "import subprocess,sys,os; env=dict(os.environ); env['PYTHONPATH']='/Users/okalistratov/Documents/sites/code:/Users/okalistratov/Documents/sites/sdk';\nfor c in ['say','status','projects','session','use','tasks','task','accept','rework']:\n r=subprocess.run([sys.executable,'-m','forgel_code',c,'--help'],env=env,capture_output=True,text=True); print('##',c); print(r.stdout)"]` → exit 0
- `["env"]` → exit 0
- `["python3", "tests/_probe_client_path.py"]` → exit 0
- `["head", "-30", "pyproject.toml"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'src'); import forgel.cli as c, inspect; print(c.__file__); print(inspect.getsource(c.cmd_daemon)[:2000])"]` → exit 0
- `["python3", "-c", "import shutil; print(shutil.which('Xvfb'), shutil.which('xterm'))"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'src'); from forgel.engine_version import engine_version; print(engine_version())"]` → exit 0
- `["python3", "-c", "import os,subprocess; env=dict(os.environ); env['PYTHONPATH']='src'; r=subprocess.run(['python3','-c','import sdk,sys; print(sdk.__file__, sys.version)'],env=dict(env,PYTHONPATH='/Users/okalistratov/Documents/sites/sdk'),capture_output=True,text=True); print(r.stdout,r.stderr)"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import sdk, importlib.metadata; print(getattr(sdk,'__version__',None), sdk.API_VERSION, getattr(sdk,'__file__',None))"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code; print(forgel_code.__version__, forgel_code.__file__)"]` → exit 0
- `["python3", "-c", "import shutil; print(shutil.which('git'), shutil.which('ps'))"]` → exit 0
- `["python3", "tests/e2e/run_client_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_path_gate", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_path_gate", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_resume", "tests.test_client_terminal_verify", "tests.test_client_terminal_work_state", "tests.test_client_terminal_decisions", "tests.test_environment", "tests.test_e2e", "-v"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=other_project,folder_project,no_inheritance,command,slash,hand_typed,empty_task_list,enter_send,free_text,session_exit,task_accept,task_send_back,question_pick", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "tests/_probe_paused.py"]` → exit 0
- `["python3", "tests/_probe_interactive.py"]` → exit 0
- `["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m))"]` → exit 0
- `["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.daemon as m; print(inspect.getsource(m))"]` → exit 0
- `["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; src=inspect.getsource(m); print('\\n'.join(line for line in src.splitlines() if line.strip().startswith('def ') or line.strip().startswith('class ')))"]` → exit 0
- `["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m.InteractiveSession.answer))"]` → exit 0
- `["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.stream as m; print(inspect.getsource(m))"]` → exit 0
- `["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.daemon as m; print(inspect.getsource(m.Daemon.stream)); print(inspect.getsource(m.Daemon.call))"]` → exit 0
- `["python3", "tests/_probe_interactive.py"]` → exit 0
- `["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m.InteractiveSession.on_finish)); print(inspect.getsource(m.InteractiveSession.settle)); print(inspect.getsource(m.InteractiveSession.message_shown))"]` → exit 0
- `["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m.InteractiveSession.on_event)); print(inspect.getsource(m.InteractiveSession._work)); print(inspect.getsource(m.InteractiveSession.submit))"]` → exit 0
- `["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.stream as m; print(inspect.getsource(m.classify)); print(inspect.getsource(m.Runner._dispatch))"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["cat", "docs/program/tasks/20261226223742_prove-the-installed-client-on-the-sdk-pa.json"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); from forgel_code.project import project_names; print(project_names({'kind':'text','text':'hi'}))"]` → exit 0
- `["python3", "-c", "import sys, inspect; sys.path.insert(0, '/Users/okalistratov/Documents/sites/code'); sys.path.insert(0, '/Users/okalistratov/Documents/sites/sdk'); import forgel_code.project as p; print(inspect.getsource(p.project_names))"]` → exit 0
- `["python3", "tests/_find_phrase.py"]` → exit 0
- `["python3", "tests/_show_source.py"]` → exit 0
- `["python3", "tests/_list_release_tasks.py"]` → exit 0
- `["python3", "tests/_validate_gate.py"]` → exit 0
- `["python3", "tests/_show_installer.py"]` → exit 0
- `["python3", "tests/_validate_gate.py"]` → exit 1
- `["python3", "tests/_validate_detail.py"]` → exit 0
- `["python3", "tests/_show_source.py"]` → exit 0
- `["python3", "tests/_show_source.py"]` → exit 0
- `["python3", "tests/_validate_detail.py"]` → exit 0
- `["python3", "tests/_validate_detail.py"]` → exit 0
- `["python3", "tests/_validate_detail.py"]` → exit 0
- `["python3", "tests/_find_phrase.py"]` → exit 0
- `["python3", "tests/_validate_detail.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_path_gate", "tests.test_project_test_environment", "tests.test_daemon_command_surface_gate", "-v"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=daemon_command_surface", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_path_gate", "tests.test_client_terminal_gate", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_decisions", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_resume", "tests.test_client_terminal_verify", "tests.test_client_terminal_work_state", "tests.test_environment", "tests.test_e2e", "tests.test_daemon_command_surface_gate", "tests.test_project_test_environment"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_path_gate"]` → exit 0

## Final Test Output

```
running tests.test_client_path_gate.EnvironmentTest.test_the_environment_sets_the_engine_home_and_no_access
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.EnvironmentTest.test_the_environment_sets_the_engine_home_and_no_access", "type": "test_start"}
passed tests.test_client_path_gate.EnvironmentTest.test_the_environment_sets_the_engine_home_and_no_access (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001545, "status": "passed", "test": "tests.test_client_path_gate.EnvironmentTest.test_the_environment_sets_the_engine_home_and_no_access", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.InvocationKindTest.test_client_operations_on_the_engine_command_line_are_forbidden", "type": "test_start"}
running tests.test_client_path_gate.InvocationKindTest.test_client_operations_on_the_engine_command_line_are_forbidden
passed tests.test_client_path_gate.InvocationKindTest.test_client_operations_on_the_engine_command_line_are_forbidden (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00024, "status": "passed", "test": "tests.test_client_path_gate.InvocationKindTest.test_client_operations_on_the_engine_command_line_are_forbidden", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.InvocationKindTest.test_lifecycle_and_version_invocations_are_permitted", "type": "test_start"}
running tests.test_client_path_gate.InvocationKindTest.test_lifecycle_and_version_invocations_are_permitted
passed tests.test_client_path_gate.InvocationKindTest.test_lifecycle_and_version_invocations_are_permitted (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_client_path_gate.InvocationKindTest.test_lifecycle_and_version_invocations_are_permitted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.InvocationVerdictTest.test_a_client_operation_on_the_engine_command_line_is_red", "type": "test_start"}
running tests.test_client_path_gate.InvocationVerdictTest.test_a_client_operation_on_the_engine_command_line_is_red
passed tests.test_client_path_gate.InvocationVerdictTest.test_a_client_operation_on_the_engine_command_line_is_red (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_client_path_gate.InvocationVerdictTest.test_a_client_operation_on_the_engine_command_line_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.InvocationVerdictTest.test_a_daemon_before_or_two_started_daemons_are_red", "type": "test_start"}
running tests.test_client_path_gate.InvocationVerdictTest.test_a_daemon_before_or_two_started_daemons_are_red
passed tests.test_client_path_gate.InvocationVerdictTest.test_a_daemon_before_or_two_started_daemons_are_red (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "tests.test_client_path_gate.InvocationVerdictTest.test_a_daemon_before_or_two_started_daemons_are_red", "type": "test_finish"}
running tests.test_client_path_gate.InvocationVerdictTest.test_lifecycle_and_version_with_one_started_daemon_are_green
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.InvocationVerdictTest.test_lifecycle_and_version_with_one_started_daemon_are_green", "type": "test_start"}
passed tests.test_client_path_gate.InvocationVerdictTest.test_lifecycle_and_version_with_one_started_daemon_are_green (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_client_path_gate.InvocationVerdictTest.test_lifecycle_and_version_with_one_started_daemon_are_green", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.InvocationVerdictTest.test_no_invocation_or_a_malformed_record_is_red", "type": "test_start"}
running tests.test_client_path_gate.InvocationVerdictTest.test_no_invocation_or_a_malformed_record_is_red
passed tests.test_client_path_gate.InvocationVerdictTest.test_no_invocation_or_a_malformed_record_is_red (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00086, "status": "passed", "test": "tests.test_client_path_gate.InvocationVerdictTest.test_no_invocation_or_a_malformed_record_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.ProvisioningTest.test_a_missing_or_stand_in_library_is_refused", "type": "test_start"}
running tests.test_client_path_gate.ProvisioningTest.test_a_missing_or_stand_in_library_is_refused
passed tests.test_client_path_gate.ProvisioningTest.test_a_missing_or_stand_in_library_is_refused (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005893, "status": "passed", "test": "tests.test_client_path_gate.ProvisioningTest.test_a_missing_or_stand_in_library_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.ProvisioningTest.test_missing_repositories_are_refused_naming_the_missing_one", "type": "test_start"}
running tests.test_client_path_gate.ProvisioningTest.test_missing_repositories_are_refused_naming_the_missing_one
passed tests.test_client_path_gate.ProvisioningTest.test_missing_repositories_are_refused_naming_the_missing_one (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001679, "status": "passed", "test": "tests.test_client_path_gate.ProvisioningTest.test_missing_repositories_are_refused_naming_the_missing_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.ProvisioningTest.test_real_reports_from_the_run_environment_are_accepted", "type": "test_start"}
running tests.test_client_path_gate.ProvisioningTest.test_real_reports_from_the_run_environment_are_accepted
passed tests.test_client_path_gate.ProvisioningTest.test_real_reports_from_the_run_environment_are_accepted (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003901, "status": "passed", "test": "tests.test_client_path_gate.ProvisioningTest.test_real_reports_from_the_run_environment_are_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.ProvisioningTest.test_the_sdk_root_names_the_missing_library_repository", "type": "test_start"}
running tests.test_client_path_gate.ProvisioningTest.test_the_sdk_root_names_the_missing_library_repository
passed tests.test_client_path_gate.ProvisioningTest.test_the_sdk_root_names_the_missing_library_repository (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001133, "status": "passed", "test": "tests.test_client_path_gate.ProvisioningTest.test_the_sdk_root_names_the_missing_library_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.ReleaseSessionLibraryTest.test_a_missing_real_library_repository_is_named", "type": "test_start"}
running tests.test_client_path_gate.ReleaseSessionLibraryTest.test_a_missing_real_library_repository_is_named
passed tests.test_client_path_gate.ReleaseSessionLibraryTest.test_a_missing_real_library_repository_is_named (0.135s)
running tests.test_client_path_gate.ReleaseSessionLibraryTest.test_the_client_installation_is_given_the_real_library_repository
FORGEL_TEST_EVENT {"duration": 0.135125, "status": "passed", "test": "tests.test_client_path_gate.ReleaseSessionLibraryTest.test_a_missing_real_library_repository_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.ReleaseSessionLibraryTest.test_the_client_installation_is_given_the_real_library_repository", "type": "test_start"}
passed tests.test_client_path_gate.ReleaseSessionLibraryTest.test_the_client_installation_is_given_the_real_library_repository (0.007s)
running tests.test_client_path_gate.WrapperTest.test_the_wrapper_records_a_version_report_and_nothing_inspected
FORGEL_TEST_EVENT {"duration": 0.006787, "status": "passed", "test": "tests.test_client_path_gate.ReleaseSessionLibraryTest.test_the_client_installation_is_given_the_real_library_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_path_gate.WrapperTest.test_the_wrapper_records_a_version_report_and_nothing_inspected", "type": "test_start"}
passed tests.test_client_path_gate.WrapperTest.test_the_wrapper_records_a_version_report_and_nothing_inspected (1.111s)
FORGEL_TEST_EVENT {"duration": 1.111434, "status": "passed", "test": "tests.test_client_path_gate.WrapperTest.test_the_wrapper_records_a_version_report_and_nothing_inspected", "type": "test_finish"}

----------------------------------------------------------------------
Ran 14 tests in 1.270s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 14, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: environment.yaml — Check declared end-to-end gates
- read_file: tests/e2e/README.md — Read gate documentation
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect real-terminal e2e runner start
- read_file: tests/e2e/run_client_e2e.py — Inspect client-against-engine e2e runner start
- read_file: tests/e2e/run_client_e2e.py — Read the rest of the client gate
- read_file: environment.yaml — Read environment gate declarations tail
- bash: ls -la /Users/okalistratov/Documents/sites/ && ls /Users/okalistratov/Documents/sites/code 2>/dev/null && ls /Users/okalistratov/Documents/sites/sdk 2>/dev/null — Locate sibling repositories
- run: ['ls', '-la', '/Users/okalistratov/Documents/sites'] — Locate sibling repositories
- run: ['git', 'status', '--short'] — Inspect repository status
- run: ['find', '/Users/okalistratov/Documents/sites/code', '-maxdepth', '3', '-type', 'f', '-not', '-path', '*/.git/*'] — Inspect client repository layout
- run: ['find', '/Users/okalistratov/Documents/sites/sdk', '-maxdepth', '3', '-type', 'f', '-not', '-path', '*/.git/*'] — Inspect SDK repository layout
- search_files: FORGEL_REPO_SDK @ . — Find SDK provisioning references
- search_files: FORGEL_REPO_CODE @ . — Find client provisioning references
- search_files: def _provision|install_client|install.*code|forgel_code_client|code_root @ tests/e2e/run_client_terminal_e2e.py — Locate provisioning in terminal e2e
- search_files: FORGEL_CODE_NO_DAEMON|FORGEL_TEST_ARGV|argv|engine_invocations|wrapper @ tests/e2e/run_client_terminal_e2e.py — Locate engine invocation handling in terminal e2e
- read_file: tests/e2e/run_client_terminal_e2e.py — Read provisioning and engine wrapper in terminal e2e
- read_file: tests/e2e/run_client_terminal_e2e.py — Read terminal e2e main driver
- run: ['cat', '/Users/okalistratov/Documents/sites/code/pyproject.toml'] — Inspect client package metadata and dependencies
- run: ['cat', '/Users/okalistratov/Documents/sites/sdk/pyproject.toml'] — Inspect SDK package metadata
- run: ['sed', '-n', '1,260p', '/Users/okalistratov/Documents/sites/code/forgel_code/cli.py'] — Read client CLI contract
- run: ["sed", "-n", "1,260p", "/Users/okalistratov/Documents/sites/code/forgel_code/daemon.py"] — Read client daemon lifecycle handling
- run: ["sed", "-n", "1,260p", "/Users/okalistratov/Documents/sites/code/install.sh"] — Read client installer
- run: ["sed", "-n", "1,220p", "/Users/okalistratov/Documents/sites/sdk/sdk/client.py"] — Read SDK client API
- read_file: /Users/okalistratov/Documents/sites/code/forgel_code/cli.py — Read client CLI contract
- read_file: /Users/okalistratov/Documents/sites/code/forgel_code/daemon.py — Read client daemon lifecycle handling
- read_file: /Users/okalistratov/Documents/sites/code/install.sh — Read client installer
- read_file: /Users/okalistratov/Documents/sites/sdk/sdk/client.py — Read SDK client API
- bash: head -50 ../code/forgel_code/cli.py — Inspect client CLI from sibling repository
- read_file: tests/e2e/sdk_probe_client.py — Read SDK probe client contract examples
- read_file: tests/e2e/run_daemon_api_e2e.py — Read SDK provisioning and real daemon scenario
- read_file: tests/test_client_terminal_gate.py — Read unit tests for terminal gate
- read_file: tests/test_client.py — Read client unit tests in main
- search_files: forgel_code|forgel-code @ . — Find all references to client invocation
- read_file: docs/program/plans/20261226213635_forgel-code-in-its-existing-repository-c.md — Read the release plan
- read_file: tests/e2e/README.md — Read remaining e2e documentation about gates
- search_files: def environment|def engine_wrapper|def engine_calls_log|def hold_engine_daemon|def engine_version_of|FORGEL_CODE_|FORGEL_ENGINE|daemon --|--ensure|--stop|--status @ tests/e2e/run_client_terminal_e2e.py — Locate environment and daemon handling in terminal e2e
- search_files: engine calls|engine invocation|argv_log|engine_calls|allowed|lifecycle|life-cycle @ tests/e2e/run_client_terminal_e2e.py — Locate invocation recording in terminal e2e
- search_files: SDK|sdk|daemon_api|daemon api|run_client_e2e|client gate @ tests — Find tests referencing client gate and SDK
- read_file: tests/e2e/run_client_terminal_e2e.py — Read terminal environment and daemon wrapper
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Steps class setup and reset logic
- read_file: tests/e2e/run_client_terminal_e2e.py — Read engine invocations check in terminal e2e
- read_file: tests/e2e/run_client_terminal_e2e.py — Read identity and project helpers
- run: ['python3', 'tests/e2e/run_client_e2e.py'] — Observe current client behavior against the real engine
- run: ['python3', '-c', "import subprocess,sys,os; env=dict(os.environ); env['PYTHONPATH']='/Users/okalistratov/Documents/sites/code:/Users/okalistratov/Documents/sites/sdk'; r=subprocess.run([sys.executable,'-m','forgel_code','--help'],env=env,capture_output=True,text=True); print(r.stdout); print(r.stderr)"] — Inspect the installed client's command surface
- run: ['python3', '-c', "from pathlib import Path; print(Path('/Users/okalistratov/Documents/sites/code/forgel_code/cli.py').read_text())"] — Read the client CLI implementation contract
- run: ['python3', '-c', "from pathlib import Path; print(Path('/Users/okalistratov/Documents/sites/code/forgel_code/daemon.py').read_text())"] — Read the client daemon lifecycle implementation
- run: ["python3", "-c", "from pathlib import Path; print(Path('/Users/okalistratov/Documents/sites/code/forgel_code/engine.py').read_text())"] — Read the client engine integration
- run: ["python3", "-c", "from pathlib import Path; print(Path('/Users/okalistratov/Documents/sites/code/install.sh').read_text())"] — Read the client installer
- search_files: FORGEL_HOME|engine_home|engine-home|daemon --ensure|daemon_ensure @ docs/daemon-api.md — Check daemon API documentation for connection and lifecycle
- search_files: FORGEL_HOME|FORGEL_ENGINE|FORGEL_CODE_HOME|NO_DAEMON|daemon --ensure|daemon_ensure|FORGEL_REPO_SDK @ tests/e2e — Find environment conventions in e2e drivers
- read_file: tests/e2e/run_daemon_api_e2e.py — Read sdk_real_daemon scenario setup and env
- read_file: tests/test_daemon_api_e2e.py — Read unit tests for SDK provisioning failure modes
- search_files: def scenario_sdk_real_daemon|class .*State|engine_home|connection_config|mode": "local|client_home @ tests/e2e/run_daemon_api_e2e.py — Locate SDK scenario setup
- read_file: tests/e2e/run_daemon_api_e2e.py — Read SDK scenario state and environment setup
- read_file: tests/e2e/run_daemon_api_e2e.py — Read ScenarioState lifecycle helpers
- read_file: docs/daemon-api.md — Read documented daemon API operations and connection discovery
- read_file: docs/daemon-api.md — Read daemon lifecycle docs
- search_files: FORGEL_ENGINE|FORGEL_CODE_NO_DAEMON|daemon --ensure|auto-start|autostart|start.*daemon @ docs — Find client lifecycle documentation
- search_files: daemon --ensure|FORGEL_HOME|def .*daemon|engine_home @ src/forgel/daemon.py — Check engine daemon lifecycle semantics
- read_file: src/forgel/engine_version.py — Check engine version report interface
- run: ['python3', '-c', "import subprocess,sys,os; env=dict(os.environ); env['PYTHONPATH']='/Users/okalistratov/Documents/sites/code:/Users/okalistratov/Documents/sites/sdk';\nfor c in ['say','status','projects','session','use','tasks','task','accept','rework']:\n r=subprocess.run([sys.executable,'-m','forgel_code',c,'--help'],env=env,capture_output=True,text=True); print('##',c); print(r.stdout)"] — Inspect client subcommand options
- read_file: docs/daemon-api.md — Read daemon lifecycle contract
- read_file: docs/engine-behaviour.md — Read engine daemon lifecycle behavior
- run: ['env'] — Check environment variables affecting home resolution
- run: ['python3', '-c', 'import subprocess,sys,os,tempfile,pathlib,shlex;\nroot=pathlib.Path.cwd(); home=pathlib.Path(tempfile.mkdtemp(prefix="probe-"));\nwrapper=home/\'forgel\'; calls=home/\'calls.log\';\nwrapper.write_text(\'#!/bin/sh\\nprintf "%s\\\\n" "$*" >> \'+shlex.quote(str(calls))+\'\\nexec \'+shlex.quote(sys.executable)+\' -m forgel "$@" --home \'+shlex.quote(str(home))+\'\\n\'); wrapper.chmod(0o755);\nenv=dict(os.environ); env.update({\'PYTHONPATH\':\'/Users/okalistratov/Documents/sites/code:/Users/okalistratov/Documents/sites/sdk\',\'FORGEL_ENGINE\':str(wrapper),\'FORGEL_HOME\':str(home),\'FORGEL_MODEL_MODE\':\'script\',\'FORGEL_PEAK_POLICY\':\'off_peak\',\'FORGEL_PEAK_HOURS\':\'0-24\',\'HOME\':str(home/\'user\')}); pathlib.Path(env[\'HOME\']).mkdir();\nr=subprocess.run([sys.executable,\'-m\',\'forgel_code\',\'projects\',\'--json\'],env=env,capture_output=True,text=True,timeout=90);\nprint(\'rc\',r.returncode); print(\'OUT\',r.stdout); print(\'ERR\',r.stderr); print(\'CALLS\', calls.read_text() if calls.exists() else \'none\');\nprint(\'ENDPOINT\', (home/\'daemon.endpoint\').exists(), (home/\'daemon.token\').exists());\nsubprocess.run([str(wrapper),\'daemon\',\'--stop\',\'--json\'],env=env,capture_output=True,text=True,timeout=60);'] — Observe client auto-starting a local daemon and its engine invocations
- run: ['python3', '-c', 'import subprocess,sys,os,tempfile,pathlib,shlex;\nroot=pathlib.Path.cwd(); home=pathlib.Path(tempfile.mkdtemp(prefix=\'probe-\'));\nwrapper=home/\'forgel\'; calls=home/\'calls.log\';\nwrapper.write_text(\'#!/bin/sh\\nprintf "%s\\\\n" "$*" >> \'+shlex.quote(str(calls))+\'\\nexec \'+shlex.quote(sys.executable)+\' -m forgel "$@" --home \'+shlex.quote(str(home))+\'\\n\'); wrapper.chmod(0o755);\nenv=dict(os.environ); env.update({\'PYTHONPATH\':\'/Users/okalistratov/Documents/sites/code:/Users/okalistratov/Documents/sites/sdk\',\'FORGEL_ENGINE\':str(wrapper),\'FORGEL_HOME\':str(home),\'FORGEL_MODEL_MODE\':\'script\',\'FORGEL_PEAK_POLICY\':\'off_peak\',\'FORGEL_PEAK_HOURS\':\'0-24\',\'HOME\':str(home/\'user\')}); pathlib.Path(env[\'HOME\']).mkdir();\nr=subprocess.run([sys.executable,\'-m\',\'forgel_code\',\'projects\',\'--json\'],env=env,capture_output=True,text=True,timeout=90);\nprint(\'rc\',r.returncode); print(\'OUT\',r.stdout); print(\'ERR\',r.stderr); print(\'CALLS\', subprocess.run([\'cat\',str(calls)],capture_output=True,text=True).stdout if calls.exists() else \'none\');\nprint(\'ENDPOINT\', (home/\'daemon.endpoint\').exists(), (home/\'daemon.token\').exists());\nsubprocess.run([str(wrapper),\'daemon\',\'--stop\',\'--json\'],env=env,capture_output=True,text=True,timeout=60);'] — Observe client auto-starting a local daemon and its engine invocations
- search_files: FORGEL_HOME|def default_home|--home @ src/forgel — Check engine home resolution from environment
- search_files: FORGEL_HOME @ tests/e2e/run_client_terminal_e2e.py — Check where terminal driver sets engine home
- read_file: src/forgel/config.py — Read settings home resolution
- read_file: src/forgel/daemon.py — Read daemon status/stop result shape
- read_file: src/forgel/daemon.py — Read ensure_daemon result shape
- read_file: src/forgel/daemon.py — Read daemon identity extraction from argv
- search_files: def ensure|def status|def stop|daemon.*--ensure|_daemon_cmd @ tests/e2e/run_daemon_api_e2e.py — Find Lifecycle helper implementation for daemon ops
- read_file: tests/e2e/run_daemon_api_e2e.py — Read Lifecycle helper for engine daemon operations
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect usage of engine path in terminal scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect engine usage in work-state scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the rest of run_gate orchestration
- read_file: tests/e2e/run_client_terminal_e2e.py — Read terminal gate teardown and reporting
- read_file: tests/e2e/run_client_terminal_e2e.py — Read session creation and client home helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect engine usage in activity/details scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect decision helper and engine usage
- read_file: tests/e2e/run_client_terminal_e2e.py — Read selection and daemon hold helpers
- search_files: def identity|def _hold_daemon|def _park_work|def _start_engine_release|def _ready|def close @ tests/e2e/run_client_terminal_e2e.py — Locate identity and lifecycle helpers in Steps
- search_files: def .*scenario|SCENARIOS =|SCENARIO_ORDER @ tests/e2e/run_client_terminal_e2e.py — Locate scenario list and order
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scenario declarations and constants
- search_files: ^\s*(SCENARIOS|SCENARIO_ORDER|GATE_BUDGET_SECONDS|RESET_SHARE_LIMIT|SETUP_TIMEOUT)\s*= @ tests/e2e/run_client_terminal_e2e.py — Find scenario set declaration
- read_file: tests/e2e/run_client_terminal_e2e.py — Read top constants and scenario declaration area
- read_file: tests/e2e/run_client_terminal_e2e.py — Read close, ready, hold daemon helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read hold_daemon and park helpers
- search_files: SCENARIOS @ tests/e2e/run_client_terminal_e2e.py — Find SCENARIOS definition
- read_file: tests/e2e/run_client_terminal_e2e.py — Read constants around scenario declaration
- read_file: tests/e2e/run_client_terminal_e2e.py — Read identity scenario and work state scenarios
- search_files: run_client_terminal_e2e|run_client_e2e|install_client|engine_wrapper|engine_calls_log @ tests — Find unit tests touching the client gates
- read_file: tests/test_e2e.py — Read e2e declaration tests
- read_file: tests/test_client_terminal_identity.py — Read terminal identity unit tests
- read_file: tests/test_environment.py — Read environment contract tests
- read_file: tests/e2e/README.md — Read real-terminal gate documentation
- search_files: real-terminal|machine-readable|run_client_e2e|run_client_terminal|forgel-code|Forgel Code @ docs — Find docs describing the declared gates
- search_files: client.*command line|command-line contract|forgel-code|run_client_e2e|run_client_terminal|machine-readable @ environment.yaml — Check gate comments to update
- search_files: run_client_terminal|run_client_e2e|real-terminal|installed client|Forgel Code @ README.md — Check root README for gate descriptions
- read_file: tests/e2e/run_release_session_e2e.py — Inspect client repo resolution in release session gate
- read_file: tests/e2e/run_release_session_e2e.py — Inspect client installation in daemon command surface scenario
- read_file: tests/e2e/run_release_session_e2e.py — Inspect daemon command surface client execution
- search_files: FORGEL_REPO_SDK|FORGEL_REPO_CODE|sdk|install_client|forgel-code|FORGEL_ENGINE @ tests/e2e/run_release_session_e2e.py — Find all client/SDK references in release session gate
- write_file: tests/_probe_client_path.py — Probe the new client path against a real daemon to learn its interface
- run: ['python3', 'tests/_probe_client_path.py'] — Run the probe against the real client and daemon
- search_files: ^version\s*= @ pyproject.toml — Check declared engine version
- run: ['head', '-30', 'pyproject.toml'] — Inspect pyproject version
- delete_file: tests/_probe_client_path.py — Remove temporary probe script
- search_files: daemon_ensure|ensure_daemon|--ensure|daemon_command|handle_daemon @ src/forgel/cli.py — Find daemon CLI JSON result shape
- search_files: def _daemon|ensure.*json|"started" @ src/forgel — Find daemon ensure JSON response construction
- read_file: src/forgel/cli.py — Read CLI entry home handling
- search_files: ensure.*json|daemon_status|def .*daemon.*command|ensure_daemon @ src/forgel/forwarding.py — Check daemon CLI forwarding behavior
- read_file: src/forgel/cli.py — Read daemon lifecycle command handler
- read_file: src/forgel/cli.py — Read daemon command output formatting
- search_files: def cmd_daemon|def _daemon_result|kind.*daemon|client_daemon @ src/forgel/cli.py — Locate daemon CLI result JSON fields
- search_files: cmd_daemon|daemon @ src/forgel/cli.py — Check daemon command JSON dispatch
- search_files: --json|json_mode|args.json @ src/forgel/cli.py — See how daemon lifecycle commands handle --json
- search_files: daemon --|--ensure|--json @ src/forgel/entry.py — Check entry dispatch for daemon JSON
- read_file: src/forgel/entry.py — Read CLI entry dispatch
- read_file: src/forgel/cli.py — Read daemon status JSON output
- search_files: --json|daemon.*--ensure|FORGEL_DAEMON|def parse @ src/forgel/client_cli.py — Check engine-side client CLI daemon handling
- search_files: json @ src/forgel/client_cli.py — Check json handling in engine client_cli
- read_file: src/forgel/forwarding.py — Read forwarding rules for daemon commands
- search_files: Daemon is running|daemon_status\(|operation.*status|engine.*network access @ src/forgel — Locate JSON daemon status implementation
- search_files: def cmd_daemon|daemon --ensure|--status|--stop @ src/forgel/cli.py — Re-check daemon CLI implementation location
- run: ['python3', '-c', "import sys; sys.path.insert(0,'src'); import forgel.cli as c, inspect; print(c.__file__); print(inspect.getsource(c.cmd_daemon)[:2000])"] — Verify engine daemon command dispatch used in this tree
- read_file: src/forgel/client.py — Read client dispatch for daemon JSON
- read_file: src/forgel/client_cli.py — Read daemon state/stop JSON output implementation
- search_files: CLIENT_COMMANDS|JSON_COMMANDS|def maybe_dispatch|daemon @ src/forgel/client.py — Check which commands client.py handles
- run: ['python3', '-c', "import shutil; print(shutil.which('Xvfb'), shutil.which('xterm'))"] — Check terminal capability availability for targeted verification
- run: ['python3', '-c', "import sys; sys.path.insert(0,'src'); from forgel.engine_version import engine_version; print(engine_version())"] — Confirm engine version source
- run: ['python3', '-c', "import os,subprocess; env=dict(os.environ); env['PYTHONPATH']='src'; r=subprocess.run(['python3','-c','import sdk,sys; print(sdk.__file__, sys.version)'],env=dict(env,PYTHONPATH='/Users/okalistratov/Documents/sites/sdk'),capture_output=True,text=True); print(r.stdout,r.stderr)"] — Check SDK importability and version
- read_file: src/forgel/daemon.py — Check daemon spawn environment inheritance
- read_file: tests/e2e/run_client_terminal_e2e.py — Read timeouts and constants used by gate
- read_file: tests/e2e/run_client_terminal_e2e.py — Read live progress/activity scenarios for engine interaction
- run: ['python3', '-c', "import sys; sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import sdk, importlib.metadata; print(getattr(sdk,'__version__',None), sdk.API_VERSION, getattr(sdk,'__file__',None))"] — Confirm SDK version and import surface
- run: ['python3', '-c', "import sys; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code; print(forgel_code.__version__, forgel_code.__file__)"] — Confirm client version and import surface
- run: ['python3', '-c', "import shutil; print(shutil.which('git'), shutil.which('ps'))"] — Confirm inspection utilities exist
- read_file: tests/e2e/gate_report.py — Check gate report check tuple format
- write_file: tests/e2e/client_path.py — Add shared client provisioning and engine-boundary helpers
- edit_file: tests/e2e/client_path.py — Add the one-daemon-per-scenario verdict helper
- edit_file: tests/e2e/run_client_terminal_e2e.py — Update the gate description to the new client path
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import shared client provisioning and boundary helpers
- edit_file: tests/e2e/run_client_terminal_e2e.py — Provision the real client and real library offline in the isolated environment
- edit_file: tests/e2e/run_client_terminal_e2e.py — Set the engine home without access configuration and log engine calls per scenario
- edit_file: tests/e2e/run_client_terminal_e2e.py — Keep the run's version inspection out of client invocation logs
- edit_file: tests/e2e/run_client_terminal_e2e.py — Keep the run's project inspections out of client invocation logs
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add the run's own daemon status inspection separated from client logs
- read_file: tests/e2e/run_client_terminal_e2e.py — Check typing imports in terminal gate
- edit_file: tests/e2e/run_client_terminal_e2e.py — Type the inspection helper with Mapping
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge session exit against the per-scenario recorded invocations
- read_file: tests/e2e/run_client_terminal_e2e.py — Read current run_gate to patch provisioning and scenario checks
- read_file: tests/e2e/run_client_terminal_e2e.py — Read gate setup preamble
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge provisioning, same-machine access and the first client path at setup
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the current scenario loop to patch per-scenario lifecycle checks
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge each scenario's engine invocations, daemon life cycle and access
- read_file: tests/e2e/run_client_terminal_e2e.py — Read provisioning check to tighten its evidence condition
- edit_file: tests/e2e/run_client_terminal_e2e.py — Name the actual expected SDK repository in provisioning failure evidence
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge that both installed components came from the real repositories
- search_files: engine_calls_log|FORGEL_CODE_NO_DAEMON|PYTHONPATH|self.values\["FORGEL_ENGINE"\]|env=values|env=self.values @ tests/e2e/run_client_terminal_e2e.py — Check for remaining old-path or logged inspection calls
- search_files: FORGEL_E2E_CALLS_LOG|inspection_values|scenario_calls_log|engine_status_of @ tests/e2e/run_client_terminal_e2e.py — Verify the new logging wiring in the terminal gate
- write_file: tests/e2e/run_client_e2e.py — Drive the installed client against a real daemon over the daemon API in the client gate
- run: ['python3', 'tests/e2e/run_client_e2e.py'] — Verify the reworked client gate against the real client and daemon
- run: ['env', 'FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify a small set of real-terminal scenarios on the new client path
- read_file: environment.yaml — Read the gate descriptions in the environment contract
- edit_file: environment.yaml — Describe the client gate on the daemon API path
- edit_file: environment.yaml — Describe the real-terminal gate on the daemon API path
- search_files: command line|machine-readable|JSON contract|client installation|installed from|--project|--text|forgel-code @ tests/e2e/README.md — Find every client-gate description to update
- read_file: tests/e2e/README.md — Read the client gate section for editing
- read_file: tests/e2e/README.md — Read the terminal gate introduction for editing
- read_file: tests/e2e/README.md — Read the terminal gate isolation paragraph for editing
- edit_file: tests/e2e/README.md — Update the gate list entry to the daemon API path
- edit_file: tests/e2e/README.md — Describe the client gate as proving the installed client on the daemon API path
- edit_file: tests/e2e/README.md — Describe the real-terminal gate on the installed library and daemon API path
- edit_file: tests/e2e/README.md — Document per-scenario daemon reset and single local daemon
- search_files: end-to-end|e2e|run_client|real-terminal|parameterized commands|command line|machine-readable @ README.md — Check root README for gate descriptions
- search_files: run_client_e2e|run_client_terminal|client gate|real-terminal|machine-readable JSON contract|forgel-code @ docs — Check other docs for gate descriptions
- search_files: client|Forgel Code|SDK|daemon API @ tests/e2e/README.md — Review remaining client-gate wording in README
- write_file: tests/test_client_path_gate.py — Add unit tests for the client path provisioning and boundary rules
- run: ['python3', '-m', 'unittest', 'tests.test_client_path_gate', '-v'] — Run the new client path and boundary unit tests
- edit_file: tests/test_client_path_gate.py — Reuse the temporary environment across report cases
- run: ['python3', '-m', 'unittest', 'tests.test_client_path_gate', '-v'] — Re-run the new unit tests
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_work_state', 'tests.test_client_terminal_decisions', 'tests.test_environment', 'tests.test_e2e', '-v'] — Run existing tests touching the client gates and environment contract
- run: ['env', 'FORGEL_E2E_SCENARIOS=other_project,folder_project,no_inheritance,command,slash,hand_typed,empty_task_list,enter_send,free_text,session_exit,task_accept,task_send_back,question_pick', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the tricky terminal scenarios on the new path
- context_page: obs-185 page 2 — Read the failed scenario output around folder_project and no_inheritance
- context_page: obs-185 page 3 — Read the failed scenario output around command and send scenarios
- search_files: NO_DAEMON|no_daemon|auto.*start|_start_daemon|DaemonUnavailable|should_forward @ src/forgel/forwarding.py — Find how forwarded CLI commands start a daemon and whether it can be suppressed
- search_files: paused|PAUSE|pause @ src/forgel/daemon.py — Check whether a paused daemon serves operations
- search_files: paused|is_paused|control.*pause @ src/forgel/forwarding.py — Check forwarding behavior when daemon paused
- search_files: X-Forgel|pause|paused|operations @ src/forgel/daemon_http.py — Check daemon HTTP operation handling while paused
- read_file: src/forgel/daemon.py — Read the daemon loop pause handling
- read_file: src/forgel/forwarding.py — Read forwarded command daemon start and operation relay
- search_files: paused|is_paused|operation|request @ src/forgel/daemon.py — Find where daemon serves queued operations relative to pause
- search_files: def serve_pending|def _serve|class DaemonRequestServer|def _dispatch|is_paused|paused @ src/forgel/forwarding.py — Inspect daemon HTTP request serving and pause interaction
- search_files: bridge|FORGEL_MODEL_BRIDGE|ModelBridge|FORGEL_MODEL_MODE @ src/forgel/model.py — Inspect model bridge mode resolution
- search_files: serve_pending|handle_request|run_request|request_from|queue|_runner @ src/forgel/forwarding.py — Locate HTTP server operation execution path
- read_file: src/forgel/forwarding.py — Read how the daemon serves pending HTTP operations
- read_file: src/forgel/forwarding.py — Read operation dispatch in the daemon HTTP server
- search_files: class Bridge|ANSWER =|MESSAGE =|COMMAND_ANSWER|WORK_ANSWER|FREE_TEXT|def __call__|def carried|def said @ tests/e2e/terminal_driver.py — Inspect terminal driver bridge and message constants
- search_files: work failed|Check the engine|still open|send the request again @ src/forgel — Find the client failure message shown in the command scenario
- search_files: work failed|still open|send the request again @ src/forgel/locales/en.json — Find the client failure text source
- read_file: src/forgel/forwarding.py — Read daemon operation execution for say and commands
- read_file: tests/e2e/terminal_driver.py — Read the terminal model bridge behavior
- read_file: tests/e2e/run_client_terminal_e2e.py — Read hold_engine_daemon and environment again
- search_files: def request_execution|def owner_message_guard|def daemon_scope|paused|is_paused @ src/forgel/preemption.py — Inspect operation execution guards under a paused daemon
- search_files: request_execution|owner_message_guard|serve_pending|serve_request|_dispatch_operation|paused @ src/forgel/preemption.py — Find how daemon serves HTTP requests concurrently
- search_files: def _execute_request|_execute_request\( @ src/forgel/forwarding.py — See if requests run on a lane thread
- read_file: src/forgel/preemption.py — Read handling of project operations served by the daemon
- read_file: src/forgel/preemption.py — Read daemon scope and request execution state
- read_file: src/forgel/preemption.py — Read daemon scope setup for serving requests
- search_files: def pause|PAUSE|is_paused|set_paused @ src/forgel/control.py — Read pause control semantics
- read_file: src/forgel/control.py — Read pause state helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read folder_project scenario send behavior
- read_file: tests/e2e/run_client_terminal_e2e.py — Read enter_send scenario behavior
- search_files: def _park_work|paused|control|_hold_daemon|hold_engine_daemon @ tests/e2e/run_client_terminal_e2e.py — Locate all pause/daemon control interactions in scenarios
- write_file: tests/_probe_paused.py — Probe whether a paused daemon serves model requests through the client
- run: ['python3', 'tests/_probe_paused.py'] — Run the paused-daemon probe
- search_files: Check the engine|the work failed|still open @ src/forgel/locales/en.json — Search engine locale for the failure wording
- search_files: catch|error|failed|retry|still open|Check the engine @ tests/e2e — Check if failure wording exists in e2e fixtures
- search_files: still open|Check the engine|work failed @ /Users/okalistratov/Documents/sites/code — Find client failure wording source
- write_file: tests/_probe_interactive.py — Probe the interactive client against a paused and unpaused real daemon
- run: ['python3', 'tests/_probe_interactive.py'] — Run the interactive client pause probe
- run: ['python3', '-c', "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m))"] — Inspect the client interactive message path
- run: ["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; cls=m.InteractiveSession; print([n for n in dir(cls) if not n.startswith('__')])"] — List interactive session methods to locate message submission
- run: ['python3', '-c', "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.daemon as m; print(inspect.getsource(m))"] — Inspect the client daemon wrapper used for interactive requests
- run: ['python3', '-c', "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; src=inspect.getsource(m); print('\\n'.join(line for line in src.splitlines() if line.strip().startswith('def ') or line.strip().startswith('class ')))"] — List interactive session method definitions
- run: ["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; cls=m.InteractiveSession;\nfor n in ['submit','accept','answer','start_worker','work','_work','on_finish','settle','message_shown']:\n print('########',n); print(inspect.getsource(getattr(cls,n)))"] — Inspect interactive submission and answer handling
- run: ['python3', '-c', "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m.InteractiveSession.answer))"] — Inspect the interactive answer call
- run: ["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m.InteractiveSession.accept))"] — Inspect the interactive accept call
- run: ["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m.InteractiveSession.work))"] — Inspect the interactive work call
- run: ["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m.InteractiveSession.settle))"] — Inspect the interactive settle call
- run: ['python3', '-c', "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.stream as m; print(inspect.getsource(m))"] — Inspect the client streaming request runner
- context_page: obs-231 page 4 — Read the streaming runner request loop
- context_page: obs-231 page 5 — Read the streaming runner response handling
- run: ['python3', '-c', "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.daemon as m; print(inspect.getsource(m.Daemon.stream)); print(inspect.getsource(m.Daemon.call))"] — Inspect the client daemon stream and call methods
- search_files: def say\(|def _say|def answer_stream|stdin|answerable|isatty|present @ src/forgel/client_cli.py — Inspect engine say operation's interactive input handling
- read_file: src/forgel/client_cli.py — Read engine say stream handling for answer input
- read_file: src/forgel/client_cli.py — Read the answer stream detection in engine say
- read_file: src/forgel/client_cli.py — Read say argument setup
- search_files: class _ReplyInput|class _ReplyOutput|def readline|def isatty|answerable @ src/forgel/forwarding.py — Check how daemon request stdin behaves for answer input
- read_file: src/forgel/client_cli.py — Read engine emit/capture result for streaming operations
- read_file: src/forgel/forwarding.py — Read _ReplyOutput and _ReplyInput behavior
- edit_file: tests/_probe_interactive.py — Show the daemon log of the paused interactive probe
- edit_file: tests/_probe_paused.py — Show the daemon log of the paused CLI probe
- edit_file: tests/_probe_interactive.py — Run only the paused interactive case for a faster diagnosis
- run: ['python3', 'tests/_probe_interactive.py'] — Run the paused interactive probe with daemon log
- run: ['python3', '-c', "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m.InteractiveSession.on_finish)); print(inspect.getsource(m.InteractiveSession.settle)); print(inspect.getsource(m.InteractiveSession.message_shown))"] — Inspect interactive answer finish and settle handling
- run: ['python3', '-c', "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m.InteractiveSession.on_event)); print(inspect.getsource(m.InteractiveSession._work)); print(inspect.getsource(m.InteractiveSession.submit))"] — Inspect interactive event rendering and work handling
- run: ['python3', '-c', "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.stream as m; print(inspect.getsource(m.classify)); print(inspect.getsource(m.Runner._dispatch))"] — Inspect how stream events derive project attribution
- run: ['ls', 'docs/program/tasks'] — Check all task records of this release
- run: ["ls", "docs/program/specs"] — Check all task specifications of this release
- read_file: docs/program/plans/20261226213635_forgel-code-in-its-existing-repository-c.md — Read plan revision findings and task ordering
- read_file: docs/program/plans/20261226213635_forgel-code-in-its-existing-repository-c.md — Read the remaining task order of the release
- run: ['cat', 'docs/program/tasks/20261226223742_prove-the-installed-client-on-the-sdk-pa.json'] — Read the current task record
- search_files: output|progress|kind|project|stdout|stream @ docs/daemon-api.md — Check documented output frame and progress fields
- read_file: docs/daemon-api.md — Read reply frame format and output frames
- read_file: docs/daemon-api.md — Read the say streamed progress event contract
- run: ["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.interactive as m; print(inspect.getsource(m.InteractiveSession.message_source)); print(inspect.getsource(m.InteractiveSession.settle_section)); print(inspect.getsource(m.InteractiveSession.finish_actions))"] — Inspect how the interactive session renders streamed replies
- search_files: "id"|"status"|"order" @ docs/program/tasks/20261226223742_stream-replies-agent-questions-interrupt.json — Check whether the stream-replies client task is complete
- search_files: "id"|"status"|"order" @ docs/program/tasks/20261226223742_perform-every-client-operation-over-the-.json — Check whether the client operations task is complete
- search_files: "id"|"status"|"order" @ docs/program/tasks/20261226223742_ship-the-sdk-with-the-forgel-code-instal.json — Check whether the installer task is complete
- run: ["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.project as m; print(inspect.getsource(m.project_names)); print(inspect.getsource(m.resolve))"] — Check how the client attributes streamed events to a project
- run: ['python3', '-c', "import sys; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); from forgel_code.project import project_names; print(project_names({'kind':'text','text':'hi'}))"] — Check project attribution of a text event without project fields
- search_files: progress|_ReplyOutput|kind.*text|live.*bool|attach|project @ src/forgel/forwarding.py — Check whether the daemon attaches project attribution to streamed progress
- search_files: progress|project|output|kind @ src/forgel/daemon_api.py — Check documented/implemented output progress projection
- search_files: "kind": "text"|kind.*text|live @ src/forgel — Find engine streamed text event construction
- read_file: docs/program/specs/20261226223742_stream-replies-agent-questions-interrupt.md — Read the client streaming task specification to understand the delivered contract
- run: ['python3', '-c', "import sys, inspect; sys.path.insert(0, '/Users/okalistratov/Documents/sites/code'); sys.path.insert(0, '/Users/okalistratov/Documents/sites/sdk'); import forgel_code.project as p; print(inspect.getsource(p.project_names))"] — Read project attribution helper used for streamed text events
- read_file: docs/program/specs/20261226223742_stream-replies-agent-questions-interrupt.md — Read the client streamed-reply requirements and acceptance
- search_files: "live"|kind.*text|text.*progress|project.*text|stream.*say @ tests — Check engine tests for the streamed text progress event contract
- read_file: tests/e2e/run_daemon_api_e2e.py — Check observed streamed text progress fields in the daemon API gate
- read_file: tests/test_daemon_questions_interrupt.py — Check unit expectations of streamed text progress
- read_file: tests/e2e/run_daemon_api_e2e.py — Read text progress parsing in daemon API gate
- list_files — List task records for this release
- search_files: 20261226223742_stream-replies @ . — Locate the stream-replies task record and state
- read_file: docs/program/tasks/20261226223742_stream-replies-agent-questions-interrupt.json — Check the status of the client streaming task
- read_file: docs/program/tasks/20261226223742_stream-replies-agent-questions-interrupt.json — Read the status and result of the streaming task
- read_file: docs/program/tasks/20261226223742_stream-replies-agent-questions-interrupt.json — Read the status and state history of the streaming task
- run: ["python3", "-c", "import pathlib; root=pathlib.Path('/Users/okalistratov/Documents/sites/code/forgel_code');\nfor p in root.glob('*.py'):\n text=p.read_text()\n if 'still open' in text or 'send the request again' in text:\n  print(p.name);\n  for i,l in enumerate(text.splitlines(),1):\n   if 'still open' in l or 'send the request again' in l: print(i,l.strip())"] — Find the client source of the resume failure message
- read_file: tests/e2e/run_client_terminal_e2e.py — Read command and slash scenario steps to compare resume behavior
- read_file: tests/e2e/run_client_terminal_e2e.py — Read slash scenario steps
- search_files: def command\( @ tests/e2e/run_client_terminal_e2e.py — Locate command scenario definition
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the command scenario implementation
- search_files: ^COMMAND\s*=|COMMAND_ANSWER|def request|resume @ tests/e2e/terminal_driver.py — Find command scenario constant and resume answer wording
- search_files: resumed|resume @ src/forgel/locales/en.json — Check engine resume answer wording
- search_files: def resume\(|client_resumed|cli_daemon_resumed|project= @ src/forgel/client_cli.py — Read engine resume operation output
- read_file: src/forgel/client_cli.py — Read resume operation implementation
- search_files: Check the engine|send the request again|still open @ tests/e2e/run_client_terminal_e2e.py — See if the error wording belongs to gate fixtures
- search_files: Check the engine @ . — Find the source of the failure wording in the project
- run: ['git', '-C', '../code', 'log', '--oneline', '-5'] — Check the client repository state for the delivered version
- run: ['git', '-C', '../code', 'status', '--short'] — Check client working tree state
- run: ["python3", "-c", "import sys,inspect; sys.path.insert(0,'/Users/okalistratov/Documents/sites/code'); sys.path.insert(0,'/Users/okalistratov/Documents/sites/sdk'); import forgel_code.commands as m; print(inspect.getsource(m.request)); print(m.COMMANDS if hasattr(m,'COMMANDS') else '')"] — Inspect client command request building for slash commands
- search_files: still open|request again|forgel-code status|work failed @ src/forgel/locales — Search engine messages for the observed failure wording
- search_files: forgel-code status|request again|still open @ src/forgel — Search engine source for the observed failure wording
- write_file: tests/_find_phrase.py — Locate the client failure wording to diagnose the command scenario
- run: ['python3', 'tests/_find_phrase.py'] — Search client repository text for the failure wording
- write_file: tests/_show_source.py — Inspect client forward-command handling and command definitions
- run: ['python3', 'tests/_show_source.py'] — Show client forward-command handling and command definitions
- search_files: COMMAND_OPERATION|command @ src/forgel/daemon_api.py — Check command operation argv handling in the daemon API
- read_file: src/forgel/daemon_api.py — Read command operation contract implementation
- read_file: src/forgel/daemon_api.py — Read argv construction for command operation
- read_file: src/forgel/daemon_api.py — Read command operation argv handling
- search_files: ### `command`|command` operation|argv` @ docs/daemon-api.md — Read documented command operation contract
- read_file: docs/daemon-api.md — Read command operation documented behavior
- write_file: tests/_list_release_tasks.py — List the status of every task of this release
- run: ['python3', 'tests/_list_release_tasks.py'] — Print current release task states
- read_file: src/forgel/session.py — Inspect engine session store helpers for direct inspection
- read_file: src/forgel/client_cli.py — Read engine active/session inspection operations
- search_files: def active_project|def active_work|get_session_project|def session_project|active_project @ src/forgel — Find direct engine functions for active and session project
- search_files: session_project_of|active_project_of|daemon_projects_of|engine_status_of @ tests — Find callers/tests of inspection helpers
- search_files: def db_path|db_path @ src/forgel/config.py — Confirm ledger database path
- search_files: def __init__.*read_only|read_only @ src/forgel/ledger.py — Check Ledger read-only constructor support
- read_file: src/forgel/project_resolution.py — Read active_project helper signature
- read_file: src/forgel/config.py — Confirm settings database filename
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import engine state readers for direct inspection without starting a daemon
- edit_file: tests/e2e/run_client_terminal_e2e.py — Read engine session and active state directly so inspections never start a daemon
- write_file: tests/_validate_gate.py — Validate the updated terminal gate against a temporary client with the observed defects patched
- edit_file: tests/_validate_gate.py — Use the real scenario name in validation
- run: ['python3', 'tests/_validate_gate.py'] — Run selected scenarios against a temporarily patched copy of the client
- write_file: tests/_show_installer.py — Check how the client installer obtains the real library offline
- run: ['python3', 'tests/_show_installer.py'] — Inspect the client installer's library provisioning behavior
- search_files: _daemon_surface_client_root|client_root =|scenario_daemon_command_surface @ tests/e2e/run_release_session_e2e.py — Find where the release-session gate prepares the client installation
- read_file: tests/e2e/run_release_session_e2e.py — Read release-session scenario setup for the client installation
- search_files: DaemonCommandSurfaceRun|_daemon_surface_client_root|daemon_command_surface @ tests — Find unit tests covering the release-session client installation
- search_files: FORGEL_SDK_SOURCE|FORGEL_CODE_SOURCE @ tests — Check tests expecting installer source configuration
- read_file: tests/test_project_test_environment.py — Read the unit test instantiating the daemon command surface run
- read_file: tests/test_daemon_command_surface_gate.py — Read tests around daemon command surface client root
- edit_file: tests/e2e/run_release_session_e2e.py — Locate the real library repository for the delivered client installer
- edit_file: tests/e2e/run_release_session_e2e.py — Supply the real library repository to the client installer offline
- edit_file: tests/_validate_gate.py — Run the whole declared terminal set during temporary validation
- run: ['python3', 'tests/_validate_gate.py'] — Validate all declared terminal scenarios against the temporarily patched client
- search_files: def live_progress|def live_activity|def task_list @ tests/e2e/run_client_terminal_e2e.py — Locate the three failing scenario implementations
- read_file: tests/e2e/run_client_terminal_e2e.py — Read live activity scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Read task list scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Read task_list scenario expectations
- read_file: tests/e2e/run_client_terminal_e2e.py — Read live_activity scenario beginning
- read_file: tests/e2e/run_client_terminal_e2e.py — Read live_progress answer settle check
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the verification-check part of live_activity
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the rest of live_activity checks
- read_file: tests/e2e/run_client_terminal_e2e.py — Read task_list remaining checks and detail expectations
- search_files: def indicator_text|def task_entries|def action_entries @ tests/e2e/run_client_terminal_e2e.py — Inspect task list and indicator parsers
- search_files: CURRENT_ACTION_LABEL|current action|indicator @ tests/e2e/run_client_terminal_e2e.py — Find indicator checks and helper definitions
- write_file: tests/_validate_detail.py — Capture full failed-check evidence for three scenarios against the patched client
- run: ['python3', 'tests/_validate_detail.py'] — Run the three scenarios with full failure evidence
- search_files: def _state_row|def _state_row|def live_state|def _last_release_stage @ tests/e2e/run_client_terminal_e2e.py — Inspect state row selection helper
- read_file: tests/e2e/run_client_terminal_e2e.py — Read state and indicator helper implementations
- search_files: def _state_row @ tests/e2e/run_client_terminal_e2e.py — Find _state_row implementation
- read_file: tests/e2e/run_client_terminal_e2e.py — Read _state_row implementation
- read_file: tests/e2e/run_client_terminal_e2e.py — Read live_state helper
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the state row helper body
- search_files: def wait_for @ tests/e2e/terminal_driver.py — Read Terminal.wait_for behavior
- read_file: tests/e2e/terminal_driver.py — Check wait_for loop
- read_file: tests/e2e/terminal_driver.py — Inspect deterministic bridge replies for check message
- search_files: action_args|"kind" == "action"|kind == "action"|runtime_ops @ src/forgel — Inspect how an action outcome is handled after a model reply
- search_files: task_qa|def run_operation @ src/forgel/runtime_ops.py — Check task_qa runtime operation behavior
- write_file: tests/_show_methods.py — Inspect client task list and current-action indicator handling
- run: ["python3", "tests/_show_methods.py"] — Show client method sources for task list and indicator
- write_file: tests/_show_source.py — Show client method sources for task list and indicator
- delete_file: tests/_show_methods.py — Remove an unused temporary inspection script
- run: ['python3', 'tests/_show_source.py'] — Show client method sources for task list and indicator
- write_file: tests/_show_source.py — Inspect client call and paint path for the task list
- run: ['python3', 'tests/_show_source.py'] — Show client call/paint methods
- edit_file: tests/_validate_detail.py — Trace bridge model replies during live_activity
- run: ['python3', 'tests/_validate_detail.py'] — Trace the verification-check request in live_activity
- edit_file: tests/_validate_detail.py — Log client stream events and final result during live_activity
- edit_file: tests/_validate_detail.py — Print the client event trace after live_activity
- edit_file: tests/_validate_detail.py — Remove verbose bridge debug output
- run: ['python3', 'tests/_validate_detail.py'] — Trace client stream events during live_activity
- edit_file: tests/e2e/run_client_terminal_e2e.py — Wait for the settled state after streamed answer text arrives
- edit_file: tests/e2e/run_client_terminal_e2e.py — Sample the task list more finely and wait for its indicator deterministically
- edit_file: tests/_validate_detail.py — Validate the adjusted live_progress and task_list sampling
- run: ['python3', 'tests/_validate_detail.py'] — Verify the two timing-sensitive scenarios against the patched client
- context_page: obs-369 page 2 — Check task_list scenario duration and pass evidence
- write_file: tests/_find_phrase.py — Find client indicator rendering code
- run: ['python3', 'tests/_find_phrase.py'] — List client indicator references
- write_file: tests/_show_source.py — Inspect how the client renders the indicator alongside the task list
- run: ["python3", "tests/_show_source.py"] — Read client indicator and task view rendering
- edit_file: tests/e2e/run_client_terminal_e2e.py — Observe the indicator during the task list command without missing it to a timing race
- edit_file: tests/e2e/run_client_terminal_e2e.py — Report indicator evidence observed while the task list was opened
- edit_file: tests/_validate_detail.py — Verify task list indicator observation
- run: ['python3', 'tests/_validate_detail.py'] — Run task_list against the patched client to check indicator observation
- delete_file: tests/_probe_paused.py — Remove a temporary probe script
- delete_file: tests/_probe_interactive.py — Remove a temporary probe script
- delete_file: tests/_find_phrase.py — Remove a temporary inspection script
- delete_file: tests/_show_source.py — Remove a temporary inspection script
- delete_file: tests/_show_installer.py — Remove a temporary inspection script
- delete_file: tests/_list_release_tasks.py — Remove a temporary inspection script
- delete_file: tests/_validate_gate.py — Remove a temporary validation script
- delete_file: tests/_validate_detail.py — Remove a temporary validation script
- edit_file: tests/test_client_path_gate.py — Add tests for the release-session client library provision
- edit_file: tests/test_client_path_gate.py — Type the fake subprocess callback in the new test
- run: ['python3', '-m', 'unittest', 'tests.test_client_path_gate', 'tests.test_project_test_environment', 'tests.test_daemon_command_surface_gate', '-v'] — Run the new tests and the release-session gate tests
- edit_file: environment.yaml — Describe the real library provision in the release-session gate
- edit_file: tests/e2e/README.md — Document the real library provision for the release-session scenario
- read_file: tests/e2e/README.md — Read release-session scenario description text
- edit_file: tests/e2e/README.md — Document the real library provision for the release-session scenario
- search_files: sys.argv|def main|scenario_selection @ tests/e2e/run_release_session_e2e.py — Check how to select one scenario of the release-session gate
- read_file: tests/e2e/run_release_session_e2e.py — Read release-session main argument handling
- run: ['env', 'FORGEL_E2E_SCENARIOS=daemon_command_surface', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Verify the release-session client installation with the real library supplied offline
- search_files: machine-readable JSON contract|say sends --text|engine receives --project|forgel-code say|passes `--project`|through its command line|engine command line @ tests/e2e/README.md — Check the gate documentation no longer describes the superseded client command-line path
- search_files: command line|machine-readable|forgel-code @ environment.yaml — Check the environment gate description is truthful
- search_files: _probe|_validate|_find_phrase|_show_source|_show_installer|_list_release @ tests — Confirm temporary development scripts are gone
- search_files: shlex\. @ tests/e2e/run_client_terminal_e2e.py — Check whether shlex is still used in the terminal gate
- search_files: json\. @ tests/e2e/run_client_terminal_e2e.py — Check json import usage
- search_files: head =|current action: |_indicator|frames @ tests/e2e/run_client_terminal_e2e.py — Review task list changes references
- run: ['python3', '-m', 'unittest', 'tests.test_client_path_gate', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_work_state', 'tests.test_environment', 'tests.test_e2e', 'tests.test_daemon_command_surface_gate', 'tests.test_project_test_environment'] — Run the affected unit tests after the final changes
