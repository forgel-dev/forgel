# Agent Run: Document the daemon command surface and lifecycle operations

- Task: `20261218143701_document-the-daemon-command-surface-and-`
- Status: `done`
- Repository: `main`
- Steps: 39
- Finished: 2026-12-18T16:52:48+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The direct operations named in the delivered engine (src/forgel/forwarding.py DIRECT_COMMANDS) are the daemon lifecycle operation, the version and cost reports, and the long-lived sessions chat, telegram, serve and live; every other operation is daemon-served.
- Documentation-only change: verified by review, with no test command per D-106 (no automated check reads documentation).

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 39
- Estimated input tokens (all calls): 2169491
- Provider input/output tokens: 2436470 / 25548
- Provider cache hit/miss tokens: 2313344 / 123126
- Estimated prompt at the end: 61581 tokens
- State: not needed

## Specification (`docs/program/specs/20261218143701_document-the-daemon-command-surface-and-.md`)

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
| Created | 2026-12-18T16:51:25+00:00 |
| Source | Plan `20261218141512_both-installers-create-their-own-isolate` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The public engine documentation claims a blanket contract the delivered engine does not honour: it says that every operation invoked from the parameterized command surface, other than the daemon lifecycle operations, is carried out inside the running daemon. In the delivered engine, besides the daemon lifecycle operations, some operations stay direct in the invoking process — the pure version and cost reports, which must work before any setup and must never start a daemon, and the long-lived interactive and server sessions, which hold an ongoing connection rather than being a one-shot request. A reader therefore cannot tell from the public text which operations are direct and which are served by the daemon, and the documents disagree with the product and with each other.

**Outcome:** The public engine documentation states the contract the delivered engine honours: an operation served by the daemon is carried out inside the running daemon and the invoked surface only passes the invocation on and relays the outcome or failure; the daemon lifecycle operations stay direct because they control the daemon rather than being served by it, with what each of them answers; the remaining direct operations stay direct in the invoking process, with the reason for each class; what a caller receives in each case; and that a forwarded operation arriving while no daemon runs has one started first and completes through it with the same observable outcome. From the public text alone a reader can determine which operations are direct and which are served by the daemon, and no public engine document claims a contract that contradicts delivered behaviour or another statement in the same document.

## Product Intent

Forgel runs coordinated work inside its daemon, so user-facing operations are served there while the parameterized command surface is a thin forwarder; at the same time some operations cannot be served by the daemon and still be usable, and the documentation must describe the surface honestly so a user or another program knows where an operation's outcome is produced and what it receives back.

## User Experience

A person reading the engine's public documentation can tell, for any operation they are about to invoke, whether its outcome is produced inside the running daemon or directly in the process they start, what they will receive back in each case, and what happens if no daemon is running. Nothing in the documentation promises behaviour the engine does not deliver, and nothing in it reads differently in two places.

## Roadmap

—

## Goals

- The public engine documentation states the contract the delivered engine honours: daemon-served operations are carried out inside the running daemon with the invoked surface forwarding and relaying, and a forwarded operation with no daemon running starts one and completes through it with the same observable outcome.
- The documentation names the operations that stay direct, gives the reason for each class, and states what each of them answers.
- A reader can determine from the public text alone, for every operation the engine offers, whether its outcome is produced directly in the invoking process or inside the daemon, and what the caller receives in either case.
- No public engine document claims a blanket rule that contradicts delivered behaviour or another statement in the same documents, and the description introduces no detail that changes with the implementation.

## Non-Goals

- Any change to the engine's delivered behaviour, including moving direct operations into the daemon or moving daemon-served operations to the invoking process.
- Changing the operations the engine offers, the arguments they accept or the result callers read.
- Describing the daemon's internals, timing, runtime bounds, local environment or other detail that changes with the implementation.
- Redesigning or re-describing the separate interactive client's screen, keyboard handling, installer or release.
- Describing interruption of background work by user messages or the chat agent's routing of them: that is a separate later release.
- Adding, keeping or requiring any automated check that reads a documentation file.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | All other operations that go through the parameterized command surface live inside the daemon: direct processing happens in the daemon's main loop and the invoked surface only forwards the call to it. | D-109, owner's message, item 3 |
| — | The engine must support reporting on the background daemon and stopping the daemon the engine identifies as its own, in addition to starting one; the shipped installer's reliance on these operations is a bug to fix on the engine's side. | D-106, owner's message, item 1 |
| — | Automated checks that read documentation text are forbidden by the project's process rules; correctness of documentation is judged by reading it. | D-023, owner's message about the documentation check |
| — | The base parameterized command surface stays in the engine; the separate interactive client replaces the interactive chat mode. | D-003, owner's message |
| — | Every client-facing operation is a parameterized operation whose caller reads one stable, machine-readable result, and the active project is an engine-side session with a default key. | D-007, owner accepted the proposal |

## Functional Requirements

- **FR-1**: [Forwarded operations] The public engine documentation states that an operation served by the daemon is carried out inside the running daemon, and that the parameterized surface a caller invokes only passes the request on and relays the daemon's outcome unchanged — its reply, or its failure together with the reason.
- **FR-2**: [Forwarded operations] The documentation states that a failed forwarded operation reaches the caller as a failure with its reason, never as a silent or partial success.
- **FR-3**: [Forwarded operations] The documentation states that a forwarded operation arriving while no daemon runs has one started first and completes through it, so a caller needs no separate start step and sees the same observable outcome whether or not a daemon was already running.
- **FR-4**: [Direct operations] The documentation states that the daemon lifecycle operations are carried out directly in the invoking process and gives the reason: they control the daemon rather than being served by it.
- **FR-5**: [Direct operations] The documentation states what each daemon lifecycle operation answers: running the daemon in the foreground; starting a background daemon only when none is running and reporting the daemon it started; reporting whether a daemon is running and which installed engine copy it runs from; and ending the daemon the engine identifies as its own, so that one daemon serves the project afterwards.
- **FR-6**: [Direct operations] The documentation states that the remaining direct operations stay direct in the invoking process and gives the reason for each class: pure reports that must work before any setup and must never start a daemon — the version report and the cost report — and the long-lived interactive and server sessions, which hold an ongoing connection instead of a one-shot request.
- **FR-7**: [Classification and caller outcome] The documentation is explicit enough that a reader determines, for every operation the engine offers, whether its outcome is produced directly in the invoking process or inside the daemon.
- **FR-8**: [Classification and caller outcome] The documentation states what a caller receives in each case: for a daemon-served operation the daemon's reply or its reason-carrying failure relayed on; for a lifecycle operation its own reported result, namely the started daemon's identity, the running state together with the engine copy in use, or the outcome of stopping; for a pure report the report's own value; and for a long-lived session that session's own continuous output for as long as it lasts.
- **FR-9**: [Classification and caller outcome] The documentation states that forwarding changes nothing a caller observes: the operations offered, the arguments each accepts and the single result a call yields stay exactly as described, so what a caller reads is unaffected by where an outcome was produced.
- **FR-10**: [Consistency] No public engine document states or implies that every operation other than the daemon lifecycle operations is carried out inside the daemon, and none says that a pure report or a long-lived interactive or server session is served by the daemon.
- **FR-11**: [Consistency] Every public engine document that says where an operation's outcome is produced states the same contract, and no such statement contradicts another statement in the same document.
- **FR-12**: [Consistency] The text describes the delivered behaviour as it is and introduces no detail that changes with the implementation; where an existing description carries such a detail, the detail is removed rather than matched by changing behaviour.

## User Stories

- As a project owner reading the engine documentation, I want to know for each operation whether it runs inside the running daemon or directly in the process I start, so that I understand what happens when I invoke it and what I get back.
- As someone driving the engine from a script, I want the documented caller view to stay the same regardless of where an operation's outcome is produced, so that forwarding never changes what I read.
- As a project owner, I want the documentation to say plainly that starting, reporting on and stopping the daemon are direct operations that control it, so that I do not expect a stopped daemon to answer them.
- As a project owner, I want the documentation to say that a forwarded operation with no daemon running starts one and completes through it, so that I do not look for a separate start step.
- As a project owner, I want the documentation to state why the version and cost reports and the long-lived sessions stay direct, so that the exception reads as a deliberate contract rather than an omission.

## Acceptance Criteria

- **AC-1**: [Forwarded operations] By reading the public engine text, a reviewer confirms that an operation served by the daemon is described as carried out inside the running daemon and the invoked surface as only passing the request on and relaying the outcome unchanged, including a failure with the reason.
- **AC-2**: [Forwarded operations] Reading the text, a reviewer confirms the stated outcome when a forwarded operation arrives while no daemon runs: one is started first, the operation completes through it, no separate start step is needed, and the observable outcome is the same as when a daemon was already running.
- **AC-3**: [Forwarded operations] Reading the text, a reviewer finds no statement presenting a failed forwarded operation as a success, a silent success or a partial success.
- **AC-4**: [Direct operations] Reading the text, a reviewer confirms which operations stay direct in the invoking process and the reason given for each class — lifecycle control, pure reports needed before setup that never start a daemon, and long-lived interactive and server sessions — and that the lifecycle operations are described as controlling the daemon rather than being served by it.
- **AC-5**: [Direct operations] Reading the text, a reviewer confirms what each daemon lifecycle operation answers: the daemon running in the foreground, a background daemon started only when none runs with the daemon it started reported, whether a daemon runs and which installed engine copy it runs from, and the engine's own daemon ended so that one daemon serves the project afterwards.
- **AC-6**: [Direct operations] For every operation of the documented surface, a reviewer can point to the public text that places it either in the invoking process or inside the daemon, and finds no operation left unclassified.
- **AC-7**: [Classification and caller outcome] Reading the text, a reviewer confirms what a caller receives in each case: the daemon's reply or its reason-carrying failure relayed on for daemon-served operations, the operation's own reported result for lifecycle operations, the report's value directly for pure reports, and the session's own continuous output for the duration of a long-lived session.
- **AC-8**: [Classification and caller outcome] Reading the text, a reviewer confirms the stated guarantee that forwarding leaves a caller's view unchanged: the operations offered, the arguments each accepts and the single result a call yields remain as described.
- **AC-9**: [Consistency] Reviewing the public engine documents, a reviewer finds no statement that every operation other than the daemon lifecycle operations is carried out inside the daemon, and no statement that a pure report or a long-lived interactive or server session is served by the daemon.
- **AC-10**: [Consistency] Reviewing the public engine documents side by side, a reviewer confirms that all statements about where an operation's outcome is produced say the same thing, and that none contradicts another statement in the same document.
- **AC-11**: [Consistency] Reviewing the text, a reviewer confirms that the described contract matches what the delivered engine does, and that no requirement, claim or wording asks the engine to change.
- **AC-12**: [Consistency] Reviewing the text, a reviewer finds that it describes behaviour and stable contracts only and introduces no detail that changes with the implementation, such as internal structure, timings, runtime bounds or local environment specifics.

## Work Packages

### 1. Forwarded operations served inside the daemon
- [Forwarded operations] The public engine documentation states that an operation served by the daemon is carried out inside the running daemon, and that the parameterized surface a caller invokes only passes the request on and relays the daemon's outcome unchanged — its reply, or its failure together with the reason.
- [Forwarded operations] The documentation states that a failed forwarded operation reaches the caller as a failure with its reason, never as a silent or partial success.
- [Forwarded operations] The documentation states that a forwarded operation arriving while no daemon runs has one started first and completes through it, so a caller needs no separate start step and sees the same observable outcome whether or not a daemon was already running.
- [Forwarded operations] By reading the public engine text, a reviewer confirms that an operation served by the daemon is described as carried out inside the running daemon and the invoked surface as only passing the request on and relaying the outcome unchanged, including a failure with the reason.
- [Forwarded operations] Reading the text, a reviewer confirms the stated outcome when a forwarded operation arrives while no daemon runs: one is started first, the operation completes through it, no separate start step is needed, and the observable outcome is the same as when a daemon was already running.
- [Forwarded operations] Reading the text, a reviewer finds no statement presenting a failed forwarded operation as a success, a silent success or a partial success.

### 2. Direct operations and what each answers
- [Direct operations] The documentation states that the daemon lifecycle operations are carried out directly in the invoking process and gives the reason: they control the daemon rather than being served by it.
- [Direct operations] The documentation states what each daemon lifecycle operation answers: running the daemon in the foreground; starting a background daemon only when none is running and reporting the daemon it started; reporting whether a daemon is running and which installed engine copy it runs from; and ending the daemon the engine identifies as its own, so that one daemon serves the project afterwards.
- [Direct operations] The documentation states that the remaining direct operations stay direct in the invoking process and gives the reason for each class: pure reports that must work before any setup and must never start a daemon — the version report and the cost report — and the long-lived interactive and server sessions, which hold an ongoing connection instead of a one-shot request.
- [Direct operations] Reading the text, a reviewer confirms which operations stay direct in the invoking process and the reason given for each class — lifecycle control, pure reports needed before setup that never start a daemon, and long-lived interactive and server sessions — and that the lifecycle operations are described as controlling the daemon rather than being served by it.
- [Direct operations] Reading the text, a reviewer confirms what each daemon lifecycle operation answers: the daemon running in the foreground, a background daemon started only when none runs with the daemon it started reported, whether a daemon runs and which installed engine copy it runs from, and the engine's own daemon ended so that one daemon serves the project afterwards.
- [Direct operations] For every operation of the documented surface, a reviewer can point to the public text that places it either in the invoking process or inside the daemon, and finds no operation left unclassified.

### 3. Determinable classification and caller outcome
- [Classification and caller outcome] The documentation is explicit enough that a reader determines, for every operation the engine offers, whether its outcome is produced directly in the invoking process or inside the daemon.
- [Classification and caller outcome] The documentation states what a caller receives in each case: for a daemon-served operation the daemon's reply or its reason-carrying failure relayed on; for a lifecycle operation its own reported result, namely the started daemon's identity, the running state together with the engine copy in use, or the outcome of stopping; for a pure report the report's own value; and for a long-lived session that session's own continuous output for as long as it lasts.
- [Classification and caller outcome] The documentation states that forwarding changes nothing a caller observes: the operations offered, the arguments each accepts and the single result a call yields stay exactly as described, so what a caller reads is unaffected by where an outcome was produced.
- [Classification and caller outcome] Reading the text, a reviewer confirms what a caller receives in each case: the daemon's reply or its reason-carrying failure relayed on for daemon-served operations, the operation's own reported result for lifecycle operations, the report's value directly for pure reports, and the session's own continuous output for the duration of a long-lived session.
- [Classification and caller outcome] Reading the text, a reviewer confirms the stated guarantee that forwarding leaves a caller's view unchanged: the operations offered, the arguments each accepts and the single result a call yields remain as described.
- [Consistency] Reviewing the public engine documents, a reviewer finds no statement that every operation other than the daemon lifecycle operations is carried out inside the daemon, and no statement that a pure report or a long-lived interactive or server session is served by the daemon.

### 4. Consistency across public documents without implementation detail
- [Consistency] No public engine document states or implies that every operation other than the daemon lifecycle operations is carried out inside the daemon, and none says that a pure report or a long-lived interactive or server session is served by the daemon.
- [Consistency] Every public engine document that says where an operation's outcome is produced states the same contract, and no such statement contradicts another statement in the same document.
- [Consistency] The text describes the delivered behaviour as it is and introduces no detail that changes with the implementation; where an existing description carries such a detail, the detail is removed rather than matched by changing behaviour.
- [Consistency] Reviewing the public engine documents side by side, a reviewer confirms that all statements about where an operation's outcome is produced say the same thing, and that none contradicts another statement in the same document.
- [Consistency] Reviewing the text, a reviewer confirms that the described contract matches what the delivered engine does, and that no requirement, claim or wording asks the engine to change.
- [Consistency] Reviewing the text, a reviewer finds that it describes behaviour and stable contracts only and introduces no detail that changes with the implementation, such as internal structure, timings, runtime bounds or local environment specifics.

## End-to-end Scope

—

## Scope Boundaries

- Making the public engine documentation state the delivered contract of where an operation's outcome is produced and what the caller receives back.
- Stating explicitly which operations stay direct and why, including the daemon lifecycle operations, the pure version and cost reports, and the long-lived interactive and server sessions.
- Removing or correcting every statement in the public engine documentation that claims a blanket rule contradicting the delivered behaviour.
- Stating what each direct operation answers and what a caller receives from a forwarded operation, including the outcome when a forwarded operation arrives while no daemon runs.
- Keeping the description consistent across the public documents that say where an operation's outcome is produced.
- Any change to the engine's delivered behaviour, including moving direct operations into the daemon or moving daemon-served operations to the invoking process.
- Changing the operations the engine offers, the arguments they accept or the result callers read.
- Describing the daemon's internals, timing, runtime bounds, local environment or other detail that changes with the implementation.
- Redesigning or re-describing the separate interactive client's screen, keyboard handling, installer or release.
- Describing interruption of background work by user messages or the chat agent's routing of them: that is a separate later release.
- Adding, keeping or requiring any automated check that reads a documentation file.

## Risks

- The recorded owner decision that all other operations of the command surface live inside the daemon is literally broader than the delivered engine. A gate could read an honest description of the delivered direct operations as contradicting that decision; the tension is reported here, but the gate may still treat it as a question for the owner.
- The blanket claim that every operation other than the lifecycle ones is carried out inside the daemon may be repeated in more than one public engine document and in more than one place in the same document; missing one occurrence leaves the documents contradicting each other.
- Describing the classification can slide into describing how forwarding is done, how long a call waits or how the daemon's exclusivity behaves — details that change with the implementation and that a reviewer would report as a documentation defect.
- A reviewer may ask for a mechanical check of the wording; the project's rules forbid checks that read documentation, and the answer is a reading by review.
- Documenting only the delivered behaviour without making the direct operations explicit would reopen the same defect in a milder form: a reader would still be unable to tell which category an operation belongs to.

## Open Questions

- None.

## Assumptions

- The delivered engine behaves as the defect describes: daemon-served operations are carried out inside the running daemon with the invoked surface forwarding and relaying; the daemon lifecycle operations stay direct; the pure version and cost reports stay direct in the invoking process and never start a daemon; the long-lived interactive and server sessions stay direct and hold an ongoing connection.
- The lifecycle operations are the ones that run the daemon in the foreground, start a background daemon only when none runs, report on the running daemon, and stop the engine's own daemon; the engine's side of reporting on and stopping a background daemon is already in place, so describing it states delivered behaviour rather than a promise.
- The pure reports whose reason for staying direct is stated are the version report and the cost report, and the long-lived sessions are the interactive terminal session and the streaming session the engine itself offers.
- Where an existing public document already states part of the contract correctly, that statement may stay as written; only inaccurate, incomplete or blanket statements need correcting.
- The reader is taken to be someone reading the engine's public documentation of its operation surface, so the classification must be recoverable from that documentation alone.
- Where the documented contract and a recorded owner decision differ in literal breadth, the owner's decision stays on record and the documentation describes the delivered engine.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- README.md
- AGENTS.md
- FORGEL.md
- PLAN.md

## Revision History

- 1.0.0 — Initial specification.
- 1.0.1 — Rewritten after the review rejection: the earlier version required documenting a blanket rule that every non-lifecycle operation is carried out inside the daemon. The specification now requires the contract the delivered engine actually honours — forwarded operations served inside the daemon, the daemon lifecycle operations direct with what each answers, the remaining direct operations with their reasons, what a caller receives in each case, the outcome when a forwarded operation arrives with no daemon running, and a public text from which the reader can determine each operation's category without any contradicting statement.
- 1.0.2 — Grouped requirements and acceptance into four cohesive work packages of three acceptance criteria each; restated requirements, acceptance, constraints, goals, user stories, risks and assumptions in observable terms without implementation detail.
- 1.0.3 — Every work package now carries its title; wording of the direct-session classes kept purely behavioural.


## Summary

Corrected the public engine documentation to describe the delivered contract instead of the over-broad blanket claim. README.md and docs/engine-behaviour.md now state that an operation served by the daemon is executed inside the running daemon and the command line only forwards it and relays the daemon's outcome unchanged (reply or reason-carrying failure, never a silent or partial success), that a forwarded command arriving with no daemon running starts one first and completes through it with the same observable outcome and no separate start step, and they list the operations that stay direct in the invoking process with the reason for each class: the daemon lifecycle operations (foreground run, background start only when none runs reporting the daemon it started, status reporting running state and installed engine copy, stop ending the engine's own daemon so one serves the project), the pure version and cost reports (must work before setup and never start a daemon), and the long-lived interactive and server sessions (chat, telegram, serve, live — ongoing connection with continuous output). Each case states what the caller receives, forwarding is documented as leaving the offered operations, accepted arguments and single call result unchanged, and the acceptance section of docs/engine-behaviour.md carries the same contract. docs/install.md remains consistent with direct lifecycle operations. Documentation text only; no code or behaviour changed and no documentation-reading test was added.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `docs/engine-behaviour.md`
- `docs/install.md`

## Commands

- `["python3", "-c", "import sys; sys.path.insert(0,'src'); from forgel import cli, client; print(cli._operation_names(cli.build_parser())); print(sorted(client.CLIENT_COMMANDS)); print(sorted(client.JSON_COMMANDS))"]` → exit 0

## Final Test Output

```
not run
```

## Actions

- read_file: src/forgel/forwarding.py
- search_files: daemon|forward|DIRECT|lifecycle @ README.md
- read_file: README.md
- search_files: daemon|forward|lifecycle|version|cost|serve|live|chat|telegram @ docs/engine-behaviour.md
- read_file: docs/engine-behaviour.md
- search_files: daemon|forward|direct|lifecycle|version|cost|live|serve|chat|telegram @ docs/install.md
- run: ['python3', '-c', "import sys; sys.path.insert(0,'src'); from forgel import cli, client; print(cli._operation_names(cli.build_parser())); print(sorted(client.CLIENT_COMMANDS)); print(sorted(client.JSON_COMMANDS))"] — enumerate the operations the engine offers to classify them accurately
- search_files: cost|serve|telegram|chat @ README.md
- search_files: def cmd_chat|def cmd_serve|def cmd_telegram|def cmd_live|def cmd_cost|def cmd_version @ src/forgel
- read_file: README.md
- read_file: src/forgel/cli.py
- read_file: src/forgel/cli.py
- search_files: def _cmd_version|"version"|"cost"|"live" @ src/forgel/cli.py
- search_files: forward|inside the (running )?daemon|daemon lifecycle|executed inside|carried out @ . *.md
- search_files: live|serve|telegram|chat @ src/forgel/client.py
- search_files: ^def live|^def serve|def client_live @ src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- search_files: def cmd_daemon|def _daemon @ src/forgel/cli.py
- read_file: src/forgel/cli.py
- search_files: cli_daemon_status_running|cli_daemon_stopped|cli_daemon_started|daemon.*json|"daemon" @ src/forgel/locales/en.json
- search_files: kind.*daemon|_daemon_envelope|daemon_status\(|stop_daemon\( @ src/forgel
- search_files: daemon|forward|lifecycle|direct operation|served by @ docs/engine-behaviour-audit.md
- read_file: docs/engine-behaviour.md
- search_files: daemon|forward|served|direct @ docs/program/commands.md
- search_files: inside the daemon|served by the daemon|daemon serves|through the daemon @ . *.md
- edit_file: README.md
- edit_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour.md
- search_files: other than the daemon lifecycle|every engine operation|every operation|is executed inside the running @ . *.md
- read_file: docs/engine-behaviour.md
- read_file: README.md
- search_files: command line only|command-line interface|relays|forward the|forwards the @ . *.md
