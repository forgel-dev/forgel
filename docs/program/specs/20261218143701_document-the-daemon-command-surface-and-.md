# Task Spec: Document the daemon command surface and lifecycle operations

## Document Information

| Field | Value |
|-------|-------|
| Feature | Document the daemon command surface and lifecycle operations |
| Project | — |
| Task | `20261218143701_document-the-daemon-command-surface-and-` |
| Plan | `20261218141512_both-installers-create-their-own-isolate` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T14:37:01+00:00 |
| Source | Plan `20261218141512_both-installers-create-their-own-isolate` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine's public documentation still presents starting the daemon as its only daemon operation and says nothing about what happens to operations invoked from the command line when a daemon is or is not running. The delivered release keeps starting, stopping and reporting on the daemon process as direct operations and executes every other operation inside the running daemon, and the shipped interactive client already relies on those daemon operations. A reader of the public documentation therefore cannot learn the contract the released product honours, and existing statements contradict it.

**Outcome:** The engine's public documentation states the daemon command contract as delivered: every operation other than the daemon lifecycle operations is executed inside the running daemon while the command line only forwards the invocation and relays the daemon's outcome or error, starting, stopping and reporting on the daemon process remain direct operations because they control the daemon rather than being served by it, and a forwarded command that arrives while no daemon runs starts one first and completes through it. Existing statements that present starting as the only daemon operation are brought into line, the text describes behaviour and stable contracts only, and the change is documentation text alone, judged by reading it.

## Product Intent

One engine daemon owns every user-facing interaction: neither owner messages nor command-line requests are handled beside the daemon but inside its own processing, and the shipped client must work against the real engine rather than against a stand-in that implements operations the engine lacks. The public documentation must state that contract so that a user or another tool can rely on it without reading the code.

## User Experience

A reader of the engine's public documentation learns that one daemon does the work, that any operation invoked from the command line is carried out by that daemon and its result relayed back unchanged, that an invocation made with no daemon running starts one and still completes, and that starting, stopping and reporting on the daemon itself are performed directly because they control it rather than being served by it. The reader also learns what the state report answers and what stopping ends, so the behaviour of an installed engine and of the client that relies on those operations is predictable from the documentation alone.

## Roadmap

—

## Goals

- The public documentation states that every operation other than the daemon lifecycle operations is executed inside the running daemon and that the command line only forwards the invocation and relays its outcome.
- The public documentation states that starting, stopping and reporting on the daemon process are direct operations, and what each of them answers or ends.
- The public documentation states that a forwarded command arriving with no daemon running starts one and completes through it, and that a caller sees the same outcome either way.
- The documentation stays behaviour-and-contract only and consistent across the public documents, and the change alters documentation text alone.

## Non-Goals

- Changing engine behaviour, accepted operations, arguments, exit behaviour or the results callers receive
- Changing the interactive client, its installer, its checks or its own documentation
- Documenting volatile internals such as internal structure, timings, runtime bounds or local environment specifics
- Describing the later, separately planned behaviour of interrupting background work at a step boundary and of routing owner messages through the chat agent

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-109: all commands that currently go through the command-line interface live in one thread inside the daemon — all direct processing happens inside the daemon and the command interface only forwards the call to it. | Recorded user decision log, D-109 (owner's message, item 3 of the request to handle user messages and commands inside the daemon) |
| — | D-106: the client installer and its checks expect the engine to support reporting the daemon's state and stopping it, while the real engine only implements starting it; this is a bug to fix so the shipped installer works with the real engine. | Recorded user decision log, D-106 (owner's message, item 1 of the same request) |
| — | Start a daemon, lifecycle stays direct: a forwarded command always runs inside the daemon, and when none is running the engine starts one first and the command completes through it, while starting, stopping and reporting on the daemon process itself remain direct operations because they control the daemon rather than being served by it. | Owner's recorded answer to question q-8399274988fb, cited in the release plan notes |

## Functional Requirements

- **FR-1**: [Commands executed inside the daemon] The public documentation states that every engine operation invoked from the command line other than the daemon lifecycle operations is executed inside the running daemon, and that the command line only forwards the invocation to the daemon and relays its outcome.
- **FR-2**: [Commands executed inside the daemon] The documentation states that a caller of a forwarded operation receives the daemon's own outcome unchanged — its reply, or its failure with the reason — and that a failed operation is reported as a failure rather than a silent or partial success, whether a daemon was already running or the invocation started one.
- **FR-3**: [Commands executed inside the daemon] The documentation states that a forwarded command arriving while no daemon is running starts one first and completes through it, so a caller needs no separate start step and no manual setup.
- **FR-4**: [Daemon lifecycle operations stay direct] The documentation states that starting the daemon, stopping it and reporting on it are direct operations that are not forwarded into the daemon, and gives the reason: they control the daemon rather than being served by it.
- **FR-5**: [Daemon lifecycle operations stay direct] The documentation states what reporting on the daemon answers — whether a daemon is running and which installed engine copy it runs from — and what stopping does: it ends the daemon the engine identifies as its own, so one daemon serves the project afterwards.
- **FR-6**: [Daemon lifecycle operations stay direct] No public engine document still presents starting a daemon as its only daemon operation; every statement about the daemon command surface reflects the complete set of lifecycle operations the delivered release provides.
- **FR-7**: [Documentation quality and reader completeness] The documentation describes behaviour and stable contracts only, and stays free of volatile internal detail such as internal structure, algorithm steps, timings, runtime bounds or local environment specifics.
- **FR-8**: [Documentation quality and reader completeness] Every public engine document that describes the daemon command surface states the same contract, with no contradiction between documents and no statement left behind from the earlier surface.
- **FR-9**: [Documentation quality and reader completeness] A reader of the public documentation alone can determine which daemon operations are direct, which operations are served by the daemon, what a caller receives back, and what happens when a command arrives while no daemon runs.
- **FR-10**: [Documentation text only] The change is documentation text only: nothing about the engine's observable behaviour, accepted operations, arguments, exit behaviour or the results callers receive differs before and after it.

## User Stories

- As a project owner I want the engine's public documentation to state that one daemon does the work and that operations invoked from the command line are carried out by it, so that I can rely on a single place where work is coordinated without reading the code.
- As a project owner I want the documentation to say that starting, stopping and inspecting the daemon stay direct operations and what each reports, so that the described behaviour matches the installed product and the client that relies on it.
- As a project owner I want the documented contract to be free of volatile implementation detail and consistent wherever it appears, so that it stays true as the code changes.

## Acceptance Criteria

- **AC-1**: [Commands executed inside the daemon] A reader confirms from the documentation that operations other than the daemon lifecycle operations are executed inside the running daemon, and that the command line only forwards the invocation and relays its outcome.
- **AC-2**: [Commands executed inside the daemon] The documentation states that a forwarded operation yields the same observable outcome for the caller whether or not a daemon was already running, that an invocation with no daemon running starts one and completes through it, and that a failed operation is shown as failing with its reason.
- **AC-3**: [Daemon lifecycle operations stay direct] The documentation names starting, stopping and reporting on the daemon process as direct operations, gives the reason they stay direct, states what reporting answers and what stopping ends, and no public document presents starting as the only daemon operation.
- **AC-4**: [Documentation quality and reader completeness] The documentation contains no volatile internal detail, and no two public engine documents state conflicting contracts for the daemon command surface.
- **AC-5**: [Documentation quality and reader completeness] A reader who reads only the public documentation can determine which daemon operations are direct, which operations are served by the daemon, what a caller receives back, and what happens when a command arrives while no daemon runs.
- **AC-6**: [Documentation text only] The change contains documentation text only: nothing about the engine's observable behaviour, accepted operations, arguments, exit behaviour or outputs differs before and after.

## Work Packages

### 1. Commands executed inside the daemon
- [Commands executed inside the daemon] The public documentation states that every engine operation invoked from the command line other than the daemon lifecycle operations is executed inside the running daemon, and that the command line only forwards the invocation to the daemon and relays its outcome.
- [Commands executed inside the daemon] The documentation states that a caller of a forwarded operation receives the daemon's own outcome unchanged — its reply, or its failure with the reason — and that a failed operation is reported as a failure rather than a silent or partial success, whether a daemon was already running or the invocation started one.
- [Commands executed inside the daemon] The documentation states that a forwarded command arriving while no daemon is running starts one first and completes through it, so a caller needs no separate start step and no manual setup.
- [Commands executed inside the daemon] A reader confirms from the documentation that operations other than the daemon lifecycle operations are executed inside the running daemon, and that the command line only forwards the invocation and relays its outcome.
- [Commands executed inside the daemon] The documentation states that a forwarded operation yields the same observable outcome for the caller whether or not a daemon was already running, that an invocation with no daemon running starts one and completes through it, and that a failed operation is shown as failing with its reason.

### 2. Daemon lifecycle operations stay direct
- [Daemon lifecycle operations stay direct] The documentation states that starting the daemon, stopping it and reporting on it are direct operations that are not forwarded into the daemon, and gives the reason: they control the daemon rather than being served by it.
- [Daemon lifecycle operations stay direct] The documentation states what reporting on the daemon answers — whether a daemon is running and which installed engine copy it runs from — and what stopping does: it ends the daemon the engine identifies as its own, so one daemon serves the project afterwards.
- [Daemon lifecycle operations stay direct] No public engine document still presents starting a daemon as its only daemon operation; every statement about the daemon command surface reflects the complete set of lifecycle operations the delivered release provides.
- [Daemon lifecycle operations stay direct] The documentation names starting, stopping and reporting on the daemon process as direct operations, gives the reason they stay direct, states what reporting answers and what stopping ends, and no public document presents starting as the only daemon operation.

### 3. Documentation quality and reader completeness
- [Documentation quality and reader completeness] The documentation describes behaviour and stable contracts only, and stays free of volatile internal detail such as internal structure, algorithm steps, timings, runtime bounds or local environment specifics.
- [Documentation quality and reader completeness] Every public engine document that describes the daemon command surface states the same contract, with no contradiction between documents and no statement left behind from the earlier surface.
- [Documentation quality and reader completeness] A reader of the public documentation alone can determine which daemon operations are direct, which operations are served by the daemon, what a caller receives back, and what happens when a command arrives while no daemon runs.
- [Documentation quality and reader completeness] The documentation contains no volatile internal detail, and no two public engine documents state conflicting contracts for the daemon command surface.
- [Documentation quality and reader completeness] A reader who reads only the public documentation can determine which daemon operations are direct, which operations are served by the daemon, what a caller receives back, and what happens when a command arrives while no daemon runs.

### 4. Documentation text only
- [Documentation text only] The change is documentation text only: nothing about the engine's observable behaviour, accepted operations, arguments, exit behaviour or the results callers receive differs before and after it.
- [Documentation text only] The change contains documentation text only: nothing about the engine's observable behaviour, accepted operations, arguments, exit behaviour or outputs differs before and after.

## End-to-end Scope

—

## Scope Boundaries

- The engine's public documentation that describes the daemon command surface and the daemon lifecycle operations
- Correcting existing statements that present starting a daemon as its only operation so they reflect the full set of lifecycle operations the delivered release provides
- Stating which operations are executed inside the daemon, how the command line relays their outcome, and what happens when a forwarded command arrives with no daemon running
- Keeping the text free of volatile internal detail and consistent wherever the same surface is described
- Changing engine behaviour, accepted operations, arguments, exit behaviour or the results callers receive
- Changing the interactive client, its installer, its checks or its own documentation
- Documenting volatile internals such as internal structure, timings, runtime bounds or local environment specifics
- Describing the later, separately planned behaviour of interrupting background work at a step boundary and of routing owner messages through the chat agent

## Risks

- The written contract could drift from what the delivered release actually does; the stated contract has to be compared against the delivered behaviour rather than accepted as plausible prose.
- The contract is spread across several public documents; updating one while an older statement survives elsewhere leaves a contradiction between them.
- Including implementation detail turns stable documentation into a copy of the current code, which is itself a documentation defect.
- Writing the contract before the release's behaviour is in place would state a contract the engine does not honour, so this work follows the behaviour work of the same release.

## Open Questions

- None.

## Assumptions

- By the time this documentation work runs, the release has already delivered the daemon lifecycle operations and the execution of all other operations inside the daemon, so the documentation describes existing behaviour rather than announcing future behaviour.
- The contract belongs in the public documentation a reader already consults for the engine's daemon and operation surface; no separate publication channel is introduced, because a reader of that documentation must be able to find the contract.
- Reporting on the daemon answers whether a daemon is running and which installed engine copy it runs from, and stopping ends the daemon the engine identifies as its own — these are the stable properties the delivered client relies on, so they are stated as the contract.
- Earlier text that told a caller to ask the engine to start a daemon before a request that changes work is corrected to say that a forwarded command starts one when none is running, while starting, stopping and reporting remain available as direct operations.

## Related Documents

- README.md
- docs/engine-behaviour.md
- docs/install.md
- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification: documenting the daemon command surface and lifecycle operations in the engine's public documentation, text-only and judged by reading it.
- 1.1.0 — respec after review: requirements and acceptance regrouped into cohesive work packages of at most four acceptance criteria each, implementation detail removed from every requirement-side field.
- 1.2.0 — work packages given explicit titles.
- 1.3.0 — respec after review: every mention of automated checks, guards or assertions of documentation removed from requirements, acceptance, constraints, goals, risks, user stories and non-goals; the specification now states documentation text only, judged by reading it.
