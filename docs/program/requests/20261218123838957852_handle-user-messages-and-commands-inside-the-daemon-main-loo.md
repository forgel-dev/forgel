# Feature: Handle user messages and commands inside the daemon main loop

## Document Information

| Field | Value |
|-------|-------|
| Feature | Handle user messages and commands inside the daemon main loop |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-18T12:38:38+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- The released engine command surface (src/forgel/cli.py, src/forgel/client.py) implements only starting a background daemon worker ('daemon --ensure'); no status or stop operation exists in the engine.
- The client repository (docs/engine-contract.md lines 464-484 and tests/stub_engine/install.sh lines 17-19) documents and stubs 'forgel daemon --status --json' (reports whether a worker runs and which engine copy it runs) and 'forgel daemon --stop --json' (ends the engine's own worker), which the client installer and its tests exercise (tests/test_install_engine.py line 186).

## Overview

The owner wants all message and command handling to live inside the daemon's own main loop. A user message must preempt any background agent work after the currently executing single step (one model call or one tool call, for every agent, not only the coding agent), hand control to the chat agent, which answers or routes the request to a task requirement change, a release replan, a roadmap entry or immediate sizing and planning, and then background work resumes. All command-line engine operations must also be forwarded to the daemon and processed in that same loop. Separately, the client installer expects the engine to report whether a background daemon worker runs and to stop it, while the released engine only starts one; that mismatch must be fixed so the shipped client installer works against the real engine.

## Product Intent

One engine daemon owns every user-facing interaction. Owner messages and command-line requests are not handled beside the daemon but inside its main loop: a message interrupts any background processing at a step boundary, the chat agent decides what the request is and routes it, and the interrupted work continues afterwards. The delivered client installer must work against the real engine rather than against a stub that implements daemon operations the engine lacks.

## User Experience

While a release or task is being worked on, the owner sends a message in the usual channel (chat or terminal client). The running agent finishes only the step it is in the middle of, background work pauses, and the chat agent handles the message: answers a question, rewrites a task's requirements, triggers a release replan, or records a new unrelated request on the roadmap or starts it when no release is active; afterwards the paused work continues. Any engine operation invoked from the command line is forwarded into the daemon's main loop and answered from there. The client installer, run against the installed engine, can query the daemon worker state and stop it and performs its installation flow without failing on missing operations.

## Roadmap

- None stated.

## Goals

- The engine and the delivered client agree on the daemon worker operations: querying whether a worker runs, stopping it, and starting it all work against the real engine and the client's checks pass against it.
- A user message interrupts any running agent's work at the next step boundary, is handled by the chat agent, and the interrupted work continues afterwards.
- The chat agent routes handled messages to the right outcome: direct answer, task requirement change, release replan, roadmap entry, or immediate sizing and planning.
- All engine operations invoked from the command line are executed in the daemon's main loop, with the command line only forwarding the request.

## Non-Goals

- Changing the roadmap, release pipeline stages or existing published releases.
- Redesigning the interactive client's terminal interface beyond the daemon worker operation mismatch.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-106 | The client installer 0.12.0 (and its tests with the stub engine installer) expect the engine to support daemon status and stop operations, while the real engine 0.12.0 only implements starting the daemon; this is a bug to fix so the shipped installer works with the real engine. | Owner's current message, item 1 |
| D-107 | Change the order and place of user message handling: all handlers must live inside the daemon, and a user message interrupts any background processing after the completion of one current step (a model call, a tool call, etc.), for ANY agent and not only the coding agent — finish ONE STEP, not the whole task, then hand control to the chat agent until it finishes handling the message. | Owner's current message, item 2 |
| D-108 | The chat agent decides where to route the message: answer immediately if it is a question; if it is a request to change a task's requirements, respec that task (then the current task continues if it was the current one, and a queued task stays queued while the coder returns to the current task); if it is a request to change the current release, replan the release; if it is a new request unrelated to the current release, either record it on the roadmap when an active release has work in progress, or hand it to work (sizing, planning, etc.) immediately when there is no current release. | Owner's current message, item 2 |
| D-109 | All other commands that currently go through the command-line interface must also live in one thread inside the daemon: all direct processing happens inside the daemon's main loop, and the command interface only forwards the call to it. | Owner's current message, item 3 |

## Functional Requirements

- **FR-1**: The engine provides the daemon worker operations the client installer and its checks expect: reporting whether a background worker is running and which engine copy it runs from, and stopping the worker the engine identifies as its own, in addition to starting one.
- **FR-2**: The delivered client installer and its checks work against the real engine for the daemon worker operations instead of relying on a stand-in that implements operations the engine lacks.
- **FR-3**: When a user message arrives while any agent is performing background work, the agent completes the single step it is currently executing (one model call or one tool call) and background processing is suspended; the chat agent then handles the message before background work resumes. This applies to every agent, not only the coding agent.
- **FR-4**: A step is a single model call or a single tool execution; the task being worked on is not abandoned or restarted because of the interruption, and it continues after the chat agent finishes handling the message.
- **FR-5**: The chat agent decides how to route each handled user message: a question is answered directly to the owner without changing work in progress.
- **FR-6**: When the user asks to change the requirements of a task, that task's requirements are rewritten; if it is the current task it continues its work afterwards, and if it is a queued task it stays in the queue while the current task's work resumes.
- **FR-7**: When the user asks for a change that belongs to the current release, the release is replanned with the added requirements, and the replan affects only that release.
- **FR-8**: When the user makes a new request unrelated to the current release: if an active release is in progress the request is recorded on the roadmap; if no release is active it is handed immediately to sizing and planning.
- **FR-9**: All other engine operations invoked through the command line are executed inside the daemon's main loop; the command line only forwards the invocation to the daemon and returns its outcome.

## User Stories

- As a project owner, I want to send a message while the daemon works on a task and get it handled promptly after the agent's current step, so I can ask, change requirements or steer work without stopping the release.
- As a project owner, I want the chat agent to route my message correctly (answer, requirement change, replan, roadmap entry, or immediate planning) so I do not need to know internal operations.
- As a project owner, I want the shipped client installer to talk to the real engine for daemon worker state and stop, so installation and update work without a stand-in implementing missing engine operations.
- As a project owner, I want every engine operation invoked from the command line to be processed inside the daemon so there is a single place where work is coordinated.

## Acceptance Criteria

- **AC-1**: With a running daemon working on a task, a user message sent mid-work is handled after the currently executing single step completes, not after the whole task finishes, and the task subsequently continues.
- **AC-2**: A user question sent during active work is answered by the chat agent while the work is suspended, and the work then resumes.
- **AC-3**: A user request to change a queued task's requirements rewrites that task's requirements, leaves it in the queue, and resumes the current task's work.
- **AC-4**: A user request to change the current release results in a replan confined to that release.
- **AC-5**: A new unrelated user request during an active release is recorded on the roadmap; when no release is active it is handed immediately to sizing and planning.
- **AC-6**: Every command-line engine operation is processed in the daemon's main loop, verified in a real run with a running daemon.
- **AC-7**: The client installer, run against the real installed engine, reports the worker state, stops a running worker determined to be the engine's own, and starts a worker, without failing on unknown operations.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- Changing the roadmap, release pipeline stages or existing published releases.
- Redesigning the interactive client's terminal interface beyond the daemon worker operation mismatch.
- Existing behavior of native tool calling for the coding agent, controller and chat agent stays in force.
- No hard limits or retry counters that interrupt the development loop may be introduced.
- Changes must not contradict recorded product decisions; a release replan triggered by a user message stays confined to the replanned release.
- The engine and client both belong to the same product; the engine must satisfy the contract the delivered client already relies on rather than the client being weakened to match a partial engine.

## Risks

- Interrupting arbitrary agents' steps may leave partial in-memory state; resumption after handling a message must be verified for every agent path.
- Moving command-line processing into the daemon's main loop can block message handling while a long operation runs; the single-loop design must keep user messages responsive at step boundaries.
- The client's stub-based checks may mask further contract mismatches between client installer and the real engine beyond the daemon operations.
- A release replan triggered by a user message may accidentally touch roadmap or other releases unless the confined replan behavior is preserved.

## Open Questions

- None.

## Assumptions

- A step is a single model call or a single tool execution inside the running agent; the interrupted agent continues its work after the chat agent finishes handling the message and its task stays in progress.
- The client's documented engine contract for the daemon worker operations (status reports whether a worker runs and which engine copy it runs, stop ends the engine's own worker) is the authoritative expectation the engine must satisfy.
- When the client installer performs its worker handling against the real engine, the engine is the side that is changed, not the client's documented contract.
- User messages that arrive while the chat agent is already handling a message are handled after the current handling completes.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-18 — Initial request recorded.
