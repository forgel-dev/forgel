# Agent Run: Describe the SDK-based client in its documentation

- Task: `20261226223742_describe-the-sdk-based-client-in-its-doc`
- Status: `done`
- Repository: `code`
- Steps: 49
- Finished: 2026-12-27T04:26:30+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 49
- Estimated input tokens (all calls): 4913152
- Provider input/output tokens: 5761807 / 40365
- Provider cache hit/miss tokens: 5639168 / 122639
- Estimated prompt at the end: 141805 tokens
- State: not needed

## Specification (`docs/program/specs/20261226223742_describe-the-sdk-based-client-in-its-doc.md`)

# Task Spec: Describe the SDK-based client in its documentation

## Document Information

| Field | Value |
|-------|-------|
| Feature | Describe the SDK-based client in its documentation |
| Project | — |
| Task | `20261226223742_describe-the-sdk-based-client-in-its-doc` |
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

Forgel Code now performs its client operations through the SDK over the daemon's API and can additionally reach a remote daemon, but the client's own documentation still presents it as a thin wrapper that runs the engine's command line as a separate process and reads its output, still describes each client capability as an engine command line with its options, and does not describe the SDK path, the remote target, what the installation brings with it, or the exact boundary left to the engine's command line. A reader is therefore told about a replaced path as if it were current.

**Outcome:** The client's documentation describes Forgel Code as a terminal client that performs all of its operations through the SDK over the daemon's API, keeps describing the unchanged user-visible behaviour on that path, explains how a remote daemon is addressed by an explicit address together with an access token while a same-machine daemon needs no token configured by the owner, states what the client's installation brings with it (the SDK, placed in the dependency environment the installation owns, with no engine brought in by the SDK), and records the engine's command line as used by the client only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and for the engine's own version report the client shows, and for nothing else. The single published record of the engine interfaces the client relies on names only those interfaces, and no passage presents the replaced process-and-output path as current. Only documentation text changes; the change is judged by reading that text.

## Product Intent

Forgel is an autonomous software studio whose engine daemon is the single processing surface, and Forgel Code is its interactive terminal client; client operations reach the daemon through the documented daemon API and its SDK, while the engine's command line remains the engine's own interface and the local daemon's life-cycle operations. The user documentation must describe the product as it now works, so an owner, an operator or a reviewer can rely on it.

## User Experience

A reader installs the client and reads one coherent account: the client is a terminal client over the daemon reached through the SDK, a daemon on the same machine is found and used without configuring a token, a remote daemon is reached by giving an address and an access token, the installation supplies the SDK the client uses, and the engine's command line is named only for the local daemon's life cycle (starting it when none is running, stopping it and reporting its state) and for the engine version shown at start-up. What the session does — messages, replies arriving as they are written, questions and answers, interrupting a run, projects, slash commands with suggestions, the terminal screen, the kept conversation — is described as before. Nothing in the documentation tells the reader that the client runs engine commands and reads their output.

## Roadmap

—

## Goals

- The client's documentation presents the SDK-over-the-daemon-API path as the current and only path, with nothing presenting the replaced process-and-output path as current.
- The client's unchanged user-visible behaviour stays fully described for a reader.
- The documentation explains remote daemon addressing by explicit address and access token, and that a same-machine daemon needs no token configured by the owner.
- The documentation records what the client still uses the engine's command line for: the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and the engine's own version report, and nothing else.
- The documentation states what the client's installation provides, including the SDK, and that the SDK does not bring the engine.
- The published record of the engine interfaces the client relies on matches what the client actually uses.
- Only the documentation text changes.

## Non-Goals

- Changing any client, installer or product behaviour; the client and the installer behave exactly as delivered by the other tasks of the release.
- Describing internals that change with the code — internal structure, algorithm steps, timings, runtime bounds, test durations, local environment specifics.
- Restating the daemon's own API contract, the SDK's internals or the engine's documentation; the client's documentation refers to them at the level a client reader needs.
- The real-terminal end-to-end verification of the client and its scenarios, which are updated and proven outside this task.
- Changing, deprecating or re-documenting the engine's command line itself; it remains the engine's own interface.
- Work in the SDK, the engine or any other part of the product.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Forgel Code is rewritten to use the SDK instead of calling the engine command line directly and parsing output, keeping its behaviour: messages, reply streaming, questions and answers, interruption, project handling and all other client capabilities. | User decision log D-114 and the equivalent D-125; release sizing, Release 3. |
| — | The machine-readable parameterised engine commands are no longer the client's entry point: client operations go through the daemon API and the SDK, and the engine's command line keeps the daemon's life-cycle operations. | User decision log D-118, D-127, D-139; and D-112 / D-138 that the daemon's own life cycle stays a direct command-line operation. |
| — | Forgel Code is a thin client that imports nothing from the engine and lives separately from it. | User decision log D-119, D-128, D-013. |
| — | The client may run the engine's direct life-cycle command for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and read the engine's own version report for the start-up block; every client operation goes through the SDK over the daemon's API and nothing else uses the engine command line. | Recorded owner answer to planner question q-24b0d1eda298, cited in the release plan notes. |
| — | A daemon on the same machine is reached without the owner configuring a token (loopback access with an auto-issued per-user local credential); network access is enabled only explicitly, and a remote target is an explicit protected address with an access token behind a TLS-terminating reverse proxy. | Recorded owner answers to planner questions q-136e7a969092 and q-054640e167b9, cited in the release plan notes. |
| — | The correctness of documentation is established by reading its text, never by an automated check of the documentation. | User decision log D-023, D-123, D-143 and the project rule that documentation is verified by review. |

## Functional Requirements

- **FR-1**: The client's documentation presents Forgel Code as a terminal client that performs its operations through the SDK over the daemon's API, and the description of the client as a wrapper that runs an engine command as a separate process and reads its output is removed, so no passage presents that replaced path as current.
- **FR-2**: The documentation keeps describing the client's user-visible behaviour unchanged and on the new path: the continuous interactive session, replies shown while they are written, agent questions and answers (ready-made options with a typed answer, a multi-select variant, several questions as one list), interrupting a running request, the two project modes, slash commands with suggestions, the screen's regions and its keyboard and paste behaviour, and the conversation kept per working place.
- **FR-3**: Wherever the documentation describes a capability of the client, it presents the capability itself as performed through the SDK against the daemon's API; the passages and tables that paired each client capability with a specific engine command line and its options are removed or restated.
- **FR-4**: The documentation records that the client declares the SDK as its one new runtime requirement, adds no other third-party runtime requirement, contains no engine code and imports nothing from the engine.
- **FR-5**: The documentation explains how the client is pointed at a remote daemon by an explicit address together with an access token, and that a daemon on the same machine is used automatically without the owner configuring a token.
- **FR-6**: The documentation states that starting a local daemon applies only to a same-machine daemon: for a remote target the client never starts a local daemon and reports a clear error naming what is missing when the address or the token is not given, and reports a daemon whose protocol version it does not support as a clear incompatibility rather than an unexplained failure.
- **FR-7**: The documentation records what the client still uses the engine's command line for and nothing else: the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and the engine's own version report that the client shows; every other client operation goes through the SDK over the daemon's API.
- **FR-8**: The documentation states that the client's declared minimum supported engine version is judged against the same-machine engine from that engine's own version report, with a refusal naming the minimum and the next step for a missing, unreadable or older engine, while a connection to a remote daemon is judged by the daemon's protocol version instead of the engine's version report.
- **FR-9**: The single published record of the engine interfaces the client relies on is restated to name only the interfaces the client still uses — the engine's installation interfaces, its version report and the local daemon's life-cycle operations — and no longer records client-facing engine operations the client now performs through the SDK, while remaining accurate to what the engine side publishes.
- **FR-10**: The documentation states what the client's installation brings with it: installing the client also provides the SDK the client uses, the installation owns the dependency environment in which the client and the SDK are placed and every installed launcher starts from it, the SDK does not bring the engine, and the engine's command line remains the engine's own interface.
- **FR-11**: The change is limited to the documentation text: no behaviour of the client, of its installation or of its interaction with the daemon changes.

## User Stories

- As an owner installing Forgel Code I want the documentation to tell me what the installation brings with it, so that I know the client arrives together with the SDK it uses and needs no manual dependency step.
- As an owner connecting to a daemon on another machine I want to read how a remote daemon is addressed with an address and a token, so that I can connect without guessing and know that a daemon on my own machine needs none.
- As an operator I want the documentation to name exactly what the client uses the engine's command line for, so that I can reason about the boundary between the client and the engine.
- As a reader I want no part of the documentation to describe the client as running engine commands and reading their output, so that I am not misled about how the client works.
- As a maintainer I want the single record of the engine interfaces the client relies on to match what the client actually uses, so that it stays the place to check a dependency.

## Acceptance Criteria

- **AC-1**: Reading the client's documentation, the client is described as performing its operations through the SDK over the daemon's API, and no passage presents running an engine command as a separate process and reading its output as the client's current path. Checked by review.
- **AC-2**: The documentation still describes the client's user-visible behaviour unchanged — interactive session, replies arriving as written, agent questions and answers including the multi-select variant, interrupting a running request, the two project modes, slash commands with suggestions, the screen regions and keyboard and paste behaviour, the kept conversation. Checked by review.
- **AC-3**: No passage or table in the documentation pairs a client capability with a specific engine command line and its options; each described capability is presented as the operation the client performs through the SDK. Checked by review.
- **AC-4**: The documentation records the SDK as the client's only new runtime requirement, no other third-party runtime requirement, and that the client contains no engine code and imports nothing from the engine. Checked by review.
- **AC-5**: The documentation explains that a remote daemon is addressed by an explicit address together with an access token, and that a same-machine daemon needs no token configured by the owner. Checked by review.
- **AC-6**: The documentation states that a local daemon is started only for a same-machine target, that a remote target without an address or a token yields a clear error naming what is missing, and that an unsupported daemon protocol version is reported as a clear incompatibility. Checked by review.
- **AC-7**: The documentation names the engine's command line as used by the client only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and for the engine's own version report, and offers no other use of it. Checked by review.
- **AC-8**: The documentation states that the minimum supported engine version is judged from the same-machine engine's own version report with a refusal naming the minimum and the next step, and that a remote daemon is judged by its protocol version instead. Checked by review.
- **AC-9**: The single published record of the engine interfaces the client relies on lists only the interfaces the client still uses — the engine's installation interfaces, its version report and the local daemon's life-cycle operations — and contains no client-facing engine operation that the client now performs through the SDK. Checked by review.
- **AC-10**: The documentation states that the client's installation provides the SDK the client uses in the dependency environment the installation owns, that the SDK does not bring the engine, and that the engine's command line remains the engine's own interface. Checked by review.
- **AC-11**: Reading the change, the documentation text is the only thing altered: no behaviour of the client, of its installation or of its interaction with the daemon is described differently from how the delivered client behaves. Checked by review.

## Work Packages

### 1. The client is documented on the SDK path
- The client's documentation presents Forgel Code as a terminal client that performs its operations through the SDK over the daemon's API, and the description of the client as a wrapper that runs an engine command as a separate process and reads its output is removed, so no passage presents that replaced path as current.
- The documentation keeps describing the client's user-visible behaviour unchanged and on the new path: the continuous interactive session, replies shown while they are written, agent questions and answers (ready-made options with a typed answer, a multi-select variant, several questions as one list), interrupting a running request, the two project modes, slash commands with suggestions, the screen's regions and its keyboard and paste behaviour, and the conversation kept per working place.
- Wherever the documentation describes a capability of the client, it presents the capability itself as performed through the SDK against the daemon's API; the passages and tables that paired each client capability with a specific engine command line and its options are removed or restated.
- The documentation records that the client declares the SDK as its one new runtime requirement, adds no other third-party runtime requirement, contains no engine code and imports nothing from the engine.
- Reading the client's documentation, the client is described as performing its operations through the SDK over the daemon's API, and no passage presents running an engine command as a separate process and reading its output as the client's current path. Checked by review.
- The documentation still describes the client's user-visible behaviour unchanged — interactive session, replies arriving as written, agent questions and answers including the multi-select variant, interrupting a running request, the two project modes, slash commands with suggestions, the screen regions and keyboard and paste behaviour, the kept conversation. Checked by review.
- No passage or table in the documentation pairs a client capability with a specific engine command line and its options; each described capability is presented as the operation the client performs through the SDK. Checked by review.
- The documentation records the SDK as the client's only new runtime requirement, no other third-party runtime requirement, and that the client contains no engine code and imports nothing from the engine. Checked by review.

### 2. Remote daemon and same-machine access
- The documentation explains how the client is pointed at a remote daemon by an explicit address together with an access token, and that a daemon on the same machine is used automatically without the owner configuring a token.
- The documentation states that starting a local daemon applies only to a same-machine daemon: for a remote target the client never starts a local daemon and reports a clear error naming what is missing when the address or the token is not given, and reports a daemon whose protocol version it does not support as a clear incompatibility rather than an unexplained failure.
- The documentation explains that a remote daemon is addressed by an explicit address together with an access token, and that a same-machine daemon needs no token configured by the owner. Checked by review.
- The documentation states that a local daemon is started only for a same-machine target, that a remote target without an address or a token yields a clear error naming what is missing, and that an unsupported daemon protocol version is reported as a clear incompatibility. Checked by review.

### 3. The engine command line's remaining boundary and its published record
- The documentation records what the client still uses the engine's command line for and nothing else: the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and the engine's own version report that the client shows; every other client operation goes through the SDK over the daemon's API.
- The documentation states that the client's declared minimum supported engine version is judged against the same-machine engine from that engine's own version report, with a refusal naming the minimum and the next step for a missing, unreadable or older engine, while a connection to a remote daemon is judged by the daemon's protocol version instead of the engine's version report.
- The single published record of the engine interfaces the client relies on is restated to name only the interfaces the client still uses — the engine's installation interfaces, its version report and the local daemon's life-cycle operations — and no longer records client-facing engine operations the client now performs through the SDK, while remaining accurate to what the engine side publishes.
- The documentation names the engine's command line as used by the client only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and for the engine's own version report, and offers no other use of it. Checked by review.
- The documentation states that the minimum supported engine version is judged from the same-machine engine's own version report with a refusal naming the minimum and the next step, and that a remote daemon is judged by its protocol version instead. Checked by review.
- The single published record of the engine interfaces the client relies on lists only the interfaces the client still uses — the engine's installation interfaces, its version report and the local daemon's life-cycle operations — and contains no client-facing engine operation that the client now performs through the SDK. Checked by review.

### 4. What the installation brings and that only the documentation changes
- The documentation states what the client's installation brings with it: installing the client also provides the SDK the client uses, the installation owns the dependency environment in which the client and the SDK are placed and every installed launcher starts from it, the SDK does not bring the engine, and the engine's command line remains the engine's own interface.
- The change is limited to the documentation text: no behaviour of the client, of its installation or of its interaction with the daemon changes.
- The documentation states that the client's installation provides the SDK the client uses in the dependency environment the installation owns, that the SDK does not bring the engine, and that the engine's command line remains the engine's own interface. Checked by review.
- Reading the change, the documentation text is the only thing altered: no behaviour of the client, of its installation or of its interaction with the daemon is described differently from how the delivered client behaves. Checked by review.

## End-to-end Scope

—

## Scope Boundaries

- The user-facing documentation of the client: what the client is, how it reaches the daemon, how it is installed, its capabilities and their output, its interactive session and its engine boundary.
- The single published record of the engine interfaces the client relies on.
- Removing or restating every passage that presents the replaced path — running an engine command as a separate process and reading its output, and tables pairing a client capability with a specific engine command line and its options — as current.
- Recording the client's runtime dependency on the SDK, the remote daemon target with address and access token, what the installer brings with it, and the engine command line's remaining uses.
- Keeping the description of the client's unchanged user-visible behaviour accurate on the new path.
- Changing any client, installer or product behaviour; the client and the installer behave exactly as delivered by the other tasks of the release.
- Describing internals that change with the code — internal structure, algorithm steps, timings, runtime bounds, test durations, local environment specifics.
- Restating the daemon's own API contract, the SDK's internals or the engine's documentation; the client's documentation refers to them at the level a client reader needs.
- The real-terminal end-to-end verification of the client and its scenarios, which are updated and proven outside this task.
- Changing, deprecating or re-documenting the engine's command line itself; it remains the engine's own interface.
- Work in the SDK, the engine or any other part of the product.

## Risks

- This documentation task depends on the client tasks of the release having delivered the SDK path, the remote target and the installer's delivery of the SDK; documenting an unsettled behaviour would record something that does not exist.
- Incomplete removal of the process-and-output description leaves a contradiction between passages and presents the replaced path as current in parts of the text.
- The boundary of the engine's command line was restated several times during planning; documenting a narrower boundary — only starting a daemon and the version report — would contradict the recorded owner answer and the client's use of stopping a daemon and reporting its state in its installation and update flow.
- Conflating the same-machine engine version check with the remote protocol version check would contradict the client's behaviour and mislead a reader connecting to a remote daemon.
- Rewriting the capability descriptions may drop accurate user-facing information about the client's own capabilities; the documentation must keep that surface complete while changing how the operations are described.
- Describing an installation step or a daemon operation in implementation terms would make the text a copy of the current code rather than a description a reader can rely on.

## Open Questions

- None.

## Assumptions

- The client's SDK operation channel, its remote-daemon target and the installer's delivery of the SDK are delivered by the other tasks of the same release before this documentation task runs, so the documentation describes behaviour the client has at that point.
- The client keeps its own installed capability surface, and its one-shot operations and their output forms are described as client operations over the SDK rather than as engine command lines.
- The record of the engine interfaces the client relies on is kept inside the client's own documentation and is linked from its user-facing description.
- The engine version shown in the client's start-up block still comes from the engine's own version report in a same-machine run, as settled by the recorded owner answer about the engine binary.
- The client's existing description of its user-visible behaviour is rewritten in place rather than replaced by a new separate document.
- The documentation stays accurate about the client's installation, its dependency environment and the minimum supported engine version, without adding internals that change with the code.

## Related Documents

- README.md
- docs/engine-contract.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification; restated the engine-boundary wording so the documented engine command line covers the local daemon's whole life cycle (starting a local daemon when none is running, stopping it and reporting its state) and the engine version report, and nothing else, per the release review findings.
- 1.0.1 — work packages restated with titled packages and numeric indices; implementation references removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.0.2 — removed every statement about automated checks and their outcomes; all acceptance is by reading the documentation text, and the requirement set now covers only what the text must say.


## Summary

Restated the Forgel Code documentation for the SDK-over-daemon-API client and narrowed the engine-interface record to the interfaces the client still uses.

- README.md now describes Forgel Code as a terminal client performing every operation through the SDK over the daemon's API, with no process-and-output wrapper description. It records the SDK as the client's one runtime requirement, no other third-party requirement, no engine code or engine imports, and states what the installation brings (client and SDK in the installation's dependency environment, every launcher starting from it, the SDK not bringing the engine, the engine command line remaining the engine's own interface).
- Added the remote-daemon documentation: explicit protected address plus access token through options or environment, automatic same-machine access with no configured token, refusal naming the missing setting when only one is supplied, no local daemon started for a remote target, and a clear incompatibility for an unsupported daemon interface version. The engine version section now distinguishes the same-machine minimum-engine check from the remote protocol-version check and keeps the refusal wording and next step.
- Removed the capability-to-engine-command table and engine command examples; each client command is now described as one daemon API operation through the SDK, keeping the unchanged output, task-selection, accept/rework and failure behaviour. Kept all user-visible session behaviour (streaming replies, questions and multi-select answers, interruption, two project modes, slash suggestions, screen regions, keyboard/paste, kept conversation) and restated its state, question, slash-command and live-work flows on the daemon path.
- docs/engine-contract.md now records only the engine's installation interfaces, version report and local daemon life-cycle operations (`daemon --status`, `--stop`, `--ensure`), removing the client-facing project, event, release, proposal and question engine commands; it notes that all other client operations use the SDK over the daemon API.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `docs/engine-contract.md`

## Commands

- none

## Final Test Output

```
not run
```

## Actions

- read_file: README.md — Read the client's user documentation that must be restated
- read_file: docs/engine-contract.md — Read the published engine-interface record that must be narrowed
- read_file: pyproject.toml — Check declared dependencies and versions
- read_file: README.md — Read the next page of the README
- read_file: docs/engine-contract.md — Read the next page of the engine contract record
- read_file: README.md — Continue reading the README
- read_file: docs/engine-contract.md — Continue reading the engine contract record
- read_file: README.md — Read README lines 260-480
- read_file: docs/engine-contract.md — Read the next range of the engine contract
- read_file: README.md — Read README lines 365-474
- read_file: README.md — Read README lines 578-796
- read_file: docs/engine-contract.md — Read engine contract lines 396-524
- read_file: README.md — Read the README tail
- read_file: forgel_code/remote.py — Understand remote daemon target behaviour
- read_file: forgel_code/engine.py — Understand client engine/SDK channel and engine command usage
- read_file: forgel_code/compat.py — Understand minimum engine version vs protocol version checks
- read_file: forgel_code/remote.py — Read the remote target failure handling
- read_file: forgel_code/cli.py — Understand cli options and behaviour
- read_file: forgel_code/daemon.py — Understand SDK-over-daemon-API client behaviour
- read_file: forgel_code/cli.py — Read the rest of cli.py
- search_files: sdk|SDK @ install.sh — See how the installer provides the SDK
- read_file: forgel_code/cli.py — Read CLI main completion
- read_file: forgel_code/daemon.py — Read daemon channel behaviour
- search_files: remote|protocol|version|MIN_ENGINE|sdk|SDK @ forgel_code/session.py — Find session remote/protocol/engine-version handling
- read_file: forgel_code/interactive.py — Read interactive session entry and remote/daemon wiring
- search_files: remote|Daemon\(|is_remote|compat|MIN_ENGINE @ forgel_code — Locate remote-daemon and version-check usage across the client
- read_file: install.sh — Read installer's SDK and environment comments
- read_file: CHANGELOG.md — Check whether changelog describes the client path
- search_files: engine command|forgel <command>|forgel say|forgel status|forgel task|--json|machine-readable|stdout @ README.md — Find README passages presenting the replaced CLI path
- search_files: ensure_daemon|daemon_status|stop_daemon|engine\.run|compat\.confirm @ forgel_code — Find every local daemon life-cycle and version-report use
- search_files: protocol|api_version|API_VERSION|interface version|version mismatch @ forgel_code — Find remote protocol-version handling details
- search_files: def run\(|remote_address|is_remote|compat\.confirm|ensure_daemon @ forgel_code/interactive.py — Locate interactive remote and confirm handling
- read_file: forgel_code/interactive.py — Read session version confirmation and remote branch
- read_file: forgel_code/interactive.py — Read session daemon start and version block
- read_file: forgel_code/interactive.py — Read session startup identity and remote resolution
- search_files: logo|startup|start-up|start up|version|daemon|engine call @ README.md — Find all README passages mentioning engine, daemon, startup and version
- read_file: forgel_code/slash.py — Understand slash command suggestions on the daemon path
- read_file: forgel_code/commands.py — Understand client command forwarding through daemon
- search_files: def command|operation.*command|call\(|stream|subscribe|events\( @ forgel_code/daemon.py — Check daemon API operations and streaming used
- read_file: forgel_code/engine.py — Read Engine._run failure reporting
- read_file: forgel_code/daemon.py — Read daemon call/stream/command handling
- read_file: forgel_code/compat.py — Read compat.confirm refusal messages
- read_file: forgel_code/__init__.py — Check declared minimum engine version and package version
- search_files: engine_error|reported_project|prefix|daemon: @ tests/test_cli.py — Check documented output shape expectations
- search_files: ENGINE_VERSION_UNAVAILABLE|engine_version|forgel-code %s|LOGO @ forgel_code/interactive.py — Verify startup identity content
- read_file: forgel_code/interactive.py — Read remote startup failure handling in session
- search_files: import sdk|sdk @ tests — Check whether test suite needs the SDK installed
- read_file: tests/test_install_sdk.py — Check SDK installer tests for documented behavior
- edit_file: README.md — Restate the client introduction on the SDK path
- edit_file: README.md — State that installation provides the engine and the SDK
- edit_file: README.md — Describe the SDK in the installation's dependency environment
- read_file: README.md — Verify the edited README opening
- edit_file: README.md — Describe how the installation provides and validates the SDK
- edit_file: README.md — Record the remote protocol-version check and the version report shown at startup
- read_file: README.md — Read README version, source and install options sections after edits
- edit_file: README.md — Limit the minimum-engine refusal to same-machine targets
- edit_file: README.md — Document the SDK runtime requirement, SDK source and remote daemon target
- search_files: engine|Engine @ README.md — Find all remaining README mentions of the engine after edits
- read_file: README.md — Read session state-flow paragraph for restatement
- read_file: README.md — Read questions, slash and message path paragraphs
- edit_file: README.md — Present the session's message and state flow as SDK operations on the daemon
- edit_file: README.md — Restate questions, slash commands, message routing and failure handling on the daemon path
- read_file: README.md — Read the commands, output, active project and daemon sections for restatement
- edit_file: README.md — Restate client commands and output on the SDK daemon API path
- read_file: README.md — Read remaining README sections to restate active-project and daemon behaviour
- edit_file: README.md — Make the daemon refusal wording precise
- edit_file: README.md — Restate project scoping and daemon calls on the SDK path
- edit_file: README.md — Refer to daemon reports consistently in the active-project section
- edit_file: README.md — State the SDK as a test prerequisite now that the client imports it
- search_files: forgel <command>|stdout|separate process|thin wrapper|engine command|forgel say|forgel task|--project|forgel status|forgel tasks|child process|Engine command|Engine command line|Engine call @ README.md — Check for remaining replaced-path passages in README
- search_files: the engine|engine's|an engine |engine reports|engine could|engine fails|engine call|engine keeps|engine words|engine gives|engine is|engine moves|engine receives|engine still @ README.md — Check remaining engine wording for accuracy on the daemon path
- edit_file: README.md — Use daemon wording for state reports
- edit_file: README.md — Use daemon wording for activity reports
- edit_file: README.md — Use daemon wording for live work reporting
- edit_file: README.md — Use daemon wording for an action that did not finish
- edit_file: README.md — Use daemon wording for unfiltered messages
- edit_file: README.md — Use daemon wording for the project list
- search_files: engine words|engine reports|engine gave|engine failed|engine moves|engine receives|engine keeps|engine could @ README.md — Confirm remaining engine wording is gone
- write_file: docs/engine-contract.md — Restate the engine-interface record to only the interfaces the client still uses
- search_files: forgel (say|status|tasks|task|plan|session|answer|use|project-for|active|projects|resume|pause|history)|proposal|question|event stream|release stage @ docs/engine-contract.md — Verify no replaced client-facing engine operations remain in the contract record
- search_files: engine command|forgel <command>|separate process|stdout|thin wrapper|forgel say|forgel task|--project|forgel status|forgel tasks|child process @ README.md — Verify no replaced path remains in README
- read_file: README.md — Review the dependency-environment paragraph in the README
- read_file: README.md — Review the active-project opening in the README
- edit_file: README.md — State the SDK placement in the shared dependency environment
- search_files: forgel |forgel`|`forgel|engine command|command line|--json @ README.md — Audit all engine command-line mentions in README
- search_files: forgel|command line|daemon --|version @ docs/engine-contract.md — Audit engine interfaces named in the record
- search_files: interrupt|Ctrl|multi|checkbox|several questions|conversation belongs|paste @ README.md — Verify unchanged user-visible behaviour remains documented
- search_files: process|stdout|JSON object|wrapper|parse|output @ README.md — Check no remaining old process-and-output path wording
- search_files: stop|status|ensure|daemon @ README.md — Verify the local daemon life-cycle description is complete
- edit_file: README.md — State the engine command line's remaining boundary explicitly in the daemon section
- edit_file: README.md — Avoid a volatile heartbeat detail while keeping the single-daemon contract
- search_files: say|status|tasks|daemon|version @ tests/stub_engine.py — Check the stand-in engine expresses only the recorded engine interfaces
- search_files: say|status|tasks|daemon|version @ tests/stub_engine/install.sh — Check the stand-in engine installer's interfaces
- read_file: tests/stub_engine.py — Check the stand-in engine's current interface coverage
- search_files: stub_engine @ tests — Check whether the old command stand-in is still exercised by tests
- read_file: README.md — Review the edited options and remote daemon section
- read_file: README.md — Review the edited commands, output and daemon sections
