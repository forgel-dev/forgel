# Agent Run: Perform every client operation over the daemon HTTP API through the SDK

- Task: `20261226223742_perform-every-client-operation-over-the-`
- Status: `done`
- Repository: `code`
- Steps: 331
- Finished: 2026-12-27T01:17:38+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The released CLI help description text stays unchanged, since the owner-visible interface contract is preserved.
- Test fixture configuration is supplied per daemon instance and every test closes its interactive sessions before its daemon and environment are torn down.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 331
- Estimated input tokens (all calls): 93762795
- Provider input/output tokens: 119571552 / 362969
- Provider cache hit/miss tokens: 118781696 / 789856
- Estimated prompt at the end: 270806 tokens
- State: not needed

## Specification (`docs/program/specs/20261226223742_perform-every-client-operation-over-the-.md`)

# Task Spec: Perform every client operation over the daemon HTTP API through the SDK

## Document Information

| Field | Value |
|-------|-------|
| Feature | Perform every client operation over the daemon HTTP API through the SDK |
| Project | — |
| Task | `20261226223742_perform-every-client-operation-over-the-` |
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

Forgel Code still obtains every result by running the engine's own interface as a separate process and reading the text it prints. That interface belongs to the engine, while the daemon that owns every operation publishes its own documented API and the project ships a client library over it. The client therefore depends on an interface that is not its own and bypasses the daemon that actually carries out every operation.

**Outcome:** The installed Forgel Code client performs every client operation — the state of the work, the task list and one task's detail, accepting a task, sending it back for rework, retrying it, decomposing a goal, pausing and resuming work, the project list, choosing the active project, the short session history, resolving which project a folder belongs to, and the commands the owner enters after a slash — through the daemon's published API by means of the project's client library, and the text the owner types starts its request in the daemon the same way, producing the results and the clear structured failures the owner saw before. The engine's own interface serves the client only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state, as the client's own installation and update flow uses — and for the engine's own version report, and for nothing else. A same-machine caller still configures nothing and performs no separate start step, an unavailable daemon still fails clearly, the client declares the client library for the daemon API as its one new runtime requirement and contains no engine code, and the client's verification proves the same behaviours against the daemon channel instead of a simulated engine interface, without losing coverage.

## Product Intent

Forgel Code is the real interactive terminal client of the Forgel daemon and stays a thin client (D-002, D-012, D-119, D-128). The recorded product decisions require it to be rewritten onto the daemon API and its client library instead of calling the engine's interface directly and parsing what it prints, keeping its current behaviour, while the engine's interface remains the engine's own and keeps the daemon's life-cycle operations (D-114, D-125, D-138, D-139).

## User Experience

The owner opens Forgel Code and works with the daemon exactly as before: messages and replies, the work section, project selection from the folder or by command, the task list and a task's detail, accepting a task or sending it back, planning, pausing and resuming, the project list, the short session history and the slash commands with their suggestions. Nothing in that experience changes, and the failures the owner already knows — a task that is not there, an operation the daemon does not offer for the requested action, invalid arguments, a daemon that is not answering, an engine older than the supported minimum — read as clearly as before. On the owner's own machine nothing is configured and no daemon is started by hand: when none is running, the client brings one up through the engine's life-cycle operation. The engine's interface is visible to the owner only there and in the version shown at startup.

## Roadmap

—

## Goals

- Every client operation reaches the daemon through its published API by means of the project's client library, with the same results the owner saw before.
- The owner's typed text starts its request in the daemon, without the client using the engine's interface to carry it.
- The engine's interface serves only the local daemon's life cycle (starting a local daemon when none is running, stopping it and reporting its state) and the engine's own version report, and nothing else.
- A same-machine caller needs no configuration and no separate start step, and an unavailable daemon still fails clearly.
- The clear structured failures the owner knew survive the move.
- The client declares the client library for the daemon API as its one new runtime requirement and contains no engine code.
- The client's verification proves the same behaviours against the daemon channel without losing coverage.

## Non-Goals

- Connecting the client to a daemon on another machine by an explicit address and access token, and the protocol-version compatibility rule for a remote target.
- The installer shipping the client library, and the isolation of the installed engine and client dependency environment.
- Writing the documentation that describes the client's new channel.
- Any change to the daemon's API, to its published contract, or to the engine repository.
- Creating a new repository, or changing any repository other than the client repository.
- Keeping the engine interface as a fallback or alternative channel for any client operation.
- New client features beyond the behaviour the owner already has.
- The engine's own interface itself: it stays untouched and keeps the daemon's life-cycle operations.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine binary stays for the local daemon's life cycle and the engine's own version report, and nothing else: the client may run the engine's direct life-cycle command for the local daemon's life cycle (starting a local daemon when none is running, stopping it and reporting its state) and read the engine's version report for the startup block, while every client operation goes through the client library over the daemon API. | Recorded owner answer to planning question q-24b0d1eda298 — chosen option: "Engine binary stays for life-cycle and version only" (cited in this release's plan notes). |
| — | A daemon on the same machine is reachable over the loopback interface with an automatically issued per-user local credential, so same-machine access needs no configuration from the owner. | Recorded owner answer to planning question q-136e7a969092, cited in this release's plan notes. |
| — | Network access to a daemon is allowed only behind a TLS-terminating reverse proxy: a target on another machine is an explicit protected address plus an access token. | Recorded owner answer to planning question q-054640e167b9, cited in this release's plan notes (bounds the out-of-scope remote target). |
| — | Forgel Code is rewritten on the client library for the daemon API instead of calling the engine interface directly and parsing its output, keeping its current behaviour (messages, reply streaming, questions and answers, interruption, project handling and all other client capabilities); it stays in its existing repository. | User decisions D-114, D-125. |
| — | The machine-readable parameterised commands are no longer the client's entry point: client operations go through the daemon API, and the engine's interface keeps the daemon's life-cycle operations. | User decisions D-118, D-127, D-139. |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation of the engine's interface; all client operations work through the daemon API. | User decisions D-112, D-138. |
| — | Forgel Code is a thin UI client that does not call the model, read project files or run checks, imports nothing from the engine, and lives in its own public repository in the same organisation as the engine. | User decisions D-002, D-004, D-012, D-119, D-128. |
| — | Exactly two project modes: an explicit project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered; inheriting the project from the engine's current project is removed. | User decisions D-047, D-048, D-052. |
| — | The engine and client installers install all dependencies into a separate isolated environment they create and switch every installed executable and launcher to it, so the client's runtime requirements are satisfied by the installation without manual steps. | User decision D-105 (the installer work belongs to a sibling task of this release). |
| — | Automated checks that read documentation text are forbidden; documentation correctness is established by review of the text. | User decisions D-123, D-143. |
| — | End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups with a proportionate reset cost. | User decisions D-122, D-142. |

## Functional Requirements

- **FR-1**: R1 — Every client operation — the state of the work, the task list, one task's detail, accepting a task, sending a task back for rework with remarks, retrying a task, decomposing a goal, pausing and resuming work, the project list, choosing the active project, the short session history, resolving which project a folder belongs to, and the commands the owner enters after a slash — is carried out by the daemon through its published API by means of the project's client library, in both the scripted use and the interactive session, and yields the results the owner saw before.
- **FR-2**: R2 — Each of those operations fails the way the owner saw before, as a clear structured failure rather than an unreadable answer or a silent stop: a task that is not in the daemon's list, an operation the daemon does not offer for the requested action, invalid arguments, a daemon that is not answering, and an engine older than the supported minimum. Each failure names what failed and the next action.
- **FR-3**: R3 — The scripted use keeps its output contract: human-readable text by default, and on request exactly one structured report per use naming the requested operation, the active project, whether it succeeded and, on failure, the reason, with a failing outcome signalled as a failure rather than as a success.
- **FR-4**: R4 — The text the owner types is handed to the daemon and starts the request there, and the client takes the outcome of that request from the daemon; for that message the client neither runs the engine's interface nor reads text the engine prints.
- **FR-5**: R5 — The owner-visible behaviour of the client stays as it is: the terminal interface with its regions, the two project modes (an explicit project, chosen by command or from the folder, shows only its own work and attributes unattributed work to it; with no project the daemon's messages are shown unfiltered), slash commands with their suggestion list, and the replies the owner sees.
- **FR-6**: R6 — The engine's interface is used by the client only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state, as the client's own installation and update flow uses — and for the engine's own version report; for nothing else, and no client operation obtains its result by reading text the engine prints.
- **FR-7**: R7 — A caller on the same machine needs no configuration and no separate start step: when no daemon answers, the client makes a local daemon available and continues; when no daemon answers and none can be made available, the client reports a clear structured failure promptly instead of waiting indefinitely.
- **FR-8**: R8 — For a run on the same machine the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine older than the minimum supported version is refused with the clear report as before. Compatibility of a protocol version with a daemon on another machine is not decided by this task.
- **FR-9**: R9 — The client declares the project's client library for the daemon API as its one new runtime requirement, adds no other third-party runtime requirement, and contains no engine code: it neither imports the engine nor reproduces the engine's behaviour.
- **FR-10**: R10 — The client's verification proves the same behaviours against the daemon channel as it proved before; no behaviour covered before loses its coverage, no existing check is removed, skipped or weakened, and no check proves a client behaviour by simulating the engine interface instead of the daemon.

## User Stories

- As the owner, I want every client action to reach the daemon over its published API so that the client stops depending on the engine's own interface.
- As a same-machine user, I want the client to find or bring up a local daemon without configuring anything or starting it myself, so that my first action just works.
- As the owner, I want the failures I already know — task not found, operation not offered, invalid arguments, daemon unavailable, engine too old — to stay as clear as they are, so nothing becomes harder to diagnose.
- As a maintainer, I want the engine's interface to stay the engine's own, so the client and the engine can change without breaking each other.

## Acceptance Criteria

- **AC-1**: AC1 — Each operation of R1 returns, through the daemon channel, the same result the owner saw before, in both the scripted use and the interactive session. Check: the client's own verification.
- **AC-2**: AC2 — Each failure of R2 is reported as a clear structured failure naming what failed and the next action, including a daemon that does not answer and an operation the daemon refuses. Check: the client's own verification; the wording is judged by review.
- **AC-3**: AC3 — On request the scripted use reports exactly one structured object per use, and a failure is signalled as a failure; without that request the output is human-readable text. Check: the client's own verification.
- **AC-4**: AC4 — The text the owner types reaches the daemon and starts the request there, with no use of the engine's interface to carry that message and no reading of text the engine prints for it, while a local daemon that is not running is still brought up as part of the life cycle. Check: the client's own verification.
- **AC-5**: AC5 — The terminal interface, the two project modes and the slash-command suggestions behave as before on the new channel. Check: the client's own verification; presentation details are judged by review.
- **AC-6**: AC6 — No client operation is carried out by using the engine's interface or by reading text it prints; the engine's interface is exercised only for the local daemon's life cycle and the engine's own version report. Check: the client's own verification, and review.
- **AC-7**: AC7 — With no daemon running, a same-machine operation makes a local daemon available and succeeds without configuration or a separate start step; with no daemon reachable and none makeable available, the client reports the failure promptly instead of hanging. Check: the client's own verification.
- **AC-8**: AC8 — On a same-machine run the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine below the supported minimum is refused with the clear report as before. Check: the client's own verification; the rendered identity is judged by review.
- **AC-9**: AC9 — The client's declared runtime requirements name the project's client library for the daemon API as the only new requirement and no other third-party package, and the client neither imports the engine nor reproduces its behaviour. Check: the client's own verification, and review.
- **AC-10**: AC10 — The client's verification suites pass and prove the same behaviours against the daemon channel, and review confirms that no behaviour previously covered lost its coverage and that no check was removed, skipped or weakened. Check: the client's own verification, and review.

## Work Packages

### 1. Client operations over the daemon channel
- R1 — Every client operation — the state of the work, the task list, one task's detail, accepting a task, sending a task back for rework with remarks, retrying a task, decomposing a goal, pausing and resuming work, the project list, choosing the active project, the short session history, resolving which project a folder belongs to, and the commands the owner enters after a slash — is carried out by the daemon through its published API by means of the project's client library, in both the scripted use and the interactive session, and yields the results the owner saw before.
- R2 — Each of those operations fails the way the owner saw before, as a clear structured failure rather than an unreadable answer or a silent stop: a task that is not in the daemon's list, an operation the daemon does not offer for the requested action, invalid arguments, a daemon that is not answering, and an engine older than the supported minimum. Each failure names what failed and the next action.
- R3 — The scripted use keeps its output contract: human-readable text by default, and on request exactly one structured report per use naming the requested operation, the active project, whether it succeeded and, on failure, the reason, with a failing outcome signalled as a failure rather than as a success.
- AC1 — Each operation of R1 returns, through the daemon channel, the same result the owner saw before, in both the scripted use and the interactive session. Check: the client's own verification.
- AC2 — Each failure of R2 is reported as a clear structured failure naming what failed and the next action, including a daemon that does not answer and an operation the daemon refuses. Check: the client's own verification; the wording is judged by review.
- AC3 — On request the scripted use reports exactly one structured object per use, and a failure is signalled as a failure; without that request the output is human-readable text. Check: the client's own verification.

### 2. The owner's message, the unchanged experience and the local daemon
- R4 — The text the owner types is handed to the daemon and starts the request there, and the client takes the outcome of that request from the daemon; for that message the client neither runs the engine's interface nor reads text the engine prints.
- R5 — The owner-visible behaviour of the client stays as it is: the terminal interface with its regions, the two project modes (an explicit project, chosen by command or from the folder, shows only its own work and attributes unattributed work to it; with no project the daemon's messages are shown unfiltered), slash commands with their suggestion list, and the replies the owner sees.
- R6 — The engine's interface is used by the client only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state, as the client's own installation and update flow uses — and for the engine's own version report; for nothing else, and no client operation obtains its result by reading text the engine prints.
- R7 — A caller on the same machine needs no configuration and no separate start step: when no daemon answers, the client makes a local daemon available and continues; when no daemon answers and none can be made available, the client reports a clear structured failure promptly instead of waiting indefinitely.
- AC4 — The text the owner types reaches the daemon and starts the request there, with no use of the engine's interface to carry that message and no reading of text the engine prints for it, while a local daemon that is not running is still brought up as part of the life cycle. Check: the client's own verification.
- AC5 — The terminal interface, the two project modes and the slash-command suggestions behave as before on the new channel. Check: the client's own verification; presentation details are judged by review.
- AC6 — No client operation is carried out by using the engine's interface or by reading text it prints; the engine's interface is exercised only for the local daemon's life cycle and the engine's own version report. Check: the client's own verification, and review.
- AC7 — With no daemon running, a same-machine operation makes a local daemon available and succeeds without configuration or a separate start step; with no daemon reachable and none makeable available, the client reports the failure promptly instead of hanging. Check: the client's own verification.

### 3. Startup identity, dependency boundary and proof on the new channel
- R8 — For a run on the same machine the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine older than the minimum supported version is refused with the clear report as before. Compatibility of a protocol version with a daemon on another machine is not decided by this task.
- R9 — The client declares the project's client library for the daemon API as its one new runtime requirement, adds no other third-party runtime requirement, and contains no engine code: it neither imports the engine nor reproduces the engine's behaviour.
- R10 — The client's verification proves the same behaviours against the daemon channel as it proved before; no behaviour covered before loses its coverage, no existing check is removed, skipped or weakened, and no check proves a client behaviour by simulating the engine interface instead of the daemon.
- AC8 — On a same-machine run the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine below the supported minimum is refused with the clear report as before. Check: the client's own verification; the rendered identity is judged by review.
- AC9 — The client's declared runtime requirements name the project's client library for the daemon API as the only new requirement and no other third-party package, and the client neither imports the engine nor reproduces its behaviour. Check: the client's own verification, and review.
- AC10 — The client's verification suites pass and prove the same behaviours against the daemon channel, and review confirms that no behaviour previously covered lost its coverage and that no check was removed, skipped or weakened. Check: the client's own verification, and review.

## End-to-end Scope

—

## Scope Boundaries

- Every client operation listed in R1, in both the scripted use and the interactive terminal session, moved onto the daemon's published API through the project's client library.
- Submitting the owner's typed text and receiving that request's outcome from the daemon.
- The engine interface's boundary: the local daemon's life cycle (starting a local daemon when none is running, stopping it, reporting its state) and the engine's own version report only.
- Automatic same-machine access without configuration and without a separate start step, and a clear bounded failure when no daemon answers and none can be made available.
- The identity shown at startup with the client and engine versions, and the minimum supported engine version for a same-machine run.
- The client library for the daemon API as the client's one new runtime requirement, and no engine code in the client.
- Rebuilding the client's verification onto the daemon channel.
- Connecting the client to a daemon on another machine by an explicit address and access token, and the protocol-version compatibility rule for a remote target.
- The installer shipping the client library, and the isolation of the installed engine and client dependency environment.
- Writing the documentation that describes the client's new channel.
- Any change to the daemon's API, to its published contract, or to the engine repository.
- Creating a new repository, or changing any repository other than the client repository.
- Keeping the engine interface as a fallback or alternative channel for any client operation.
- New client features beyond the behaviour the owner already has.
- The engine's own interface itself: it stays untouched and keeps the daemon's life-cycle operations.

## Risks

- The real-terminal verification of the whole product lives with the engine repository and is updated by sibling tasks; until that update the client's new channel can leave that verification failing, and this task cannot prove the real owner experience on its own.
- A simulated daemon in the client's own verification can mirror the client's assumptions instead of the daemon's published contract and hide a drift between the two, exactly as a simulated engine interface once did; the verification must follow the daemon's published contract.
- Moving the channel can silently drop the minimum-version refusal or the automatic local daemon start, leaving a same-machine owner facing a failure where no start step was ever needed.
- The installation and update flow relies on the engine's life-cycle operations to stop the daemon and report its state; an over-narrow reading of the engine boundary would break that flow.
- The minimum engine version refusal must stay scoped to the same-machine run, otherwise it collides with the protocol-version rule of the later work for a remote target.
- The client's questions, interruption and live progress rest today on reading the engine's streamed text; a partial move can leave those paths silently broken while the operation channel already speaks only to the daemon.
- The interactive surface is large; converting only part of it leaves some operations on the engine interface and keeps the reading of printed engine text alive.
- A daemon that does not answer must produce a bounded, clear failure; an unbounded wait would look to the owner like the client hanging.
- Any further third-party runtime requirement would break the client's dependency-free packaging promise.

## Open Questions

- None.

## Assumptions

- The released client library for the daemon API already covers every operation the client performs, with structured results and structured errors, including resolving the project a folder belongs to, forwarding the owner's commands, choosing the session and showing its history, planning, pausing and resuming, the task decisions, the project list, and receiving the streamed output of a running request.
- The daemon reports the same structured failure information the engine's own machine-readable answers reported, so the client's failures keep their form.
- Same-machine access to the daemon is automatic, with nothing for the caller to configure (recorded owner answer q-136e7a969092).
- The engine's life-cycle operations include starting a local daemon when none is running, stopping it and reporting its state, and the client's own installation and update flow already relies on them (D-106).
- The engine's own version report remains the source of the engine version shown at startup and of the minimum-version refusal.
- Delivering the client library inside an installed client is the installer task's acceptance; this task only makes the client declare it as its requirement.
- A simulated daemon is acceptable inside the client's own verification; the real owner experience is proven in the real-terminal run that belongs to the sibling work.

## Related Documents

- docs/engine-contract.md
- README.md
- AGENTS.md
- FORGEL.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for this task.
- 1.0.1 — applied the release review findings: restated the outcome and the engine-interface requirement consistently so the engine's interface serves the local daemon's whole life cycle (starting a local daemon when none is running, stopping it and reporting its state, as the installation and update flow uses) and the engine's own version report, and nothing else; restated the dependency requirement to what this task delivers (the client library for the daemon API as the client's one new runtime requirement, no other third-party runtime requirement, no engine code) instead of claiming that installing the client provides it; scoped the engine-version requirement and its acceptance to a same-machine run, leaving a remote target's protocol-version rule to the remote-target task; gave the owner's typed message its own requirement and acceptance criterion; cited the recorded owner answers (q-24b0d1eda298, q-136e7a969092, q-054640e167b9) in the user decisions.
- 1.0.2 — restructured the specification into three titled work packages with integer indices so no package covers more than four acceptance criteria; rewrote requirements, acceptance, constraints, goals, risks, assumptions and user stories as observable behaviour only, without naming commands, files, packages, tools or runtime steps.


## Summary

Completed the remaining work on the daemon-channel rewrite and made the whole repository suite deterministic and green.

What changed in this attempt:
- Restored the released CLI help description in `forgel_code/cli.py` so the owner-visible help text stays as before.
- Added a readable failure statement in `forgel_code/interactive.py`: interactive failures now show the clear engine message (with a specific structured code where meaningful, and the daemon-unavailable guidance intact) instead of the raw structured envelope, and the `next step:` line survives readable and unsplit; the owner-facing failure tests now pass on the real text.
- Bound the stand-in daemon in `tests/fake_daemon.py` to a per-instance fixture environment (`DaemonServer.env`, attached to each request as `request.env`) instead of reading the ambient process environment on every request; added a shared `close_session` teardown that ends requests, interrupts runners and joins session threads.
- Updated the test suites to bind their fixture environment to their daemon instance, mirror dynamic fixtures into that instance, stop leaking process environment (saved-environment overwrite fixes in actions/proposal/questions/minimum-engine tests), keep subprocess environments out of the process environment, and close every opened interactive session before daemon/environment cleanup. This removes the order/grouping-dependent cross-test contamination.
- Fixed the harness isolation check so its in-flight sleep fixture reaches its bound daemon instance and the stub-contract/daemon-response assumptions are verified against the instance's own fixtures.

Verification: `python3 -m unittest discover -s tests` passes in one run: 1163 tests, OK, 0 failures/skips.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `.tmp_probe/cut_stream.py`
- `.tmp_probe/find_sdk_command.py`
- `.tmp_probe/harness_scan.py`
- `.tmp_probe/inspect_main_api.py`
- `.tmp_probe/inspect_op_sdk.py`
- `.tmp_probe/inspect_sdk.py`
- `.tmp_probe/probe_main.py`
- `.tmp_probe/read_sdk_docs.py`
- `.tmp_probe/read_sdk_tests.py`
- `.tmp_probe/scan_harness.py`
- `.tmp_probe/scan_tests.py`
- `_build_backend.py`
- `forgel_code/__init__.py`
- `forgel_code/cli.py`
- `forgel_code/commands.py`
- `forgel_code/daemon.py`
- `forgel_code/engine.py`
- `forgel_code/interactive.py`
- `forgel_code/project.py`
- `forgel_code/stream.py`
- `install.sh`
- `pyproject.toml`
- `tests/delivery_engine.py`
- `tests/fake_daemon.py`
- `tests/test_actions.py`
- `tests/test_cli.py`
- `tests/test_cli_extra.py`
- `tests/test_conversation.py`
- `tests/test_engine_confirmation.py`
- `tests/test_enter_send.py`
- `tests/test_extras.py`
- `tests/test_harness_isolation.py`
- `tests/test_idle_session.py`
- `tests/test_in_flight_indicator.py`
- `tests/test_install.py`
- `tests/test_install_acquisition.py`
- `tests/test_interactive.py`
- `tests/test_live_activity.py`
- `tests/test_live_order.py`
- `tests/test_live_work.py`
- `tests/test_localization.py`
- `tests/test_minimum_engine.py`
- `tests/test_no_daemon.py`
- `tests/test_packaging.py`
- `tests/test_paste.py`
- `tests/test_project.py`
- `tests/test_prompt_echo.py`
- `tests/test_proposal.py`
- `tests/test_questions.py`
- `tests/test_redact.py`
- `tests/test_redact_descriptor.py`
- `tests/test_redact_french_joined.py`
- `tests/test_redact_french_spanish.py`
- `tests/test_release_audit_installed.py`
- `tests/test_release_audit_session.py`
- `tests/test_retained_text.py`
- `tests/test_session_stream.py`
- `tests/test_slash.py`
- `tests/test_startup_history.py`
- `tests/test_stub_contract.py`
- `tests/test_task_list_view.py`
- `tests/test_work_as_it_moves.py`
- `tests/test_work_section.py`

## Commands

- `["ls", "-la"]` → exit 0
- `["wc", "-l", "forgel_code/cli.py", "forgel_code/commands.py", "forgel_code/engine.py", "forgel_code/interactive.py", "forgel_code/session.py", "forgel_code/stream.py", "forgel_code/project.py", "forgel_code/slash.py"]` → exit 0
- `["python3", "-m", "pip", "list"]` → exit 0
- `["ls", "/Users/okalistratov/Documents/sites"]` → exit 0
- `["python3", "-c", "import importlib.util; print(importlib.util.find_spec('forgel_sdk')); print(importlib.util.find_spec('forgel'))"]` → exit 0
- `["python3", "-m", "pip", "index", "versions", "forgel-sdk"]` → exit 1
- `["find", ".tmp_probe", "-maxdepth", "4", "-type", "f"]` → exit 0
- `["ls", "-la", "/Users/okalistratov/Documents/sites/sdk"]` → exit 0
- `["git", "ls-remote", "https://github.com/forgel-dev/sdk"]` → exit 0
- `["python3", "-c", "import subprocess; print(subprocess.run(['ls','/Users/okalistratov/Documents/sites/sdk/sdk'],capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-m", "pip", "install", "git+https://github.com/forgel-dev/sdk@v0.1.0"]` → exit 0
- `["python3", "-c", "import sdk; print(sdk.__file__); print(dir(sdk))"]` → exit 0
- `["python3", "-c", "import sdk; print(sdk.__version__)"]` → exit 0
- `["python3", "-c", "import sdk.client as c; print(c.__doc__)"]` → exit 0
- `["python3", "-c", "import sdk; print(sdk.OPERATIONS)"]` → exit 0
- `["python3", "-c", "import sdk; print(sdk.connect.__doc__); print(sdk.Client.__doc__)"]` → exit 0
- `["python3", "-c", "import sdk.client as m, inspect; print(inspect.getsource(m))"]` → exit 0
- `["python3", "-c", "import sdk.connection as m, inspect; print(inspect.getsource(m))"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(inspect.getsource(sdk))"]` → exit 0
- `["python3", "-c", "import sdk.events as m, inspect; print(inspect.getsource(m))"]` → exit 0
- `["find", "tests", "-maxdepth", "3", "-type", "f"]` → exit 0
- `["python3", "-c", "import sdk.connection as m; print(m._default_engine_home())"]` → exit 0
- `["python3", "-c", "import sdk.connection as m, inspect; print(inspect.getsource(m._resolve_home))"]` → exit 0
- `["python3", "-c", "import sdk.connection as m, inspect; print(inspect.getsource(m._establish_local))"]` → exit 0
- `["python3", "-c", "import sdk.connection as m, inspect; print(inspect.getsource(m._default_engine_home))"]` → exit 0
- `["python3", "-c", "from sdk import connection as m; import inspect; print(inspect.getsource(m._home_instance))"]` → exit 0
- `["python3", ".tmp_probe/inspect_sdk.py"]` → exit 0
- `["python3", ".tmp_probe/read_sdk_docs.py"]` → exit 0
- `["python3", ".tmp_probe/read_sdk_tests.py"]` → exit 0
- `["python3", ".tmp_probe/read_sdk_tests.py"]` → exit 0
- `["python3", ".tmp_probe/inspect_op_sdk.py"]` → exit 0
- `["python3", ".tmp_probe/scan_tests.py"]` → exit 0
- `["curl", "-fsSL", "https://github.com/forgel-dev/main/archive/refs/tags/v0.21.0.tar.gz", "-o", ".tmp_probe/main.tar.gz"]` → exit 56
- `["git", "ls-remote", "--tags", "https://github.com/forgel-dev/main"]` → exit 128
- `["ls", "/Users/okalistratov/Documents/sites/main"]` → exit 1
- `["python3", ".tmp_probe/find_sdk_command.py"]` → exit 0
- `["python3", ".tmp_probe/cut_stream.py"]` → exit 0
- `["python3", "-c", "import forgel_code.cli, forgel_code.interactive, forgel_code.daemon, forgel_code.stream; print('ok')"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_no_daemon", "tests.test_version_report", "tests.test_packaging"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_session_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_actions", "tests.test_paste", "tests.test_prompt_echo", "tests.test_proposal", "tests.test_questions", "tests.test_minimum_engine"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_conversation", "tests.test_project", "tests.test_work_section"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_activity", "tests.test_live_order", "tests.test_live_work", "tests.test_in_flight_indicator", "tests.test_task_list_view", "tests.test_startup_history"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_localization", "tests.test_slash", "tests.test_task_list_view"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_localization", "tests.test_task_list_view", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli", "tests.test_cli_extra", "tests.test_engine_confirmation", "tests.test_extras", "tests.test_packaging"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_cli", "tests.test_cli_extra", "tests.test_engine_confirmation", "tests.test_extras", "tests.test_packaging"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "tests.test_harness_isolation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_markup", "tests.test_redraw_scope", "tests.test_resize_redraw", "tests.test_redact", "tests.test_redact_descriptor", "tests.test_redact_french_joined", "tests.test_redact_french_spanish", "tests.test_retained_text"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_redact", "tests.test_redact_descriptor", "tests.test_redact_french_joined", "tests.test_redact_french_spanish", "tests.test_retained_text"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_identity_block", "tests.test_stub_contract", "tests.test_no_daemon", "tests.test_markup", "tests.test_redraw_scope", "tests.test_resize_redraw"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_stub_contract"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_engine", "tests.test_install_environment", "tests.test_install_acquisition", "tests.test_install_bounded_stop", "tests.test_install_fresh_shell_answer", "tests.test_install_timeout_verdict", "tests.test_install_worker", "tests.test_check_cleanup", "tests.test_install"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_actions", "tests.test_paste", "tests.test_prompt_echo", "tests.test_proposal", "tests.test_questions", "tests.test_minimum_engine", "tests.test_stub_contract", "tests.test_no_daemon", "tests.test_install_acquisition"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_stub_contract", "tests.test_no_daemon", "tests.test_proposal.ScriptedRunTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_enter_send", "tests.test_input", "tests.test_display", "tests.test_regions", "tests.test_screen", "tests.test_packaging_types", "tests.test_install_acquisition", "tests.test_extras"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_enter_send"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_session_stream", "tests.test_slash", "tests.test_task_list_view", "tests.test_work_section", "tests.test_live_work"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_session_stream.FailureTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli_extra", "tests.test_release_audit_installed.CapabilityNoticeTest", "tests.test_stub_contract"]` → exit 0
- `["python3", "-c", "import forgel_code, forgel_code.cli, forgel_code.daemon, forgel_code.interactive, forgel_code.stream, forgel_code.project, forgel_code.commands; print('imports ok')"]` → exit 0
- `["python3", "-m", "unittest", "tests.delivery_engine", "tests.fake_daemon", "tests.test_actions", "tests.test_cli", "tests.test_cli_extra", "tests.test_conversation", "tests.test_engine_confirmation", "tests.test_enter_send", "tests.test_extras", "tests.test_idle_session", "tests.test_in_flight_indicator", "tests.test_install", "tests.test_install_acquisition", "tests.test_interactive", "tests.test_live_activity", "tests.test_live_order", "tests.test_live_work", "tests.test_localization", "tests.test_minimum_engine", "tests.test_no_daemon", "tests.test_packaging", "tests.test_paste", "tests.test_project", "tests.test_prompt_echo", "tests.test_proposal", "tests.test_questions", "tests.test_redact", "tests.test_redact_descriptor", "tests.test_redact_french_joined", "tests.test_redact_french_spanish", "tests.test_release_audit_installed", "tests.test_release_audit_session", "tests.test_retained_text", "tests.test_session_stream", "tests.test_slash", "tests.test_startup_history", "tests.test_stub_contract", "tests.test_task_list_view", "tests.test_work_as_it_moves", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "tests.test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_actions", "tests.test_prompt_echo", "tests.test_proposal", "tests.test_questions", "tests.test_live_work", "tests.test_live_activity", "tests.test_live_order", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_task_list_view", "tests.test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_stub_contract", "tests.test_cli_help_description", "tests.test_actions.UnfinishedActionTest", "tests.test_prompt_echo.TypingWhileTheEngineWorksTest", "tests.test_proposal.UndecidedProposalTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli", "tests.test_cli_extra", "tests.test_engine_confirmation", "tests.test_project", "tests.test_conversation", "tests.test_localization", "tests.test_slash", "tests.test_task_list_view", "tests.test_minimum_engine", "tests.test_session_stream"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste", "tests.test_live_activity", "tests.test_live_order", "tests.test_live_work", "tests.test_work_section", "tests.test_work_as_it_moves", "tests.test_startup_history", "tests.test_idle_session", "tests.test_in_flight_indicator", "tests.test_interactive", "tests.test_questions", "tests.test_proposal", "tests.test_actions", "tests.test_prompt_echo", "tests.test_engine_confirmation"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_proposal", "tests.test_questions", "tests.test_actions", "tests.test_prompt_echo", "tests.test_in_flight_indicator", "tests.test_live_work", "tests.test_live_activity", "tests.test_live_order", "tests.test_work_section", "tests.test_work_as_it_moves", "tests.test_paste", "tests.test_conversation", "tests.test_session_stream", "tests.test_idle_session", "tests.test_engine_confirmation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed", "tests.test_redact", "tests.test_redact_descriptor", "tests.test_redact_french_joined", "tests.test_redact_french_spanish", "tests.test_retained_text", "tests.test_no_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_harness_isolation"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
running test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable", "type": "test_start"}
passed test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable (0.000s)
running test_actions.EntryTest.test_a_request_without_actions_shows_no_entry
FORGEL_TEST_EVENT {"duration": 0.000483, "status": "passed", "test": "test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_a_request_without_actions_shows_no_entry", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "test_actions.EntryTest.test_a_request_without_actions_shows_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever", "type": "test_start"}
passed test_actions.EntryTest.test_a_request_without_actions_shows_no_entry (0.000s)
running test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever
passed test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever (0.000s)
running test_actions.EntryTest.test_a_started_entry_settles_in_place
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_a_started_entry_settles_in_place", "type": "test_start"}
passed test_actions.EntryTest.test_a_started_entry_settles_in_place (0.000s)
running test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content
FORGEL_TEST_EVENT {"duration": 0.000145, "status": "passed", "test": "test_actions.EntryTest.test_a_started_entry_settles_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content", "type": "test_start"}
passed test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content (0.000s)
running test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view", "type": "test_start"}
passed test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view (0.000s)
running test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened
FORGEL_TEST_EVENT {"duration": 0.000287, "status": "passed", "test": "test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened", "type": "test_start"}
passed test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened (0.000s)
running test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language
FORGEL_TEST_EVENT {"duration": 0.000164, "status": "passed", "test": "test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language", "type": "test_start"}
passed test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000161, "status": "passed", "test": "test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language", "type": "test_finish"}
running test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable", "type": "test_start"}
passed test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070989, "status": "passed", "test": "test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order", "type": "test_start"}
running test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order
passed test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062186, "status": "passed", "test": "test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry", "type": "test_start"}
running test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry
passed test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059093, "status": "passed", "test": "test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends", "type": "test_start"}
running test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends
passed test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends (1.573s)
FORGEL_TEST_EVENT {"duration": 1.572687, "status": "passed", "test": "test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome", "type": "test_start"}
running test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome
passed test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060008, "status": "passed", "test": "test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_the_entries_stay_with_their_turn", "type": "test_start"}
running test_actions.LiveActionTest.test_the_entries_stay_with_their_turn
passed test_actions.LiveActionTest.test_the_entries_stay_with_their_turn (0.075s)
FORGEL_TEST_EVENT {"duration": 0.074642, "status": "passed", "test": "test_actions.LiveActionTest.test_the_entries_stay_with_their_turn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll", "type": "test_start"}
running test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll
FORGEL_TEST_EVENT {"duration": 1.070364, "status": "passed", "test": "test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll", "type": "test_finish"}
passed test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll (1.070s)
running test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away", "type": "test_start"}
passed test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060541, "status": "passed", "test": "test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away", "type": "test_finish"}
running test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome", "type": "test_start"}
passed test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000105, "status": "passed", "test": "test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome", "type": "test_start"}
running test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome
passed test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome (0.000s)
running test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own
passed test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome", "type": "test_finish"}
running test_actions.StreamEventTest.test_the_answer_text_is_still_text
passed test_actions.StreamEventTest.test_the_answer_text_is_still_text (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.StreamEventTest.test_the_answer_text_is_still_text", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "test_actions.StreamEventTest.test_the_answer_text_is_still_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed", "type": "test_start"}
running test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event
passed test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event (0.000s)
running test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed
passed test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061105, "status": "passed", "test": "test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed", "type": "test_start"}
running test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed
passed test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103414, "status": "passed", "test": "test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_check_cleanup.CheckCleanupTest.test_successful_check_stops_its_background_process", "type": "test_start"}
running test_check_cleanup.CheckCleanupTest.test_successful_check_stops_its_background_process
passed test_check_cleanup.CheckCleanupTest.test_successful_check_stops_its_background_process (4.052s)
FORGEL_TEST_EVENT {"duration": 4.052252, "status": "passed", "test": "test_check_cleanup.CheckCleanupTest.test_successful_check_stops_its_background_process", "type": "test_finish"}
running test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process", "type": "test_start"}
passed test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process (5.821s)
FORGEL_TEST_EVENT {"duration": 5.821252, "status": "passed", "test": "test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors (0.411s)
FORGEL_TEST_EVENT {"duration": 0.411363, "status": "passed", "test": "test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_accept_reaches_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_accept_reaches_the_engine", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_accept_reaches_the_engine (0.347s)
FORGEL_TEST_EVENT {"duration": 0.347347, "status": "passed", "test": "test_cli.AcceptReworkTest.test_accept_reaches_the_engine", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session (0.339s)
FORGEL_TEST_EVENT {"duration": 0.339067, "status": "passed", "test": "test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks (0.353s)
FORGEL_TEST_EVENT {"duration": 0.352736, "status": "passed", "test": "test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_rework_requires_remarks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_rework_requires_remarks", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_rework_requires_remarks (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053704, "status": "passed", "test": "test_cli.AcceptReworkTest.test_rework_requires_remarks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine", "type": "test_start"}
running test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine
passed test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine (0.449s)
FORGEL_TEST_EVENT {"duration": 0.449071, "status": "passed", "test": "test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine", "type": "test_finish"}
running test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object", "type": "test_start"}
passed test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052662, "status": "passed", "test": "test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field", "type": "test_start"}
running test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field
passed test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053015, "status": "passed", "test": "test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout", "type": "test_start"}
running test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout
passed test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052823, "status": "passed", "test": "test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout", "type": "test_finish"}
running test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field", "type": "test_start"}
passed test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05297, "status": "passed", "test": "test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CliSmokeTests.test_command_help_exits_zero", "type": "test_start"}
running test_cli.CliSmokeTests.test_command_help_exits_zero
passed test_cli.CliSmokeTests.test_command_help_exits_zero (0.004s)
running test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes
FORGEL_TEST_EVENT {"duration": 0.004383, "status": "passed", "test": "test_cli.CliSmokeTests.test_command_help_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes", "type": "test_start"}
passed test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes (0.219s)
FORGEL_TEST_EVENT {"duration": 0.218726, "status": "passed", "test": "test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_start"}
running test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands
passed test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004353, "status": "passed", "test": "test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version", "type": "test_start"}
running test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version
passed test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000146, "status": "passed", "test": "test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version", "type": "test_finish"}
running test_cli.CommandTest.test_engine_is_always_called_with_json_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_engine_is_always_called_with_json_flag", "type": "test_start"}
passed test_cli.CommandTest.test_engine_is_always_called_with_json_flag (1.164s)
FORGEL_TEST_EVENT {"duration": 1.163699, "status": "passed", "test": "test_cli.CommandTest.test_engine_is_always_called_with_json_flag", "type": "test_finish"}
running test_cli.CommandTest.test_engine_option_is_parsed_not_scanned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_engine_option_is_parsed_not_scanned", "type": "test_start"}
passed test_cli.CommandTest.test_engine_option_is_parsed_not_scanned (0.402s)
FORGEL_TEST_EVENT {"duration": 0.402255, "status": "passed", "test": "test_cli.CommandTest.test_engine_option_is_parsed_not_scanned", "type": "test_finish"}
running test_cli.CommandTest.test_json_flag_before_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_json_flag_before_the_command", "type": "test_start"}
passed test_cli.CommandTest.test_json_flag_before_the_command (0.336s)
FORGEL_TEST_EVENT {"duration": 0.336192, "status": "passed", "test": "test_cli.CommandTest.test_json_flag_before_the_command", "type": "test_finish"}
running test_cli.CommandTest.test_json_output_with_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_json_output_with_flag", "type": "test_start"}
passed test_cli.CommandTest.test_json_output_with_flag (1.161s)
FORGEL_TEST_EVENT {"duration": 1.161132, "status": "passed", "test": "test_cli.CommandTest.test_json_output_with_flag", "type": "test_finish"}
running test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json", "type": "test_start"}
passed test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json (0.338s)
FORGEL_TEST_EVENT {"duration": 0.337853, "status": "passed", "test": "test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json", "type": "test_finish"}
running test_cli.CommandTest.test_text_output_without_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_text_output_without_flag", "type": "test_start"}
passed test_cli.CommandTest.test_text_output_without_flag (1.178s)
FORGEL_TEST_EVENT {"duration": 1.177533, "status": "passed", "test": "test_cli.CommandTest.test_text_output_without_flag", "type": "test_finish"}
running test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin", "type": "test_start"}
passed test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin (0.354s)
FORGEL_TEST_EVENT {"duration": 0.353838, "status": "passed", "test": "test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin", "type": "test_finish"}
running test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale", "type": "test_start"}
passed test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale (0.445s)
FORGEL_TEST_EVENT {"duration": 0.445462, "status": "passed", "test": "test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale", "type": "test_finish"}
running test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero", "type": "test_start"}
passed test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero (0.339s)
FORGEL_TEST_EVENT {"duration": 0.338989, "status": "passed", "test": "test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero", "type": "test_finish"}
running test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object", "type": "test_start"}
passed test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object (0.345s)
FORGEL_TEST_EVENT {"duration": 0.345382, "status": "passed", "test": "test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object", "type": "test_finish"}
running test_cli.FailureTest.test_missing_engine_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.FailureTest.test_missing_engine_is_reported", "type": "test_start"}
passed test_cli.FailureTest.test_missing_engine_is_reported (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053811, "status": "passed", "test": "test_cli.FailureTest.test_missing_engine_is_reported", "type": "test_finish"}
running test_cli.HelpTest.test_global_options_are_declared_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.HelpTest.test_global_options_are_declared_once", "type": "test_start"}
passed test_cli.HelpTest.test_global_options_are_declared_once (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001105, "status": "passed", "test": "test_cli.HelpTest.test_global_options_are_declared_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else", "type": "test_start"}
running test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else
passed test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else (0.004s)
running test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set
FORGEL_TEST_EVENT {"duration": 0.004303, "status": "passed", "test": "test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer", "type": "test_start"}
passed test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set (0.000s)
running test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer
passed test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer (0.343s)
FORGEL_TEST_EVENT {"duration": 0.342503, "status": "passed", "test": "test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer", "type": "test_finish"}
running test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt", "type": "test_start"}
passed test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt (0.346s)
FORGEL_TEST_EVENT {"duration": 0.345664, "status": "passed", "test": "test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command (0.343s)
FORGEL_TEST_EVENT {"duration": 0.343195, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action (0.342s)
FORGEL_TEST_EVENT {"duration": 0.342041, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command (0.361s)
FORGEL_TEST_EVENT {"duration": 0.361077, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language (0.355s)
FORGEL_TEST_EVENT {"duration": 0.354585, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object (0.350s)
FORGEL_TEST_EVENT {"duration": 0.3497, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged (0.357s)
FORGEL_TEST_EVENT {"duration": 0.356886, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command (0.353s)
FORGEL_TEST_EVENT {"duration": 0.352658, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053721, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers", "type": "test_finish"}
running test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib", "type": "test_start"}
passed test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib (0.176s)
FORGEL_TEST_EVENT {"duration": 0.175967, "status": "passed", "test": "test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package", "type": "test_start"}
running test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package
passed test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003005, "status": "passed", "test": "test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone", "type": "test_start"}
running test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone
passed test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone (0.355s)
FORGEL_TEST_EVENT {"duration": 0.354552, "status": "passed", "test": "test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone", "type": "test_finish"}
running test_cli.PlanShapeTest.test_free_text_is_the_goal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.PlanShapeTest.test_free_text_is_the_goal", "type": "test_start"}
passed test_cli.PlanShapeTest.test_free_text_is_the_goal (0.354s)
FORGEL_TEST_EVENT {"duration": 0.354248, "status": "passed", "test": "test_cli.PlanShapeTest.test_free_text_is_the_goal", "type": "test_finish"}
running test_cli.PlanShapeTest.test_milestone_is_an_explicit_option
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.PlanShapeTest.test_milestone_is_an_explicit_option", "type": "test_start"}
passed test_cli.PlanShapeTest.test_milestone_is_an_explicit_option (0.348s)
FORGEL_TEST_EVENT {"duration": 0.34752, "status": "passed", "test": "test_cli.PlanShapeTest.test_milestone_is_an_explicit_option", "type": "test_finish"}
running test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project", "type": "test_start"}
passed test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project (0.579s)
FORGEL_TEST_EVENT {"duration": 0.579474, "status": "passed", "test": "test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project", "type": "test_finish"}
running test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed", "type": "test_start"}
passed test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed (0.462s)
FORGEL_TEST_EVENT {"duration": 0.461854, "status": "passed", "test": "test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed", "type": "test_finish"}
running test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command", "type": "test_start"}
passed test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command (0.934s)
FORGEL_TEST_EVENT {"duration": 0.933699, "status": "passed", "test": "test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command", "type": "test_finish"}
running test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project", "type": "test_start"}
passed test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053473, "status": "passed", "test": "test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed", "type": "test_start"}
running test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed
passed test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed (1.122s)
FORGEL_TEST_EVENT {"duration": 1.122485, "status": "passed", "test": "test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed", "type": "test_finish"}
running test_cli.SessionTest.test_default_project_is_not_selected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.SessionTest.test_default_project_is_not_selected", "type": "test_start"}
passed test_cli.SessionTest.test_default_project_is_not_selected (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054644, "status": "passed", "test": "test_cli.SessionTest.test_default_project_is_not_selected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.SessionTest.test_projects_command_goes_to_the_engine", "type": "test_start"}
running test_cli.SessionTest.test_projects_command_goes_to_the_engine
passed test_cli.SessionTest.test_projects_command_goes_to_the_engine (0.349s)
FORGEL_TEST_EVENT {"duration": 0.348625, "status": "passed", "test": "test_cli.SessionTest.test_projects_command_goes_to_the_engine", "type": "test_finish"}
running test_cli.SessionTest.test_use_persists_the_active_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.SessionTest.test_use_persists_the_active_project", "type": "test_start"}
passed test_cli.SessionTest.test_use_persists_the_active_project (0.343s)
FORGEL_TEST_EVENT {"duration": 0.343059, "status": "passed", "test": "test_cli.SessionTest.test_use_persists_the_active_project", "type": "test_finish"}
running test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_start"}
passed test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure (0.353s)
FORGEL_TEST_EVENT {"duration": 0.352539, "status": "passed", "test": "test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_finish"}
running test_cli.StructuredErrorTest.test_string_error_is_carried_through
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StructuredErrorTest.test_string_error_is_carried_through", "type": "test_start"}
passed test_cli.StructuredErrorTest.test_string_error_is_carried_through (0.350s)
FORGEL_TEST_EVENT {"duration": 0.350006, "status": "passed", "test": "test_cli.StructuredErrorTest.test_string_error_is_carried_through", "type": "test_finish"}
running test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object", "type": "test_start"}
passed test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object (0.345s)
FORGEL_TEST_EVENT {"duration": 0.34519, "status": "passed", "test": "test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object", "type": "test_finish"}
running test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes", "type": "test_start"}
passed test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes (0.461s)
FORGEL_TEST_EVENT {"duration": 0.461373, "status": "passed", "test": "test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes", "type": "test_finish"}
running test_cli.StubContractTest.test_stub_rejects_a_missing_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StubContractTest.test_stub_rejects_a_missing_action", "type": "test_start"}
passed test_cli.StubContractTest.test_stub_rejects_a_missing_action (0.363s)
FORGEL_TEST_EVENT {"duration": 0.363161, "status": "passed", "test": "test_cli.StubContractTest.test_stub_rejects_a_missing_action", "type": "test_finish"}
running test_cli.StubContractTest.test_stub_rejects_an_unknown_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StubContractTest.test_stub_rejects_an_unknown_action", "type": "test_start"}
passed test_cli.StubContractTest.test_stub_rejects_an_unknown_action (0.309s)
FORGEL_TEST_EVENT {"duration": 0.308519, "status": "passed", "test": "test_cli.StubContractTest.test_stub_rejects_an_unknown_action", "type": "test_finish"}
running test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send", "type": "test_start"}
passed test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send (0.357s)
FORGEL_TEST_EVENT {"duration": 0.356741, "status": "passed", "test": "test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send", "type": "test_finish"}
running test_cli.TaskLookupTest.test_ambiguous_task_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.TaskLookupTest.test_ambiguous_task_is_an_error", "type": "test_start"}
passed test_cli.TaskLookupTest.test_ambiguous_task_is_an_error (0.337s)
FORGEL_TEST_EVENT {"duration": 0.33685, "status": "passed", "test": "test_cli.TaskLookupTest.test_ambiguous_task_is_an_error", "type": "test_finish"}
running test_cli.TaskLookupTest.test_only_top_level_entries_are_matched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.TaskLookupTest.test_only_top_level_entries_are_matched", "type": "test_start"}
passed test_cli.TaskLookupTest.test_only_top_level_entries_are_matched (0.363s)
FORGEL_TEST_EVENT {"duration": 0.362504, "status": "passed", "test": "test_cli.TaskLookupTest.test_only_top_level_entries_are_matched", "type": "test_finish"}
running test_cli.TaskLookupTest.test_task_id_field_is_understood
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.TaskLookupTest.test_task_id_field_is_understood", "type": "test_start"}
passed test_cli.TaskLookupTest.test_task_id_field_is_understood (0.349s)
FORGEL_TEST_EVENT {"duration": 0.348915, "status": "passed", "test": "test_cli.TaskLookupTest.test_task_id_field_is_understood", "type": "test_finish"}
running test_cli.TaskLookupTest.test_task_shows_only_the_requested_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.TaskLookupTest.test_task_shows_only_the_requested_task", "type": "test_start"}
passed test_cli.TaskLookupTest.test_task_shows_only_the_requested_task (0.348s)
FORGEL_TEST_EVENT {"duration": 0.348133, "status": "passed", "test": "test_cli.TaskLookupTest.test_task_shows_only_the_requested_task", "type": "test_finish"}
running test_cli.TaskLookupTest.test_unknown_task_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.TaskLookupTest.test_unknown_task_is_reported", "type": "test_start"}
passed test_cli.TaskLookupTest.test_unknown_task_is_reported (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413324, "status": "passed", "test": "test_cli.TaskLookupTest.test_unknown_task_is_reported", "type": "test_finish"}
running test_cli_extra.CliSmokeTests.test_help_exits_zero_and_lists_the_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_start"}
passed test_cli_extra.CliSmokeTests.test_help_exits_zero_and_lists_the_commands (0.158s)
FORGEL_TEST_EVENT {"duration": 0.157966, "status": "passed", "test": "test_cli_extra.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_finish"}
running test_cli_extra.CliSmokeTests.test_version_exits_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.CliSmokeTests.test_version_exits_zero", "type": "test_start"}
passed test_cli_extra.CliSmokeTests.test_version_exits_zero (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104312, "status": "passed", "test": "test_cli_extra.CliSmokeTests.test_version_exits_zero", "type": "test_finish"}
running test_cli_extra.EngineIdentityTest.test_failure_names_the_engine_that_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.EngineIdentityTest.test_failure_names_the_engine_that_answered", "type": "test_start"}
passed test_cli_extra.EngineIdentityTest.test_failure_names_the_engine_that_answered (0.437s)
FORGEL_TEST_EVENT {"duration": 0.43713, "status": "passed", "test": "test_cli_extra.EngineIdentityTest.test_failure_names_the_engine_that_answered", "type": "test_finish"}
running test_cli_extra.ExactPhraseTest.test_a_remark_that_starts_with_a_hyphen_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.ExactPhraseTest.test_a_remark_that_starts_with_a_hyphen_is_kept", "type": "test_start"}
passed test_cli_extra.ExactPhraseTest.test_a_remark_that_starts_with_a_hyphen_is_kept (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457574, "status": "passed", "test": "test_cli_extra.ExactPhraseTest.test_a_remark_that_starts_with_a_hyphen_is_kept", "type": "test_finish"}
running test_cli_extra.ExactPhraseTest.test_the_task_example_phrase_reaches_the_engine_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.ExactPhraseTest.test_the_task_example_phrase_reaches_the_engine_unchanged", "type": "test_start"}
passed test_cli_extra.ExactPhraseTest.test_the_task_example_phrase_reaches_the_engine_unchanged (0.498s)
FORGEL_TEST_EVENT {"duration": 0.497941, "status": "passed", "test": "test_cli_extra.ExactPhraseTest.test_the_task_example_phrase_reaches_the_engine_unchanged", "type": "test_finish"}
running test_cli_extra.StructuredErrorPassthroughTest.test_non_zero_exit_error_object_fields_are_delivered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.StructuredErrorPassthroughTest.test_non_zero_exit_error_object_fields_are_delivered", "type": "test_start"}
passed test_cli_extra.StructuredErrorPassthroughTest.test_non_zero_exit_error_object_fields_are_delivered (0.454s)
FORGEL_TEST_EVENT {"duration": 0.454096, "status": "passed", "test": "test_cli_extra.StructuredErrorPassthroughTest.test_non_zero_exit_error_object_fields_are_delivered", "type": "test_finish"}
running test_cli_extra.StructuredErrorPassthroughTest.test_the_human_channel_shows_the_same_fields
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.StructuredErrorPassthroughTest.test_the_human_channel_shows_the_same_fields", "type": "test_start"}
passed test_cli_extra.StructuredErrorPassthroughTest.test_the_human_channel_shows_the_same_fields (0.442s)
FORGEL_TEST_EVENT {"duration": 0.442054, "status": "passed", "test": "test_cli_extra.StructuredErrorPassthroughTest.test_the_human_channel_shows_the_same_fields", "type": "test_finish"}
running test_cli_help_description.HelpDescriptionTest.test_help_printed_as_a_process_carries_the_released_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_help_description.HelpDescriptionTest.test_help_printed_as_a_process_carries_the_released_text", "type": "test_start"}
passed test_cli_help_description.HelpDescriptionTest.test_help_printed_as_a_process_carries_the_released_text (0.119s)
FORGEL_TEST_EVENT {"duration": 0.118857, "status": "passed", "test": "test_cli_help_description.HelpDescriptionTest.test_help_printed_as_a_process_carries_the_released_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_help_description.HelpDescriptionTest.test_the_help_output_carries_the_released_text", "type": "test_start"}
running test_cli_help_description.HelpDescriptionTest.test_the_help_output_carries_the_released_text
FORGEL_TEST_EVENT {"duration": 0.004339, "status": "passed", "test": "test_cli_help_description.HelpDescriptionTest.test_the_help_output_carries_the_released_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_help_description.HelpDescriptionTest.test_the_help_output_does_not_advertise_the_interactive_session", "type": "test_start"}
passed test_cli_help_description.HelpDescriptionTest.test_the_help_output_carries_the_released_text (0.004s)
running test_cli_help_description.HelpDescriptionTest.test_the_help_output_does_not_advertise_the_interactive_session
passed test_cli_help_description.HelpDescriptionTest.test_the_help_output_does_not_advertise_the_interactive_session (0.004s)
running test_cli_help_description.HelpDescriptionTest.test_the_parser_description_is_the_released_text
FORGEL_TEST_EVENT {"duration": 0.003785, "status": "passed", "test": "test_cli_help_description.HelpDescriptionTest.test_the_help_output_does_not_advertise_the_interactive_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_help_description.HelpDescriptionTest.test_the_parser_description_is_the_released_text", "type": "test_start"}
passed test_cli_help_description.HelpDescriptionTest.test_the_parser_description_is_the_released_text (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004052, "status": "passed", "test": "test_cli_help_description.HelpDescriptionTest.test_the_parser_description_is_the_released_text", "type": "test_finish"}
running test_conversation.AppearanceTest.test_a_restored_reply_is_shown_as_it_was_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.AppearanceTest.test_a_restored_reply_is_shown_as_it_was_live", "type": "test_start"}
passed test_conversation.AppearanceTest.test_a_restored_reply_is_shown_as_it_was_live (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056001, "status": "passed", "test": "test_conversation.AppearanceTest.test_a_restored_reply_is_shown_as_it_was_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.AppearanceTest.test_an_answer_that_arrived_in_pieces_comes_back_whole", "type": "test_start"}
running test_conversation.AppearanceTest.test_an_answer_that_arrived_in_pieces_comes_back_whole
passed test_conversation.AppearanceTest.test_an_answer_that_arrived_in_pieces_comes_back_whole (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062772, "status": "passed", "test": "test_conversation.AppearanceTest.test_an_answer_that_arrived_in_pieces_comes_back_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.AppearanceTest.test_owner_and_agent_turns_stay_distinguishable", "type": "test_start"}
running test_conversation.AppearanceTest.test_owner_and_agent_turns_stay_distinguishable
passed test_conversation.AppearanceTest.test_owner_and_agent_turns_stay_distinguishable (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055227, "status": "passed", "test": "test_conversation.AppearanceTest.test_owner_and_agent_turns_stay_distinguishable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.AppearanceTest.test_the_whole_history_scrolls_back_past_the_screen", "type": "test_start"}
running test_conversation.AppearanceTest.test_the_whole_history_scrolls_back_past_the_screen
passed test_conversation.AppearanceTest.test_the_whole_history_scrolls_back_past_the_screen (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053584, "status": "passed", "test": "test_conversation.AppearanceTest.test_the_whole_history_scrolls_back_past_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_decision_taken_in_the_session_travels_with_the_next_message", "type": "test_start"}
running test_conversation.ContinuityTest.test_a_decision_taken_in_the_session_travels_with_the_next_message
passed test_conversation.ContinuityTest.test_a_decision_taken_in_the_session_travels_with_the_next_message (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085897, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_decision_taken_in_the_session_travels_with_the_next_message", "type": "test_finish"}
running test_conversation.ContinuityTest.test_a_kept_conversation_carries_no_secret
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_kept_conversation_carries_no_secret", "type": "test_start"}
passed test_conversation.ContinuityTest.test_a_kept_conversation_carries_no_secret (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062021, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_kept_conversation_carries_no_secret", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_large_message_travels_whole_before_the_earlier_turns", "type": "test_start"}
running test_conversation.ContinuityTest.test_a_large_message_travels_whole_before_the_earlier_turns
passed test_conversation.ContinuityTest.test_a_large_message_travels_whole_before_the_earlier_turns (0.138s)
FORGEL_TEST_EVENT {"duration": 0.13774, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_large_message_travels_whole_before_the_earlier_turns", "type": "test_finish"}
running test_conversation.ContinuityTest.test_a_long_conversation_still_travels_in_one_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_long_conversation_still_travels_in_one_request", "type": "test_start"}
passed test_conversation.ContinuityTest.test_a_long_conversation_still_travels_in_one_request (0.127s)
FORGEL_TEST_EVENT {"duration": 0.12669, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_long_conversation_still_travels_in_one_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_message_too_large_for_the_turns_is_whole_and_still_counted", "type": "test_start"}
running test_conversation.ContinuityTest.test_a_message_too_large_for_the_turns_is_whole_and_still_counted
passed test_conversation.ContinuityTest.test_a_message_too_large_for_the_turns_is_whole_and_still_counted (0.259s)
FORGEL_TEST_EVENT {"duration": 0.258945, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_message_too_large_for_the_turns_is_whole_and_still_counted", "type": "test_finish"}
running test_conversation.ContinuityTest.test_a_second_message_in_one_session_continues_the_first_exchange
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_second_message_in_one_session_continues_the_first_exchange", "type": "test_start"}
passed test_conversation.ContinuityTest.test_a_second_message_in_one_session_continues_the_first_exchange (0.077s)
FORGEL_TEST_EVENT {"duration": 0.077013, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_second_message_in_one_session_continues_the_first_exchange", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_an_action_of_an_earlier_answer_travels_within_the_same_session", "type": "test_start"}
running test_conversation.ContinuityTest.test_an_action_of_an_earlier_answer_travels_within_the_same_session
passed test_conversation.ContinuityTest.test_an_action_of_an_earlier_answer_travels_within_the_same_session (0.076s)
FORGEL_TEST_EVENT {"duration": 0.07614, "status": "passed", "test": "test_conversation.ContinuityTest.test_an_action_of_an_earlier_answer_travels_within_the_same_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_the_actions_and_decisions_of_the_conversation_travel_with_it", "type": "test_start"}
running test_conversation.ContinuityTest.test_the_actions_and_decisions_of_the_conversation_travel_with_it
passed test_conversation.ContinuityTest.test_the_actions_and_decisions_of_the_conversation_travel_with_it (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062458, "status": "passed", "test": "test_conversation.ContinuityTest.test_the_actions_and_decisions_of_the_conversation_travel_with_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_the_next_message_carries_the_earlier_dialogue_in_order", "type": "test_start"}
running test_conversation.ContinuityTest.test_the_next_message_carries_the_earlier_dialogue_in_order
passed test_conversation.ContinuityTest.test_the_next_message_carries_the_earlier_dialogue_in_order (0.075s)
FORGEL_TEST_EVENT {"duration": 0.074677, "status": "passed", "test": "test_conversation.ContinuityTest.test_the_next_message_carries_the_earlier_dialogue_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_the_owner_is_told_how_many_earlier_turns_were_left_out", "type": "test_start"}
running test_conversation.ContinuityTest.test_the_owner_is_told_how_many_earlier_turns_were_left_out
passed test_conversation.ContinuityTest.test_the_owner_is_told_how_many_earlier_turns_were_left_out (0.120s)
FORGEL_TEST_EVENT {"duration": 0.119713, "status": "passed", "test": "test_conversation.ContinuityTest.test_the_owner_is_told_how_many_earlier_turns_were_left_out", "type": "test_finish"}
running test_conversation.ContinuityTest.test_the_owner_text_is_carried_and_restored_unaltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_the_owner_text_is_carried_and_restored_unaltered", "type": "test_start"}
passed test_conversation.ContinuityTest.test_the_owner_text_is_carried_and_restored_unaltered (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084385, "status": "passed", "test": "test_conversation.ContinuityTest.test_the_owner_text_is_carried_and_restored_unaltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_turns_of_another_working_place_never_take_part", "type": "test_start"}
running test_conversation.ContinuityTest.test_turns_of_another_working_place_never_take_part
passed test_conversation.ContinuityTest.test_turns_of_another_working_place_never_take_part (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062732, "status": "passed", "test": "test_conversation.ContinuityTest.test_turns_of_another_working_place_never_take_part", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.InterruptionTest.test_an_interrupted_reply_is_kept_and_marked", "type": "test_start"}
running test_conversation.InterruptionTest.test_an_interrupted_reply_is_kept_and_marked
passed test_conversation.InterruptionTest.test_an_interrupted_reply_is_kept_and_marked (0.076s)
running test_conversation.InterruptionTest.test_the_following_message_continues_from_the_part_that_arrived
FORGEL_TEST_EVENT {"duration": 0.076492, "status": "passed", "test": "test_conversation.InterruptionTest.test_an_interrupted_reply_is_kept_and_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.InterruptionTest.test_the_following_message_continues_from_the_part_that_arrived", "type": "test_start"}
passed test_conversation.InterruptionTest.test_the_following_message_continues_from_the_part_that_arrived (0.086s)
running test_conversation.InterruptionTest.test_the_interruption_survives_a_restart_and_the_conversation_goes_on
FORGEL_TEST_EVENT {"duration": 0.086202, "status": "passed", "test": "test_conversation.InterruptionTest.test_the_following_message_continues_from_the_part_that_arrived", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.InterruptionTest.test_the_interruption_survives_a_restart_and_the_conversation_goes_on", "type": "test_start"}
passed test_conversation.InterruptionTest.test_the_interruption_survives_a_restart_and_the_conversation_goes_on (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089842, "status": "passed", "test": "test_conversation.InterruptionTest.test_the_interruption_survives_a_restart_and_the_conversation_goes_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.RestoreTest.test_an_abrupt_end_keeps_every_completed_exchange", "type": "test_start"}
running test_conversation.RestoreTest.test_an_abrupt_end_keeps_every_completed_exchange
passed test_conversation.RestoreTest.test_an_abrupt_end_keeps_every_completed_exchange (0.088s)
FORGEL_TEST_EVENT {"duration": 0.08781, "status": "passed", "test": "test_conversation.RestoreTest.test_an_abrupt_end_keeps_every_completed_exchange", "type": "test_finish"}
running test_conversation.RestoreTest.test_keeping_the_conversation_never_duplicates_a_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.RestoreTest.test_keeping_the_conversation_never_duplicates_a_turn", "type": "test_start"}
passed test_conversation.RestoreTest.test_keeping_the_conversation_never_duplicates_a_turn (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060666, "status": "passed", "test": "test_conversation.RestoreTest.test_keeping_the_conversation_never_duplicates_a_turn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.RestoreTest.test_the_client_start_shows_the_conversation_without_being_asked", "type": "test_start"}
running test_conversation.RestoreTest.test_the_client_start_shows_the_conversation_without_being_asked
passed test_conversation.RestoreTest.test_the_client_start_shows_the_conversation_without_being_asked (0.356s)
FORGEL_TEST_EVENT {"duration": 0.355791, "status": "passed", "test": "test_conversation.RestoreTest.test_the_client_start_shows_the_conversation_without_being_asked", "type": "test_finish"}
running test_conversation.RestoreTest.test_the_earlier_exchanges_come_back_in_order_and_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.RestoreTest.test_the_earlier_exchanges_come_back_in_order_and_once", "type": "test_start"}
passed test_conversation.RestoreTest.test_the_earlier_exchanges_come_back_in_order_and_once (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089212, "status": "passed", "test": "test_conversation.RestoreTest.test_the_earlier_exchanges_come_back_in_order_and_once", "type": "test_finish"}
running test_conversation.RestoreTest.test_the_session_opens_the_conversation_of_its_own_working_place
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.RestoreTest.test_the_session_opens_the_conversation_of_its_own_working_place", "type": "test_start"}
passed test_conversation.RestoreTest.test_the_session_opens_the_conversation_of_its_own_working_place (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061251, "status": "passed", "test": "test_conversation.RestoreTest.test_the_session_opens_the_conversation_of_its_own_working_place", "type": "test_finish"}
running test_display.SplitSequenceTest.test_a_hat_that_starts_no_control_sequence_is_passed_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_display.SplitSequenceTest.test_a_hat_that_starts_no_control_sequence_is_passed_over", "type": "test_start"}
passed test_display.SplitSequenceTest.test_a_hat_that_starts_no_control_sequence_is_passed_over (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000154, "status": "passed", "test": "test_display.SplitSequenceTest.test_a_hat_that_starts_no_control_sequence_is_passed_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_display.SplitSequenceTest.test_a_split_sequence_moves_the_cursor_as_one_write_would", "type": "test_start"}
running test_display.SplitSequenceTest.test_a_split_sequence_moves_the_cursor_as_one_write_would
passed test_display.SplitSequenceTest.test_a_split_sequence_moves_the_cursor_as_one_write_would (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "test_display.SplitSequenceTest.test_a_split_sequence_moves_the_cursor_as_one_write_would", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_display.SplitSequenceTest.test_an_erase_split_across_writes_still_erases", "type": "test_start"}
running test_display.SplitSequenceTest.test_an_erase_split_across_writes_still_erases
passed test_display.SplitSequenceTest.test_an_erase_split_across_writes_still_erases (0.000s)
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "test_display.SplitSequenceTest.test_an_erase_split_across_writes_still_erases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_display.SplitSequenceTest.test_the_bytes_of_a_split_sequence_are_never_shown", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "test_display.SplitSequenceTest.test_the_bytes_of_a_split_sequence_are_never_shown", "type": "test_finish"}
running test_display.SplitSequenceTest.test_the_bytes_of_a_split_sequence_are_never_shown
passed test_display.SplitSequenceTest.test_the_bytes_of_a_split_sequence_are_never_shown (0.000s)
running test_engine_confirmation.EngineReportReaderTest.test_a_refusal_reports_no_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.EngineReportReaderTest.test_a_refusal_reports_no_version", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "test_engine_confirmation.EngineReportReaderTest.test_a_refusal_reports_no_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.EngineReportReaderTest.test_a_version_nested_in_another_object_is_not_permitted", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "test_engine_confirmation.EngineReportReaderTest.test_a_version_nested_in_another_object_is_not_permitted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.EngineReportReaderTest.test_only_permitted_versions_are_ordered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.8e-05, "status": "passed", "test": "test_engine_confirmation.EngineReportReaderTest.test_only_permitted_versions_are_ordered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.EngineReportReaderTest.test_the_top_level_version_is_the_reported_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "test_engine_confirmation.EngineReportReaderTest.test_the_top_level_version_is_the_reported_one", "type": "test_finish"}
passed test_engine_confirmation.EngineReportReaderTest.test_a_refusal_reports_no_version (0.000s)
running test_engine_confirmation.EngineReportReaderTest.test_a_version_nested_in_another_object_is_not_permitted
passed test_engine_confirmation.EngineReportReaderTest.test_a_version_nested_in_another_object_is_not_permitted (0.000s)
running test_engine_confirmation.EngineReportReaderTest.test_only_permitted_versions_are_ordered
passed test_engine_confirmation.EngineReportReaderTest.test_only_permitted_versions_are_ordered (0.000s)
running test_engine_confirmation.EngineReportReaderTest.test_the_top_level_version_is_the_reported_one
passed test_engine_confirmation.EngineReportReaderTest.test_the_top_level_version_is_the_reported_one (0.000s)
running test_engine_confirmation.MissingEngineJsonTest.test_the_json_answer_names_the_minimum_and_the_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.MissingEngineJsonTest.test_the_json_answer_names_the_minimum_and_the_install", "type": "test_start"}
passed test_engine_confirmation.MissingEngineJsonTest.test_the_json_answer_names_the_minimum_and_the_install (0.153s)
FORGEL_TEST_EVENT {"duration": 0.152815, "status": "passed", "test": "test_engine_confirmation.MissingEngineJsonTest.test_the_json_answer_names_the_minimum_and_the_install", "type": "test_finish"}
running test_engine_confirmation.MissingEngineTest.test_the_message_names_the_minimum_and_the_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.MissingEngineTest.test_the_message_names_the_minimum_and_the_install", "type": "test_start"}
passed test_engine_confirmation.MissingEngineTest.test_the_message_names_the_minimum_and_the_install (0.155s)
FORGEL_TEST_EVENT {"duration": 0.15452, "status": "passed", "test": "test_engine_confirmation.MissingEngineTest.test_the_message_names_the_minimum_and_the_install", "type": "test_finish"}
running test_engine_confirmation.MissingEngineTest.test_the_minimum_is_the_one_the_version_answer_declares
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.MissingEngineTest.test_the_minimum_is_the_one_the_version_answer_declares", "type": "test_start"}
passed test_engine_confirmation.MissingEngineTest.test_the_minimum_is_the_one_the_version_answer_declares (0.257s)
FORGEL_TEST_EVENT {"duration": 0.25712, "status": "passed", "test": "test_engine_confirmation.MissingEngineTest.test_the_minimum_is_the_one_the_version_answer_declares", "type": "test_finish"}
running test_engine_confirmation.OutdatedEngineTest.test_the_json_failure_carries_the_same_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.OutdatedEngineTest.test_the_json_failure_carries_the_same_message", "type": "test_start"}
passed test_engine_confirmation.OutdatedEngineTest.test_the_json_failure_carries_the_same_message (0.408s)
FORGEL_TEST_EVENT {"duration": 0.408133, "status": "passed", "test": "test_engine_confirmation.OutdatedEngineTest.test_the_json_failure_carries_the_same_message", "type": "test_finish"}
running test_engine_confirmation.OutdatedEngineTest.test_the_message_names_both_versions_and_no_work_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.OutdatedEngineTest.test_the_message_names_both_versions_and_no_work_runs", "type": "test_start"}
passed test_engine_confirmation.OutdatedEngineTest.test_the_message_names_both_versions_and_no_work_runs (0.461s)
FORGEL_TEST_EVENT {"duration": 0.460771, "status": "passed", "test": "test_engine_confirmation.OutdatedEngineTest.test_the_message_names_both_versions_and_no_work_runs", "type": "test_finish"}
running test_engine_confirmation.PermittedReportFormTest.test_a_leading_version_marker_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PermittedReportFormTest.test_a_leading_version_marker_changes_nothing", "type": "test_start"}
passed test_engine_confirmation.PermittedReportFormTest.test_a_leading_version_marker_changes_nothing (0.444s)
FORGEL_TEST_EVENT {"duration": 0.443863, "status": "passed", "test": "test_engine_confirmation.PermittedReportFormTest.test_a_leading_version_marker_changes_nothing", "type": "test_finish"}
running test_engine_confirmation.PermittedReportFormTest.test_a_report_among_other_lines_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PermittedReportFormTest.test_a_report_among_other_lines_is_accepted", "type": "test_start"}
passed test_engine_confirmation.PermittedReportFormTest.test_a_report_among_other_lines_is_accepted (0.433s)
FORGEL_TEST_EVENT {"duration": 0.432969, "status": "passed", "test": "test_engine_confirmation.PermittedReportFormTest.test_a_report_among_other_lines_is_accepted", "type": "test_finish"}
running test_engine_confirmation.PermittedReportFormTest.test_an_internal_prerelease_above_the_minimum_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PermittedReportFormTest.test_an_internal_prerelease_above_the_minimum_is_accepted", "type": "test_start"}
passed test_engine_confirmation.PermittedReportFormTest.test_an_internal_prerelease_above_the_minimum_is_accepted (0.443s)
FORGEL_TEST_EVENT {"duration": 0.443437, "status": "passed", "test": "test_engine_confirmation.PermittedReportFormTest.test_an_internal_prerelease_above_the_minimum_is_accepted", "type": "test_finish"}
running test_engine_confirmation.PermittedReportFormTest.test_the_guaranteed_report_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PermittedReportFormTest.test_the_guaranteed_report_is_accepted", "type": "test_start"}
passed test_engine_confirmation.PermittedReportFormTest.test_the_guaranteed_report_is_accepted (0.439s)
FORGEL_TEST_EVENT {"duration": 0.439002, "status": "passed", "test": "test_engine_confirmation.PermittedReportFormTest.test_the_guaranteed_report_is_accepted", "type": "test_finish"}
running test_engine_confirmation.PermittedReportFormTest.test_trailing_zero_components_change_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PermittedReportFormTest.test_trailing_zero_components_change_nothing", "type": "test_start"}
passed test_engine_confirmation.PermittedReportFormTest.test_trailing_zero_components_change_nothing (0.630s)
FORGEL_TEST_EVENT {"duration": 0.629965, "status": "passed", "test": "test_engine_confirmation.PermittedReportFormTest.test_trailing_zero_components_change_nothing", "type": "test_finish"}
running test_engine_confirmation.PreReleaseOrderingTest.test_a_prerelease_below_the_minimum_is_not_supported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_a_prerelease_below_the_minimum_is_not_supported", "type": "test_start"}
passed test_engine_confirmation.PreReleaseOrderingTest.test_a_prerelease_below_the_minimum_is_not_supported (0.000s)
running test_engine_confirmation.PreReleaseOrderingTest.test_prerelease_numbers_order_numerically
FORGEL_TEST_EVENT {"duration": 0.00017, "status": "passed", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_a_prerelease_below_the_minimum_is_not_supported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_prerelease_numbers_order_numerically", "type": "test_start"}
passed test_engine_confirmation.PreReleaseOrderingTest.test_prerelease_numbers_order_numerically (0.000s)
running test_engine_confirmation.PreReleaseOrderingTest.test_the_pep_440_spellings_are_the_same_versions
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_prerelease_numbers_order_numerically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_the_pep_440_spellings_are_the_same_versions", "type": "test_start"}
passed test_engine_confirmation.PreReleaseOrderingTest.test_the_pep_440_spellings_are_the_same_versions (0.000s)
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_the_pep_440_spellings_are_the_same_versions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_the_stages_order_alpha_beta_rc_final", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_the_stages_order_alpha_beta_rc_final", "type": "test_finish"}
running test_engine_confirmation.PreReleaseOrderingTest.test_the_stages_order_alpha_beta_rc_final
passed test_engine_confirmation.PreReleaseOrderingTest.test_the_stages_order_alpha_beta_rc_final (0.000s)
running test_engine_confirmation.UnconfirmedEngineTest.test_the_message_names_the_declared_minimum
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnconfirmedEngineTest.test_the_message_names_the_declared_minimum", "type": "test_start"}
passed test_engine_confirmation.UnconfirmedEngineTest.test_the_message_names_the_declared_minimum (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457891, "status": "passed", "test": "test_engine_confirmation.UnconfirmedEngineTest.test_the_message_names_the_declared_minimum", "type": "test_finish"}
running test_engine_confirmation.UnreadableReportTest.test_the_human_answer_names_the_minimum_and_the_upgrade
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnreadableReportTest.test_the_human_answer_names_the_minimum_and_the_upgrade", "type": "test_start"}
passed test_engine_confirmation.UnreadableReportTest.test_the_human_answer_names_the_minimum_and_the_upgrade (0.410s)
FORGEL_TEST_EVENT {"duration": 0.4098, "status": "passed", "test": "test_engine_confirmation.UnreadableReportTest.test_the_human_answer_names_the_minimum_and_the_upgrade", "type": "test_finish"}
running test_engine_confirmation.UnreadableReportTest.test_the_json_answer_carries_the_same_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnreadableReportTest.test_the_json_answer_carries_the_same_message", "type": "test_start"}
passed test_engine_confirmation.UnreadableReportTest.test_the_json_answer_carries_the_same_message (0.415s)
FORGEL_TEST_EVENT {"duration": 0.415313, "status": "passed", "test": "test_engine_confirmation.UnreadableReportTest.test_the_json_answer_carries_the_same_message", "type": "test_finish"}
running test_engine_confirmation.UnusableVersionTest.test_a_non_numeric_version_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnusableVersionTest.test_a_non_numeric_version_is_refused", "type": "test_start"}
passed test_engine_confirmation.UnusableVersionTest.test_a_non_numeric_version_is_refused (0.410s)
FORGEL_TEST_EVENT {"duration": 0.410158, "status": "passed", "test": "test_engine_confirmation.UnusableVersionTest.test_a_non_numeric_version_is_refused", "type": "test_finish"}
running test_engine_confirmation.UnusableVersionTest.test_a_prerelease_below_the_minimum_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnusableVersionTest.test_a_prerelease_below_the_minimum_is_refused", "type": "test_start"}
passed test_engine_confirmation.UnusableVersionTest.test_a_prerelease_below_the_minimum_is_refused (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409916, "status": "passed", "test": "test_engine_confirmation.UnusableVersionTest.test_a_prerelease_below_the_minimum_is_refused", "type": "test_finish"}
running test_engine_confirmation.UnusableVersionTest.test_an_answer_without_a_version_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnusableVersionTest.test_an_answer_without_a_version_is_refused", "type": "test_start"}
passed test_engine_confirmation.UnusableVersionTest.test_an_answer_without_a_version_is_refused (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409635, "status": "passed", "test": "test_engine_confirmation.UnusableVersionTest.test_an_answer_without_a_version_is_refused", "type": "test_finish"}
running test_enter_send.EnterSendTest.test_arrows_and_in_line_editing_work_on_the_message_over_the_task_list
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_arrows_and_in_line_editing_work_on_the_message_over_the_task_list", "type": "test_start"}
passed test_enter_send.EnterSendTest.test_arrows_and_in_line_editing_work_on_the_message_over_the_task_list (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063233, "status": "passed", "test": "test_enter_send.EnterSendTest.test_arrows_and_in_line_editing_work_on_the_message_over_the_task_list", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_enter_accepts_a_slash_suggestion_instead_of_sending_raw_text", "type": "test_start"}
running test_enter_send.EnterSendTest.test_enter_accepts_a_slash_suggestion_instead_of_sending_raw_text
passed test_enter_send.EnterSendTest.test_enter_accepts_a_slash_suggestion_instead_of_sending_raw_text (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061116, "status": "passed", "test": "test_enter_send.EnterSendTest.test_enter_accepts_a_slash_suggestion_instead_of_sending_raw_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_a_task_detail_is_open", "type": "test_start"}
running test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_a_task_detail_is_open
passed test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_a_task_detail_is_open (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090555, "status": "passed", "test": "test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_a_task_detail_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_the_task_list_is_open", "type": "test_start"}
running test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_the_task_list_is_open
passed test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_the_task_list_is_open (0.094s)
running test_enter_send.EnterSendTest.test_enter_with_an_empty_input_window_still_opens_the_task_detail
FORGEL_TEST_EVENT {"duration": 0.094223, "status": "passed", "test": "test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_the_task_list_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_enter_with_an_empty_input_window_still_opens_the_task_detail", "type": "test_start"}
passed test_enter_send.EnterSendTest.test_enter_with_an_empty_input_window_still_opens_the_task_detail (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062659, "status": "passed", "test": "test_enter_send.EnterSendTest.test_enter_with_an_empty_input_window_still_opens_the_task_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_pasting_lines_only_fills_the_input_and_a_later_enter_sends_it", "type": "test_start"}
running test_enter_send.EnterSendTest.test_pasting_lines_only_fills_the_input_and_a_later_enter_sends_it
passed test_enter_send.EnterSendTest.test_pasting_lines_only_fills_the_input_and_a_later_enter_sends_it (0.061s)
FORGEL_TEST_EVENT {"duration": 0.06138, "status": "passed", "test": "test_enter_send.EnterSendTest.test_pasting_lines_only_fills_the_input_and_a_later_enter_sends_it", "type": "test_finish"}
running test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample", "type": "test_start"}
passed test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample (0.126s)
FORGEL_TEST_EVENT {"duration": 0.125853, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement", "type": "test_start"}
running test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement
passed test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement (0.089s)
running test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles
FORGEL_TEST_EVENT {"duration": 0.088609, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles", "type": "test_start"}
passed test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086828, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles", "type": "test_finish"}
running test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table", "type": "test_start"}
passed test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087021, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical", "type": "test_start"}
running test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical
passed test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089249, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table", "type": "test_start"}
running test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table
passed test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table (0.088s)
FORGEL_TEST_EVENT {"duration": 0.088423, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table", "type": "test_finish"}
running test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero", "type": "test_start"}
passed test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000303, "status": "passed", "test": "test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero", "type": "test_finish"}
running test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra", "type": "test_start"}
passed test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001389, "status": "passed", "test": "test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra", "type": "test_finish"}
running test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test", "type": "test_start"}
passed test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test (0.000s)
running test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement
FORGEL_TEST_EVENT {"duration": 0.00043, "status": "passed", "test": "test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement", "type": "test_start"}
passed test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement (0.000s)
running test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement
FORGEL_TEST_EVENT {"duration": 0.000433, "status": "passed", "test": "test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement", "type": "test_start"}
passed test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement (0.000s)
running test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library
FORGEL_TEST_EVENT {"duration": 0.000294, "status": "passed", "test": "test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library", "type": "test_start"}
passed test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006468, "status": "passed", "test": "test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library", "type": "test_finish"}
running test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only", "type": "test_start"}
passed test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000495, "status": "passed", "test": "test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata", "type": "test_start"}
running test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata
passed test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata (0.173s)
FORGEL_TEST_EVENT {"duration": 0.173113, "status": "passed", "test": "test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata", "type": "test_finish"}
running test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata", "type": "test_start"}
passed test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata (0.107s)
FORGEL_TEST_EVENT {"duration": 0.106593, "status": "passed", "test": "test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist", "type": "test_start"}
running test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist
passed test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist (0.152s)
FORGEL_TEST_EVENT {"duration": 0.151988, "status": "passed", "test": "test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist", "type": "test_finish"}
running test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata", "type": "test_start"}
passed test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103457, "status": "passed", "test": "test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel", "type": "test_start"}
running test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel
passed test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103091, "status": "passed", "test": "test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_the_build_needs_no_requirements", "type": "test_start"}
running test_extras.WheelExtrasTest.test_the_build_needs_no_requirements
passed test_extras.WheelExtrasTest.test_the_build_needs_no_requirements (0.080s)
FORGEL_TEST_EVENT {"duration": 0.080437, "status": "passed", "test": "test_extras.WheelExtrasTest.test_the_build_needs_no_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency", "type": "test_start"}
running test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency
passed test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104632, "status": "passed", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra", "type": "test_start"}
running test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra
passed test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105888, "status": "passed", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra", "type": "test_finish"}
running test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker", "type": "test_start"}
passed test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103672, "status": "passed", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement", "type": "test_start"}
running test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement
passed test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104731, "status": "passed", "test": "test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement", "type": "test_finish"}
running test_harness_isolation.QuestionStateWaitTest.test_an_empty_or_missing_state_is_not_taken_as_the_expected_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_an_empty_or_missing_state_is_not_taken_as_the_expected_state", "type": "test_start"}
passed test_harness_isolation.QuestionStateWaitTest.test_an_empty_or_missing_state_is_not_taken_as_the_expected_state (0.629s)
FORGEL_TEST_EVENT {"duration": 0.629483, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_an_empty_or_missing_state_is_not_taken_as_the_expected_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_empty_at_first_read", "type": "test_start"}
running test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_empty_at_first_read
passed test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_empty_at_first_read (0.209s)
FORGEL_TEST_EVENT {"duration": 0.208819, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_empty_at_first_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_not_yet_written", "type": "test_start"}
running test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_not_yet_written
passed test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_not_yet_written (0.232s)
running test_harness_isolation.QuestionStateWaitTest.test_the_state_that_arrives_after_a_delay_is_observed
FORGEL_TEST_EVENT {"duration": 0.231826, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_not_yet_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_arrives_after_a_delay_is_observed", "type": "test_start"}
passed test_harness_isolation.QuestionStateWaitTest.test_the_state_that_arrives_after_a_delay_is_observed (0.221s)
running test_harness_isolation.QuestionStateWaitTest.test_the_state_that_is_already_there_is_taken_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.221114, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_arrives_after_a_delay_is_observed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_is_already_there_is_taken_without_a_wait", "type": "test_start"}
passed test_harness_isolation.QuestionStateWaitTest.test_the_state_that_is_already_there_is_taken_without_a_wait (0.001s)
running test_harness_isolation.QuestionStateWaitTest.test_the_state_that_never_appears_fails_at_the_limit_with_both_states
FORGEL_TEST_EVENT {"duration": 0.000747, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_is_already_there_is_taken_without_a_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_never_appears_fails_at_the_limit_with_both_states", "type": "test_start"}
passed test_harness_isolation.QuestionStateWaitTest.test_the_state_that_never_appears_fails_at_the_limit_with_both_states (0.317s)
FORGEL_TEST_EVENT {"duration": 0.316854, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_never_appears_fails_at_the_limit_with_both_states", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.SlashSuiteIsolationTest.test_a_check_that_fails_partway_ends_what_it_started", "type": "test_start"}
running test_harness_isolation.SlashSuiteIsolationTest.test_a_check_that_fails_partway_ends_what_it_started
passed test_harness_isolation.SlashSuiteIsolationTest.test_a_check_that_fails_partway_ends_what_it_started (3.732s)
FORGEL_TEST_EVENT {"duration": 3.731549, "status": "passed", "test": "test_harness_isolation.SlashSuiteIsolationTest.test_a_check_that_fails_partway_ends_what_it_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.SlashSuiteIsolationTest.test_the_checks_reach_the_same_outcomes_in_another_order_and_again", "type": "test_start"}
running test_harness_isolation.SlashSuiteIsolationTest.test_the_checks_reach_the_same_outcomes_in_another_order_and_again
passed test_harness_isolation.SlashSuiteIsolationTest.test_the_checks_reach_the_same_outcomes_in_another_order_and_again (2.253s)
FORGEL_TEST_EVENT {"duration": 2.252623, "status": "passed", "test": "test_harness_isolation.SlashSuiteIsolationTest.test_the_checks_reach_the_same_outcomes_in_another_order_and_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.ConfirmedEngineTest.test_a_missing_engine_names_no_version", "type": "test_start"}
running test_identity_block.ConfirmedEngineTest.test_a_missing_engine_names_no_version
passed test_identity_block.ConfirmedEngineTest.test_a_missing_engine_names_no_version (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004821, "status": "passed", "test": "test_identity_block.ConfirmedEngineTest.test_a_missing_engine_names_no_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.ConfirmedEngineTest.test_a_supported_engine_names_the_version_it_reported", "type": "test_start"}
running test_identity_block.ConfirmedEngineTest.test_a_supported_engine_names_the_version_it_reported
passed test_identity_block.ConfirmedEngineTest.test_a_supported_engine_names_the_version_it_reported (0.276s)
FORGEL_TEST_EVENT {"duration": 0.275978, "status": "passed", "test": "test_identity_block.ConfirmedEngineTest.test_a_supported_engine_names_the_version_it_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.ConfirmedEngineTest.test_an_engine_that_reports_no_version_names_none", "type": "test_start"}
running test_identity_block.ConfirmedEngineTest.test_an_engine_that_reports_no_version_names_none
passed test_identity_block.ConfirmedEngineTest.test_an_engine_that_reports_no_version_names_none (0.289s)
FORGEL_TEST_EVENT {"duration": 0.289248, "status": "passed", "test": "test_identity_block.ConfirmedEngineTest.test_an_engine_that_reports_no_version_names_none", "type": "test_finish"}
running test_identity_block.ConfirmedEngineTest.test_an_outdated_engine_still_names_the_version_it_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.ConfirmedEngineTest.test_an_outdated_engine_still_names_the_version_it_reported", "type": "test_start"}
passed test_identity_block.ConfirmedEngineTest.test_an_outdated_engine_still_names_the_version_it_reported (0.297s)
FORGEL_TEST_EVENT {"duration": 0.296711, "status": "passed", "test": "test_identity_block.ConfirmedEngineTest.test_an_outdated_engine_still_names_the_version_it_reported", "type": "test_finish"}
running test_identity_block.IdentityTextTest.test_an_unreported_engine_version_is_stated_plainly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.IdentityTextTest.test_an_unreported_engine_version_is_stated_plainly", "type": "test_start"}
passed test_identity_block.IdentityTextTest.test_an_unreported_engine_version_is_stated_plainly (0.000s)
running test_identity_block.IdentityTextTest.test_the_block_fits_every_display_it_is_drawn_on
FORGEL_TEST_EVENT {"duration": 0.000228, "status": "passed", "test": "test_identity_block.IdentityTextTest.test_an_unreported_engine_version_is_stated_plainly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.IdentityTextTest.test_the_block_fits_every_display_it_is_drawn_on", "type": "test_start"}
passed test_identity_block.IdentityTextTest.test_the_block_fits_every_display_it_is_drawn_on (0.000s)
running test_identity_block.IdentityTextTest.test_the_block_is_an_ascii_logo_with_both_versions
FORGEL_TEST_EVENT {"duration": 0.000301, "status": "passed", "test": "test_identity_block.IdentityTextTest.test_the_block_fits_every_display_it_is_drawn_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.IdentityTextTest.test_the_block_is_an_ascii_logo_with_both_versions", "type": "test_start"}
passed test_identity_block.IdentityTextTest.test_the_block_is_an_ascii_logo_with_both_versions (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "test_identity_block.IdentityTextTest.test_the_block_is_an_ascii_logo_with_both_versions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.IdentityTextTest.test_the_engine_version_is_the_one_reported_and_nothing_else", "type": "test_start"}
running test_identity_block.IdentityTextTest.test_the_engine_version_is_the_one_reported_and_nothing_else
passed test_identity_block.IdentityTextTest.test_the_engine_version_is_the_one_reported_and_nothing_else (0.000s)
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "test_identity_block.IdentityTextTest.test_the_engine_version_is_the_one_reported_and_nothing_else", "type": "test_finish"}
running test_identity_block.PainterOnceTest.test_a_window_resize_does_not_write_the_block_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.PainterOnceTest.test_a_window_resize_does_not_write_the_block_again", "type": "test_start"}
passed test_identity_block.PainterOnceTest.test_a_window_resize_does_not_write_the_block_again (0.001s)
running test_identity_block.PainterOnceTest.test_typing_and_journal_growth_never_write_the_block_twice
FORGEL_TEST_EVENT {"duration": 0.00059, "status": "passed", "test": "test_identity_block.PainterOnceTest.test_a_window_resize_does_not_write_the_block_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.PainterOnceTest.test_typing_and_journal_growth_never_write_the_block_twice", "type": "test_start"}
passed test_identity_block.PainterOnceTest.test_typing_and_journal_growth_never_write_the_block_twice (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001007, "status": "passed", "test": "test_identity_block.PainterOnceTest.test_typing_and_journal_growth_never_write_the_block_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_a_captured_stream_keeps_its_plain_output", "type": "test_start"}
running test_identity_block.SessionIdentityTest.test_a_captured_stream_keeps_its_plain_output
passed test_identity_block.SessionIdentityTest.test_a_captured_stream_keeps_its_plain_output (0.001s)
running test_identity_block.SessionIdentityTest.test_an_engine_without_a_version_states_it_unavailable
FORGEL_TEST_EVENT {"duration": 0.000938, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_a_captured_stream_keeps_its_plain_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_an_engine_without_a_version_states_it_unavailable", "type": "test_start"}
passed test_identity_block.SessionIdentityTest.test_an_engine_without_a_version_states_it_unavailable (0.001s)
running test_identity_block.SessionIdentityTest.test_markdown_and_a_diff_are_still_drawn_with_the_block_present
FORGEL_TEST_EVENT {"duration": 0.000926, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_an_engine_without_a_version_states_it_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_markdown_and_a_diff_are_still_drawn_with_the_block_present", "type": "test_start"}
passed test_identity_block.SessionIdentityTest.test_markdown_and_a_diff_are_still_drawn_with_the_block_present (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001771, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_markdown_and_a_diff_are_still_drawn_with_the_block_present", "type": "test_finish"}
running test_identity_block.SessionIdentityTest.test_resizing_the_window_and_refreshing_another_region_write_it_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_resizing_the_window_and_refreshing_another_region_write_it_once", "type": "test_start"}
passed test_identity_block.SessionIdentityTest.test_resizing_the_window_and_refreshing_another_region_write_it_once (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001598, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_resizing_the_window_and_refreshing_another_region_write_it_once", "type": "test_finish"}
running test_identity_block.SessionIdentityTest.test_the_first_screen_shows_the_logo_and_both_versions_above_the_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_the_first_screen_shows_the_logo_and_both_versions_above_the_input", "type": "test_start"}
passed test_identity_block.SessionIdentityTest.test_the_first_screen_shows_the_logo_and_both_versions_above_the_input (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001046, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_the_first_screen_shows_the_logo_and_both_versions_above_the_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_typing_scrolling_and_redrawing_write_the_block_once", "type": "test_start"}
running test_identity_block.SessionIdentityTest.test_typing_scrolling_and_redrawing_write_the_block_once
passed test_identity_block.SessionIdentityTest.test_typing_scrolling_and_redrawing_write_the_block_once (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001753, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_typing_scrolling_and_redrawing_write_the_block_once", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_change_made_elsewhere_appears_with_the_next_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_change_made_elsewhere_appears_with_the_next_request", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_change_made_elsewhere_appears_with_the_next_request (1.506s)
FORGEL_TEST_EVENT {"duration": 1.506097, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_change_made_elsewhere_appears_with_the_next_request", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_change_of_one_projects_work_keeps_the_other_projects_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_change_of_one_projects_work_keeps_the_other_projects_message", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_change_of_one_projects_work_keeps_the_other_projects_message (1.417s)
FORGEL_TEST_EVENT {"duration": 1.41686, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_change_of_one_projects_work_keeps_the_other_projects_message", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_failure_is_stated_when_the_owner_asks_and_the_session_goes_on
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_failure_is_stated_when_the_owner_asks_and_the_session_goes_on", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_failure_is_stated_when_the_owner_asks_and_the_session_goes_on (1.124s)
FORGEL_TEST_EVENT {"duration": 1.12369, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_failure_is_stated_when_the_owner_asks_and_the_session_goes_on", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_half_written_sentence_is_kept_and_sent_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_half_written_sentence_is_kept_and_sent_whole", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_half_written_sentence_is_kept_and_sent_whole (1.408s)
FORGEL_TEST_EVENT {"duration": 1.408447, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_half_written_sentence_is_kept_and_sent_whole", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_listing_states_its_projects_only_when_it_states_their_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_listing_states_its_projects_only_when_it_states_their_work", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_listing_states_its_projects_only_when_it_states_their_work (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05302, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_listing_states_its_projects_only_when_it_states_their_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_listing_summary_keeps_every_projects_own_work_and_changes", "type": "test_start"}
running test_idle_session.IdleSessionTest.test_a_listing_summary_keeps_every_projects_own_work_and_changes
passed test_idle_session.IdleSessionTest.test_a_listing_summary_keeps_every_projects_own_work_and_changes (1.463s)
FORGEL_TEST_EVENT {"duration": 1.46302, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_listing_summary_keeps_every_projects_own_work_and_changes", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_listing_that_only_names_its_projects_shows_their_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_listing_that_only_names_its_projects_shows_their_work", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_listing_that_only_names_its_projects_shows_their_work (1.399s)
FORGEL_TEST_EVENT {"duration": 1.399275, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_listing_that_only_names_its_projects_shows_their_work", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_listing_that_states_every_project_is_shown_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_listing_that_states_every_project_is_shown_once", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_listing_that_states_every_project_is_shown_once (0.350s)
FORGEL_TEST_EVENT {"duration": 0.350163, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_listing_that_states_every_project_is_shown_once", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_project_that_states_its_work_in_its_own_words_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_project_that_states_its_work_in_its_own_words_is_shown", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_project_that_states_its_work_in_its_own_words_is_shown (0.347s)
FORGEL_TEST_EVENT {"duration": 0.3466, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_project_that_states_its_work_in_its_own_words_is_shown", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_projects_identity_stays_whole_on_a_narrow_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_projects_identity_stays_whole_on_a_narrow_screen", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_projects_identity_stays_whole_on_a_narrow_screen (0.339s)
FORGEL_TEST_EVENT {"duration": 0.338503, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_projects_identity_stays_whole_on_a_narrow_screen", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_question_keeps_its_place_when_the_state_cannot_be_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_question_keeps_its_place_when_the_state_cannot_be_read", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_question_keeps_its_place_when_the_state_cannot_be_read (3.461s)
FORGEL_TEST_EVENT {"duration": 3.460876, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_question_keeps_its_place_when_the_state_cannot_be_read", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_question_naming_its_project_is_answered_on_that_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_question_naming_its_project_is_answered_on_that_project", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_question_naming_its_project_is_answered_on_that_project (0.450s)
FORGEL_TEST_EVENT {"duration": 0.450149, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_question_naming_its_project_is_answered_on_that_project", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_question_that_arrives_while_the_owner_waits_is_shown_and_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_question_that_arrives_while_the_owner_waits_is_shown_and_answered", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_question_that_arrives_while_the_owner_waits_is_shown_and_answered (1.482s)
FORGEL_TEST_EVENT {"duration": 1.4822, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_question_that_arrives_while_the_owner_waits_is_shown_and_answered", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_question_the_session_reports_is_answered_on_its_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_question_the_session_reports_is_answered_on_its_project", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_question_the_session_reports_is_answered_on_its_project (0.457s)
FORGEL_TEST_EVENT {"duration": 0.457479, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_question_the_session_reports_is_answered_on_its_project", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_report_that_states_a_projects_work_is_shown_as_it_gave_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_report_that_states_a_projects_work_is_shown_as_it_gave_it", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_report_that_states_a_projects_work_is_shown_as_it_gave_it (0.419s)
FORGEL_TEST_EVENT {"duration": 0.419017, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_report_that_states_a_projects_work_is_shown_as_it_gave_it", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_an_answer_never_runs_beside_a_read_of_the_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_an_answer_never_runs_beside_a_read_of_the_state", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_an_answer_never_runs_beside_a_read_of_the_state (10.682s)
FORGEL_TEST_EVENT {"duration": 10.681932, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_an_answer_never_runs_beside_a_read_of_the_state", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_an_idle_session_reads_only_what_the_owner_waits_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_an_idle_session_reads_only_what_the_owner_waits_for", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_an_idle_session_reads_only_what_the_owner_waits_for (3.372s)
FORGEL_TEST_EVENT {"duration": 3.372098, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_an_idle_session_reads_only_what_the_owner_waits_for", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_each_projects_stage_transition_reaches_a_no_project_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_each_projects_stage_transition_reaches_a_no_project_session", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_each_projects_stage_transition_reaches_a_no_project_session (1.395s)
FORGEL_TEST_EVENT {"duration": 1.395174, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_each_projects_stage_transition_reaches_a_no_project_session", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_every_project_the_daemon_holds_is_shown_with_its_own_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_every_project_the_daemon_holds_is_shown_with_its_own_work", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_every_project_the_daemon_holds_is_shown_with_its_own_work (0.395s)
FORGEL_TEST_EVENT {"duration": 0.394594, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_every_project_the_daemon_holds_is_shown_with_its_own_work", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_input_that_ends_at_once_still_prompts_and_ends_cleanly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_input_that_ends_at_once_still_prompts_and_ends_cleanly", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_input_that_ends_at_once_still_prompts_and_ends_cleanly (0.364s)
FORGEL_TEST_EVENT {"duration": 0.363681, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_input_that_ends_at_once_still_prompts_and_ends_cleanly", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_projects_the_daemon_holds_are_shown_from_their_own_keys
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_projects_the_daemon_holds_are_shown_from_their_own_keys", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_projects_the_daemon_holds_are_shown_from_their_own_keys (0.354s)
FORGEL_TEST_EVENT {"duration": 0.353778, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_projects_the_daemon_holds_are_shown_from_their_own_keys", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_the_state_is_shown_when_the_session_opens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_the_state_is_shown_when_the_session_opens", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_the_state_is_shown_when_the_session_opens (0.442s)
FORGEL_TEST_EVENT {"duration": 0.441559, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_the_state_is_shown_when_the_session_opens", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_work_that_moved_past_the_reports_text_still_appears
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_work_that_moved_past_the_reports_text_still_appears", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_work_that_moved_past_the_reports_text_still_appears (1.500s)
FORGEL_TEST_EVENT {"duration": 1.500393, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_work_that_moved_past_the_reports_text_still_appears", "type": "test_finish"}
running test_idle_session.LeavingSessionTest.test_a_request_that_ended_unexpectedly_holds_no_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.LeavingSessionTest.test_a_request_that_ended_unexpectedly_holds_no_session", "type": "test_start"}
passed test_idle_session.LeavingSessionTest.test_a_request_that_ended_unexpectedly_holds_no_session (0.347s)
FORGEL_TEST_EVENT {"duration": 0.346818, "status": "passed", "test": "test_idle_session.LeavingSessionTest.test_a_request_that_ended_unexpectedly_holds_no_session", "type": "test_finish"}
running test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_after_a_command_the_engine_refuses
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_after_a_command_the_engine_refuses", "type": "test_start"}
passed test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_after_a_command_the_engine_refuses (0.402s)
FORGEL_TEST_EVENT {"duration": 0.402387, "status": "passed", "test": "test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_after_a_command_the_engine_refuses", "type": "test_finish"}
running test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_while_an_answer_is_arriving
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_while_an_answer_is_arriving", "type": "test_start"}
passed test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_while_an_answer_is_arriving (2.458s)
FORGEL_TEST_EVENT {"duration": 2.457862, "status": "passed", "test": "test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_while_an_answer_is_arriving", "type": "test_finish"}
running test_idle_session.LeavingSessionTest.test_leaving_the_session_ends_it_though_a_command_still_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.LeavingSessionTest.test_leaving_the_session_ends_it_though_a_command_still_runs", "type": "test_start"}
passed test_idle_session.LeavingSessionTest.test_leaving_the_session_ends_it_though_a_command_still_runs (2.562s)
FORGEL_TEST_EVENT {"duration": 2.561844, "status": "passed", "test": "test_idle_session.LeavingSessionTest.test_leaving_the_session_ends_it_though_a_command_still_runs", "type": "test_finish"}
running test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_start"}
passed test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean (1.675s)
FORGEL_TEST_EVENT {"duration": 1.675232, "status": "passed", "test": "test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_start"}
running test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown
passed test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown (4.084s)
FORGEL_TEST_EVENT {"duration": 4.084245, "status": "passed", "test": "test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_finish"}
running test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_start"}
passed test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00224, "status": "passed", "test": "test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_finish"}
running test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_start"}
passed test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action (0.468s)
FORGEL_TEST_EVENT {"duration": 0.468427, "status": "passed", "test": "test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_finish"}
running test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_start"}
passed test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place (1.577s)
FORGEL_TEST_EVENT {"duration": 1.577055, "status": "passed", "test": "test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_start"}
running test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator
passed test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator (0.092s)
FORGEL_TEST_EVENT {"duration": 0.091569, "status": "passed", "test": "test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_start"}
running test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator
passed test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator (0.680s)
FORGEL_TEST_EVENT {"duration": 0.680313, "status": "passed", "test": "test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_finish"}
running test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_start"}
passed test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves (1.069s)
FORGEL_TEST_EVENT {"duration": 1.069246, "status": "passed", "test": "test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_finish"}
running test_input.DrawnRowsTest.test_a_message_drawn_as_one_row_still_recalls_the_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_a_message_drawn_as_one_row_still_recalls_the_history", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "test_input.DrawnRowsTest.test_a_message_drawn_as_one_row_still_recalls_the_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_a_redrawn_window_is_followed_at_once", "type": "test_start"}
passed test_input.DrawnRowsTest.test_a_message_drawn_as_one_row_still_recalls_the_history (0.000s)
running test_input.DrawnRowsTest.test_a_redrawn_window_is_followed_at_once
passed test_input.DrawnRowsTest.test_a_redrawn_window_is_followed_at_once (0.000s)
running test_input.DrawnRowsTest.test_a_wide_character_is_never_split_by_the_caret
FORGEL_TEST_EVENT {"duration": 0.000307, "status": "passed", "test": "test_input.DrawnRowsTest.test_a_redrawn_window_is_followed_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_a_wide_character_is_never_split_by_the_caret", "type": "test_start"}
passed test_input.DrawnRowsTest.test_a_wide_character_is_never_split_by_the_caret (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000157, "status": "passed", "test": "test_input.DrawnRowsTest.test_a_wide_character_is_never_split_by_the_caret", "type": "test_finish"}
running test_input.DrawnRowsTest.test_down_on_the_last_row_reaches_the_end_and_typing_appends_there
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_down_on_the_last_row_reaches_the_end_and_typing_appends_there", "type": "test_start"}
passed test_input.DrawnRowsTest.test_down_on_the_last_row_reaches_the_end_and_typing_appends_there (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "test_input.DrawnRowsTest.test_down_on_the_last_row_reaches_the_end_and_typing_appends_there", "type": "test_finish"}
running test_input.DrawnRowsTest.test_down_walks_every_drawn_row_and_reaches_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_down_walks_every_drawn_row_and_reaches_the_end", "type": "test_start"}
passed test_input.DrawnRowsTest.test_down_walks_every_drawn_row_and_reaches_the_end (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000236, "status": "passed", "test": "test_input.DrawnRowsTest.test_down_walks_every_drawn_row_and_reaches_the_end", "type": "test_finish"}
running test_input.DrawnRowsTest.test_moving_inside_a_wrapped_message_never_recalls_a_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_moving_inside_a_wrapped_message_never_recalls_a_message", "type": "test_start"}
passed test_input.DrawnRowsTest.test_moving_inside_a_wrapped_message_never_recalls_a_message (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000381, "status": "passed", "test": "test_input.DrawnRowsTest.test_moving_inside_a_wrapped_message_never_recalls_a_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_the_horizontal_place_is_kept_and_clamped_to_a_shorter_row", "type": "test_start"}
running test_input.DrawnRowsTest.test_the_horizontal_place_is_kept_and_clamped_to_a_shorter_row
passed test_input.DrawnRowsTest.test_the_horizontal_place_is_kept_and_clamped_to_a_shorter_row (0.000s)
running test_input.DrawnRowsTest.test_the_text_past_the_wrap_can_be_reached_and_edited
FORGEL_TEST_EVENT {"duration": 0.000136, "status": "passed", "test": "test_input.DrawnRowsTest.test_the_horizontal_place_is_kept_and_clamped_to_a_shorter_row", "type": "test_finish"}
passed test_input.DrawnRowsTest.test_the_text_past_the_wrap_can_be_reached_and_edited (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_the_text_past_the_wrap_can_be_reached_and_edited", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "test_input.DrawnRowsTest.test_the_text_past_the_wrap_can_be_reached_and_edited", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_a_paste_of_several_thousand_characters_survives_whole", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "test_input.EditorTest.test_a_paste_of_several_thousand_characters_survives_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_history_is_recalled_and_the_draft_returns", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "test_input.EditorTest.test_history_is_recalled_and_the_draft_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_multiline_entry_keeps_its_line_breaks", "type": "test_start"}
running test_input.EditorTest.test_a_paste_of_several_thousand_characters_survives_whole
passed test_input.EditorTest.test_a_paste_of_several_thousand_characters_survives_whole (0.000s)
running test_input.EditorTest.test_history_is_recalled_and_the_draft_returns
passed test_input.EditorTest.test_history_is_recalled_and_the_draft_returns (0.000s)
running test_input.EditorTest.test_multiline_entry_keeps_its_line_breaks
passed test_input.EditorTest.test_multiline_entry_keeps_its_line_breaks (0.000s)
running test_input.EditorTest.test_typing_and_arrows_edit_in_the_middle_of_a_line
FORGEL_TEST_EVENT {"duration": 0.000108, "status": "passed", "test": "test_input.EditorTest.test_multiline_entry_keeps_its_line_breaks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_typing_and_arrows_edit_in_the_middle_of_a_line", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "test_input.EditorTest.test_typing_and_arrows_edit_in_the_middle_of_a_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_wide_characters_are_edited_at_the_caret", "type": "test_start"}
passed test_input.EditorTest.test_typing_and_arrows_edit_in_the_middle_of_a_line (0.000s)
running test_input.EditorTest.test_wide_characters_are_edited_at_the_caret
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "test_input.EditorTest.test_wide_characters_are_edited_at_the_caret", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_word_movement_and_editing_keep_the_rest", "type": "test_start"}
passed test_input.EditorTest.test_wide_characters_are_edited_at_the_caret (0.000s)
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "test_input.EditorTest.test_word_movement_and_editing_keep_the_rest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.KeyTest.test_a_pasted_block_arrives_as_one_unchanged_key", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "test_input.KeyTest.test_a_pasted_block_arrives_as_one_unchanged_key", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.KeyTest.test_a_sequence_split_across_reads_is_decoded_once", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "test_input.KeyTest.test_a_sequence_split_across_reads_is_decoded_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.KeyTest.test_arrow_keys_carry_their_direction", "type": "test_start"}
running test_input.EditorTest.test_word_movement_and_editing_keep_the_rest
passed test_input.EditorTest.test_word_movement_and_editing_keep_the_rest (0.000s)
running test_input.KeyTest.test_a_pasted_block_arrives_as_one_unchanged_key
passed test_input.KeyTest.test_a_pasted_block_arrives_as_one_unchanged_key (0.000s)
running test_input.KeyTest.test_a_sequence_split_across_reads_is_decoded_once
passed test_input.KeyTest.test_a_sequence_split_across_reads_is_decoded_once (0.000s)
running test_input.KeyTest.test_arrow_keys_carry_their_direction
passed test_input.KeyTest.test_arrow_keys_carry_their_direction (0.000s)
running test_input.KeyTest.test_control_keys_stay_apart_from_text
passed test_input.KeyTest.test_control_keys_stay_apart_from_text (0.000s)
running test_input.KeyTest.test_wide_characters_are_text_of_their_own
passed test_input.KeyTest.test_wide_characters_are_text_of_their_own (0.000s)
running test_input.ScreenInputTest.test_a_multiline_message_keeps_its_caret_in_sight
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "test_input.KeyTest.test_arrow_keys_carry_their_direction", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.KeyTest.test_control_keys_stay_apart_from_text", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "test_input.KeyTest.test_control_keys_stay_apart_from_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.KeyTest.test_wide_characters_are_text_of_their_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "test_input.KeyTest.test_wide_characters_are_text_of_their_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_a_multiline_message_keeps_its_caret_in_sight", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000105, "status": "passed", "test": "test_input.ScreenInputTest.test_a_multiline_message_keeps_its_caret_in_sight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_a_small_display_keeps_the_frame_and_the_caret_inside", "type": "test_start"}
passed test_input.ScreenInputTest.test_a_multiline_message_keeps_its_caret_in_sight (0.000s)
running test_input.ScreenInputTest.test_a_small_display_keeps_the_frame_and_the_caret_inside
passed test_input.ScreenInputTest.test_a_small_display_keeps_the_frame_and_the_caret_inside (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000235, "status": "passed", "test": "test_input.ScreenInputTest.test_a_small_display_keeps_the_frame_and_the_caret_inside", "type": "test_finish"}
running test_input.ScreenInputTest.test_a_wide_line_wraps_on_cell_boundaries
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_a_wide_line_wraps_on_cell_boundaries", "type": "test_start"}
passed test_input.ScreenInputTest.test_a_wide_line_wraps_on_cell_boundaries (0.000s)
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "test_input.ScreenInputTest.test_a_wide_line_wraps_on_cell_boundaries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_the_caret_column_counts_display_cells", "type": "test_start"}
running test_input.ScreenInputTest.test_the_caret_column_counts_display_cells
passed test_input.ScreenInputTest.test_the_caret_column_counts_display_cells (0.000s)
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "test_input.ScreenInputTest.test_the_caret_column_counts_display_cells", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_the_drawn_rows_hold_the_width_the_window_gives_them", "type": "test_start"}
running test_input.ScreenInputTest.test_the_drawn_rows_hold_the_width_the_window_gives_them
passed test_input.ScreenInputTest.test_the_drawn_rows_hold_the_width_the_window_gives_them (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "test_input.ScreenInputTest.test_the_drawn_rows_hold_the_width_the_window_gives_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_the_edited_text_survives_a_display_resize", "type": "test_start"}
running test_input.ScreenInputTest.test_the_edited_text_survives_a_display_resize
passed test_input.ScreenInputTest.test_the_edited_text_survives_a_display_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "test_input.ScreenInputTest.test_the_edited_text_survives_a_display_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent", "type": "test_start"}
running test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent
passed test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent (0.209s)
FORGEL_TEST_EVENT {"duration": 0.208752, "status": "passed", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent", "type": "test_finish"}
running test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker", "type": "test_start"}
passed test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045096, "status": "passed", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker", "type": "test_finish"}
running test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block", "type": "test_start"}
passed test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045468, "status": "passed", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block", "type": "test_finish"}
running test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged", "type": "test_start"}
passed test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038214, "status": "passed", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged", "type": "test_finish"}
running test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed", "type": "test_start"}
passed test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed (3.805s)
FORGEL_TEST_EVENT {"duration": 3.8049, "status": "passed", "test": "test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed", "type": "test_finish"}
running test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry", "type": "test_start"}
passed test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry (2.789s)
FORGEL_TEST_EVENT {"duration": 2.78855, "status": "passed", "test": "test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry", "type": "test_finish"}
running test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded", "type": "test_start"}
passed test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded (5.827s)
FORGEL_TEST_EVENT {"duration": 5.826843, "status": "passed", "test": "test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded", "type": "test_finish"}
running test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry", "type": "test_start"}
passed test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry (3.174s)
FORGEL_TEST_EVENT {"duration": 3.17444, "status": "passed", "test": "test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry", "type": "test_finish"}
running test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success", "type": "test_start"}
passed test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success (3.833s)
FORGEL_TEST_EVENT {"duration": 3.83261, "status": "passed", "test": "test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success", "type": "test_finish"}
running test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success", "type": "test_start"}
passed test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success (3.818s)
FORGEL_TEST_EVENT {"duration": 3.817661, "status": "passed", "test": "test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success", "type": "test_finish"}
running test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout", "type": "test_start"}
passed test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006564, "status": "passed", "test": "test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout", "type": "test_finish"}
running test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path", "type": "test_start"}
passed test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path (3.325s)
FORGEL_TEST_EVENT {"duration": 3.325158, "status": "passed", "test": "test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path", "type": "test_finish"}
running test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too", "type": "test_start"}
passed test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too (2.829s)
FORGEL_TEST_EVENT {"duration": 2.829248, "status": "passed", "test": "test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too", "type": "test_finish"}
running test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched", "type": "test_start"}
passed test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched (2.867s)
FORGEL_TEST_EVENT {"duration": 2.866737, "status": "passed", "test": "test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched", "type": "test_finish"}
running test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories", "type": "test_start"}
passed test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002059, "status": "passed", "test": "test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories", "type": "test_finish"}
running test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile", "type": "test_start"}
passed test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile (6.681s)
FORGEL_TEST_EVENT {"duration": 6.680839, "status": "passed", "test": "test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile", "type": "test_finish"}
running test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable", "type": "test_start"}
passed test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable (7.565s)
FORGEL_TEST_EVENT {"duration": 7.564797, "status": "passed", "test": "test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable", "type": "test_finish"}
running test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable", "type": "test_start"}
passed test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable (5.689s)
FORGEL_TEST_EVENT {"duration": 5.689021, "status": "passed", "test": "test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable", "type": "test_finish"}
running test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines", "type": "test_start"}
passed test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines (5.471s)
FORGEL_TEST_EVENT {"duration": 5.470789, "status": "passed", "test": "test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once (0.044s)
FORGEL_TEST_EVENT {"duration": 0.044259, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone (0.019s)
FORGEL_TEST_EVENT {"duration": 0.01932, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left (2.809s)
FORGEL_TEST_EVENT {"duration": 2.808719, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039728, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed (3.100s)
FORGEL_TEST_EVENT {"duration": 3.099535, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016262, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038837, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile", "type": "test_finish"}
running test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists", "type": "test_start"}
passed test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists (3.022s)
FORGEL_TEST_EVENT {"duration": 3.021884, "status": "passed", "test": "test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists", "type": "test_finish"}
running test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile", "type": "test_start"}
passed test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile (3.037s)
FORGEL_TEST_EVENT {"duration": 3.036602, "status": "passed", "test": "test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile", "type": "test_finish"}
running test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns", "type": "test_start"}
passed test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns (3.026s)
FORGEL_TEST_EVENT {"duration": 3.026492, "status": "passed", "test": "test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns", "type": "test_finish"}
running test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc", "type": "test_start"}
passed test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc (3.318s)
FORGEL_TEST_EVENT {"duration": 3.31831, "status": "passed", "test": "test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc", "type": "test_finish"}
running test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc", "type": "test_start"}
passed test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc (3.353s)
FORGEL_TEST_EVENT {"duration": 3.352612, "status": "passed", "test": "test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc", "type": "test_finish"}
running test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path", "type": "test_start"}
passed test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path (2.761s)
FORGEL_TEST_EVENT {"duration": 2.760526, "status": "passed", "test": "test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path", "type": "test_finish"}
running test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced", "type": "test_start"}
passed test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced (3.049s)
FORGEL_TEST_EVENT {"duration": 3.04924, "status": "passed", "test": "test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced", "type": "test_finish"}
running test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory", "type": "test_start"}
passed test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory (3.133s)
FORGEL_TEST_EVENT {"duration": 3.132517, "status": "passed", "test": "test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory", "type": "test_finish"}
running test_install.InstallerTest.test_install_exits_zero_and_prints_the_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_install_exits_zero_and_prints_the_version", "type": "test_start"}
passed test_install.InstallerTest.test_install_exits_zero_and_prints_the_version (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002071, "status": "passed", "test": "test_install.InstallerTest.test_install_exits_zero_and_prints_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check", "type": "test_start"}
running test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check
passed test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check (0.002s)
running test_install.InstallerTest.test_launcher_prints_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.001789, "status": "passed", "test": "test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_launcher_prints_the_installed_version", "type": "test_start"}
passed test_install.InstallerTest.test_launcher_prints_the_installed_version (0.109s)
FORGEL_TEST_EVENT {"duration": 0.108896, "status": "passed", "test": "test_install.InstallerTest.test_launcher_prints_the_installed_version", "type": "test_finish"}
running test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install", "type": "test_start"}
passed test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015171, "status": "passed", "test": "test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install", "type": "test_finish"}
running test_install.InstallerTest.test_missing_interpreter_fails_with_a_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_missing_interpreter_fails_with_a_message", "type": "test_start"}
passed test_install.InstallerTest.test_missing_interpreter_fails_with_a_message (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017535, "status": "passed", "test": "test_install.InstallerTest.test_missing_interpreter_fails_with_a_message", "type": "test_finish"}
running test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin", "type": "test_start"}
passed test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin (3.186s)
FORGEL_TEST_EVENT {"duration": 3.186092, "status": "passed", "test": "test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin", "type": "test_finish"}
running test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin", "type": "test_start"}
passed test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin (3.394s)
FORGEL_TEST_EVENT {"duration": 3.394205, "status": "passed", "test": "test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin", "type": "test_finish"}
running test_install.InstallerTest.test_profile_gets_one_marked_path_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_profile_gets_one_marked_path_block", "type": "test_start"}
passed test_install.InstallerTest.test_profile_gets_one_marked_path_block (0.002s)
running test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification
FORGEL_TEST_EVENT {"duration": 0.002174, "status": "passed", "test": "test_install.InstallerTest.test_profile_gets_one_marked_path_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification", "type": "test_start"}
passed test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification (2.749s)
FORGEL_TEST_EVENT {"duration": 2.748554, "status": "passed", "test": "test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification", "type": "test_finish"}
running test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry", "type": "test_start"}
passed test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry (5.750s)
FORGEL_TEST_EVENT {"duration": 5.750075, "status": "passed", "test": "test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry", "type": "test_finish"}
running test_install.InstallerTest.test_script_is_executable_and_parses_with_sh
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_script_is_executable_and_parses_with_sh", "type": "test_start"}
passed test_install.InstallerTest.test_script_is_executable_and_parses_with_sh (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014803, "status": "passed", "test": "test_install.InstallerTest.test_script_is_executable_and_parses_with_sh", "type": "test_finish"}
running test_install.InstallerTest.test_second_run_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_second_run_is_idempotent", "type": "test_start"}
passed test_install.InstallerTest.test_second_run_is_idempotent (5.855s)
FORGEL_TEST_EVENT {"duration": 5.854809, "status": "passed", "test": "test_install.InstallerTest.test_second_run_is_idempotent", "type": "test_finish"}
running test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent", "type": "test_start"}
passed test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent (0.314s)
FORGEL_TEST_EVENT {"duration": 0.314425, "status": "passed", "test": "test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent", "type": "test_finish"}
running test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile", "type": "test_start"}
passed test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile (3.451s)
FORGEL_TEST_EVENT {"duration": 3.451248, "status": "passed", "test": "test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile", "type": "test_finish"}
running test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile", "type": "test_start"}
passed test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile (3.300s)
FORGEL_TEST_EVENT {"duration": 3.299638, "status": "passed", "test": "test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile", "type": "test_finish"}
running test_install.InstallerUninstallTest.test_uninstall_removes_everything
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerUninstallTest.test_uninstall_removes_everything", "type": "test_start"}
passed test_install.InstallerUninstallTest.test_uninstall_removes_everything (3.161s)
FORGEL_TEST_EVENT {"duration": 3.161128, "status": "passed", "test": "test_install.InstallerUninstallTest.test_uninstall_removes_everything", "type": "test_finish"}
running test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc", "type": "test_start"}
passed test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043686, "status": "passed", "test": "test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc", "type": "test_finish"}
running test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported", "type": "test_start"}
passed test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported (3.913s)
FORGEL_TEST_EVENT {"duration": 3.913413, "status": "passed", "test": "test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported", "type": "test_finish"}
running test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version", "type": "test_start"}
passed test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version (0.329s)
FORGEL_TEST_EVENT {"duration": 0.329376, "status": "passed", "test": "test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.PlainPipInstallTest.test_install_exits_zero", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "test_install.PlainPipInstallTest.test_install_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements", "type": "test_start"}
running test_install.PlainPipInstallTest.test_install_exits_zero
passed test_install.PlainPipInstallTest.test_install_exits_zero (0.000s)
running test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements
passed test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000864, "status": "passed", "test": "test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements", "type": "test_finish"}
running test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version", "type": "test_start"}
passed test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099257, "status": "passed", "test": "test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version", "type": "test_finish"}
running test_install_acquisition.ExistingEngineTest.test_a_newer_engine_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ExistingEngineTest.test_a_newer_engine_is_kept", "type": "test_start"}
passed test_install_acquisition.ExistingEngineTest.test_a_newer_engine_is_kept (3.602s)
FORGEL_TEST_EVENT {"duration": 3.601823, "status": "passed", "test": "test_install_acquisition.ExistingEngineTest.test_a_newer_engine_is_kept", "type": "test_finish"}
running test_install_acquisition.ExistingEngineTest.test_an_equal_engine_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ExistingEngineTest.test_an_equal_engine_is_kept", "type": "test_start"}
passed test_install_acquisition.ExistingEngineTest.test_an_equal_engine_is_kept (3.594s)
FORGEL_TEST_EVENT {"duration": 3.594362, "status": "passed", "test": "test_install_acquisition.ExistingEngineTest.test_an_equal_engine_is_kept", "type": "test_finish"}
running test_install_acquisition.ExistingEngineTest.test_an_older_engine_is_replaced_by_the_offered_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ExistingEngineTest.test_an_older_engine_is_replaced_by_the_offered_one", "type": "test_start"}
passed test_install_acquisition.ExistingEngineTest.test_an_older_engine_is_replaced_by_the_offered_one (4.630s)
FORGEL_TEST_EVENT {"duration": 4.629873, "status": "passed", "test": "test_install_acquisition.ExistingEngineTest.test_an_older_engine_is_replaced_by_the_offered_one", "type": "test_finish"}
running test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_install_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_install_fails_the_run", "type": "test_start"}
passed test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_install_fails_the_run (1.663s)
FORGEL_TEST_EVENT {"duration": 1.663356, "status": "passed", "test": "test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_install_fails_the_run", "type": "test_finish"}
running test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_report_a_version_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_report_a_version_fails_the_run", "type": "test_start"}
passed test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_report_a_version_fails_the_run (1.647s)
FORGEL_TEST_EVENT {"duration": 1.647, "status": "passed", "test": "test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_report_a_version_fails_the_run", "type": "test_finish"}
running test_install_acquisition.ServedSourceTest.test_client_uses_the_engine_the_run_placed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceTest.test_client_uses_the_engine_the_run_placed", "type": "test_start"}
passed test_install_acquisition.ServedSourceTest.test_client_uses_the_engine_the_run_placed (3.649s)
FORGEL_TEST_EVENT {"duration": 3.649121, "status": "passed", "test": "test_install_acquisition.ServedSourceTest.test_client_uses_the_engine_the_run_placed", "type": "test_finish"}
running test_install_acquisition.ServedSourceTest.test_installer_receives_the_engine_published_inputs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceTest.test_installer_receives_the_engine_published_inputs", "type": "test_start"}
passed test_install_acquisition.ServedSourceTest.test_installer_receives_the_engine_published_inputs (3.149s)
FORGEL_TEST_EVENT {"duration": 3.1488, "status": "passed", "test": "test_install_acquisition.ServedSourceTest.test_installer_receives_the_engine_published_inputs", "type": "test_finish"}
running test_install_acquisition.ServedSourceTest.test_the_engine_comes_from_the_release_the_source_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceTest.test_the_engine_comes_from_the_release_the_source_publishes", "type": "test_start"}
passed test_install_acquisition.ServedSourceTest.test_the_engine_comes_from_the_release_the_source_publishes (3.153s)
FORGEL_TEST_EVENT {"duration": 3.153194, "status": "passed", "test": "test_install_acquisition.ServedSourceTest.test_the_engine_comes_from_the_release_the_source_publishes", "type": "test_finish"}
running test_install_acquisition.ServedSourceTest.test_the_offered_version_is_the_installed_and_reported_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceTest.test_the_offered_version_is_the_installed_and_reported_one", "type": "test_start"}
passed test_install_acquisition.ServedSourceTest.test_the_offered_version_is_the_installed_and_reported_one (3.140s)
FORGEL_TEST_EVENT {"duration": 3.139943, "status": "passed", "test": "test_install_acquisition.ServedSourceTest.test_the_offered_version_is_the_installed_and_reported_one", "type": "test_finish"}
running test_install_acquisition.ServedSourceTest.test_unexpected_top_level_directory_yields_a_working_pair
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceTest.test_unexpected_top_level_directory_yields_a_working_pair", "type": "test_start"}
passed test_install_acquisition.ServedSourceTest.test_unexpected_top_level_directory_yields_a_working_pair (3.729s)
FORGEL_TEST_EVENT {"duration": 3.729006, "status": "passed", "test": "test_install_acquisition.ServedSourceTest.test_unexpected_top_level_directory_yields_a_working_pair", "type": "test_finish"}
running test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_fault_in_locating_the_installer_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_fault_in_locating_the_installer_fails_the_run", "type": "test_start"}
passed test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_fault_in_locating_the_installer_fails_the_run (1.657s)
FORGEL_TEST_EVENT {"duration": 1.656649, "status": "passed", "test": "test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_fault_in_locating_the_installer_fails_the_run", "type": "test_finish"}
running test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_tree_without_an_installer_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_tree_without_an_installer_fails_the_run", "type": "test_start"}
passed test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_tree_without_an_installer_fails_the_run (1.651s)
FORGEL_TEST_EVENT {"duration": 1.650962, "status": "passed", "test": "test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_tree_without_an_installer_fails_the_run", "type": "test_finish"}
running test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_release_the_source_does_not_serve_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_release_the_source_does_not_serve_fails_the_run", "type": "test_start"}
passed test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_release_the_source_does_not_serve_fails_the_run (1.660s)
FORGEL_TEST_EVENT {"duration": 1.659841, "status": "passed", "test": "test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_release_the_source_does_not_serve_fails_the_run", "type": "test_finish"}
running test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_source_that_names_no_release_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_source_that_names_no_release_fails_the_run", "type": "test_start"}
passed test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_source_that_names_no_release_fails_the_run (1.653s)
FORGEL_TEST_EVENT {"duration": 1.652763, "status": "passed", "test": "test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_source_that_names_no_release_fails_the_run", "type": "test_finish"}
running test_install_acquisition.UnreachableSourceTest.test_a_fault_in_fetching_the_source_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.UnreachableSourceTest.test_a_fault_in_fetching_the_source_fails_the_run", "type": "test_start"}
passed test_install_acquisition.UnreachableSourceTest.test_a_fault_in_fetching_the_source_fails_the_run (1.659s)
FORGEL_TEST_EVENT {"duration": 1.658538, "status": "passed", "test": "test_install_acquisition.UnreachableSourceTest.test_a_fault_in_fetching_the_source_fails_the_run", "type": "test_finish"}
running test_install_acquisition.UnreachableSourceTest.test_a_fault_in_unpacking_the_source_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.UnreachableSourceTest.test_a_fault_in_unpacking_the_source_fails_the_run", "type": "test_start"}
passed test_install_acquisition.UnreachableSourceTest.test_a_fault_in_unpacking_the_source_fails_the_run (1.750s)
FORGEL_TEST_EVENT {"duration": 1.749793, "status": "passed", "test": "test_install_acquisition.UnreachableSourceTest.test_a_fault_in_unpacking_the_source_fails_the_run", "type": "test_finish"}
running test_install_acquisition.UnreachableSourceTest.test_a_source_that_cannot_be_reached_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.UnreachableSourceTest.test_a_source_that_cannot_be_reached_fails_the_run", "type": "test_start"}
passed test_install_acquisition.UnreachableSourceTest.test_a_source_that_cannot_be_reached_fails_the_run (1.177s)
FORGEL_TEST_EVENT {"duration": 1.176674, "status": "passed", "test": "test_install_acquisition.UnreachableSourceTest.test_a_source_that_cannot_be_reached_fails_the_run", "type": "test_finish"}
running test_install_bounded_stop.BoundedStopTest.test_a_session_leaving_no_usable_record_still_stops_what_it_started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_leaving_no_usable_record_still_stops_what_it_started", "type": "test_start"}
passed test_install_bounded_stop.BoundedStopTest.test_a_session_leaving_no_usable_record_still_stops_what_it_started (2.627s)
FORGEL_TEST_EVENT {"duration": 2.627132, "status": "passed", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_leaving_no_usable_record_still_stops_what_it_started", "type": "test_finish"}
running test_install_bounded_stop.BoundedStopTest.test_a_session_that_never_answers_ends_inside_the_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_that_never_answers_ends_inside_the_limit", "type": "test_start"}
passed test_install_bounded_stop.BoundedStopTest.test_a_session_that_never_answers_ends_inside_the_limit (5.536s)
FORGEL_TEST_EVENT {"duration": 5.5362, "status": "passed", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_that_never_answers_ends_inside_the_limit", "type": "test_finish"}
running test_install_bounded_stop.BoundedStopTest.test_a_session_that_refuses_the_stop_but_answers_keeps_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_that_refuses_the_stop_but_answers_keeps_its_outcome", "type": "test_start"}
passed test_install_bounded_stop.BoundedStopTest.test_a_session_that_refuses_the_stop_but_answers_keeps_its_outcome (2.623s)
FORGEL_TEST_EVENT {"duration": 2.623458, "status": "passed", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_that_refuses_the_stop_but_answers_keeps_its_outcome", "type": "test_finish"}
running test_install_bounded_stop.BoundedStopTest.test_an_unsuccessful_answer_leaves_nothing_the_step_started_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_bounded_stop.BoundedStopTest.test_an_unsuccessful_answer_leaves_nothing_the_step_started_running", "type": "test_start"}
passed test_install_bounded_stop.BoundedStopTest.test_an_unsuccessful_answer_leaves_nothing_the_step_started_running (2.577s)
FORGEL_TEST_EVENT {"duration": 2.577345, "status": "passed", "test": "test_install_bounded_stop.BoundedStopTest.test_an_unsuccessful_answer_leaves_nothing_the_step_started_running", "type": "test_finish"}
running test_install_engine.ClientOnlyTest.test_client_only_queries_and_changes_no_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.ClientOnlyTest.test_client_only_queries_and_changes_no_engine", "type": "test_start"}
passed test_install_engine.ClientOnlyTest.test_client_only_queries_and_changes_no_engine (3.232s)
FORGEL_TEST_EVENT {"duration": 3.23205, "status": "passed", "test": "test_install_engine.ClientOnlyTest.test_client_only_queries_and_changes_no_engine", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_a_version_that_cannot_be_ordered_never_satisfies_the_minimum
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_a_version_that_cannot_be_ordered_never_satisfies_the_minimum", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_a_version_that_cannot_be_ordered_never_satisfies_the_minimum (1.212s)
FORGEL_TEST_EVENT {"duration": 1.211521, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_a_version_that_cannot_be_ordered_never_satisfies_the_minimum", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_an_unorderable_present_engine_is_replaced_by_a_supported_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_an_unorderable_present_engine_is_replaced_by_a_supported_one", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_an_unorderable_present_engine_is_replaced_by_a_supported_one (4.264s)
FORGEL_TEST_EVENT {"duration": 4.263536, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_an_unorderable_present_engine_is_replaced_by_a_supported_one", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_engine_below_the_minimum_never_satisfies_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_engine_below_the_minimum_never_satisfies_it", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_engine_below_the_minimum_never_satisfies_it (2.267s)
FORGEL_TEST_EVENT {"duration": 2.26735, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_engine_below_the_minimum_never_satisfies_it", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_failing_engine_installation_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_failing_engine_installation_fails_the_run", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_failing_engine_installation_fails_the_run (1.247s)
FORGEL_TEST_EVENT {"duration": 1.246681, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_failing_engine_installation_fails_the_run", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_offered_version_below_the_minimum_and_no_engine_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_offered_version_below_the_minimum_and_no_engine_fails", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_offered_version_below_the_minimum_and_no_engine_fails (1.211s)
FORGEL_TEST_EVENT {"duration": 1.211097, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_offered_version_below_the_minimum_and_no_engine_fails", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_unreachable_engine_source_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_unreachable_engine_source_fails_the_run", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_unreachable_engine_source_fails_the_run (1.210s)
FORGEL_TEST_EVENT {"duration": 1.209693, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_unreachable_engine_source_fails_the_run", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_unreadable_source_still_names_the_engine_found
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_unreadable_source_still_names_the_engine_found", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_unreadable_source_still_names_the_engine_found (2.107s)
FORGEL_TEST_EVENT {"duration": 2.106987, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_unreadable_source_still_names_the_engine_found", "type": "test_finish"}
running test_install_engine.EngineKeptTest.test_a_prefix_or_trailing_zeros_do_not_make_a_newer_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineKeptTest.test_a_prefix_or_trailing_zeros_do_not_make_a_newer_version", "type": "test_start"}
passed test_install_engine.EngineKeptTest.test_a_prefix_or_trailing_zeros_do_not_make_a_newer_version (3.373s)
FORGEL_TEST_EVENT {"duration": 3.372746, "status": "passed", "test": "test_install_engine.EngineKeptTest.test_a_prefix_or_trailing_zeros_do_not_make_a_newer_version", "type": "test_finish"}
running test_install_engine.EngineKeptTest.test_a_supported_engine_answering_its_report_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineKeptTest.test_a_supported_engine_answering_its_report_is_kept", "type": "test_start"}
passed test_install_engine.EngineKeptTest.test_a_supported_engine_answering_its_report_is_kept (2.967s)
FORGEL_TEST_EVENT {"duration": 2.966965, "status": "passed", "test": "test_install_engine.EngineKeptTest.test_a_supported_engine_answering_its_report_is_kept", "type": "test_finish"}
running test_install_engine.EngineKeptTest.test_engine_above_the_offered_version_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineKeptTest.test_engine_above_the_offered_version_is_kept", "type": "test_start"}
passed test_install_engine.EngineKeptTest.test_engine_above_the_offered_version_is_kept (3.424s)
FORGEL_TEST_EVENT {"duration": 3.423874, "status": "passed", "test": "test_install_engine.EngineKeptTest.test_engine_above_the_offered_version_is_kept", "type": "test_finish"}
running test_install_engine.EngineKeptTest.test_engine_at_the_offered_version_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineKeptTest.test_engine_at_the_offered_version_is_kept", "type": "test_start"}
passed test_install_engine.EngineKeptTest.test_engine_at_the_offered_version_is_kept (3.355s)
FORGEL_TEST_EVENT {"duration": 3.35497, "status": "passed", "test": "test_install_engine.EngineKeptTest.test_engine_at_the_offered_version_is_kept", "type": "test_finish"}
running test_install_engine.EngineObtainedTest.test_absent_engine_is_installed_and_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineObtainedTest.test_absent_engine_is_installed_and_reported", "type": "test_start"}
passed test_install_engine.EngineObtainedTest.test_absent_engine_is_installed_and_reported (3.201s)
FORGEL_TEST_EVENT {"duration": 3.200981, "status": "passed", "test": "test_install_engine.EngineObtainedTest.test_absent_engine_is_installed_and_reported", "type": "test_finish"}
running test_install_engine.EngineObtainedTest.test_installed_engine_is_at_or_above_the_declared_minimum
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineObtainedTest.test_installed_engine_is_at_or_above_the_declared_minimum", "type": "test_start"}
passed test_install_engine.EngineObtainedTest.test_installed_engine_is_at_or_above_the_declared_minimum (3.174s)
FORGEL_TEST_EVENT {"duration": 3.173677, "status": "passed", "test": "test_install_engine.EngineObtainedTest.test_installed_engine_is_at_or_above_the_declared_minimum", "type": "test_finish"}
running test_install_engine.EngineReplacedTest.test_replaced_engine_is_never_older_than_the_present_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineReplacedTest.test_replaced_engine_is_never_older_than_the_present_one", "type": "test_start"}
passed test_install_engine.EngineReplacedTest.test_replaced_engine_is_never_older_than_the_present_one (3.363s)
FORGEL_TEST_EVENT {"duration": 3.36255, "status": "passed", "test": "test_install_engine.EngineReplacedTest.test_replaced_engine_is_never_older_than_the_present_one", "type": "test_finish"}
running test_install_engine.EngineReplacedTest.test_strictly_newer_offered_engine_replaces_the_present_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineReplacedTest.test_strictly_newer_offered_engine_replaces_the_present_one", "type": "test_start"}
passed test_install_engine.EngineReplacedTest.test_strictly_newer_offered_engine_replaces_the_present_one (4.191s)
FORGEL_TEST_EVENT {"duration": 4.191469, "status": "passed", "test": "test_install_engine.EngineReplacedTest.test_strictly_newer_offered_engine_replaces_the_present_one", "type": "test_finish"}
running test_install_engine.ProfileOptOutTest.test_opt_out_still_installs_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.ProfileOptOutTest.test_opt_out_still_installs_the_engine", "type": "test_start"}
passed test_install_engine.ProfileOptOutTest.test_opt_out_still_installs_the_engine (2.981s)
FORGEL_TEST_EVENT {"duration": 2.980845, "status": "passed", "test": "test_install_engine.ProfileOptOutTest.test_opt_out_still_installs_the_engine", "type": "test_finish"}
running test_install_engine.PublishedEntryPointTest.test_a_strictly_newer_offered_engine_replaces_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.PublishedEntryPointTest.test_a_strictly_newer_offered_engine_replaces_it", "type": "test_start"}
passed test_install_engine.PublishedEntryPointTest.test_a_strictly_newer_offered_engine_replaces_it (4.255s)
FORGEL_TEST_EVENT {"duration": 4.255219, "status": "passed", "test": "test_install_engine.PublishedEntryPointTest.test_a_strictly_newer_offered_engine_replaces_it", "type": "test_finish"}
running test_install_engine.PublishedEntryPointTest.test_the_engine_at_the_published_entry_point_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.PublishedEntryPointTest.test_the_engine_at_the_published_entry_point_is_kept", "type": "test_start"}
passed test_install_engine.PublishedEntryPointTest.test_the_engine_at_the_published_entry_point_is_kept (3.328s)
FORGEL_TEST_EVENT {"duration": 3.327755, "status": "passed", "test": "test_install_engine.PublishedEntryPointTest.test_the_engine_at_the_published_entry_point_is_kept", "type": "test_finish"}
running test_install_engine.RemovalTest.test_uninstall_keeps_the_engine_and_removes_the_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.RemovalTest.test_uninstall_keeps_the_engine_and_removes_the_client", "type": "test_start"}
passed test_install_engine.RemovalTest.test_uninstall_keeps_the_engine_and_removes_the_client (3.300s)
FORGEL_TEST_EVENT {"duration": 3.300163, "status": "passed", "test": "test_install_engine.RemovalTest.test_uninstall_keeps_the_engine_and_removes_the_client", "type": "test_finish"}
running test_install_engine.RepeatedInstallTest.test_repeating_the_default_installation_changes_no_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.RepeatedInstallTest.test_repeating_the_default_installation_changes_no_engine", "type": "test_start"}
passed test_install_engine.RepeatedInstallTest.test_repeating_the_default_installation_changes_no_engine (5.692s)
FORGEL_TEST_EVENT {"duration": 5.691801, "status": "passed", "test": "test_install_engine.RepeatedInstallTest.test_repeating_the_default_installation_changes_no_engine", "type": "test_finish"}
running test_install_environment.ClientOnlyEnvironmentTest.test_client_only_creates_its_own_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_client_only_creates_its_own_environment", "type": "test_start"}
passed test_install_environment.ClientOnlyEnvironmentTest.test_client_only_creates_its_own_environment (2.454s)
FORGEL_TEST_EVENT {"duration": 2.453901, "status": "passed", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_client_only_creates_its_own_environment", "type": "test_finish"}
running test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_is_usable_from_a_new_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_is_usable_from_a_new_terminal", "type": "test_start"}
passed test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_is_usable_from_a_new_terminal (2.417s)
FORGEL_TEST_EVENT {"duration": 2.416735, "status": "passed", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_is_usable_from_a_new_terminal", "type": "test_finish"}
running test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_works_when_shared_package_locations_are_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_works_when_shared_package_locations_are_unavailable", "type": "test_start"}
passed test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_works_when_shared_package_locations_are_unavailable (2.444s)
FORGEL_TEST_EVENT {"duration": 2.443672, "status": "passed", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_works_when_shared_package_locations_are_unavailable", "type": "test_finish"}
running test_install_environment.CombinedEnvironmentTest.test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.CombinedEnvironmentTest.test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment", "type": "test_start"}
passed test_install_environment.CombinedEnvironmentTest.test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment (5.029s)
FORGEL_TEST_EVENT {"duration": 5.028509, "status": "passed", "test": "test_install_environment.CombinedEnvironmentTest.test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment", "type": "test_finish"}
running test_install_environment.CombinedEnvironmentTest.test_both_launchers_run_from_the_one_created_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.CombinedEnvironmentTest.test_both_launchers_run_from_the_one_created_environment", "type": "test_start"}
passed test_install_environment.CombinedEnvironmentTest.test_both_launchers_run_from_the_one_created_environment (3.222s)
FORGEL_TEST_EVENT {"duration": 3.222412, "status": "passed", "test": "test_install_environment.CombinedEnvironmentTest.test_both_launchers_run_from_the_one_created_environment", "type": "test_finish"}
running test_install_environment.FailureSafetyTest.test_a_dependency_that_cannot_be_prepared_leaves_the_previous_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.FailureSafetyTest.test_a_dependency_that_cannot_be_prepared_leaves_the_previous_install", "type": "test_start"}
passed test_install_environment.FailureSafetyTest.test_a_dependency_that_cannot_be_prepared_leaves_the_previous_install (4.074s)
FORGEL_TEST_EVENT {"duration": 4.073661, "status": "passed", "test": "test_install_environment.FailureSafetyTest.test_a_dependency_that_cannot_be_prepared_leaves_the_previous_install", "type": "test_finish"}
running test_install_environment.FailureSafetyTest.test_a_failed_engine_preparation_leaves_the_previous_pair_working
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.FailureSafetyTest.test_a_failed_engine_preparation_leaves_the_previous_pair_working", "type": "test_start"}
passed test_install_environment.FailureSafetyTest.test_a_failed_engine_preparation_leaves_the_previous_pair_working (4.999s)
FORGEL_TEST_EVENT {"duration": 4.999124, "status": "passed", "test": "test_install_environment.FailureSafetyTest.test_a_failed_engine_preparation_leaves_the_previous_pair_working", "type": "test_finish"}
running test_install_environment.FailureSafetyTest.test_a_failed_environment_leaves_the_previous_installation_working
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.FailureSafetyTest.test_a_failed_environment_leaves_the_previous_installation_working", "type": "test_start"}
passed test_install_environment.FailureSafetyTest.test_a_failed_environment_leaves_the_previous_installation_working (4.439s)
FORGEL_TEST_EVENT {"duration": 4.439491, "status": "passed", "test": "test_install_environment.FailureSafetyTest.test_a_failed_environment_leaves_the_previous_installation_working", "type": "test_finish"}
running test_install_environment.FailureSafetyTest.test_a_failed_first_environment_selects_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.FailureSafetyTest.test_a_failed_first_environment_selects_nothing", "type": "test_start"}
passed test_install_environment.FailureSafetyTest.test_a_failed_first_environment_selects_nothing (1.218s)
FORGEL_TEST_EVENT {"duration": 1.218381, "status": "passed", "test": "test_install_environment.FailureSafetyTest.test_a_failed_first_environment_selects_nothing", "type": "test_finish"}
running test_install_environment.RemovalEnvironmentTest.test_removing_a_client_installed_alone_removes_its_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RemovalEnvironmentTest.test_removing_a_client_installed_alone_removes_its_environment", "type": "test_start"}
passed test_install_environment.RemovalEnvironmentTest.test_removing_a_client_installed_alone_removes_its_environment (2.351s)
FORGEL_TEST_EVENT {"duration": 2.351262, "status": "passed", "test": "test_install_environment.RemovalEnvironmentTest.test_removing_a_client_installed_alone_removes_its_environment", "type": "test_finish"}
running test_install_environment.RemovalEnvironmentTest.test_removing_a_combined_client_keeps_the_engine_in_its_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RemovalEnvironmentTest.test_removing_a_combined_client_keeps_the_engine_in_its_environment", "type": "test_start"}
passed test_install_environment.RemovalEnvironmentTest.test_removing_a_combined_client_keeps_the_engine_in_its_environment (3.081s)
FORGEL_TEST_EVENT {"duration": 3.08113, "status": "passed", "test": "test_install_environment.RemovalEnvironmentTest.test_removing_a_combined_client_keeps_the_engine_in_its_environment", "type": "test_finish"}
running test_install_environment.RepeatAndReplaceTest.test_a_client_installed_alone_moves_into_the_shared_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RepeatAndReplaceTest.test_a_client_installed_alone_moves_into_the_shared_environment", "type": "test_start"}
passed test_install_environment.RepeatAndReplaceTest.test_a_client_installed_alone_moves_into_the_shared_environment (5.595s)
FORGEL_TEST_EVENT {"duration": 5.59516, "status": "passed", "test": "test_install_environment.RepeatAndReplaceTest.test_a_client_installed_alone_moves_into_the_shared_environment", "type": "test_finish"}
running test_install_environment.RepeatAndReplaceTest.test_a_newer_client_version_replaces_the_installed_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RepeatAndReplaceTest.test_a_newer_client_version_replaces_the_installed_one", "type": "test_start"}
passed test_install_environment.RepeatAndReplaceTest.test_a_newer_client_version_replaces_the_installed_one (5.731s)
FORGEL_TEST_EVENT {"duration": 5.730852, "status": "passed", "test": "test_install_environment.RepeatAndReplaceTest.test_a_newer_client_version_replaces_the_installed_one", "type": "test_finish"}
running test_install_environment.RepeatAndReplaceTest.test_a_newer_engine_replaces_the_environment_and_keeps_one_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RepeatAndReplaceTest.test_a_newer_engine_replaces_the_environment_and_keeps_one_client", "type": "test_start"}
passed test_install_environment.RepeatAndReplaceTest.test_a_newer_engine_replaces_the_environment_and_keeps_one_client (6.620s)
FORGEL_TEST_EVENT {"duration": 6.619605, "status": "passed", "test": "test_install_environment.RepeatAndReplaceTest.test_a_newer_engine_replaces_the_environment_and_keeps_one_client", "type": "test_finish"}
running test_install_environment.RepeatAndReplaceTest.test_repeating_the_installation_leaves_one_environment_and_one_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RepeatAndReplaceTest.test_repeating_the_installation_leaves_one_environment_and_one_block", "type": "test_start"}
passed test_install_environment.RepeatAndReplaceTest.test_repeating_the_installation_leaves_one_environment_and_one_block (5.489s)
FORGEL_TEST_EVENT {"duration": 5.489421, "status": "passed", "test": "test_install_environment.RepeatAndReplaceTest.test_repeating_the_installation_leaves_one_environment_and_one_block", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_a_new_terminal_runs_the_installed_client_with_no_environment_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_a_new_terminal_runs_the_installed_client_with_no_environment_step", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_a_new_terminal_runs_the_installed_client_with_no_environment_step (3.117s)
FORGEL_TEST_EVENT {"duration": 3.117152, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_a_new_terminal_runs_the_installed_client_with_no_environment_step", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created (3.060s)
FORGEL_TEST_EVENT {"duration": 3.059659, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_the_client_works_when_shared_package_locations_are_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_the_client_works_when_shared_package_locations_are_unavailable", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_the_client_works_when_shared_package_locations_are_unavailable (3.079s)
FORGEL_TEST_EVENT {"duration": 3.079048, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_the_client_works_when_shared_package_locations_are_unavailable", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_the_engine_launcher_runs_from_the_same_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_launcher_runs_from_the_same_environment", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_the_engine_launcher_runs_from_the_same_environment (3.068s)
FORGEL_TEST_EVENT {"duration": 3.067709, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_launcher_runs_from_the_same_environment", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_the_engine_runs_only_from_the_created_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_runs_only_from_the_created_environment", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_the_engine_runs_only_from_the_created_environment (3.219s)
FORGEL_TEST_EVENT {"duration": 3.219434, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_runs_only_from_the_created_environment", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_the_engine_works_when_shared_package_locations_are_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_works_when_shared_package_locations_are_unavailable", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_the_engine_works_when_shared_package_locations_are_unavailable (3.049s)
FORGEL_TEST_EVENT {"duration": 3.048605, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_works_when_shared_package_locations_are_unavailable", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass (2.293s)
FORGEL_TEST_EVENT {"duration": 2.293056, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_failure_names_the_change_the_placement_and_the_next_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_failure_names_the_change_the_placement_and_the_next_step", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_failure_names_the_change_the_placement_and_the_next_step (2.287s)
FORGEL_TEST_EVENT {"duration": 2.286819, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_failure_names_the_change_the_placement_and_the_next_step", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_passing_run_is_repeatable_without_touching_the_rest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_passing_run_is_repeatable_without_touching_the_rest", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_passing_run_is_repeatable_without_touching_the_rest (4.342s)
FORGEL_TEST_EVENT {"duration": 4.341694, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_passing_run_is_repeatable_without_touching_the_rest", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound (5.738s)
FORGEL_TEST_EVENT {"duration": 5.737572, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_slow_answer_is_waited_for_and_passes_on_its_own_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_slow_answer_is_waited_for_and_passes_on_its_own_answer", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_slow_answer_is_waited_for_and_passes_on_its_own_answer (6.346s)
FORGEL_TEST_EVENT {"duration": 6.345759, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_slow_answer_is_waited_for_and_passes_on_its_own_answer", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure (2.298s)
FORGEL_TEST_EVENT {"duration": 2.297674, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_that_does_not_resolve_fails_with_its_own_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_that_does_not_resolve_fails_with_its_own_outcome", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_that_does_not_resolve_fails_with_its_own_outcome (2.314s)
FORGEL_TEST_EVENT {"duration": 2.313654, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_that_does_not_resolve_fails_with_its_own_outcome", "type": "test_finish"}
running test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_overrun_that_ends_before_the_timeout_is_recorded_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_overrun_that_ends_before_the_timeout_is_recorded_is_a_failure", "type": "test_start"}
passed test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_overrun_that_ends_before_the_timeout_is_recorded_is_a_failure (3.103s)
FORGEL_TEST_EVENT {"duration": 3.103224, "status": "passed", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_overrun_that_ends_before_the_timeout_is_recorded_is_a_failure", "type": "test_finish"}
running test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_at_the_limit_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_at_the_limit_is_a_failure", "type": "test_start"}
passed test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_at_the_limit_is_a_failure (3.242s)
FORGEL_TEST_EVENT {"duration": 3.241613, "status": "passed", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_at_the_limit_is_a_failure", "type": "test_finish"}
running test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_just_after_the_limit_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_just_after_the_limit_is_a_failure", "type": "test_start"}
passed test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_just_after_the_limit_is_a_failure (4.020s)
FORGEL_TEST_EVENT {"duration": 4.020453, "status": "passed", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_just_after_the_limit_is_a_failure", "type": "test_finish"}
running test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_inside_the_bound_keeps_its_own_nonzero_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_inside_the_bound_keeps_its_own_nonzero_outcome", "type": "test_start"}
passed test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_inside_the_bound_keeps_its_own_nonzero_outcome (3.242s)
FORGEL_TEST_EVENT {"duration": 3.242359, "status": "passed", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_inside_the_bound_keeps_its_own_nonzero_outcome", "type": "test_finish"}
running test_install_worker.ClientOnlyWorkerTest.test_client_only_leaves_the_worker_and_engine_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.ClientOnlyWorkerTest.test_client_only_leaves_the_worker_and_engine_unchanged", "type": "test_start"}
passed test_install_worker.ClientOnlyWorkerTest.test_client_only_leaves_the_worker_and_engine_unchanged (3.263s)
FORGEL_TEST_EVENT {"duration": 3.262707, "status": "passed", "test": "test_install_worker.ClientOnlyWorkerTest.test_client_only_leaves_the_worker_and_engine_unchanged", "type": "test_finish"}
running test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_report_its_worker_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_report_its_worker_fails_the_run", "type": "test_start"}
passed test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_report_its_worker_fails_the_run (4.059s)
FORGEL_TEST_EVENT {"duration": 4.058559, "status": "passed", "test": "test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_report_its_worker_fails_the_run", "type": "test_finish"}
running test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_start_the_replacement_worker_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_start_the_replacement_worker_fails_the_run", "type": "test_start"}
passed test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_start_the_replacement_worker_fails_the_run (4.839s)
FORGEL_TEST_EVENT {"duration": 4.839394, "status": "passed", "test": "test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_start_the_replacement_worker_fails_the_run", "type": "test_finish"}
running test_install_worker.NoWorkerTest.test_no_worker_running_leaves_none_and_reports_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.NoWorkerTest.test_no_worker_running_leaves_none_and_reports_it", "type": "test_start"}
passed test_install_worker.NoWorkerTest.test_no_worker_running_leaves_none_and_reports_it (3.155s)
FORGEL_TEST_EVENT {"duration": 3.155461, "status": "passed", "test": "test_install_worker.NoWorkerTest.test_no_worker_running_leaves_none_and_reports_it", "type": "test_finish"}
running test_install_worker.RepeatedWorkerTest.test_two_identical_runs_replace_the_worker_each_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.RepeatedWorkerTest.test_two_identical_runs_replace_the_worker_each_time", "type": "test_start"}
passed test_install_worker.RepeatedWorkerTest.test_two_identical_runs_replace_the_worker_each_time (7.699s)
FORGEL_TEST_EVENT {"duration": 7.698624, "status": "passed", "test": "test_install_worker.RepeatedWorkerTest.test_two_identical_runs_replace_the_worker_each_time", "type": "test_finish"}
running test_install_worker.RunningWorkerReplacedTest.test_a_kept_engine_still_replaces_the_worker_for_a_client_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.RunningWorkerReplacedTest.test_a_kept_engine_still_replaces_the_worker_for_a_client_change", "type": "test_start"}
passed test_install_worker.RunningWorkerReplacedTest.test_a_kept_engine_still_replaces_the_worker_for_a_client_change (4.127s)
FORGEL_TEST_EVENT {"duration": 4.12743, "status": "passed", "test": "test_install_worker.RunningWorkerReplacedTest.test_a_kept_engine_still_replaces_the_worker_for_a_client_change", "type": "test_finish"}
running test_install_worker.RunningWorkerReplacedTest.test_a_strictly_newer_engine_replaces_the_worker_on_the_new_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.RunningWorkerReplacedTest.test_a_strictly_newer_engine_replaces_the_worker_on_the_new_version", "type": "test_start"}
passed test_install_worker.RunningWorkerReplacedTest.test_a_strictly_newer_engine_replaces_the_worker_on_the_new_version (5.028s)
FORGEL_TEST_EVENT {"duration": 5.027771, "status": "passed", "test": "test_install_worker.RunningWorkerReplacedTest.test_a_strictly_newer_engine_replaces_the_worker_on_the_new_version", "type": "test_finish"}
running test_install_worker.RunningWorkerReplacedTest.test_an_absent_engine_still_replaces_the_earlier_workers_copy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.RunningWorkerReplacedTest.test_an_absent_engine_still_replaces_the_earlier_workers_copy", "type": "test_start"}
passed test_install_worker.RunningWorkerReplacedTest.test_an_absent_engine_still_replaces_the_earlier_workers_copy (4.819s)
FORGEL_TEST_EVENT {"duration": 4.819194, "status": "passed", "test": "test_install_worker.RunningWorkerReplacedTest.test_an_absent_engine_still_replaces_the_earlier_workers_copy", "type": "test_finish"}
running test_install_worker.StubbornWorkerTest.test_a_stop_that_leaves_the_worker_running_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.StubbornWorkerTest.test_a_stop_that_leaves_the_worker_running_fails_the_run", "type": "test_start"}
passed test_install_worker.StubbornWorkerTest.test_a_stop_that_leaves_the_worker_running_fails_the_run (4.476s)
FORGEL_TEST_EVENT {"duration": 4.475787, "status": "passed", "test": "test_install_worker.StubbornWorkerTest.test_a_stop_that_leaves_the_worker_running_fails_the_run", "type": "test_finish"}
running test_install_worker.StubbornWorkerTest.test_a_worker_that_cannot_be_ended_fails_with_the_next_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.StubbornWorkerTest.test_a_worker_that_cannot_be_ended_fails_with_the_next_action", "type": "test_start"}
passed test_install_worker.StubbornWorkerTest.test_a_worker_that_cannot_be_ended_fails_with_the_next_action (4.446s)
FORGEL_TEST_EVENT {"duration": 4.445602, "status": "passed", "test": "test_install_worker.StubbornWorkerTest.test_a_worker_that_cannot_be_ended_fails_with_the_next_action", "type": "test_finish"}
running test_install_worker.StubbornWorkerTest.test_a_worker_that_ignores_a_polite_stop_is_replaced_in_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.StubbornWorkerTest.test_a_worker_that_ignores_a_polite_stop_is_replaced_in_time", "type": "test_start"}
passed test_install_worker.StubbornWorkerTest.test_a_worker_that_ignores_a_polite_stop_is_replaced_in_time (6.932s)
FORGEL_TEST_EVENT {"duration": 6.931643, "status": "passed", "test": "test_install_worker.StubbornWorkerTest.test_a_worker_that_ignores_a_polite_stop_is_replaced_in_time", "type": "test_finish"}
running test_interactive.BareStartTest.test_help_still_prints_help
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.BareStartTest.test_help_still_prints_help", "type": "test_start"}
passed test_interactive.BareStartTest.test_help_still_prints_help (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052588, "status": "passed", "test": "test_interactive.BareStartTest.test_help_still_prints_help", "type": "test_finish"}
running test_interactive.BareStartTest.test_no_arguments_shows_a_prompt_and_keeps_the_session_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.BareStartTest.test_no_arguments_shows_a_prompt_and_keeps_the_session_open", "type": "test_start"}
passed test_interactive.BareStartTest.test_no_arguments_shows_a_prompt_and_keeps_the_session_open (0.421s)
FORGEL_TEST_EVENT {"duration": 0.421033, "status": "passed", "test": "test_interactive.BareStartTest.test_no_arguments_shows_a_prompt_and_keeps_the_session_open", "type": "test_finish"}
running test_interactive.EngineTroubleTest.test_a_missing_engine_keeps_the_session_open_and_accepting_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.EngineTroubleTest.test_a_missing_engine_keeps_the_session_open_and_accepting_input", "type": "test_start"}
passed test_interactive.EngineTroubleTest.test_a_missing_engine_keeps_the_session_open_and_accepting_input (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055841, "status": "passed", "test": "test_interactive.EngineTroubleTest.test_a_missing_engine_keeps_the_session_open_and_accepting_input", "type": "test_finish"}
running test_interactive.EngineTroubleTest.test_a_too_old_engine_keeps_the_session_open_and_accepting_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.EngineTroubleTest.test_a_too_old_engine_keeps_the_session_open_and_accepting_input", "type": "test_start"}
passed test_interactive.EngineTroubleTest.test_a_too_old_engine_keeps_the_session_open_and_accepting_input (0.414s)
FORGEL_TEST_EVENT {"duration": 0.414415, "status": "passed", "test": "test_interactive.EngineTroubleTest.test_a_too_old_engine_keeps_the_session_open_and_accepting_input", "type": "test_finish"}
running test_interactive.FailureTest.test_a_failure_shows_the_cause_and_the_next_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.FailureTest.test_a_failure_shows_the_cause_and_the_next_step", "type": "test_start"}
passed test_interactive.FailureTest.test_a_failure_shows_the_cause_and_the_next_step (0.343s)
FORGEL_TEST_EVENT {"duration": 0.343421, "status": "passed", "test": "test_interactive.FailureTest.test_a_failure_shows_the_cause_and_the_next_step", "type": "test_finish"}
running test_interactive.FailureTest.test_the_session_stays_usable_after_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.FailureTest.test_the_session_stays_usable_after_a_failure", "type": "test_start"}
passed test_interactive.FailureTest.test_the_session_stays_usable_after_a_failure (0.355s)
FORGEL_TEST_EVENT {"duration": 0.355104, "status": "passed", "test": "test_interactive.FailureTest.test_the_session_stays_usable_after_a_failure", "type": "test_finish"}
running test_interactive.LanguageTest.test_a_russian_message_gets_a_russian_reply
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.LanguageTest.test_a_russian_message_gets_a_russian_reply", "type": "test_start"}
passed test_interactive.LanguageTest.test_a_russian_message_gets_a_russian_reply (0.347s)
FORGEL_TEST_EVENT {"duration": 0.346642, "status": "passed", "test": "test_interactive.LanguageTest.test_a_russian_message_gets_a_russian_reply", "type": "test_finish"}
running test_interactive.LanguageTest.test_leaving_in_russian_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.LanguageTest.test_leaving_in_russian_ends_the_session", "type": "test_start"}
passed test_interactive.LanguageTest.test_leaving_in_russian_ends_the_session (0.342s)
FORGEL_TEST_EVENT {"duration": 0.341537, "status": "passed", "test": "test_interactive.LanguageTest.test_leaving_in_russian_ends_the_session", "type": "test_finish"}
running test_interactive.LeaveTest.test_leaving_ends_the_session_immediately
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.LeaveTest.test_leaving_ends_the_session_immediately", "type": "test_start"}
passed test_interactive.LeaveTest.test_leaving_ends_the_session_immediately (0.342s)
FORGEL_TEST_EVENT {"duration": 0.341767, "status": "passed", "test": "test_interactive.LeaveTest.test_leaving_ends_the_session_immediately", "type": "test_finish"}
running test_interactive.LeaveTest.test_no_request_continues_after_leaving
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.LeaveTest.test_no_request_continues_after_leaving", "type": "test_start"}
passed test_interactive.LeaveTest.test_no_request_continues_after_leaving (0.055s)
FORGEL_TEST_EVENT {"duration": 0.05495, "status": "passed", "test": "test_interactive.LeaveTest.test_no_request_continues_after_leaving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.LeaveTest.test_the_end_of_input_ends_the_session", "type": "test_start"}
running test_interactive.LeaveTest.test_the_end_of_input_ends_the_session
passed test_interactive.LeaveTest.test_the_end_of_input_ends_the_session (0.339s)
FORGEL_TEST_EVENT {"duration": 0.339312, "status": "passed", "test": "test_interactive.LeaveTest.test_the_end_of_input_ends_the_session", "type": "test_finish"}
running test_interactive.OneShotUnchangedTest.test_one_shot_output_and_exit_status_are_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OneShotUnchangedTest.test_one_shot_output_and_exit_status_are_unchanged", "type": "test_start"}
passed test_interactive.OneShotUnchangedTest.test_one_shot_output_and_exit_status_are_unchanged (0.338s)
FORGEL_TEST_EVENT {"duration": 0.337734, "status": "passed", "test": "test_interactive.OneShotUnchangedTest.test_one_shot_output_and_exit_status_are_unchanged", "type": "test_finish"}
running test_interactive.OneShotUnchangedTest.test_the_machine_readable_form_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OneShotUnchangedTest.test_the_machine_readable_form_is_unchanged", "type": "test_start"}
passed test_interactive.OneShotUnchangedTest.test_the_machine_readable_form_is_unchanged (0.347s)
FORGEL_TEST_EVENT {"duration": 0.346526, "status": "passed", "test": "test_interactive.OneShotUnchangedTest.test_the_machine_readable_form_is_unchanged", "type": "test_finish"}
running test_interactive.OrdinaryTextTest.test_a_send_back_without_remarks_is_sent_to_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OrdinaryTextTest.test_a_send_back_without_remarks_is_sent_to_the_engine", "type": "test_start"}
passed test_interactive.OrdinaryTextTest.test_a_send_back_without_remarks_is_sent_to_the_engine (0.344s)
FORGEL_TEST_EVENT {"duration": 0.344479, "status": "passed", "test": "test_interactive.OrdinaryTextTest.test_a_send_back_without_remarks_is_sent_to_the_engine", "type": "test_finish"}
running test_interactive.OrdinaryTextTest.test_a_task_without_an_action_is_sent_to_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OrdinaryTextTest.test_a_task_without_an_action_is_sent_to_the_engine", "type": "test_start"}
passed test_interactive.OrdinaryTextTest.test_a_task_without_an_action_is_sent_to_the_engine (0.340s)
FORGEL_TEST_EVENT {"duration": 0.340421, "status": "passed", "test": "test_interactive.OrdinaryTextTest.test_a_task_without_an_action_is_sent_to_the_engine", "type": "test_finish"}
running test_interactive.OrdinaryTextTest.test_an_action_without_a_task_is_sent_to_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OrdinaryTextTest.test_an_action_without_a_task_is_sent_to_the_engine", "type": "test_start"}
passed test_interactive.OrdinaryTextTest.test_an_action_without_a_task_is_sent_to_the_engine (0.342s)
FORGEL_TEST_EVENT {"duration": 0.341893, "status": "passed", "test": "test_interactive.OrdinaryTextTest.test_an_action_without_a_task_is_sent_to_the_engine", "type": "test_finish"}
running test_interactive.OrdinaryTextTest.test_an_ambiguous_request_performs_no_local_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OrdinaryTextTest.test_an_ambiguous_request_performs_no_local_action", "type": "test_start"}
passed test_interactive.OrdinaryTextTest.test_an_ambiguous_request_performs_no_local_action (0.344s)
FORGEL_TEST_EVENT {"duration": 0.343646, "status": "passed", "test": "test_interactive.OrdinaryTextTest.test_an_ambiguous_request_performs_no_local_action", "type": "test_finish"}
running test_interactive.OrdinaryTextTest.test_several_matching_actions_reach_the_engine_as_a_model_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OrdinaryTextTest.test_several_matching_actions_reach_the_engine_as_a_model_request", "type": "test_start"}
passed test_interactive.OrdinaryTextTest.test_several_matching_actions_reach_the_engine_as_a_model_request (0.343s)
FORGEL_TEST_EVENT {"duration": 0.342943, "status": "passed", "test": "test_interactive.OrdinaryTextTest.test_several_matching_actions_reach_the_engine_as_a_model_request", "type": "test_finish"}
running test_interactive.ResolveTest.test_a_plain_sentence_is_a_free_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.ResolveTest.test_a_plain_sentence_is_a_free_request", "type": "test_start"}
passed test_interactive.ResolveTest.test_a_plain_sentence_is_a_free_request (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "test_interactive.ResolveTest.test_a_plain_sentence_is_a_free_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.ResolveTest.test_former_client_actions_are_free_requests_unaltered", "type": "test_start"}
running test_interactive.ResolveTest.test_former_client_actions_are_free_requests_unaltered
passed test_interactive.ResolveTest.test_former_client_actions_are_free_requests_unaltered (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000199, "status": "passed", "test": "test_interactive.ResolveTest.test_former_client_actions_are_free_requests_unaltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.ResolveTest.test_leaving_is_recognised", "type": "test_start"}
running test_interactive.ResolveTest.test_leaving_is_recognised
passed test_interactive.ResolveTest.test_leaving_is_recognised (0.000s)
running test_interactive.ResolveTest.test_other_requests_stay_free_text
FORGEL_TEST_EVENT {"duration": 0.000237, "status": "passed", "test": "test_interactive.ResolveTest.test_leaving_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.ResolveTest.test_other_requests_stay_free_text", "type": "test_start"}
passed test_interactive.ResolveTest.test_other_requests_stay_free_text (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "test_interactive.ResolveTest.test_other_requests_stay_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SecretTest.test_a_secret_never_reaches_the_screen", "type": "test_start"}
running test_interactive.SecretTest.test_a_secret_never_reaches_the_screen
passed test_interactive.SecretTest.test_a_secret_never_reaches_the_screen (0.339s)
FORGEL_TEST_EVENT {"duration": 0.338852, "status": "passed", "test": "test_interactive.SecretTest.test_a_secret_never_reaches_the_screen", "type": "test_finish"}
running test_interactive.SecretTest.test_a_whole_failure_notice_keeps_its_identifier
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SecretTest.test_a_whole_failure_notice_keeps_its_identifier", "type": "test_start"}
passed test_interactive.SecretTest.test_a_whole_failure_notice_keeps_its_identifier (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053091, "status": "passed", "test": "test_interactive.SecretTest.test_a_whole_failure_notice_keeps_its_identifier", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SecretTest.test_an_identifier_is_not_mistaken_for_key_material", "type": "test_start"}
running test_interactive.SecretTest.test_an_identifier_is_not_mistaken_for_key_material
passed test_interactive.SecretTest.test_an_identifier_is_not_mistaken_for_key_material (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053133, "status": "passed", "test": "test_interactive.SecretTest.test_an_identifier_is_not_mistaken_for_key_material", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SecretTest.test_key_material_is_redacted", "type": "test_start"}
running test_interactive.SecretTest.test_key_material_is_redacted
passed test_interactive.SecretTest.test_key_material_is_redacted (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053144, "status": "passed", "test": "test_interactive.SecretTest.test_key_material_is_redacted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SecretTest.test_no_key_material_is_kept_in_the_conversation", "type": "test_start"}
running test_interactive.SecretTest.test_no_key_material_is_kept_in_the_conversation
passed test_interactive.SecretTest.test_no_key_material_is_kept_in_the_conversation (0.343s)
FORGEL_TEST_EVENT {"duration": 0.343377, "status": "passed", "test": "test_interactive.SecretTest.test_no_key_material_is_kept_in_the_conversation", "type": "test_finish"}
running test_interactive.SensitiveTest.test_a_request_is_sent_to_the_engine_as_free_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SensitiveTest.test_a_request_is_sent_to_the_engine_as_free_text", "type": "test_start"}
passed test_interactive.SensitiveTest.test_a_request_is_sent_to_the_engine_as_free_text (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053086, "status": "passed", "test": "test_interactive.SensitiveTest.test_a_request_is_sent_to_the_engine_as_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_a_phrase_is_answered_and_the_session_stays_open", "type": "test_start"}
running test_interactive.SessionFlowTest.test_a_phrase_is_answered_and_the_session_stays_open
passed test_interactive.SessionFlowTest.test_a_phrase_is_answered_and_the_session_stays_open (0.367s)
FORGEL_TEST_EVENT {"duration": 0.366857, "status": "passed", "test": "test_interactive.SessionFlowTest.test_a_phrase_is_answered_and_the_session_stays_open", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_a_project_selected_by_an_earlier_session_is_not_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_a_project_selected_by_an_earlier_session_is_not_shown", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_a_project_selected_by_an_earlier_session_is_not_shown (0.334s)
FORGEL_TEST_EVENT {"duration": 0.334397, "status": "passed", "test": "test_interactive.SessionFlowTest.test_a_project_selected_by_an_earlier_session_is_not_shown", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_a_refused_switch_keeps_the_previous_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_a_refused_switch_keeps_the_previous_project", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_a_refused_switch_keeps_the_previous_project (0.057s)
FORGEL_TEST_EVENT {"duration": 0.05677, "status": "passed", "test": "test_interactive.SessionFlowTest.test_a_refused_switch_keeps_the_previous_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_a_resume_the_engine_refuses_keeps_the_session_usable", "type": "test_start"}
running test_interactive.SessionFlowTest.test_a_resume_the_engine_refuses_keeps_the_session_usable
passed test_interactive.SessionFlowTest.test_a_resume_the_engine_refuses_keeps_the_session_usable (0.355s)
FORGEL_TEST_EVENT {"duration": 0.355281, "status": "passed", "test": "test_interactive.SessionFlowTest.test_a_resume_the_engine_refuses_keeps_the_session_usable", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_a_task_is_shown_with_its_title_and_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_a_task_is_shown_with_its_title_and_state", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_a_task_is_shown_with_its_title_and_state (0.341s)
FORGEL_TEST_EVENT {"duration": 0.341083, "status": "passed", "test": "test_interactive.SessionFlowTest.test_a_task_is_shown_with_its_title_and_state", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_action_words_with_task_ids_reach_the_engine_as_model_requests
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_action_words_with_task_ids_reach_the_engine_as_model_requests", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_action_words_with_task_ids_reach_the_engine_as_model_requests (0.343s)
FORGEL_TEST_EVENT {"duration": 0.342902, "status": "passed", "test": "test_interactive.SessionFlowTest.test_action_words_with_task_ids_reach_the_engine_as_model_requests", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_goal_words_reach_the_engine_as_a_model_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_goal_words_reach_the_engine_as_a_model_request", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_goal_words_reach_the_engine_as_a_model_request (0.356s)
FORGEL_TEST_EVENT {"duration": 0.355636, "status": "passed", "test": "test_interactive.SessionFlowTest.test_goal_words_reach_the_engine_as_a_model_request", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_resume_after_a_project_is_selected_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_resume_after_a_project_is_selected_is_accepted", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_resume_after_a_project_is_selected_is_accepted (0.341s)
FORGEL_TEST_EVENT {"duration": 0.340683, "status": "passed", "test": "test_interactive.SessionFlowTest.test_resume_after_a_project_is_selected_is_accepted", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_retry_pause_and_resume_words_reach_the_engine_as_model_requests
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_retry_pause_and_resume_words_reach_the_engine_as_model_requests", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_retry_pause_and_resume_words_reach_the_engine_as_model_requests (0.348s)
FORGEL_TEST_EVENT {"duration": 0.347813, "status": "passed", "test": "test_interactive.SessionFlowTest.test_retry_pause_and_resume_words_reach_the_engine_as_model_requests", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_switching_project_applies_to_later_requests
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_switching_project_applies_to_later_requests", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_switching_project_applies_to_later_requests (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060885, "status": "passed", "test": "test_interactive.SessionFlowTest.test_switching_project_applies_to_later_requests", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_task_action_words_after_a_selected_project_name_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_task_action_words_after_a_selected_project_name_it", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_task_action_words_after_a_selected_project_name_it (0.345s)
FORGEL_TEST_EVENT {"duration": 0.345305, "status": "passed", "test": "test_interactive.SessionFlowTest.test_task_action_words_after_a_selected_project_name_it", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_task_and_release_state_are_read_when_the_session_opens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_task_and_release_state_are_read_when_the_session_opens", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_task_and_release_state_are_read_when_the_session_opens (0.337s)
FORGEL_TEST_EVENT {"duration": 0.336716, "status": "passed", "test": "test_interactive.SessionFlowTest.test_task_and_release_state_are_read_when_the_session_opens", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_the_project_of_the_place_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_the_project_of_the_place_is_shown", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_the_project_of_the_place_is_shown (0.335s)
FORGEL_TEST_EVENT {"duration": 0.335287, "status": "passed", "test": "test_interactive.SessionFlowTest.test_the_project_of_the_place_is_shown", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_the_state_after_resume_is_read_for_the_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_the_state_after_resume_is_read_for_the_selected_project", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_the_state_after_resume_is_read_for_the_selected_project (0.350s)
FORGEL_TEST_EVENT {"duration": 0.349729, "status": "passed", "test": "test_interactive.SessionFlowTest.test_the_state_after_resume_is_read_for_the_selected_project", "type": "test_finish"}
running test_interactive.ThinClientTest.test_the_session_does_not_call_a_model_or_read_project_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.ThinClientTest.test_the_session_does_not_call_a_model_or_read_project_files", "type": "test_start"}
passed test_interactive.ThinClientTest.test_the_session_does_not_call_a_model_or_read_project_files (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002829, "status": "passed", "test": "test_interactive.ThinClientTest.test_the_session_does_not_call_a_model_or_read_project_files", "type": "test_finish"}
running test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_start"}
passed test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068283, "status": "passed", "test": "test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_start"}
running test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean
passed test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062946, "status": "passed", "test": "test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_start"}
running test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity
passed test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067486, "status": "passed", "test": "test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_start"}
running test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry
passed test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry (0.074s)
FORGEL_TEST_EVENT {"duration": 0.074051, "status": "passed", "test": "test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_start"}
running test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing
passed test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing (3.573s)
FORGEL_TEST_EVENT {"duration": 3.573291, "status": "passed", "test": "test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_finish"}
running test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_start"}
passed test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay (2.505s)
FORGEL_TEST_EVENT {"duration": 2.50524, "status": "passed", "test": "test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_finish"}
running test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first", "type": "test_start"}
passed test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first (3.396s)
FORGEL_TEST_EVENT {"duration": 3.396123, "status": "passed", "test": "test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive", "type": "test_start"}
running test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive
passed test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive (3.188s)
FORGEL_TEST_EVENT {"duration": 3.187824, "status": "passed", "test": "test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order", "type": "test_start"}
running test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order
passed test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order (3.096s)
FORGEL_TEST_EVENT {"duration": 3.09555, "status": "passed", "test": "test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries", "type": "test_start"}
running test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries
passed test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries (2.791s)
FORGEL_TEST_EVENT {"duration": 2.790969, "status": "passed", "test": "test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries", "type": "test_finish"}
running test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_start"}
passed test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged (2.471s)
FORGEL_TEST_EVENT {"duration": 2.471475, "status": "passed", "test": "test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_start"}
running test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs
passed test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs (2.481s)
FORGEL_TEST_EVENT {"duration": 2.481105, "status": "passed", "test": "test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_start"}
running test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing
passed test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing (2.474s)
running test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown
FORGEL_TEST_EVENT {"duration": 2.473837, "status": "passed", "test": "test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_start"}
passed test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown (1.272s)
FORGEL_TEST_EVENT {"duration": 1.272453, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_finish"}
running test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_start"}
passed test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves (2.481s)
FORGEL_TEST_EVENT {"duration": 2.480628, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_start"}
running test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives
passed test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives (2.486s)
FORGEL_TEST_EVENT {"duration": 2.486352, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_start"}
running test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it
passed test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it (2.488s)
FORGEL_TEST_EVENT {"duration": 2.487508, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_finish"}
running test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_start"}
passed test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work (2.487s)
FORGEL_TEST_EVENT {"duration": 2.486523, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_start"}
running test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached
passed test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached (2.483s)
FORGEL_TEST_EVENT {"duration": 2.483473, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_finish"}
running test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_start"}
passed test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached (0.000s)
running test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display
passed test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_start"}
running test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own
passed test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own (0.000s)
running test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_start"}
passed test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached (0.000s)
running test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated
passed test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated (0.000s)
running test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it
passed test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
running test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language
passed test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_start"}
running test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work
passed test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work (0.000s)
running test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it
passed test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it (2.500s)
FORGEL_TEST_EVENT {"duration": 2.499601, "status": "passed", "test": "test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_start"}
running test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome
passed test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome (3.698s)
FORGEL_TEST_EVENT {"duration": 3.697656, "status": "passed", "test": "test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_start"}
running test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed
passed test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed (1.276s)
FORGEL_TEST_EVENT {"duration": 1.275514, "status": "passed", "test": "test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_start"}
running test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted
passed test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted (20.365s)
FORGEL_TEST_EVENT {"duration": 20.365263, "status": "passed", "test": "test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_finish"}
running test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_start"}
passed test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000159, "status": "passed", "test": "test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_finish"}
running test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_start"}
passed test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are (2.484s)
FORGEL_TEST_EVENT {"duration": 2.483612, "status": "passed", "test": "test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
running test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
passed test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (2.472s)
FORGEL_TEST_EVENT {"duration": 2.471971, "status": "passed", "test": "test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
running test_localization.DetectionTest.test_a_french_elision_is_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.DetectionTest.test_a_french_elision_is_recognised", "type": "test_start"}
passed test_localization.DetectionTest.test_a_french_elision_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "test_localization.DetectionTest.test_a_french_elision_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.DetectionTest.test_a_fresh_session_starts_in_english", "type": "test_start"}
running test_localization.DetectionTest.test_a_fresh_session_starts_in_english
passed test_localization.DetectionTest.test_a_fresh_session_starts_in_english (0.000s)
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "test_localization.DetectionTest.test_a_fresh_session_starts_in_english", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.DetectionTest.test_a_message_without_a_signal_keeps_the_current_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "test_localization.DetectionTest.test_a_message_without_a_signal_keeps_the_current_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.DetectionTest.test_diacritics_case_and_whitespace_carry_no_meaning", "type": "test_start"}
running test_localization.DetectionTest.test_a_message_without_a_signal_keeps_the_current_language
passed test_localization.DetectionTest.test_a_message_without_a_signal_keeps_the_current_language (0.000s)
running test_localization.DetectionTest.test_diacritics_case_and_whitespace_carry_no_meaning
passed test_localization.DetectionTest.test_diacritics_case_and_whitespace_carry_no_meaning (0.000s)
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "test_localization.DetectionTest.test_diacritics_case_and_whitespace_carry_no_meaning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.DetectionTest.test_each_language_is_recognised", "type": "test_start"}
running test_localization.DetectionTest.test_each_language_is_recognised
passed test_localization.DetectionTest.test_each_language_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "test_localization.DetectionTest.test_each_language_is_recognised", "type": "test_finish"}
running test_localization.FailureFramingTest.test_a_french_failure_is_framed_in_french_and_quotes_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.FailureFramingTest.test_a_french_failure_is_framed_in_french_and_quotes_the_engine", "type": "test_start"}
passed test_localization.FailureFramingTest.test_a_french_failure_is_framed_in_french_and_quotes_the_engine (0.381s)
FORGEL_TEST_EVENT {"duration": 0.380637, "status": "passed", "test": "test_localization.FailureFramingTest.test_a_french_failure_is_framed_in_french_and_quotes_the_engine", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_a_french_message_composes_every_sentence_in_french
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_a_french_message_composes_every_sentence_in_french", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_a_french_message_composes_every_sentence_in_french (0.355s)
FORGEL_TEST_EVENT {"duration": 0.35523, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_a_french_message_composes_every_sentence_in_french", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_a_later_message_in_another_language_moves_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_a_later_message_in_another_language_moves_the_session", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_a_later_message_in_another_language_moves_the_session (0.345s)
FORGEL_TEST_EVENT {"duration": 0.345269, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_a_later_message_in_another_language_moves_the_session", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_a_message_without_letters_keeps_the_current_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_a_message_without_letters_keeps_the_current_language", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_a_message_without_letters_keeps_the_current_language (0.352s)
FORGEL_TEST_EVENT {"duration": 0.35161, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_a_message_without_letters_keeps_the_current_language", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_a_russian_message_reaches_the_engine_unaltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_a_russian_message_reaches_the_engine_unaltered", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_a_russian_message_reaches_the_engine_unaltered (0.339s)
FORGEL_TEST_EVENT {"duration": 0.338927, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_a_russian_message_reaches_the_engine_unaltered", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_a_spanish_message_composes_every_sentence_in_spanish
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_a_spanish_message_composes_every_sentence_in_spanish", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_a_spanish_message_composes_every_sentence_in_spanish (0.343s)
FORGEL_TEST_EVENT {"duration": 0.342535, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_a_spanish_message_composes_every_sentence_in_spanish", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_an_english_message_keeps_every_sentence_english
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_an_english_message_keeps_every_sentence_english", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_an_english_message_keeps_every_sentence_english (0.340s)
FORGEL_TEST_EVENT {"duration": 0.339956, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_an_english_message_keeps_every_sentence_english", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_engine_values_are_shown_as_the_engine_reported_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_engine_values_are_shown_as_the_engine_reported_them", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_engine_values_are_shown_as_the_engine_reported_them (0.344s)
FORGEL_TEST_EVENT {"duration": 0.344193, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_engine_values_are_shown_as_the_engine_reported_them", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_following_replies_stay_in_the_signalled_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_following_replies_stay_in_the_signalled_language", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_following_replies_stay_in_the_signalled_language (0.351s)
FORGEL_TEST_EVENT {"duration": 0.350701, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_following_replies_stay_in_the_signalled_language", "type": "test_finish"}
running test_localization.SensitiveDetectionTest.test_such_requests_are_free_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.SensitiveDetectionTest.test_such_requests_are_free_text", "type": "test_start"}
passed test_localization.SensitiveDetectionTest.test_such_requests_are_free_text (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000408, "status": "passed", "test": "test_localization.SensitiveDetectionTest.test_such_requests_are_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.WordingSetTest.test_a_missing_language_is_never_filled_from_another", "type": "test_start"}
running test_localization.WordingSetTest.test_a_missing_language_is_never_filled_from_another
passed test_localization.WordingSetTest.test_a_missing_language_is_never_filled_from_another (0.001s)
running test_localization.WordingSetTest.test_the_four_languages_carry_the_same_sentences
FORGEL_TEST_EVENT {"duration": 0.000943, "status": "passed", "test": "test_localization.WordingSetTest.test_a_missing_language_is_never_filled_from_another", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.WordingSetTest.test_the_four_languages_carry_the_same_sentences", "type": "test_start"}
passed test_localization.WordingSetTest.test_the_four_languages_carry_the_same_sentences (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000608, "status": "passed", "test": "test_localization.WordingSetTest.test_the_four_languages_carry_the_same_sentences", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.ArrivingChangeTest.test_a_change_is_drawn_as_a_diff_from_the_fence_that_opens_it", "type": "test_start"}
running test_markup.ArrivingChangeTest.test_a_change_is_drawn_as_a_diff_from_the_fence_that_opens_it
passed test_markup.ArrivingChangeTest.test_a_change_is_drawn_as_a_diff_from_the_fence_that_opens_it (0.005s)
running test_markup.ArrivingChangeTest.test_a_settled_change_is_drawn_as_the_completed_answer
FORGEL_TEST_EVENT {"duration": 0.005036, "status": "passed", "test": "test_markup.ArrivingChangeTest.test_a_change_is_drawn_as_a_diff_from_the_fence_that_opens_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.ArrivingChangeTest.test_a_settled_change_is_drawn_as_the_completed_answer", "type": "test_start"}
passed test_markup.ArrivingChangeTest.test_a_settled_change_is_drawn_as_the_completed_answer (0.001s)
running test_markup.ArrivingChangeTest.test_the_files_name_never_changes_once_it_is_drawn
FORGEL_TEST_EVENT {"duration": 0.001359, "status": "passed", "test": "test_markup.ArrivingChangeTest.test_a_settled_change_is_drawn_as_the_completed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.ArrivingChangeTest.test_the_files_name_never_changes_once_it_is_drawn", "type": "test_start"}
passed test_markup.ArrivingChangeTest.test_the_files_name_never_changes_once_it_is_drawn (0.001s)
running test_markup.ArrivingChangeTest.test_the_lines_that_arrived_never_change_once_they_are_drawn
FORGEL_TEST_EVENT {"duration": 0.000514, "status": "passed", "test": "test_markup.ArrivingChangeTest.test_the_files_name_never_changes_once_it_is_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.ArrivingChangeTest.test_the_lines_that_arrived_never_change_once_they_are_drawn", "type": "test_start"}
passed test_markup.ArrivingChangeTest.test_the_lines_that_arrived_never_change_once_they_are_drawn (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000884, "status": "passed", "test": "test_markup.ArrivingChangeTest.test_the_lines_that_arrived_never_change_once_they_are_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CodeBlockTest.test_a_declared_language_tells_its_tokens_apart", "type": "test_start"}
running test_markup.CodeBlockTest.test_a_declared_language_tells_its_tokens_apart
passed test_markup.CodeBlockTest.test_a_declared_language_tells_its_tokens_apart (0.000s)
running test_markup.CodeBlockTest.test_an_undeclared_language_is_a_delimited_block
FORGEL_TEST_EVENT {"duration": 0.000271, "status": "passed", "test": "test_markup.CodeBlockTest.test_a_declared_language_tells_its_tokens_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CodeBlockTest.test_an_undeclared_language_is_a_delimited_block", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "test_markup.CodeBlockTest.test_an_undeclared_language_is_a_delimited_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CodeBlockTest.test_an_unknown_language_is_a_delimited_block_without_colour", "type": "test_start"}
passed test_markup.CodeBlockTest.test_an_undeclared_language_is_a_delimited_block (0.000s)
running test_markup.CodeBlockTest.test_an_unknown_language_is_a_delimited_block_without_colour
passed test_markup.CodeBlockTest.test_an_unknown_language_is_a_delimited_block_without_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "test_markup.CodeBlockTest.test_an_unknown_language_is_a_delimited_block_without_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CodeBlockTest.test_the_code_itself_is_unchanged", "type": "test_start"}
running test_markup.CodeBlockTest.test_the_code_itself_is_unchanged
passed test_markup.CodeBlockTest.test_the_code_itself_is_unchanged (0.000s)
running test_markup.CompletedReplyTest.test_a_table_keeps_its_rows_and_marks_its_header
FORGEL_TEST_EVENT {"duration": 0.000162, "status": "passed", "test": "test_markup.CodeBlockTest.test_the_code_itself_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompletedReplyTest.test_a_table_keeps_its_rows_and_marks_its_header", "type": "test_start"}
passed test_markup.CompletedReplyTest.test_a_table_keeps_its_rows_and_marks_its_header (0.001s)
running test_markup.CompletedReplyTest.test_emphasis_and_inline_code_are_carried_by_styling
FORGEL_TEST_EVENT {"duration": 0.000577, "status": "passed", "test": "test_markup.CompletedReplyTest.test_a_table_keeps_its_rows_and_marks_its_header", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompletedReplyTest.test_emphasis_and_inline_code_are_carried_by_styling", "type": "test_start"}
passed test_markup.CompletedReplyTest.test_emphasis_and_inline_code_are_carried_by_styling (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000508, "status": "passed", "test": "test_markup.CompletedReplyTest.test_emphasis_and_inline_code_are_carried_by_styling", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompletedReplyTest.test_every_word_is_shown_once_in_its_own_order", "type": "test_start"}
running test_markup.CompletedReplyTest.test_every_word_is_shown_once_in_its_own_order
passed test_markup.CompletedReplyTest.test_every_word_is_shown_once_in_its_own_order (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000655, "status": "passed", "test": "test_markup.CompletedReplyTest.test_every_word_is_shown_once_in_its_own_order", "type": "test_finish"}
running test_markup.CompletedReplyTest.test_no_construct_delimiter_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompletedReplyTest.test_no_construct_delimiter_is_shown", "type": "test_start"}
passed test_markup.CompletedReplyTest.test_no_construct_delimiter_is_shown (0.001s)
running test_markup.CompletedReplyTest.test_the_structure_of_the_reply_is_shown
FORGEL_TEST_EVENT {"duration": 0.00052, "status": "passed", "test": "test_markup.CompletedReplyTest.test_no_construct_delimiter_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompletedReplyTest.test_the_structure_of_the_reply_is_shown", "type": "test_start"}
passed test_markup.CompletedReplyTest.test_the_structure_of_the_reply_is_shown (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000498, "status": "passed", "test": "test_markup.CompletedReplyTest.test_the_structure_of_the_reply_is_shown", "type": "test_finish"}
running test_markup.CompositionPresentationTest.test_a_plain_surface_is_shown_the_text_it_was_written_as
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompositionPresentationTest.test_a_plain_surface_is_shown_the_text_it_was_written_as", "type": "test_start"}
passed test_markup.CompositionPresentationTest.test_a_plain_surface_is_shown_the_text_it_was_written_as (0.000s)
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "test_markup.CompositionPresentationTest.test_a_plain_surface_is_shown_the_text_it_was_written_as", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompositionPresentationTest.test_scrolling_back_keeps_an_earlier_answer_formatted", "type": "test_start"}
running test_markup.CompositionPresentationTest.test_scrolling_back_keeps_an_earlier_answer_formatted
passed test_markup.CompositionPresentationTest.test_scrolling_back_keeps_an_earlier_answer_formatted (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000317, "status": "passed", "test": "test_markup.CompositionPresentationTest.test_scrolling_back_keeps_an_earlier_answer_formatted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompositionPresentationTest.test_the_answer_is_read_as_its_constructs", "type": "test_start"}
running test_markup.CompositionPresentationTest.test_the_answer_is_read_as_its_constructs
passed test_markup.CompositionPresentationTest.test_the_answer_is_read_as_its_constructs (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "test_markup.CompositionPresentationTest.test_the_answer_is_read_as_its_constructs", "type": "test_finish"}
running test_markup.CompositionPresentationTest.test_the_sessions_own_wording_is_never_read_as_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompositionPresentationTest.test_the_sessions_own_wording_is_never_read_as_markup", "type": "test_start"}
passed test_markup.CompositionPresentationTest.test_the_sessions_own_wording_is_never_read_as_markup (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "test_markup.CompositionPresentationTest.test_the_sessions_own_wording_is_never_read_as_markup", "type": "test_finish"}
running test_markup.FileChangeTest.test_a_block_that_declares_itself_a_change_is_a_diff
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_block_that_declares_itself_a_change_is_a_diff", "type": "test_start"}
passed test_markup.FileChangeTest.test_a_block_that_declares_itself_a_change_is_a_diff (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000352, "status": "passed", "test": "test_markup.FileChangeTest.test_a_block_that_declares_itself_a_change_is_a_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_change_in_a_quote_is_drawn_inside_the_quote", "type": "test_start"}
running test_markup.FileChangeTest.test_a_change_in_a_quote_is_drawn_inside_the_quote
passed test_markup.FileChangeTest.test_a_change_in_a_quote_is_drawn_inside_the_quote (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00019, "status": "passed", "test": "test_markup.FileChangeTest.test_a_change_in_a_quote_is_drawn_inside_the_quote", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_change_in_an_answer_is_drawn_as_its_diff", "type": "test_start"}
running test_markup.FileChangeTest.test_a_change_in_an_answer_is_drawn_as_its_diff
passed test_markup.FileChangeTest.test_a_change_in_an_answer_is_drawn_as_its_diff (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000239, "status": "passed", "test": "test_markup.FileChangeTest.test_a_change_in_an_answer_is_drawn_as_its_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_change_is_laid_out_again_for_a_new_width", "type": "test_start"}
running test_markup.FileChangeTest.test_a_change_is_laid_out_again_for_a_new_width
passed test_markup.FileChangeTest.test_a_change_is_laid_out_again_for_a_new_width (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000274, "status": "passed", "test": "test_markup.FileChangeTest.test_a_change_is_laid_out_again_for_a_new_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_change_never_merges_into_the_prose_around_it", "type": "test_start"}
running test_markup.FileChangeTest.test_a_change_never_merges_into_the_prose_around_it
passed test_markup.FileChangeTest.test_a_change_never_merges_into_the_prose_around_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "test_markup.FileChangeTest.test_a_change_never_merges_into_the_prose_around_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_change_of_several_files_names_each_of_them", "type": "test_start"}
running test_markup.FileChangeTest.test_a_change_of_several_files_names_each_of_them
passed test_markup.FileChangeTest.test_a_change_of_several_files_names_each_of_them (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000209, "status": "passed", "test": "test_markup.FileChangeTest.test_a_change_of_several_files_names_each_of_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_header_with_no_change_stays_as_it_was_written", "type": "test_start"}
running test_markup.FileChangeTest.test_a_header_with_no_change_stays_as_it_was_written
passed test_markup.FileChangeTest.test_a_header_with_no_change_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "test_markup.FileChangeTest.test_a_header_with_no_change_stays_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_line_a_change_does_not_write_stays_as_written", "type": "test_start"}
running test_markup.FileChangeTest.test_a_line_a_change_does_not_write_stays_as_written
passed test_markup.FileChangeTest.test_a_line_a_change_does_not_write_stays_as_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "test_markup.FileChangeTest.test_a_line_a_change_does_not_write_stays_as_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_line_wider_than_the_window_is_kept_whole", "type": "test_start"}
running test_markup.FileChangeTest.test_a_line_wider_than_the_window_is_kept_whole
passed test_markup.FileChangeTest.test_a_line_wider_than_the_window_is_kept_whole (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000134, "status": "passed", "test": "test_markup.FileChangeTest.test_a_line_wider_than_the_window_is_kept_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_new_file_is_named_by_the_name_it_gets", "type": "test_start"}
running test_markup.FileChangeTest.test_a_new_file_is_named_by_the_name_it_gets
passed test_markup.FileChangeTest.test_a_new_file_is_named_by_the_name_it_gets (0.000s)
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "test_markup.FileChangeTest.test_a_new_file_is_named_by_the_name_it_gets", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_settled_change_stays_drawn_in_the_conversation", "type": "test_start"}
running test_markup.FileChangeTest.test_a_settled_change_stays_drawn_in_the_conversation
passed test_markup.FileChangeTest.test_a_settled_change_stays_drawn_in_the_conversation (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00014, "status": "passed", "test": "test_markup.FileChangeTest.test_a_settled_change_stays_drawn_in_the_conversation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_added_removed_and_kept_lines_are_told_apart_without_colour", "type": "test_start"}
running test_markup.FileChangeTest.test_added_removed_and_kept_lines_are_told_apart_without_colour
passed test_markup.FileChangeTest.test_added_removed_and_kept_lines_are_told_apart_without_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000189, "status": "passed", "test": "test_markup.FileChangeTest.test_added_removed_and_kept_lines_are_told_apart_without_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_its_lines_keep_the_order_they_were_written_in", "type": "test_start"}
running test_markup.FileChangeTest.test_its_lines_keep_the_order_they_were_written_in
passed test_markup.FileChangeTest.test_its_lines_keep_the_order_they_were_written_in (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "test_markup.FileChangeTest.test_its_lines_keep_the_order_they_were_written_in", "type": "test_finish"}
running test_markup.FileChangeTest.test_the_content_of_every_line_is_what_the_answer_wrote
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_the_content_of_every_line_is_what_the_answer_wrote", "type": "test_start"}
passed test_markup.FileChangeTest.test_the_content_of_every_line_is_what_the_answer_wrote (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "test_markup.FileChangeTest.test_the_content_of_every_line_is_what_the_answer_wrote", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_the_files_it_touches_are_named", "type": "test_start"}
running test_markup.FileChangeTest.test_the_files_it_touches_are_named
passed test_markup.FileChangeTest.test_the_files_it_touches_are_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "test_markup.FileChangeTest.test_the_files_it_touches_are_named", "type": "test_finish"}
running test_markup.MalformedReplyTest.test_a_malformed_table_stays_as_it_was_written
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_a_malformed_table_stays_as_it_was_written", "type": "test_start"}
passed test_markup.MalformedReplyTest.test_a_malformed_table_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "test_markup.MalformedReplyTest.test_a_malformed_table_stays_as_it_was_written", "type": "test_finish"}
running test_markup.MalformedReplyTest.test_an_image_stays_as_it_was_written
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_an_image_stays_as_it_was_written", "type": "test_start"}
passed test_markup.MalformedReplyTest.test_an_image_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "test_markup.MalformedReplyTest.test_an_image_stays_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_an_unclosed_emphasis_stays_as_it_was_written", "type": "test_start"}
running test_markup.MalformedReplyTest.test_an_unclosed_emphasis_stays_as_it_was_written
passed test_markup.MalformedReplyTest.test_an_unclosed_emphasis_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "test_markup.MalformedReplyTest.test_an_unclosed_emphasis_stays_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_an_unclosed_fence_is_shown_as_code_as_it_arrives", "type": "test_start"}
running test_markup.MalformedReplyTest.test_an_unclosed_fence_is_shown_as_code_as_it_arrives
passed test_markup.MalformedReplyTest.test_an_unclosed_fence_is_shown_as_code_as_it_arrives (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005122, "status": "passed", "test": "test_markup.MalformedReplyTest.test_an_unclosed_fence_is_shown_as_code_as_it_arrives", "type": "test_finish"}
running test_markup.MalformedReplyTest.test_an_unclosed_link_stays_as_it_was_written
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_an_unclosed_link_stays_as_it_was_written", "type": "test_start"}
passed test_markup.MalformedReplyTest.test_an_unclosed_link_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "test_markup.MalformedReplyTest.test_an_unclosed_link_stays_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_an_unknown_construct_stays_as_it_was_written", "type": "test_start"}
running test_markup.MalformedReplyTest.test_an_unknown_construct_stays_as_it_was_written
passed test_markup.MalformedReplyTest.test_an_unknown_construct_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "test_markup.MalformedReplyTest.test_an_unknown_construct_stays_as_it_was_written", "type": "test_finish"}
running test_markup.MarkupReadingTest.test_a_code_span_keeps_its_content
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_code_span_keeps_its_content", "type": "test_start"}
passed test_markup.MarkupReadingTest.test_a_code_span_keeps_its_content (0.000s)
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_code_span_keeps_its_content", "type": "test_finish"}
running test_markup.MarkupReadingTest.test_a_hash_inside_a_heading_is_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_hash_inside_a_heading_is_text", "type": "test_start"}
passed test_markup.MarkupReadingTest.test_a_hash_inside_a_heading_is_text (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_hash_inside_a_heading_is_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_heading_keeps_its_text_and_loses_only_its_marker", "type": "test_start"}
running test_markup.MarkupReadingTest.test_a_heading_keeps_its_text_and_loses_only_its_marker
passed test_markup.MarkupReadingTest.test_a_heading_keeps_its_text_and_loses_only_its_marker (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_heading_keeps_its_text_and_loses_only_its_marker", "type": "test_finish"}
running test_markup.MarkupReadingTest.test_a_language_name_is_read_in_its_common_forms
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_language_name_is_read_in_its_common_forms", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_language_name_is_read_in_its_common_forms", "type": "test_finish"}
passed test_markup.MarkupReadingTest.test_a_language_name_is_read_in_its_common_forms (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_link_keeps_its_text_and_its_target", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_link_keeps_its_text_and_its_target", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_list_keeps_its_numbers_and_its_nesting", "type": "test_start"}
running test_markup.MarkupReadingTest.test_a_link_keeps_its_text_and_its_target
passed test_markup.MarkupReadingTest.test_a_link_keeps_its_text_and_its_target (0.000s)
running test_markup.MarkupReadingTest.test_a_list_keeps_its_numbers_and_its_nesting
passed test_markup.MarkupReadingTest.test_a_list_keeps_its_numbers_and_its_nesting (0.000s)
running test_markup.MarkupReadingTest.test_a_quote_is_read_as_the_blocks_it_quotes
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_list_keeps_its_numbers_and_its_nesting", "type": "test_finish"}
passed test_markup.MarkupReadingTest.test_a_quote_is_read_as_the_blocks_it_quotes (0.000s)
running test_markup.MarkupReadingTest.test_an_escaped_marker_is_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_quote_is_read_as_the_blocks_it_quotes", "type": "test_start"}
passed test_markup.MarkupReadingTest.test_an_escaped_marker_is_text (0.000s)
running test_markup.MarkupReadingTest.test_an_underscore_inside_a_word_is_part_of_the_word
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_quote_is_read_as_the_blocks_it_quotes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_an_escaped_marker_is_text", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_an_escaped_marker_is_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_an_underscore_inside_a_word_is_part_of_the_word", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_an_underscore_inside_a_word_is_part_of_the_word", "type": "test_finish"}
passed test_markup.MarkupReadingTest.test_an_underscore_inside_a_word_is_part_of_the_word (0.000s)
running test_markup.MarkupReadingTest.test_an_unknown_language_has_no_token_kinds
passed test_markup.MarkupReadingTest.test_an_unknown_language_has_no_token_kinds (0.000s)
running test_markup.MarkupReadingTest.test_code_of_a_language_keeps_every_character_in_its_tokens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_an_unknown_language_has_no_token_kinds", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.5e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_an_unknown_language_has_no_token_kinds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_code_of_a_language_keeps_every_character_in_its_tokens", "type": "test_start"}
passed test_markup.MarkupReadingTest.test_code_of_a_language_keeps_every_character_in_its_tokens (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000374, "status": "passed", "test": "test_markup.MarkupReadingTest.test_code_of_a_language_keeps_every_character_in_its_tokens", "type": "test_finish"}
running test_markup.StreamingTest.test_a_completed_construct_keeps_its_form_while_text_arrives
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.StreamingTest.test_a_completed_construct_keeps_its_form_while_text_arrives", "type": "test_start"}
passed test_markup.StreamingTest.test_a_completed_construct_keeps_its_form_while_text_arrives (0.012s)
running test_markup.StreamingTest.test_a_settled_answer_is_the_formatted_completed_reply
FORGEL_TEST_EVENT {"duration": 0.012102, "status": "passed", "test": "test_markup.StreamingTest.test_a_completed_construct_keeps_its_form_while_text_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.StreamingTest.test_a_settled_answer_is_the_formatted_completed_reply", "type": "test_start"}
passed test_markup.StreamingTest.test_a_settled_answer_is_the_formatted_completed_reply (0.002s)
running test_markup.StreamingTest.test_no_word_is_shown_twice_or_lost_as_text_arrives
FORGEL_TEST_EVENT {"duration": 0.002267, "status": "passed", "test": "test_markup.StreamingTest.test_a_settled_answer_is_the_formatted_completed_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.StreamingTest.test_no_word_is_shown_twice_or_lost_as_text_arrives", "type": "test_start"}
passed test_markup.StreamingTest.test_no_word_is_shown_twice_or_lost_as_text_arrives (0.013s)
running test_markup.SurfaceTest.test_a_captured_stream_stays_plain
FORGEL_TEST_EVENT {"duration": 0.013, "status": "passed", "test": "test_markup.StreamingTest.test_no_word_is_shown_twice_or_lost_as_text_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.SurfaceTest.test_a_captured_stream_stays_plain", "type": "test_start"}
passed test_markup.SurfaceTest.test_a_captured_stream_stays_plain (0.001s)
running test_markup.SurfaceTest.test_a_stream_that_is_not_a_terminal_never_shows_colour
FORGEL_TEST_EVENT {"duration": 0.00073, "status": "passed", "test": "test_markup.SurfaceTest.test_a_captured_stream_stays_plain", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.SurfaceTest.test_a_stream_that_is_not_a_terminal_never_shows_colour", "type": "test_start"}
passed test_markup.SurfaceTest.test_a_stream_that_is_not_a_terminal_never_shows_colour (0.000s)
running test_markup.SurfaceTest.test_a_terminal_with_colour_shows_a_reply_as_its_constructs
FORGEL_TEST_EVENT {"duration": 0.000381, "status": "passed", "test": "test_markup.SurfaceTest.test_a_stream_that_is_not_a_terminal_never_shows_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.SurfaceTest.test_a_terminal_with_colour_shows_a_reply_as_its_constructs", "type": "test_start"}
passed test_markup.SurfaceTest.test_a_terminal_with_colour_shows_a_reply_as_its_constructs (0.001s)
running test_markup.SurfaceTest.test_a_terminal_without_colour_shows_the_structure_alone
FORGEL_TEST_EVENT {"duration": 0.000526, "status": "passed", "test": "test_markup.SurfaceTest.test_a_terminal_with_colour_shows_a_reply_as_its_constructs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.SurfaceTest.test_a_terminal_without_colour_shows_the_structure_alone", "type": "test_start"}
passed test_markup.SurfaceTest.test_a_terminal_without_colour_shows_the_structure_alone (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000484, "status": "passed", "test": "test_markup.SurfaceTest.test_a_terminal_without_colour_shows_the_structure_alone", "type": "test_finish"}
running test_markup.SurfaceTest.test_the_terminal_states_whether_it_shows_colour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.SurfaceTest.test_the_terminal_states_whether_it_shows_colour", "type": "test_start"}
passed test_markup.SurfaceTest.test_the_terminal_states_whether_it_shows_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000456, "status": "passed", "test": "test_markup.SurfaceTest.test_the_terminal_states_whether_it_shows_colour", "type": "test_finish"}
running test_markup.UnstyledSurfaceTest.test_without_colour_no_styling_reaches_the_reader
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.UnstyledSurfaceTest.test_without_colour_no_styling_reaches_the_reader", "type": "test_start"}
passed test_markup.UnstyledSurfaceTest.test_without_colour_no_styling_reaches_the_reader (0.001s)
running test_markup.UnstyledSurfaceTest.test_without_colour_the_structure_still_reads
FORGEL_TEST_EVENT {"duration": 0.000621, "status": "passed", "test": "test_markup.UnstyledSurfaceTest.test_without_colour_no_styling_reaches_the_reader", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.UnstyledSurfaceTest.test_without_colour_the_structure_still_reads", "type": "test_start"}
passed test_markup.UnstyledSurfaceTest.test_without_colour_the_structure_still_reads (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000566, "status": "passed", "test": "test_markup.UnstyledSurfaceTest.test_without_colour_the_structure_still_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.WideContentTest.test_a_code_line_never_merges_into_the_prose_around_it", "type": "test_start"}
running test_markup.WideContentTest.test_a_code_line_never_merges_into_the_prose_around_it
passed test_markup.WideContentTest.test_a_code_line_never_merges_into_the_prose_around_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000218, "status": "passed", "test": "test_markup.WideContentTest.test_a_code_line_never_merges_into_the_prose_around_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.WideContentTest.test_a_code_line_wider_than_the_window_is_fully_reachable", "type": "test_start"}
running test_markup.WideContentTest.test_a_code_line_wider_than_the_window_is_fully_reachable
passed test_markup.WideContentTest.test_a_code_line_wider_than_the_window_is_fully_reachable (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "test_markup.WideContentTest.test_a_code_line_wider_than_the_window_is_fully_reachable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.WideContentTest.test_a_fitting_table_is_aligned_by_column", "type": "test_start"}
running test_markup.WideContentTest.test_a_fitting_table_is_aligned_by_column
passed test_markup.WideContentTest.test_a_fitting_table_is_aligned_by_column (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000172, "status": "passed", "test": "test_markup.WideContentTest.test_a_fitting_table_is_aligned_by_column", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.WideContentTest.test_a_table_wider_than_the_window_labels_every_cell", "type": "test_start"}
running test_markup.WideContentTest.test_a_table_wider_than_the_window_labels_every_cell
passed test_markup.WideContentTest.test_a_table_wider_than_the_window_labels_every_cell (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000212, "status": "passed", "test": "test_markup.WideContentTest.test_a_table_wider_than_the_window_labels_every_cell", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.WideContentTest.test_a_wide_character_is_measured_as_two_cells", "type": "test_start"}
running test_markup.WideContentTest.test_a_wide_character_is_measured_as_two_cells
passed test_markup.WideContentTest.test_a_wide_character_is_measured_as_two_cells (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000251, "status": "passed", "test": "test_markup.WideContentTest.test_a_wide_character_is_measured_as_two_cells", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.BelowTheMinimumTest.test_an_internal_alpha_compares_below_its_final_release", "type": "test_start"}
running test_minimum_engine.BelowTheMinimumTest.test_an_internal_alpha_compares_below_its_final_release
passed test_minimum_engine.BelowTheMinimumTest.test_an_internal_alpha_compares_below_its_final_release (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001226, "status": "passed", "test": "test_minimum_engine.BelowTheMinimumTest.test_an_internal_alpha_compares_below_its_final_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.BelowTheMinimumTest.test_the_engine_one_step_below_the_floor_is_refused", "type": "test_start"}
running test_minimum_engine.BelowTheMinimumTest.test_the_engine_one_step_below_the_floor_is_refused
passed test_minimum_engine.BelowTheMinimumTest.test_the_engine_one_step_below_the_floor_is_refused (0.337s)
FORGEL_TEST_EVENT {"duration": 0.336899, "status": "passed", "test": "test_minimum_engine.BelowTheMinimumTest.test_the_engine_one_step_below_the_floor_is_refused", "type": "test_finish"}
running test_minimum_engine.StartAtTheMinimumTest.test_the_client_start_at_the_minimum_is_an_ordinary_start
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_client_start_at_the_minimum_is_an_ordinary_start", "type": "test_start"}
passed test_minimum_engine.StartAtTheMinimumTest.test_the_client_start_at_the_minimum_is_an_ordinary_start (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413145, "status": "passed", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_client_start_at_the_minimum_is_an_ordinary_start", "type": "test_finish"}
running test_minimum_engine.StartAtTheMinimumTest.test_the_session_starts_and_answers_with_no_compatibility_notice
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_session_starts_and_answers_with_no_compatibility_notice", "type": "test_start"}
passed test_minimum_engine.StartAtTheMinimumTest.test_the_session_starts_and_answers_with_no_compatibility_notice (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060345, "status": "passed", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_session_starts_and_answers_with_no_compatibility_notice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_stand_in_reports_exactly_the_declared_minimum", "type": "test_start"}
running test_minimum_engine.StartAtTheMinimumTest.test_the_stand_in_reports_exactly_the_declared_minimum
passed test_minimum_engine.StartAtTheMinimumTest.test_the_stand_in_reports_exactly_the_declared_minimum (0.307s)
FORGEL_TEST_EVENT {"duration": 0.307157, "status": "passed", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_stand_in_reports_exactly_the_declared_minimum", "type": "test_finish"}
running test_minimum_engine.WholeSessionAtTheMinimumTest.test_an_action_and_a_decided_change_stay_whole_at_the_minimum
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.WholeSessionAtTheMinimumTest.test_an_action_and_a_decided_change_stay_whole_at_the_minimum", "type": "test_start"}
passed test_minimum_engine.WholeSessionAtTheMinimumTest.test_an_action_and_a_decided_change_stay_whole_at_the_minimum (1.079s)
FORGEL_TEST_EVENT {"duration": 1.0788, "status": "passed", "test": "test_minimum_engine.WholeSessionAtTheMinimumTest.test_an_action_and_a_decided_change_stay_whole_at_the_minimum", "type": "test_finish"}
running test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle", "type": "test_start"}
passed test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle (0.291s)
FORGEL_TEST_EVENT {"duration": 0.290985, "status": "passed", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle", "type": "test_finish"}
running test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly", "type": "test_start"}
passed test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000989, "status": "passed", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds", "type": "test_start"}
running test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds
passed test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054062, "status": "passed", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds", "type": "test_finish"}
running test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call", "type": "test_start"}
passed test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call (0.001s)
running test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked
FORGEL_TEST_EVENT {"duration": 0.000823, "status": "passed", "test": "test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked", "type": "test_start"}
passed test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000413, "status": "passed", "test": "test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked", "type": "test_finish"}
running test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements", "type": "test_start"}
passed test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements (0.156s)
running test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license
FORGEL_TEST_EVENT {"duration": 0.155575, "status": "passed", "test": "test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license", "type": "test_start"}
passed test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079441, "status": "passed", "test": "test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_sdist_and_wheel_contents", "type": "test_start"}
running test_packaging.BuildBackendTest.test_sdist_and_wheel_contents
passed test_packaging.BuildBackendTest.test_sdist_and_wheel_contents (0.171s)
FORGEL_TEST_EVENT {"duration": 0.170693, "status": "passed", "test": "test_packaging.BuildBackendTest.test_sdist_and_wheel_contents", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped", "type": "test_start"}
running test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped
passed test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped (0.147s)
running test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version
FORGEL_TEST_EVENT {"duration": 0.146571, "status": "passed", "test": "test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version", "type": "test_start"}
passed test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version (0.147s)
FORGEL_TEST_EVENT {"duration": 0.146651, "status": "passed", "test": "test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data", "type": "test_start"}
running test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data
passed test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data (0.100s)
running test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script
FORGEL_TEST_EVENT {"duration": 0.10027, "status": "passed", "test": "test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script", "type": "test_start"}
passed test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101581, "status": "passed", "test": "test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend", "type": "test_start"}
running test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend
passed test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend (0.000s)
running test_packaging.VersionSourceTest.test_backend_reads_the_package_version
FORGEL_TEST_EVENT {"duration": 0.000191, "status": "passed", "test": "test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_backend_reads_the_package_version", "type": "test_start"}
passed test_packaging.VersionSourceTest.test_backend_reads_the_package_version (0.079s)
FORGEL_TEST_EVENT {"duration": 0.078657, "status": "passed", "test": "test_packaging.VersionSourceTest.test_backend_reads_the_package_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version", "type": "test_start"}
running test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version
passed test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version (0.080s)
running test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version
FORGEL_TEST_EVENT {"duration": 0.080195, "status": "passed", "test": "test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version", "type": "test_start"}
passed test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version (0.082s)
FORGEL_TEST_EVENT {"duration": 0.081664, "status": "passed", "test": "test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_version_option_matches_built_metadata", "type": "test_start"}
running test_packaging.VersionSourceTest.test_version_option_matches_built_metadata
passed test_packaging.VersionSourceTest.test_version_option_matches_built_metadata (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084268, "status": "passed", "test": "test_packaging.VersionSourceTest.test_version_option_matches_built_metadata", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_version_option_prints_the_single_source", "type": "test_start"}
running test_packaging.VersionSourceTest.test_version_option_prints_the_single_source
passed test_packaging.VersionSourceTest.test_version_option_prints_the_single_source (0.082s)
running test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option
FORGEL_TEST_EVENT {"duration": 0.082346, "status": "passed", "test": "test_packaging.VersionSourceTest.test_version_option_prints_the_single_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option", "type": "test_start"}
passed test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104244, "status": "passed", "test": "test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging_types.TypeFileTest.test_sdist_contains_the_type_file_and_the_subpackage", "type": "test_start"}
running test_packaging_types.TypeFileTest.test_sdist_contains_the_type_file_and_the_subpackage
passed test_packaging_types.TypeFileTest.test_sdist_contains_the_type_file_and_the_subpackage (0.154s)
running test_packaging_types.TypeFileTest.test_wheel_contains_the_type_file_and_the_subpackage
FORGEL_TEST_EVENT {"duration": 0.153948, "status": "passed", "test": "test_packaging_types.TypeFileTest.test_sdist_contains_the_type_file_and_the_subpackage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging_types.TypeFileTest.test_wheel_contains_the_type_file_and_the_subpackage", "type": "test_start"}
passed test_packaging_types.TypeFileTest.test_wheel_contains_the_type_file_and_the_subpackage (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100818, "status": "passed", "test": "test_packaging_types.TypeFileTest.test_wheel_contains_the_type_file_and_the_subpackage", "type": "test_finish"}
running test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal", "type": "test_start"}
passed test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000227, "status": "passed", "test": "test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal", "type": "test_finish"}
running test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes", "type": "test_start"}
passed test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes", "type": "test_finish"}
running test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes", "type": "test_start"}
passed test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key (0.000s)
running test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes
passed test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes (0.000s)
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes", "type": "test_finish"}
running test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing", "type": "test_start"}
passed test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing (9.540s)
FORGEL_TEST_EVENT {"duration": 9.540167, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send
passed test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065848, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send
passed test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065361, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send", "type": "test_finish"}
running test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_start"}
passed test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052989, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes
passed test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063394, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries
passed test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054929, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing
passed test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053856, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing", "type": "test_finish"}
running test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing", "type": "test_start"}
passed test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052902, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content
passed test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06508, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing
passed test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053973, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange", "type": "test_start"}
running test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange
passed test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange (1.283s)
FORGEL_TEST_EVENT {"duration": 1.283443, "status": "passed", "test": "test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange", "type": "test_finish"}
running test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once", "type": "test_start"}
passed test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once (0.000s)
running test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks", "type": "test_start"}
passed test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block (0.000s)
running test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send
passed test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send (0.000s)
running test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks
passed test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks (0.000s)
running test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks", "type": "test_finish"}
passed test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block (0.000s)
running test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block", "type": "test_start"}
passed test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines (0.000s)
running test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block", "type": "test_finish"}
passed test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines", "type": "test_start"}
running test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_start"}
passed test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner (0.512s)
FORGEL_TEST_EVENT {"duration": 0.51206, "status": "passed", "test": "test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_start"}
running test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete
passed test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete (0.362s)
FORGEL_TEST_EVENT {"duration": 0.361916, "status": "passed", "test": "test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it", "type": "test_start"}
running test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it
passed test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it (0.359s)
FORGEL_TEST_EVENT {"duration": 0.358804, "status": "passed", "test": "test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it", "type": "test_finish"}
running test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_start"}
passed test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent (0.371s)
FORGEL_TEST_EVENT {"duration": 0.370874, "status": "passed", "test": "test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_finish"}
running test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_start"}
passed test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before (0.378s)
FORGEL_TEST_EVENT {"duration": 0.377614, "status": "passed", "test": "test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner (0.519s)
FORGEL_TEST_EVENT {"duration": 0.519398, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete (0.503s)
FORGEL_TEST_EVENT {"duration": 0.502722, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner (0.494s)
FORGEL_TEST_EVENT {"duration": 0.493901, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent (0.495s)
FORGEL_TEST_EVENT {"duration": 0.495389, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content (0.502s)
FORGEL_TEST_EVENT {"duration": 0.502204, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends (0.498s)
FORGEL_TEST_EVENT {"duration": 0.498497, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before (0.509s)
FORGEL_TEST_EVENT {"duration": 0.508753, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window (0.493s)
FORGEL_TEST_EVENT {"duration": 0.492592, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window", "type": "test_finish"}
running test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message", "type": "test_start"}
passed test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063027, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text", "type": "test_start"}
running test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text
passed test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053309, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once", "type": "test_start"}
running test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once
passed test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065523, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message", "type": "test_start"}
running test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message
passed test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063621, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message", "type": "test_finish"}
running test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send", "type": "test_start"}
passed test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060813, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send", "type": "test_finish"}
running test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing", "type": "test_start"}
passed test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053497, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing", "type": "test_finish"}
running test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing", "type": "test_start"}
passed test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000134, "status": "passed", "test": "test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing", "type": "test_finish"}
running test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back", "type": "test_finish"}
passed test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back (0.000s)
running test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.063336, "status": "passed", "test": "test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends", "type": "test_start"}
passed test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out (0.063s)
running test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends
passed test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063514, "status": "passed", "test": "test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends", "type": "test_finish"}
running test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_start"}
passed test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063727, "status": "passed", "test": "test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged", "type": "test_start"}
running test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged
passed test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053642, "status": "passed", "test": "test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work", "type": "test_start"}
running test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work
passed test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062823, "status": "passed", "test": "test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work", "type": "test_finish"}
running test_project.EngineFailureTest.test_an_engine_that_cannot_be_asked_leaves_the_project_undetermined
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.EngineFailureTest.test_an_engine_that_cannot_be_asked_leaves_the_project_undetermined", "type": "test_start"}
passed test_project.EngineFailureTest.test_an_engine_that_cannot_be_asked_leaves_the_project_undetermined (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057124, "status": "passed", "test": "test_project.EngineFailureTest.test_an_engine_that_cannot_be_asked_leaves_the_project_undetermined", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.EngineFailureTest.test_the_resolution_reports_the_engine_error", "type": "test_start"}
running test_project.EngineFailureTest.test_the_resolution_reports_the_engine_error
passed test_project.EngineFailureTest.test_the_resolution_reports_the_engine_error (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058291, "status": "passed", "test": "test_project.EngineFailureTest.test_the_resolution_reports_the_engine_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_naming_another_project_never_changes_the_mode", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_naming_another_project_never_changes_the_mode
passed test_project.MessageModeTest.test_a_message_naming_another_project_never_changes_the_mode (0.093s)
FORGEL_TEST_EVENT {"duration": 0.09286, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_naming_another_project_never_changes_the_mode", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_naming_its_project_as_an_object_is_written_under_it", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_naming_its_project_as_an_object_is_written_under_it
passed test_project.MessageModeTest.test_a_message_naming_its_project_as_an_object_is_written_under_it (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068453, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_naming_its_project_as_an_object_is_written_under_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_only_with_no_project", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_only_with_no_project
passed test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_only_with_no_project (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086047, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_only_with_no_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_naming_the_project_by_another_of_its_names_appears", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_naming_the_project_by_another_of_its_names_appears
passed test_project.MessageModeTest.test_a_message_naming_the_project_by_another_of_its_names_appears (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065135, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_naming_the_project_by_another_of_its_names_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_of_the_active_project_is_shown_without_a_project_name", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_of_the_active_project_is_shown_without_a_project_name
passed test_project.MessageModeTest.test_a_message_of_the_active_project_is_shown_without_a_project_name (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066881, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_of_the_active_project_is_shown_without_a_project_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_that_names_no_project_shows_with_no_project_set", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_that_names_no_project_shows_with_no_project_set
passed test_project.MessageModeTest.test_a_message_that_names_no_project_shows_with_no_project_set (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068342, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_that_names_no_project_shows_with_no_project_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_clearing_the_project_shows_every_message_under_its_project", "type": "test_start"}
running test_project.MessageModeTest.test_clearing_the_project_shows_every_message_under_its_project
passed test_project.MessageModeTest.test_clearing_the_project_shows_every_message_under_its_project (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064408, "status": "passed", "test": "test_project.MessageModeTest.test_clearing_the_project_shows_every_message_under_its_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_clearing_the_project_shows_the_previously_hidden_messages", "type": "test_start"}
running test_project.MessageModeTest.test_clearing_the_project_shows_the_previously_hidden_messages
passed test_project.MessageModeTest.test_clearing_the_project_shows_the_previously_hidden_messages (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079814, "status": "passed", "test": "test_project.MessageModeTest.test_clearing_the_project_shows_the_previously_hidden_messages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_every_message_is_shown_under_the_project_that_reported_it", "type": "test_start"}
running test_project.MessageModeTest.test_every_message_is_shown_under_the_project_that_reported_it
passed test_project.MessageModeTest.test_every_message_is_shown_under_the_project_that_reported_it (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065782, "status": "passed", "test": "test_project.MessageModeTest.test_every_message_is_shown_under_the_project_that_reported_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_every_projects_messages_appear_with_no_project_active", "type": "test_start"}
running test_project.MessageModeTest.test_every_projects_messages_appear_with_no_project_active
passed test_project.MessageModeTest.test_every_projects_messages_appear_with_no_project_active (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068759, "status": "passed", "test": "test_project.MessageModeTest.test_every_projects_messages_appear_with_no_project_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_only_the_active_projects_messages_appear", "type": "test_start"}
running test_project.MessageModeTest.test_only_the_active_projects_messages_appear
passed test_project.MessageModeTest.test_only_the_active_projects_messages_appear (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064121, "status": "passed", "test": "test_project.MessageModeTest.test_only_the_active_projects_messages_appear", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageSurfaceTest.test_a_message_of_each_project_keeps_its_own_row_and_its_own_name", "type": "test_start"}
running test_project.MessageSurfaceTest.test_a_message_of_each_project_keeps_its_own_row_and_its_own_name
passed test_project.MessageSurfaceTest.test_a_message_of_each_project_keeps_its_own_row_and_its_own_name (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000169, "status": "passed", "test": "test_project.MessageSurfaceTest.test_a_message_of_each_project_keeps_its_own_row_and_its_own_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageSurfaceTest.test_a_message_of_no_project_joins_no_name", "type": "test_start"}
running test_project.MessageSurfaceTest.test_a_message_of_no_project_joins_no_name
passed test_project.MessageSurfaceTest.test_a_message_of_no_project_joins_no_name (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000114, "status": "passed", "test": "test_project.MessageSurfaceTest.test_a_message_of_no_project_joins_no_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageSurfaceTest.test_an_answer_arriving_in_pieces_carries_one_project_name", "type": "test_start"}
running test_project.MessageSurfaceTest.test_an_answer_arriving_in_pieces_carries_one_project_name
passed test_project.MessageSurfaceTest.test_an_answer_arriving_in_pieces_carries_one_project_name (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "test_project.MessageSurfaceTest.test_an_answer_arriving_in_pieces_carries_one_project_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageSurfaceTest.test_the_terminal_draws_each_message_under_its_project", "type": "test_start"}
running test_project.MessageSurfaceTest.test_the_terminal_draws_each_message_under_its_project
passed test_project.MessageSurfaceTest.test_the_terminal_draws_each_message_under_its_project (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000341, "status": "passed", "test": "test_project.MessageSurfaceTest.test_the_terminal_draws_each_message_under_its_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_folder_of_an_attached_repository_names_its_project", "type": "test_start"}
running test_project.ResolutionTest.test_a_folder_of_an_attached_repository_names_its_project
passed test_project.ResolutionTest.test_a_folder_of_an_attached_repository_names_its_project (0.058s)
running test_project.ResolutionTest.test_a_folder_that_cannot_be_consulted_leaves_the_project_undetermined
FORGEL_TEST_EVENT {"duration": 0.058377, "status": "passed", "test": "test_project.ResolutionTest.test_a_folder_of_an_attached_repository_names_its_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_folder_that_cannot_be_consulted_leaves_the_project_undetermined", "type": "test_start"}
passed test_project.ResolutionTest.test_a_folder_that_cannot_be_consulted_leaves_the_project_undetermined (0.057s)
running test_project.ResolutionTest.test_a_folder_that_cannot_be_read_is_reported
FORGEL_TEST_EVENT {"duration": 0.057336, "status": "passed", "test": "test_project.ResolutionTest.test_a_folder_that_cannot_be_consulted_leaves_the_project_undetermined", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_folder_that_cannot_be_read_is_reported", "type": "test_start"}
passed test_project.ResolutionTest.test_a_folder_that_cannot_be_read_is_reported (0.056s)
running test_project.ResolutionTest.test_a_project_object_keeps_every_name_it_gives
FORGEL_TEST_EVENT {"duration": 0.05641, "status": "passed", "test": "test_project.ResolutionTest.test_a_folder_that_cannot_be_read_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_project_object_keeps_every_name_it_gives", "type": "test_start"}
passed test_project.ResolutionTest.test_a_project_object_keeps_every_name_it_gives (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056012, "status": "passed", "test": "test_project.ResolutionTest.test_a_project_object_keeps_every_name_it_gives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_does_not_decide_the_place", "type": "test_start"}
running test_project.ResolutionTest.test_a_project_selected_earlier_does_not_decide_the_place
passed test_project.ResolutionTest.test_a_project_selected_earlier_does_not_decide_the_place (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057479, "status": "passed", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_does_not_decide_the_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_does_not_fill_an_empty_folder", "type": "test_start"}
running test_project.ResolutionTest.test_a_project_selected_earlier_does_not_fill_an_empty_folder
passed test_project.ResolutionTest.test_a_project_selected_earlier_does_not_fill_an_empty_folder (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058294, "status": "passed", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_does_not_fill_an_empty_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_never_decides_an_attached_folder", "type": "test_start"}
running test_project.ResolutionTest.test_a_project_selected_earlier_never_decides_an_attached_folder
passed test_project.ResolutionTest.test_a_project_selected_earlier_never_decides_an_attached_folder (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058648, "status": "passed", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_never_decides_an_attached_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_source_that_cannot_be_asked_is_reported_as_undetermined", "type": "test_start"}
running test_project.ResolutionTest.test_a_source_that_cannot_be_asked_is_reported_as_undetermined
passed test_project.ResolutionTest.test_a_source_that_cannot_be_asked_is_reported_as_undetermined (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058528, "status": "passed", "test": "test_project.ResolutionTest.test_a_source_that_cannot_be_asked_is_reported_as_undetermined", "type": "test_finish"}
running test_project.ResolutionTest.test_an_attached_repository_resolves_although_the_client_never_ran_there
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_an_attached_repository_resolves_although_the_client_never_ran_there", "type": "test_start"}
passed test_project.ResolutionTest.test_an_attached_repository_resolves_although_the_client_never_ran_there (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057186, "status": "passed", "test": "test_project.ResolutionTest.test_an_attached_repository_resolves_although_the_client_never_ran_there", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_an_enclosing_folder_attaches_the_project_it_carries", "type": "test_start"}
running test_project.ResolutionTest.test_an_enclosing_folder_attaches_the_project_it_carries
passed test_project.ResolutionTest.test_an_enclosing_folder_attaches_the_project_it_carries (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055379, "status": "passed", "test": "test_project.ResolutionTest.test_an_enclosing_folder_attaches_the_project_it_carries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_no_project_is_the_outcome_when_no_attached_repository_contains_it", "type": "test_start"}
running test_project.ResolutionTest.test_no_project_is_the_outcome_when_no_attached_repository_contains_it
passed test_project.ResolutionTest.test_no_project_is_the_outcome_when_no_attached_repository_contains_it (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056245, "status": "passed", "test": "test_project.ResolutionTest.test_no_project_is_the_outcome_when_no_attached_repository_contains_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_only_the_folder_is_asked_about", "type": "test_start"}
running test_project.ResolutionTest.test_only_the_folder_is_asked_about
passed test_project.ResolutionTest.test_only_the_folder_is_asked_about (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055926, "status": "passed", "test": "test_project.ResolutionTest.test_only_the_folder_is_asked_about", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_the_answer_names_the_project_as_a_key_or_as_an_object", "type": "test_start"}
running test_project.ResolutionTest.test_the_answer_names_the_project_as_a_key_or_as_an_object
passed test_project.ResolutionTest.test_the_answer_names_the_project_as_a_key_or_as_an_object (0.055s)
FORGEL_TEST_EVENT {"duration": 0.05512, "status": "passed", "test": "test_project.ResolutionTest.test_the_answer_names_the_project_as_a_key_or_as_an_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_the_closest_attached_folder_decides", "type": "test_start"}
running test_project.ResolutionTest.test_the_closest_attached_folder_decides
passed test_project.ResolutionTest.test_the_closest_attached_folder_decides (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059212, "status": "passed", "test": "test_project.ResolutionTest.test_the_closest_attached_folder_decides", "type": "test_finish"}
running test_project.ResolutionTest.test_the_engine_project_is_never_asked_about
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_the_engine_project_is_never_asked_about", "type": "test_start"}
passed test_project.ResolutionTest.test_the_engine_project_is_never_asked_about (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057016, "status": "passed", "test": "test_project.ResolutionTest.test_the_engine_project_is_never_asked_about", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_the_engine_project_never_becomes_the_sessions_project", "type": "test_start"}
running test_project.ResolutionTest.test_the_engine_project_never_becomes_the_sessions_project
passed test_project.ResolutionTest.test_the_engine_project_never_becomes_the_sessions_project (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058232, "status": "passed", "test": "test_project.ResolutionTest.test_the_engine_project_never_becomes_the_sessions_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_the_folder_decides_although_the_engine_works_on_another_project", "type": "test_start"}
running test_project.ResolutionTest.test_the_folder_decides_although_the_engine_works_on_another_project
passed test_project.ResolutionTest.test_the_folder_decides_although_the_engine_works_on_another_project (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057482, "status": "passed", "test": "test_project.ResolutionTest.test_the_folder_decides_although_the_engine_works_on_another_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_cleared_project_is_not_restored_by_the_folder", "type": "test_start"}
running test_project.ScreenTest.test_a_cleared_project_is_not_restored_by_the_folder
passed test_project.ScreenTest.test_a_cleared_project_is_not_restored_by_the_folder (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063563, "status": "passed", "test": "test_project.ScreenTest.test_a_cleared_project_is_not_restored_by_the_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_folder_below_an_attached_place_belongs_to_that_place", "type": "test_start"}
running test_project.ScreenTest.test_a_folder_below_an_attached_place_belongs_to_that_place
passed test_project.ScreenTest.test_a_folder_below_an_attached_place_belongs_to_that_place (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060284, "status": "passed", "test": "test_project.ScreenTest.test_a_folder_below_an_attached_place_belongs_to_that_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_folder_project_is_active_on_the_first_screen", "type": "test_start"}
running test_project.ScreenTest.test_a_folder_project_is_active_on_the_first_screen
passed test_project.ScreenTest.test_a_folder_project_is_active_on_the_first_screen (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061708, "status": "passed", "test": "test_project.ScreenTest.test_a_folder_project_is_active_on_the_first_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_folder_project_scopes_every_read_of_the_session", "type": "test_start"}
running test_project.ScreenTest.test_a_folder_project_scopes_every_read_of_the_session
passed test_project.ScreenTest.test_a_folder_project_scopes_every_read_of_the_session (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065128, "status": "passed", "test": "test_project.ScreenTest.test_a_folder_project_scopes_every_read_of_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_folder_that_cannot_be_consulted_is_undetermined", "type": "test_start"}
running test_project.ScreenTest.test_a_folder_that_cannot_be_consulted_is_undetermined
passed test_project.ScreenTest.test_a_folder_that_cannot_be_consulted_is_undetermined (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063565, "status": "passed", "test": "test_project.ScreenTest.test_a_folder_that_cannot_be_consulted_is_undetermined", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_folder_that_cannot_be_read_is_undetermined", "type": "test_start"}
running test_project.ScreenTest.test_a_folder_that_cannot_be_read_is_undetermined
passed test_project.ScreenTest.test_a_folder_that_cannot_be_read_is_undetermined (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063301, "status": "passed", "test": "test_project.ScreenTest.test_a_folder_that_cannot_be_read_is_undetermined", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_later_engine_project_never_becomes_the_sessions_project", "type": "test_start"}
running test_project.ScreenTest.test_a_later_engine_project_never_becomes_the_sessions_project
passed test_project.ScreenTest.test_a_later_engine_project_never_becomes_the_sessions_project (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067723, "status": "passed", "test": "test_project.ScreenTest.test_a_later_engine_project_never_becomes_the_sessions_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_does_not_fill_an_empty_start", "type": "test_start"}
running test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_does_not_fill_an_empty_start
passed test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_does_not_fill_an_empty_start (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060858, "status": "passed", "test": "test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_does_not_fill_an_empty_start", "type": "test_finish"}
running test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_is_not_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_is_not_shown", "type": "test_start"}
passed test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_is_not_shown (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061498, "status": "passed", "test": "test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_is_not_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_selection_for_the_place_does_not_decide_the_screen", "type": "test_start"}
running test_project.ScreenTest.test_a_selection_for_the_place_does_not_decide_the_screen
passed test_project.ScreenTest.test_a_selection_for_the_place_does_not_decide_the_screen (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061369, "status": "passed", "test": "test_project.ScreenTest.test_a_selection_for_the_place_does_not_decide_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_selection_of_another_place_does_not_decide_this_folder", "type": "test_start"}
running test_project.ScreenTest.test_a_selection_of_another_place_does_not_decide_this_folder
passed test_project.ScreenTest.test_a_selection_of_another_place_does_not_decide_this_folder (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062871, "status": "passed", "test": "test_project.ScreenTest.test_a_selection_of_another_place_does_not_decide_this_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_source_that_cannot_be_asked_is_stated_on_the_screen", "type": "test_start"}
running test_project.ScreenTest.test_a_source_that_cannot_be_asked_is_stated_on_the_screen
passed test_project.ScreenTest.test_a_source_that_cannot_be_asked_is_stated_on_the_screen (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059928, "status": "passed", "test": "test_project.ScreenTest.test_a_source_that_cannot_be_asked_is_stated_on_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_switch_does_not_decide_a_later_session_in_the_same_place", "type": "test_start"}
running test_project.ScreenTest.test_a_switch_does_not_decide_a_later_session_in_the_same_place
passed test_project.ScreenTest.test_a_switch_does_not_decide_a_later_session_in_the_same_place (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065357, "status": "passed", "test": "test_project.ScreenTest.test_a_switch_does_not_decide_a_later_session_in_the_same_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_switch_during_the_session_replaces_the_resolved_project", "type": "test_start"}
running test_project.ScreenTest.test_a_switch_during_the_session_replaces_the_resolved_project
passed test_project.ScreenTest.test_a_switch_during_the_session_replaces_the_resolved_project (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061354, "status": "passed", "test": "test_project.ScreenTest.test_a_switch_during_the_session_replaces_the_resolved_project", "type": "test_finish"}
running test_project.ScreenTest.test_a_switch_is_not_overwritten_by_a_later_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_switch_is_not_overwritten_by_a_later_source", "type": "test_start"}
passed test_project.ScreenTest.test_a_switch_is_not_overwritten_by_a_later_source (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060493, "status": "passed", "test": "test_project.ScreenTest.test_a_switch_is_not_overwritten_by_a_later_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_switch_records_no_working_place", "type": "test_start"}
running test_project.ScreenTest.test_a_switch_records_no_working_place
passed test_project.ScreenTest.test_a_switch_records_no_working_place (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059404, "status": "passed", "test": "test_project.ScreenTest.test_a_switch_records_no_working_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_an_engine_project_is_never_shown_as_active", "type": "test_start"}
running test_project.ScreenTest.test_an_engine_project_is_never_shown_as_active
passed test_project.ScreenTest.test_an_engine_project_is_never_shown_as_active (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061233, "status": "passed", "test": "test_project.ScreenTest.test_an_engine_project_is_never_shown_as_active", "type": "test_finish"}
running test_project.ScreenTest.test_an_installation_operation_names_no_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_an_installation_operation_names_no_project", "type": "test_start"}
passed test_project.ScreenTest.test_an_installation_operation_names_no_project (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067335, "status": "passed", "test": "test_project.ScreenTest.test_an_installation_operation_names_no_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_clearing_the_project_returns_the_session_to_no_project", "type": "test_start"}
running test_project.ScreenTest.test_clearing_the_project_returns_the_session_to_no_project
passed test_project.ScreenTest.test_clearing_the_project_returns_the_session_to_no_project (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076229, "status": "passed", "test": "test_project.ScreenTest.test_clearing_the_project_returns_the_session_to_no_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_every_project_request_of_the_session_names_the_active_project", "type": "test_start"}
running test_project.ScreenTest.test_every_project_request_of_the_session_names_the_active_project
passed test_project.ScreenTest.test_every_project_request_of_the_session_names_the_active_project (0.079s)
FORGEL_TEST_EVENT {"duration": 0.078852, "status": "passed", "test": "test_project.ScreenTest.test_every_project_request_of_the_session_names_the_active_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_no_project_is_stated_plainly_with_no_task_of_any_project", "type": "test_start"}
running test_project.ScreenTest.test_no_project_is_stated_plainly_with_no_task_of_any_project
passed test_project.ScreenTest.test_no_project_is_stated_plainly_with_no_task_of_any_project (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060889, "status": "passed", "test": "test_project.ScreenTest.test_no_project_is_stated_plainly_with_no_task_of_any_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_the_owner_can_set_a_project_without_a_folder", "type": "test_start"}
running test_project.ScreenTest.test_the_owner_can_set_a_project_without_a_folder
passed test_project.ScreenTest.test_the_owner_can_set_a_project_without_a_folder (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059362, "status": "passed", "test": "test_project.ScreenTest.test_the_owner_can_set_a_project_without_a_folder", "type": "test_finish"}
running test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002636, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_start"}
running test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order
passed test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001112, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_start"}
running test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports
passed test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000986, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_start"}
running test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing
passed test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001143, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_start"}
running test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke
passed test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000778, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_finish"}
running test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001148, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_start"}
running test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once
passed test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002338, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_finish"}
running test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001708, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_finish"}
running test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00116, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_finish"}
running test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000944, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_finish"}
running test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.001321, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read (0.001s)
running test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard
passed test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard (2.087s)
FORGEL_TEST_EVENT {"duration": 2.086615, "status": "passed", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_finish"}
running test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_start"}
passed test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole (4.095s)
FORGEL_TEST_EVENT {"duration": 4.095227, "status": "passed", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_start"}
running test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input
passed test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103152, "status": "passed", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_start"}
running test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow
FORGEL_TEST_EVENT {"duration": 8.094582, "status": "passed", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_finish"}
passed test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow (8.095s)
running test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing", "type": "test_start"}
passed test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing (0.432s)
FORGEL_TEST_EVENT {"duration": 0.432156, "status": "passed", "test": "test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing", "type": "test_finish"}
running test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given", "type": "test_start"}
passed test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given (0.090s)
FORGEL_TEST_EVENT {"duration": 0.090068, "status": "passed", "test": "test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown", "type": "test_start"}
running test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown
passed test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown (0.149s)
FORGEL_TEST_EVENT {"duration": 0.149184, "status": "passed", "test": "test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown", "type": "test_finish"}
running test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently", "type": "test_start"}
passed test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089091, "status": "passed", "test": "test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen", "type": "test_start"}
running test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen
FORGEL_TEST_EVENT {"duration": 0.085926, "status": "passed", "test": "test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for", "type": "test_start"}
passed test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen (0.086s)
running test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for
passed test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103578, "status": "passed", "test": "test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues", "type": "test_start"}
running test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues
passed test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues (0.091s)
FORGEL_TEST_EVENT {"duration": 0.091281, "status": "passed", "test": "test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart", "type": "test_start"}
running test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart
passed test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105928, "status": "passed", "test": "test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away", "type": "test_start"}
running test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away
passed test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087653, "status": "passed", "test": "test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits", "type": "test_start"}
running test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits
passed test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits (0.088s)
FORGEL_TEST_EVENT {"duration": 0.088177, "status": "passed", "test": "test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits", "type": "test_finish"}
running test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so", "type": "test_start"}
passed test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden", "type": "test_start"}
running test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden
passed test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000167, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show", "type": "test_start"}
running test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show
passed test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show (0.001s)
running test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour
FORGEL_TEST_EVENT {"duration": 0.000565, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour", "type": "test_start"}
passed test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour (0.000s)
running test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff
FORGEL_TEST_EVENT {"duration": 0.000137, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff", "type": "test_start"}
passed test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it", "type": "test_start"}
running test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it
passed test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it (0.000s)
running test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language
FORGEL_TEST_EVENT {"duration": 0.000185, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language", "type": "test_start"}
passed test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000142, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language", "type": "test_finish"}
running test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing", "type": "test_start"}
passed test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing (0.000s)
running test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own", "type": "test_finish"}
passed test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own (0.000s)
running test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event
passed test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_an_action_is_still_an_action", "type": "test_start"}
running test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines
passed test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines (0.000s)
running test_proposal.ProposalEventTest.test_an_action_is_still_an_action
passed test_proposal.ProposalEventTest.test_an_action_is_still_an_action (0.000s)
running test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "test_proposal.ProposalEventTest.test_an_action_is_still_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in", "type": "test_start"}
passed test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in (0.000s)
running test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide", "type": "test_start"}
passed test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide (0.444s)
FORGEL_TEST_EVENT {"duration": 0.443759, "status": "passed", "test": "test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance", "type": "test_start"}
running test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance
passed test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054389, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing", "type": "test_start"}
running test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing
passed test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing (0.062s)
FORGEL_TEST_EVENT {"duration": 0.06247, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted", "type": "test_start"}
running test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted
passed test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted (0.109s)
FORGEL_TEST_EVENT {"duration": 0.109397, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided", "type": "test_start"}
running test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided
passed test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062444, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session", "type": "test_start"}
running test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session
passed test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session (0.105s)
FORGEL_TEST_EVENT {"duration": 0.1049, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing", "type": "test_start"}
running test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing
passed test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086595, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing", "type": "test_finish"}
running test_questions.AnswerDeliveryRuleTest.test_an_answer_is_written_while_the_requests_input_is_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_is_written_while_the_requests_input_is_open", "type": "test_start"}
passed test_questions.AnswerDeliveryRuleTest.test_an_answer_is_written_while_the_requests_input_is_open (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000147, "status": "passed", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_is_written_while_the_requests_input_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_closed_input_is_not_delivered", "type": "test_start"}
running test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_closed_input_is_not_delivered
passed test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_closed_input_is_not_delivered (0.000s)
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_closed_input_is_not_delivered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_request_with_no_input_is_not_delivered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_request_with_no_input_is_not_delivered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.EndingDuringQuestionTest.test_ending_the_session_sends_no_answer", "type": "test_start"}
running test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_request_with_no_input_is_not_delivered
passed test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_request_with_no_input_is_not_delivered (0.000s)
running test_questions.EndingDuringQuestionTest.test_ending_the_session_sends_no_answer
passed test_questions.EndingDuringQuestionTest.test_ending_the_session_sends_no_answer (0.399s)
FORGEL_TEST_EVENT {"duration": 0.399359, "status": "passed", "test": "test_questions.EndingDuringQuestionTest.test_ending_the_session_sends_no_answer", "type": "test_finish"}
running test_questions.KeptQuestionTest.test_an_engine_that_refuses_the_answer_leaves_the_question_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.KeptQuestionTest.test_an_engine_that_refuses_the_answer_leaves_the_question_waiting", "type": "test_start"}
passed test_questions.KeptQuestionTest.test_an_engine_that_refuses_the_answer_leaves_the_question_waiting (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059708, "status": "passed", "test": "test_questions.KeptQuestionTest.test_an_engine_that_refuses_the_answer_leaves_the_question_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.KeptQuestionTest.test_an_object_that_is_no_question_is_not_shown_or_asked", "type": "test_start"}
running test_questions.KeptQuestionTest.test_an_object_that_is_no_question_is_not_shown_or_asked
passed test_questions.KeptQuestionTest.test_an_object_that_is_no_question_is_not_shown_or_asked (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057755, "status": "passed", "test": "test_questions.KeptQuestionTest.test_an_object_that_is_no_question_is_not_shown_or_asked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.KeptQuestionTest.test_the_answer_to_a_kept_question_is_recorded_against_it", "type": "test_start"}
running test_questions.KeptQuestionTest.test_the_answer_to_a_kept_question_is_recorded_against_it
passed test_questions.KeptQuestionTest.test_the_answer_to_a_kept_question_is_recorded_against_it (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059441, "status": "passed", "test": "test_questions.KeptQuestionTest.test_the_answer_to_a_kept_question_is_recorded_against_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.KeptQuestionTest.test_the_question_the_engine_keeps_is_shown_at_rest", "type": "test_start"}
running test_questions.KeptQuestionTest.test_the_question_the_engine_keeps_is_shown_at_rest
passed test_questions.KeptQuestionTest.test_the_question_the_engine_keeps_is_shown_at_rest (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059017, "status": "passed", "test": "test_questions.KeptQuestionTest.test_the_question_the_engine_keeps_is_shown_at_rest", "type": "test_finish"}
running test_questions.MultipleAnswerTest.test_an_option_unchecked_before_confirming_is_not_delivered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.MultipleAnswerTest.test_an_option_unchecked_before_confirming_is_not_delivered", "type": "test_start"}
passed test_questions.MultipleAnswerTest.test_an_option_unchecked_before_confirming_is_not_delivered (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084522, "status": "passed", "test": "test_questions.MultipleAnswerTest.test_an_option_unchecked_before_confirming_is_not_delivered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.MultipleAnswerTest.test_confirming_nothing_sends_nothing_and_says_what_is_missing", "type": "test_start"}
running test_questions.MultipleAnswerTest.test_confirming_nothing_sends_nothing_and_says_what_is_missing
passed test_questions.MultipleAnswerTest.test_confirming_nothing_sends_nothing_and_says_what_is_missing (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089429, "status": "passed", "test": "test_questions.MultipleAnswerTest.test_confirming_nothing_sends_nothing_and_says_what_is_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.MultipleAnswerTest.test_the_checked_options_travel_with_the_typed_answer", "type": "test_start"}
running test_questions.MultipleAnswerTest.test_the_checked_options_travel_with_the_typed_answer
passed test_questions.MultipleAnswerTest.test_the_checked_options_travel_with_the_typed_answer (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079694, "status": "passed", "test": "test_questions.MultipleAnswerTest.test_the_checked_options_travel_with_the_typed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.MultipleAnswerTest.test_typed_text_with_no_option_ticked_is_the_whole_answer", "type": "test_start"}
running test_questions.MultipleAnswerTest.test_typed_text_with_no_option_ticked_is_the_whole_answer
passed test_questions.MultipleAnswerTest.test_typed_text_with_no_option_ticked_is_the_whole_answer (0.085s)
FORGEL_TEST_EVENT {"duration": 0.085471, "status": "passed", "test": "test_questions.MultipleAnswerTest.test_typed_text_with_no_option_ticked_is_the_whole_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_a_multi_select_question_keeps_its_free_text_beside_the_checkboxes", "type": "test_start"}
running test_questions.QuestionDrawingTest.test_a_multi_select_question_keeps_its_free_text_beside_the_checkboxes
passed test_questions.QuestionDrawingTest.test_a_multi_select_question_keeps_its_free_text_beside_the_checkboxes (0.000s)
running test_questions.QuestionDrawingTest.test_a_multi_select_question_shows_a_checkbox_per_option
FORGEL_TEST_EVENT {"duration": 0.000273, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_a_multi_select_question_keeps_its_free_text_beside_the_checkboxes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_a_multi_select_question_shows_a_checkbox_per_option", "type": "test_start"}
passed test_questions.QuestionDrawingTest.test_a_multi_select_question_shows_a_checkbox_per_option (0.000s)
running test_questions.QuestionDrawingTest.test_a_single_question_always_offers_a_free_text_form
FORGEL_TEST_EVENT {"duration": 0.00021, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_a_multi_select_question_shows_a_checkbox_per_option", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_a_single_question_always_offers_a_free_text_form", "type": "test_start"}
passed test_questions.QuestionDrawingTest.test_a_single_question_always_offers_a_free_text_form (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00019, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_a_single_question_always_offers_a_free_text_form", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_a_single_question_shows_its_text_every_label_and_description", "type": "test_start"}
running test_questions.QuestionDrawingTest.test_a_single_question_shows_its_text_every_label_and_description
passed test_questions.QuestionDrawingTest.test_a_single_question_shows_its_text_every_label_and_description (0.000s)
running test_questions.QuestionDrawingTest.test_no_pending_question_draws_no_surface
FORGEL_TEST_EVENT {"duration": 0.000191, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_a_single_question_shows_its_text_every_label_and_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_no_pending_question_draws_no_surface", "type": "test_start"}
passed test_questions.QuestionDrawingTest.test_no_pending_question_draws_no_surface (0.000s)
running test_questions.QuestionDrawingTest.test_several_questions_are_one_list_with_the_current_one_marked
FORGEL_TEST_EVENT {"duration": 0.000192, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_no_pending_question_draws_no_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_several_questions_are_one_list_with_the_current_one_marked", "type": "test_start"}
passed test_questions.QuestionDrawingTest.test_several_questions_are_one_list_with_the_current_one_marked (0.000s)
running test_questions.QuestionDrawingTest.test_the_count_names_the_question_being_answered
FORGEL_TEST_EVENT {"duration": 0.0003, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_several_questions_are_one_list_with_the_current_one_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_the_count_names_the_question_being_answered", "type": "test_start"}
passed test_questions.QuestionDrawingTest.test_the_count_names_the_question_being_answered (0.000s)
running test_questions.QuestionDrawingTest.test_the_option_the_owner_picked_is_marked
FORGEL_TEST_EVENT {"duration": 0.000229, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_the_count_names_the_question_being_answered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_the_option_the_owner_picked_is_marked", "type": "test_start"}
passed test_questions.QuestionDrawingTest.test_the_option_the_owner_picked_is_marked (0.000s)
running test_questions.QuestionDrawingTest.test_the_surface_speaks_the_owner_language
FORGEL_TEST_EVENT {"duration": 0.000178, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_the_option_the_owner_picked_is_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_the_surface_speaks_the_owner_language", "type": "test_start"}
passed test_questions.QuestionDrawingTest.test_the_surface_speaks_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0002, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_the_surface_speaks_the_owner_language", "type": "test_finish"}
running test_questions.QuestionEventTest.test_a_question_answers_are_reported_as_pending_answered_or_withdrawn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_a_question_answers_are_reported_as_pending_answered_or_withdrawn", "type": "test_start"}
passed test_questions.QuestionEventTest.test_a_question_answers_are_reported_as_pending_answered_or_withdrawn (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "test_questions.QuestionEventTest.test_a_question_answers_are_reported_as_pending_answered_or_withdrawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_a_question_may_carry_its_own_report_as_one_object", "type": "test_start"}
running test_questions.QuestionEventTest.test_a_question_may_carry_its_own_report_as_one_object
passed test_questions.QuestionEventTest.test_a_question_may_carry_its_own_report_as_one_object (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_a_question_may_carry_its_own_report_as_one_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_a_question_naming_nothing_is_no_event", "type": "test_start"}
running test_questions.QuestionEventTest.test_a_question_naming_nothing_is_no_event
passed test_questions.QuestionEventTest.test_a_question_naming_nothing_is_no_event (0.000s)
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_a_question_naming_nothing_is_no_event", "type": "test_finish"}
running test_questions.QuestionEventTest.test_a_question_that_accepts_several_answers_says_so
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_a_question_that_accepts_several_answers_says_so", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_a_question_that_accepts_several_answers_says_so", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_a_single_answer_question_is_an_event_of_its_own", "type": "test_start"}
passed test_questions.QuestionEventTest.test_a_question_that_accepts_several_answers_says_so (0.000s)
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_a_single_answer_question_is_an_event_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_an_action_and_a_text_are_still_what_they_were", "type": "test_start"}
running test_questions.QuestionEventTest.test_a_single_answer_question_is_an_event_of_its_own
passed test_questions.QuestionEventTest.test_a_single_answer_question_is_an_event_of_its_own (0.000s)
running test_questions.QuestionEventTest.test_an_action_and_a_text_are_still_what_they_were
passed test_questions.QuestionEventTest.test_an_action_and_a_text_are_still_what_they_were (0.000s)
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_an_action_and_a_text_are_still_what_they_were", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_each_option_carries_its_answer_its_label_and_its_description", "type": "test_start"}
running test_questions.QuestionEventTest.test_each_option_carries_its_answer_its_label_and_its_description
passed test_questions.QuestionEventTest.test_each_option_carries_its_answer_its_label_and_its_description (0.000s)
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_each_option_carries_its_answer_its_label_and_its_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_questions_asked_together_are_one_event_with_each_of_them", "type": "test_start"}
running test_questions.QuestionEventTest.test_questions_asked_together_are_one_event_with_each_of_them
passed test_questions.QuestionEventTest.test_questions_asked_together_are_one_event_with_each_of_them (0.000s)
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_questions_asked_together_are_one_event_with_each_of_them", "type": "test_finish"}
running test_questions.QuestionOutlivingItsRequestTest.test_a_question_left_by_a_finished_request_keeps_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionOutlivingItsRequestTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_start"}
passed test_questions.QuestionOutlivingItsRequestTest.test_a_question_left_by_a_finished_request_keeps_waiting (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088666, "status": "passed", "test": "test_questions.QuestionOutlivingItsRequestTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionOutlivingItsRequestTest.test_an_answer_after_the_request_ended_reaches_no_other_question", "type": "test_start"}
running test_questions.QuestionOutlivingItsRequestTest.test_an_answer_after_the_request_ended_reaches_no_other_question
passed test_questions.QuestionOutlivingItsRequestTest.test_an_answer_after_the_request_ended_reaches_no_other_question (0.099s)
FORGEL_TEST_EVENT {"duration": 0.09948, "status": "passed", "test": "test_questions.QuestionOutlivingItsRequestTest.test_an_answer_after_the_request_ended_reaches_no_other_question", "type": "test_finish"}
running test_questions.QuestionScopeTest.test_a_failing_request_leaves_the_question_unanswered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_a_failing_request_leaves_the_question_unanswered", "type": "test_start"}
passed test_questions.QuestionScopeTest.test_a_failing_request_leaves_the_question_unanswered (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060757, "status": "passed", "test": "test_questions.QuestionScopeTest.test_a_failing_request_leaves_the_question_unanswered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_a_later_request_asking_the_same_question_is_answered_again", "type": "test_start"}
running test_questions.QuestionScopeTest.test_a_later_request_asking_the_same_question_is_answered_again
passed test_questions.QuestionScopeTest.test_a_later_request_asking_the_same_question_is_answered_again (0.134s)
FORGEL_TEST_EVENT {"duration": 0.133983, "status": "passed", "test": "test_questions.QuestionScopeTest.test_a_later_request_asking_the_same_question_is_answered_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_a_question_the_engine_withdraws_stops_being_displayed", "type": "test_start"}
running test_questions.QuestionScopeTest.test_a_question_the_engine_withdraws_stops_being_displayed
passed test_questions.QuestionScopeTest.test_a_question_the_engine_withdraws_stops_being_displayed (0.572s)
FORGEL_TEST_EVENT {"duration": 0.571686, "status": "passed", "test": "test_questions.QuestionScopeTest.test_a_question_the_engine_withdraws_stops_being_displayed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_a_request_without_a_question_leaves_the_input_as_it_was", "type": "test_start"}
running test_questions.QuestionScopeTest.test_a_request_without_a_question_leaves_the_input_as_it_was
passed test_questions.QuestionScopeTest.test_a_request_without_a_question_leaves_the_input_as_it_was (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060657, "status": "passed", "test": "test_questions.QuestionScopeTest.test_a_request_without_a_question_leaves_the_input_as_it_was", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_leaving_the_question_sends_no_answer", "type": "test_start"}
running test_questions.QuestionScopeTest.test_leaving_the_question_sends_no_answer
passed test_questions.QuestionScopeTest.test_leaving_the_question_sends_no_answer (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084974, "status": "passed", "test": "test_questions.QuestionScopeTest.test_leaving_the_question_sends_no_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_the_keyboard_acts_inside_the_question_and_the_composed_text_stays", "type": "test_start"}
running test_questions.QuestionScopeTest.test_the_keyboard_acts_inside_the_question_and_the_composed_text_stays
passed test_questions.QuestionScopeTest.test_the_keyboard_acts_inside_the_question_and_the_composed_text_stays (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056238, "status": "passed", "test": "test_questions.QuestionScopeTest.test_the_keyboard_acts_inside_the_question_and_the_composed_text_stays", "type": "test_finish"}
running test_questions.SeveralQuestionsTest.test_each_answer_is_delivered_once_to_the_question_that_asked_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SeveralQuestionsTest.test_each_answer_is_delivered_once_to_the_question_that_asked_it", "type": "test_start"}
passed test_questions.SeveralQuestionsTest.test_each_answer_is_delivered_once_to_the_question_that_asked_it (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090694, "status": "passed", "test": "test_questions.SeveralQuestionsTest.test_each_answer_is_delivered_once_to_the_question_that_asked_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SeveralQuestionsTest.test_the_count_follows_the_answer_being_given", "type": "test_start"}
running test_questions.SeveralQuestionsTest.test_the_count_follows_the_answer_being_given
passed test_questions.SeveralQuestionsTest.test_the_count_follows_the_answer_being_given (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086886, "status": "passed", "test": "test_questions.SeveralQuestionsTest.test_the_count_follows_the_answer_being_given", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SeveralQuestionsTest.test_they_are_one_list_with_the_current_one_marked_and_the_rest_counted", "type": "test_start"}
running test_questions.SeveralQuestionsTest.test_they_are_one_list_with_the_current_one_marked_and_the_rest_counted
passed test_questions.SeveralQuestionsTest.test_they_are_one_list_with_the_current_one_marked_and_the_rest_counted (0.078s)
FORGEL_TEST_EVENT {"duration": 0.078498, "status": "passed", "test": "test_questions.SeveralQuestionsTest.test_they_are_one_list_with_the_current_one_marked_and_the_rest_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SharedIdentifierQuestionsTest.test_a_report_that_carries_the_whole_set_shows_each_of_its_questions", "type": "test_start"}
running test_questions.SharedIdentifierQuestionsTest.test_a_report_that_carries_the_whole_set_shows_each_of_its_questions
passed test_questions.SharedIdentifierQuestionsTest.test_a_report_that_carries_the_whole_set_shows_each_of_its_questions (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054905, "status": "passed", "test": "test_questions.SharedIdentifierQuestionsTest.test_a_report_that_carries_the_whole_set_shows_each_of_its_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SharedIdentifierQuestionsTest.test_an_answered_question_leaves_the_others_in_their_order", "type": "test_start"}
running test_questions.SharedIdentifierQuestionsTest.test_an_answered_question_leaves_the_others_in_their_order
passed test_questions.SharedIdentifierQuestionsTest.test_an_answered_question_leaves_the_others_in_their_order (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087091, "status": "passed", "test": "test_questions.SharedIdentifierQuestionsTest.test_an_answered_question_leaves_the_others_in_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SharedIdentifierQuestionsTest.test_each_answer_reaches_the_question_it_was_given_for", "type": "test_start"}
running test_questions.SharedIdentifierQuestionsTest.test_each_answer_reaches_the_question_it_was_given_for
passed test_questions.SharedIdentifierQuestionsTest.test_each_answer_reaches_the_question_it_was_given_for (0.090s)
FORGEL_TEST_EVENT {"duration": 0.09023, "status": "passed", "test": "test_questions.SharedIdentifierQuestionsTest.test_each_answer_reaches_the_question_it_was_given_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SharedIdentifierQuestionsTest.test_one_question_being_over_leaves_the_others_of_its_set", "type": "test_start"}
running test_questions.SharedIdentifierQuestionsTest.test_one_question_being_over_leaves_the_others_of_its_set
passed test_questions.SharedIdentifierQuestionsTest.test_one_question_being_over_leaves_the_others_of_its_set (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052622, "status": "passed", "test": "test_questions.SharedIdentifierQuestionsTest.test_one_question_being_over_leaves_the_others_of_its_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SharedIdentifierQuestionsTest.test_they_are_all_kept_in_the_order_they_were_asked", "type": "test_start"}
running test_questions.SharedIdentifierQuestionsTest.test_they_are_all_kept_in_the_order_they_were_asked
passed test_questions.SharedIdentifierQuestionsTest.test_they_are_all_kept_in_the_order_they_were_asked (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086613, "status": "passed", "test": "test_questions.SharedIdentifierQuestionsTest.test_they_are_all_kept_in_the_order_they_were_asked", "type": "test_finish"}
running test_questions.ShownQuestionTest.test_a_question_is_shown_before_the_request_that_asked_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.ShownQuestionTest.test_a_question_is_shown_before_the_request_that_asked_it_ends", "type": "test_start"}
passed test_questions.ShownQuestionTest.test_a_question_is_shown_before_the_request_that_asked_it_ends (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086094, "status": "passed", "test": "test_questions.ShownQuestionTest.test_a_question_is_shown_before_the_request_that_asked_it_ends", "type": "test_finish"}
running test_questions.ShownQuestionTest.test_the_question_and_its_options_are_shown_while_the_engine_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.ShownQuestionTest.test_the_question_and_its_options_are_shown_while_the_engine_waits", "type": "test_start"}
passed test_questions.ShownQuestionTest.test_the_question_and_its_options_are_shown_while_the_engine_waits (0.084s)
FORGEL_TEST_EVENT {"duration": 0.083907, "status": "passed", "test": "test_questions.ShownQuestionTest.test_the_question_and_its_options_are_shown_while_the_engine_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.ShownQuestionTest.test_the_rest_of_the_session_keeps_working_while_the_question_waits", "type": "test_start"}
running test_questions.ShownQuestionTest.test_the_rest_of_the_session_keeps_working_while_the_question_waits
passed test_questions.ShownQuestionTest.test_the_rest_of_the_session_keeps_working_while_the_question_waits (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084895, "status": "passed", "test": "test_questions.ShownQuestionTest.test_the_rest_of_the_session_keeps_working_while_the_question_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SingleAnswerTest.test_the_answer_is_stated_as_taken_for_the_question_it_belongs_to", "type": "test_start"}
running test_questions.SingleAnswerTest.test_the_answer_is_stated_as_taken_for_the_question_it_belongs_to
passed test_questions.SingleAnswerTest.test_the_answer_is_stated_as_taken_for_the_question_it_belongs_to (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090891, "status": "passed", "test": "test_questions.SingleAnswerTest.test_the_answer_is_stated_as_taken_for_the_question_it_belongs_to", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SingleAnswerTest.test_the_arrows_pick_an_option_and_confirming_delivers_it", "type": "test_start"}
running test_questions.SingleAnswerTest.test_the_arrows_pick_an_option_and_confirming_delivers_it
passed test_questions.SingleAnswerTest.test_the_arrows_pick_an_option_and_confirming_delivers_it (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090958, "status": "passed", "test": "test_questions.SingleAnswerTest.test_the_arrows_pick_an_option_and_confirming_delivers_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SingleAnswerTest.test_the_arrows_return_to_an_option_after_typing", "type": "test_start"}
running test_questions.SingleAnswerTest.test_the_arrows_return_to_an_option_after_typing
passed test_questions.SingleAnswerTest.test_the_arrows_return_to_an_option_after_typing (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087768, "status": "passed", "test": "test_questions.SingleAnswerTest.test_the_arrows_return_to_an_option_after_typing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SingleAnswerTest.test_typing_an_answer_takes_the_place_of_the_picked_option", "type": "test_start"}
running test_questions.SingleAnswerTest.test_typing_an_answer_takes_the_place_of_the_picked_option
passed test_questions.SingleAnswerTest.test_typing_an_answer_takes_the_place_of_the_picked_option (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081044, "status": "passed", "test": "test_questions.SingleAnswerTest.test_typing_an_answer_takes_the_place_of_the_picked_option", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.StateAnswerParsingTest.test_a_nested_question_is_found_and_an_answered_one_is_skipped", "type": "test_start"}
running test_questions.StateAnswerParsingTest.test_a_nested_question_is_found_and_an_answered_one_is_skipped
passed test_questions.StateAnswerParsingTest.test_a_nested_question_is_found_and_an_answered_one_is_skipped (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00013, "status": "passed", "test": "test_questions.StateAnswerParsingTest.test_a_nested_question_is_found_and_an_answered_one_is_skipped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.StateAnswerParsingTest.test_an_object_that_merely_has_an_identifier_and_a_title_is_no_question", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "test_questions.StateAnswerParsingTest.test_an_object_that_merely_has_an_identifier_and_a_title_is_no_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.StateAnswerParsingTest.test_questions_are_read_from_the_state_they_are_kept_in", "type": "test_start"}
running test_questions.StateAnswerParsingTest.test_an_object_that_merely_has_an_identifier_and_a_title_is_no_question
passed test_questions.StateAnswerParsingTest.test_an_object_that_merely_has_an_identifier_and_a_title_is_no_question (0.000s)
running test_questions.StateAnswerParsingTest.test_questions_are_read_from_the_state_they_are_kept_in
passed test_questions.StateAnswerParsingTest.test_questions_are_read_from_the_state_they_are_kept_in (0.000s)
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "test_questions.StateAnswerParsingTest.test_questions_are_read_from_the_state_they_are_kept_in", "type": "test_finish"}
running test_redact.LineBreakAndPunctuationFormTest.test_a_bracketed_value_is_masked_with_its_brackets
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_bracketed_value_is_masked_with_its_brackets", "type": "test_start"}
passed test_redact.LineBreakAndPunctuationFormTest.test_a_bracketed_value_is_masked_with_its_brackets (0.000s)
running test_redact.LineBreakAndPunctuationFormTest.test_a_label_without_a_value_stays_as_written
FORGEL_TEST_EVENT {"duration": 0.000179, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_bracketed_value_is_masked_with_its_brackets", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_label_without_a_value_stays_as_written", "type": "test_start"}
passed test_redact.LineBreakAndPunctuationFormTest.test_a_label_without_a_value_stays_as_written (0.000s)
running test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_a_colon_is_masked
FORGEL_TEST_EVENT {"duration": 0.000164, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_label_without_a_value_stays_as_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_a_colon_is_masked", "type": "test_start"}
passed test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_a_colon_is_masked (0.000s)
running test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_the_label_is_masked
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_a_colon_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_the_label_is_masked", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_the_label_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_next_line_keeps_the_line_count", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_next_line_keeps_the_line_count", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_any_whitespace_with_a_line_break_separates", "type": "test_start"}
passed test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_the_label_is_masked (0.000s)
running test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_next_line_keeps_the_line_count
passed test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_next_line_keeps_the_line_count (0.000s)
running test_redact.LineBreakAndPunctuationFormTest.test_any_whitespace_with_a_line_break_separates
passed test_redact.LineBreakAndPunctuationFormTest.test_any_whitespace_with_a_line_break_separates (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_any_whitespace_with_a_line_break_separates", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_other_lines_stay_character_for_character", "type": "test_start"}
running test_redact.LineBreakAndPunctuationFormTest.test_other_lines_stay_character_for_character
passed test_redact.LineBreakAndPunctuationFormTest.test_other_lines_stay_character_for_character (0.000s)
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_other_lines_stay_character_for_character", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_punctuation_before_a_value_is_masked_with_it", "type": "test_start"}
running test_redact.LineBreakAndPunctuationFormTest.test_punctuation_before_a_value_is_masked_with_it
passed test_redact.LineBreakAndPunctuationFormTest.test_punctuation_before_a_value_is_masked_with_it (0.000s)
running test_redact.LineBreakAndPunctuationFormTest.test_secret_free_multiline_text_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.000187, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_punctuation_before_a_value_is_masked_with_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_secret_free_multiline_text_is_unchanged", "type": "test_start"}
passed test_redact.LineBreakAndPunctuationFormTest.test_secret_free_multiline_text_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000183, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_secret_free_multiline_text_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_the_new_forms_are_idempotent_and_carry_one_marker", "type": "test_start"}
running test_redact.LineBreakAndPunctuationFormTest.test_the_new_forms_are_idempotent_and_carry_one_marker
passed test_redact.LineBreakAndPunctuationFormTest.test_the_new_forms_are_idempotent_and_carry_one_marker (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000209, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_the_new_forms_are_idempotent_and_carry_one_marker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_colon_joined_value_is_masked", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_a_colon_joined_value_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_compound_label_is_masked", "type": "test_start"}
running test_redact.RedactFormTest.test_a_colon_joined_value_is_masked
passed test_redact.RedactFormTest.test_a_colon_joined_value_is_masked (0.000s)
running test_redact.RedactFormTest.test_a_compound_label_is_masked
passed test_redact.RedactFormTest.test_a_compound_label_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "test_redact.RedactFormTest.test_a_compound_label_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_double_quoted_label_keeps_its_quotes_and_masks_the_value", "type": "test_start"}
running test_redact.RedactFormTest.test_a_double_quoted_label_keeps_its_quotes_and_masks_the_value
passed test_redact.RedactFormTest.test_a_double_quoted_label_keeps_its_quotes_and_masks_the_value (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "test_redact.RedactFormTest.test_a_double_quoted_label_keeps_its_quotes_and_masks_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_json_style_label_masks_its_value", "type": "test_start"}
running test_redact.RedactFormTest.test_a_json_style_label_masks_its_value
passed test_redact.RedactFormTest.test_a_json_style_label_masks_its_value (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000176, "status": "passed", "test": "test_redact.RedactFormTest.test_a_json_style_label_masks_its_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_mentioned_label_is_left_alone", "type": "test_start"}
running test_redact.RedactFormTest.test_a_mentioned_label_is_left_alone
passed test_redact.RedactFormTest.test_a_mentioned_label_is_left_alone (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0003, "status": "passed", "test": "test_redact.RedactFormTest.test_a_mentioned_label_is_left_alone", "type": "test_finish"}
running test_redact.RedactFormTest.test_a_quoted_label_does_not_mask_its_neighbours
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_quoted_label_does_not_mask_its_neighbours", "type": "test_start"}
passed test_redact.RedactFormTest.test_a_quoted_label_does_not_mask_its_neighbours (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000286, "status": "passed", "test": "test_redact.RedactFormTest.test_a_quoted_label_does_not_mask_its_neighbours", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_quoted_label_keeps_repeated_separators_visible", "type": "test_start"}
running test_redact.RedactFormTest.test_a_quoted_label_keeps_repeated_separators_visible
passed test_redact.RedactFormTest.test_a_quoted_label_keeps_repeated_separators_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "test_redact.RedactFormTest.test_a_quoted_label_keeps_repeated_separators_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_quoted_label_masks_an_unquoted_value", "type": "test_start"}
running test_redact.RedactFormTest.test_a_quoted_label_masks_an_unquoted_value
passed test_redact.RedactFormTest.test_a_quoted_label_masks_an_unquoted_value (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "test_redact.RedactFormTest.test_a_quoted_label_masks_an_unquoted_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_quoted_value_is_masked_between_its_quotes", "type": "test_start"}
running test_redact.RedactFormTest.test_a_quoted_value_is_masked_between_its_quotes
passed test_redact.RedactFormTest.test_a_quoted_value_is_masked_between_its_quotes (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000131, "status": "passed", "test": "test_redact.RedactFormTest.test_a_quoted_value_is_masked_between_its_quotes", "type": "test_finish"}
running test_redact.RedactFormTest.test_a_russian_label_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_russian_label_is_masked", "type": "test_start"}
passed test_redact.RedactFormTest.test_a_russian_label_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_a_russian_label_is_masked", "type": "test_finish"}
running test_redact.RedactFormTest.test_a_single_quoted_label_keeps_its_quotes_and_masks_the_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_single_quoted_label_keeps_its_quotes_and_masks_the_value", "type": "test_start"}
passed test_redact.RedactFormTest.test_a_single_quoted_label_keeps_its_quotes_and_masks_the_value (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "test_redact.RedactFormTest.test_a_single_quoted_label_keeps_its_quotes_and_masks_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_whitespace_joined_value_still_is_masked", "type": "test_start"}
running test_redact.RedactFormTest.test_a_whitespace_joined_value_still_is_masked
passed test_redact.RedactFormTest.test_a_whitespace_joined_value_still_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_a_whitespace_joined_value_still_is_masked", "type": "test_finish"}
running test_redact.RedactFormTest.test_an_authorization_scheme_stays_visible
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_an_authorization_scheme_stays_visible", "type": "test_start"}
passed test_redact.RedactFormTest.test_an_authorization_scheme_stays_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_an_authorization_scheme_stays_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_an_equals_joined_value_is_masked", "type": "test_start"}
running test_redact.RedactFormTest.test_an_equals_joined_value_is_masked
passed test_redact.RedactFormTest.test_an_equals_joined_value_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_an_equals_joined_value_is_masked", "type": "test_finish"}
running test_redact.RedactFormTest.test_each_masked_value_carries_exactly_one_marker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_each_masked_value_carries_exactly_one_marker", "type": "test_start"}
passed test_redact.RedactFormTest.test_each_masked_value_carries_exactly_one_marker (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "test_redact.RedactFormTest.test_each_masked_value_carries_exactly_one_marker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_every_separator_character_stays_visible", "type": "test_start"}
running test_redact.RedactFormTest.test_every_separator_character_stays_visible
passed test_redact.RedactFormTest.test_every_separator_character_stays_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_every_separator_character_stays_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_no_character_of_a_quoted_secret_stays_visible", "type": "test_start"}
running test_redact.RedactFormTest.test_no_character_of_a_quoted_secret_stays_visible
passed test_redact.RedactFormTest.test_no_character_of_a_quoted_secret_stays_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "test_redact.RedactFormTest.test_no_character_of_a_quoted_secret_stays_visible", "type": "test_finish"}
running test_redact.RedactFormTest.test_redaction_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_redaction_is_idempotent", "type": "test_start"}
passed test_redact.RedactFormTest.test_redaction_is_idempotent (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000315, "status": "passed", "test": "test_redact.RedactFormTest.test_redaction_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_secret_free_text_is_unchanged", "type": "test_start"}
running test_redact.RedactFormTest.test_secret_free_text_is_unchanged
passed test_redact.RedactFormTest.test_secret_free_text_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000145, "status": "passed", "test": "test_redact.RedactFormTest.test_secret_free_text_is_unchanged", "type": "test_finish"}
running test_redact.ScreenMaskingTest.test_a_quoted_label_in_an_engine_reply_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.ScreenMaskingTest.test_a_quoted_label_in_an_engine_reply_is_masked", "type": "test_start"}
passed test_redact.ScreenMaskingTest.test_a_quoted_label_in_an_engine_reply_is_masked (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065805, "status": "passed", "test": "test_redact.ScreenMaskingTest.test_a_quoted_label_in_an_engine_reply_is_masked", "type": "test_finish"}
running test_redact.ScreenMaskingTest.test_a_value_on_the_next_line_of_a_reply_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.ScreenMaskingTest.test_a_value_on_the_next_line_of_a_reply_is_masked", "type": "test_start"}
passed test_redact.ScreenMaskingTest.test_a_value_on_the_next_line_of_a_reply_is_masked (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067364, "status": "passed", "test": "test_redact.ScreenMaskingTest.test_a_value_on_the_next_line_of_a_reply_is_masked", "type": "test_finish"}
running test_redact.ScreenMaskingTest.test_an_engine_error_is_masked_before_display
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.ScreenMaskingTest.test_an_engine_error_is_masked_before_display", "type": "test_start"}
passed test_redact.ScreenMaskingTest.test_an_engine_error_is_masked_before_display (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064743, "status": "passed", "test": "test_redact.ScreenMaskingTest.test_an_engine_error_is_masked_before_display", "type": "test_finish"}
running test_redact.ScreenMaskingTest.test_an_engine_reply_is_masked_before_display
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.ScreenMaskingTest.test_an_engine_reply_is_masked_before_display", "type": "test_start"}
passed test_redact.ScreenMaskingTest.test_an_engine_reply_is_masked_before_display (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068329, "status": "passed", "test": "test_redact.ScreenMaskingTest.test_an_engine_reply_is_masked_before_display", "type": "test_finish"}
running test_redact.ScreenMaskingTest.test_engine_state_shown_in_the_session_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.ScreenMaskingTest.test_engine_state_shown_in_the_session_is_masked", "type": "test_start"}
passed test_redact.ScreenMaskingTest.test_engine_state_shown_in_the_session_is_masked (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068861, "status": "passed", "test": "test_redact.ScreenMaskingTest.test_engine_state_shown_in_the_session_is_masked", "type": "test_finish"}
running test_redact_descriptor.DescriptorFormTest.test_a_descriptor_before_the_value_keeps_the_label_visible
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_a_descriptor_before_the_value_keeps_the_label_visible", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_a_descriptor_before_the_value_keeps_the_label_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000479, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_a_descriptor_before_the_value_keeps_the_label_visible", "type": "test_finish"}
running test_redact_descriptor.DescriptorFormTest.test_a_russian_label_with_a_descriptor_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_a_russian_label_with_a_descriptor_is_masked", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_a_russian_label_with_a_descriptor_is_masked (0.000s)
running test_redact_descriptor.DescriptorFormTest.test_a_sentence_that_begins_with_the_label_is_masked
FORGEL_TEST_EVENT {"duration": 0.000243, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_a_russian_label_with_a_descriptor_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_a_sentence_that_begins_with_the_label_is_masked", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_a_sentence_that_begins_with_the_label_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000225, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_a_sentence_that_begins_with_the_label_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_no_part_of_the_credential_stays_visible", "type": "test_start"}
running test_redact_descriptor.DescriptorFormTest.test_no_part_of_the_credential_stays_visible
passed test_redact_descriptor.DescriptorFormTest.test_no_part_of_the_credential_stays_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000235, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_no_part_of_the_credential_stays_visible", "type": "test_finish"}
running test_redact_descriptor.DescriptorFormTest.test_prose_without_a_value_stays_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_prose_without_a_value_stays_unchanged", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_prose_without_a_value_stays_unchanged (0.000s)
running test_redact_descriptor.DescriptorFormTest.test_several_ordinary_words_keep_the_value_the_credential
FORGEL_TEST_EVENT {"duration": 0.000236, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_prose_without_a_value_stays_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_several_ordinary_words_keep_the_value_the_credential", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_several_ordinary_words_keep_the_value_the_credential (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000114, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_several_ordinary_words_keep_the_value_the_credential", "type": "test_finish"}
running test_redact_descriptor.DescriptorFormTest.test_the_descriptor_correction_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_the_descriptor_correction_is_idempotent", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_the_descriptor_correction_is_idempotent (0.000s)
running test_redact_descriptor.DescriptorFormTest.test_the_previously_masked_forms_are_unchanged
FORGEL_TEST_EVENT {"duration": 0.000234, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_the_descriptor_correction_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_the_previously_masked_forms_are_unchanged", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_the_previously_masked_forms_are_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000189, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_the_previously_masked_forms_are_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_hides_the_credential", "type": "test_start"}
running test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_hides_the_credential
passed test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_hides_the_credential (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055933, "status": "passed", "test": "test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_hides_the_credential", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_read_failure_hides_the_credential", "type": "test_start"}
running test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_read_failure_hides_the_credential
passed test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_read_failure_hides_the_credential (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056068, "status": "passed", "test": "test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_read_failure_hides_the_credential", "type": "test_finish"}
running test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_masks_its_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_masks_its_value", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_masks_its_value (0.000s)
running test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_matches_its_spaced_equivalent
FORGEL_TEST_EVENT {"duration": 0.000372, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_masks_its_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_matches_its_spaced_equivalent", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_matches_its_spaced_equivalent (0.002s)
running test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_without_a_value_is_left_alone
FORGEL_TEST_EVENT {"duration": 0.001509, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_matches_its_spaced_equivalent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_without_a_value_is_left_alone", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_without_a_value_is_left_alone (0.000s)
running test_redact_french_joined.JoinedFrenchLabelTest.test_every_joined_spelling_removes_the_value
FORGEL_TEST_EVENT {"duration": 0.000325, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_without_a_value_is_left_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_every_joined_spelling_removes_the_value", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchLabelTest.test_every_joined_spelling_removes_the_value (0.000s)
running test_redact_french_joined.JoinedFrenchLabelTest.test_joined_masking_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.000398, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_every_joined_spelling_removes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_joined_masking_is_idempotent", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchLabelTest.test_joined_masking_is_idempotent (0.000s)
running test_redact_french_joined.JoinedFrenchLabelTest.test_other_labels_and_the_spaced_form_still_redact
FORGEL_TEST_EVENT {"duration": 0.00016, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_joined_masking_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_other_labels_and_the_spaced_form_still_redact", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchLabelTest.test_other_labels_and_the_spaced_form_still_redact (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000151, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_other_labels_and_the_spaced_form_still_redact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_error_is_masked_before_display_and_retention", "type": "test_start"}
running test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_error_is_masked_before_display_and_retention
passed test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_error_is_masked_before_display_and_retention (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054733, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_error_is_masked_before_display_and_retention", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_reply_is_masked_before_display", "type": "test_start"}
running test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_reply_is_masked_before_display
passed test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_reply_is_masked_before_display (0.058s)
FORGEL_TEST_EVENT {"duration": 0.0575, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_reply_is_masked_before_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_the_joined_state_is_retained_masked", "type": "test_start"}
running test_redact_french_joined.JoinedFrenchRetentionTest.test_the_joined_state_is_retained_masked
passed test_redact_french_joined.JoinedFrenchRetentionTest.test_the_joined_state_is_retained_masked (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056393, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_the_joined_state_is_retained_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_error_is_masked_before_display_and_retention", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_error_is_masked_before_display_and_retention
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_error_is_masked_before_display_and_retention (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057565, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_error_is_masked_before_display_and_retention", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_reply_is_masked_before_display", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_reply_is_masked_before_display
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_reply_is_masked_before_display (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055441, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_reply_is_masked_before_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_error_is_masked_before_display_and_retention", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_error_is_masked_before_display_and_retention
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_error_is_masked_before_display_and_retention (0.057s)
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_reply_is_masked_before_display
FORGEL_TEST_EVENT {"duration": 0.056941, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_error_is_masked_before_display_and_retention", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_reply_is_masked_before_display", "type": "test_start"}
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_reply_is_masked_before_display (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054343, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_reply_is_masked_before_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_french_state_is_retained_masked", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_french_state_is_retained_masked
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_french_state_is_retained_masked (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056108, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_french_state_is_retained_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_spanish_state_is_retained_masked", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_spanish_state_is_retained_masked
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_spanish_state_is_retained_masked (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056663, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_spanish_state_is_retained_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_label_inside_another_language_is_masked", "type": "test_start"}
running test_redact_french_spanish.FrenchLabelTest.test_a_french_label_inside_another_language_is_masked
passed test_redact_french_spanish.FrenchLabelTest.test_a_french_label_inside_another_language_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000339, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_label_inside_another_language_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_is_masked", "type": "test_start"}
running test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_is_masked
passed test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_is_masked (0.001s)
running test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_tolerates_any_whitespace
FORGEL_TEST_EVENT {"duration": 0.000589, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_tolerates_any_whitespace", "type": "test_start"}
passed test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_tolerates_any_whitespace (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000146, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_tolerates_any_whitespace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_every_french_value_of_one_line_is_masked", "type": "test_start"}
running test_redact_french_spanish.FrenchLabelTest.test_every_french_value_of_one_line_is_masked
passed test_redact_french_spanish.FrenchLabelTest.test_every_french_value_of_one_line_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000185, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_every_french_value_of_one_line_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_french_masking_is_idempotent", "type": "test_start"}
running test_redact_french_spanish.FrenchLabelTest.test_french_masking_is_idempotent
passed test_redact_french_spanish.FrenchLabelTest.test_french_masking_is_idempotent (0.000s)
running test_redact_french_spanish.FrenchLabelTest.test_french_prose_without_a_value_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.000185, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_french_masking_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_french_prose_without_a_value_is_unchanged", "type": "test_start"}
passed test_redact_french_spanish.FrenchLabelTest.test_french_prose_without_a_value_is_unchanged (0.000s)
running test_redact_french_spanish.FrenchLabelTest.test_no_part_of_a_french_value_stays_visible
FORGEL_TEST_EVENT {"duration": 0.000291, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_french_prose_without_a_value_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_no_part_of_a_french_value_stays_visible", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000144, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_no_part_of_a_french_value_stays_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_the_french_separators_match_the_existing_ones", "type": "test_start"}
passed test_redact_french_spanish.FrenchLabelTest.test_no_part_of_a_french_value_stays_visible (0.000s)
running test_redact_french_spanish.FrenchLabelTest.test_the_french_separators_match_the_existing_ones
passed test_redact_french_spanish.FrenchLabelTest.test_the_french_separators_match_the_existing_ones (0.000s)
running test_redact_french_spanish.FrenchLabelTest.test_the_french_words_for_key_token_and_secret_are_masked
FORGEL_TEST_EVENT {"duration": 0.000263, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_the_french_separators_match_the_existing_ones", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_the_french_words_for_key_token_and_secret_are_masked", "type": "test_start"}
passed test_redact_french_spanish.FrenchLabelTest.test_the_french_words_for_key_token_and_secret_are_masked (0.000s)
running test_redact_french_spanish.SpanishLabelTest.test_a_spanish_label_inside_another_language_is_masked
FORGEL_TEST_EVENT {"duration": 0.000257, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_the_french_words_for_key_token_and_secret_are_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_a_spanish_label_inside_another_language_is_masked", "type": "test_start"}
passed test_redact_french_spanish.SpanishLabelTest.test_a_spanish_label_inside_another_language_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_a_spanish_label_inside_another_language_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_a_spanish_password_label_is_masked", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_a_spanish_password_label_is_masked
passed test_redact_french_spanish.SpanishLabelTest.test_a_spanish_password_label_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000265, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_a_spanish_password_label_is_masked", "type": "test_finish"}
running test_redact_french_spanish.SpanishLabelTest.test_every_spanish_value_of_one_line_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_every_spanish_value_of_one_line_is_masked", "type": "test_start"}
passed test_redact_french_spanish.SpanishLabelTest.test_every_spanish_value_of_one_line_is_masked (0.000s)
running test_redact_french_spanish.SpanishLabelTest.test_no_part_of_a_spanish_value_stays_visible
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_every_spanish_value_of_one_line_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_no_part_of_a_spanish_value_stays_visible", "type": "test_start"}
passed test_redact_french_spanish.SpanishLabelTest.test_no_part_of_a_spanish_value_stays_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_no_part_of_a_spanish_value_stays_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_spanish_masking_is_idempotent", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_spanish_masking_is_idempotent
passed test_redact_french_spanish.SpanishLabelTest.test_spanish_masking_is_idempotent (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000176, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_spanish_masking_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_spanish_prose_without_a_value_is_unchanged", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_spanish_prose_without_a_value_is_unchanged
passed test_redact_french_spanish.SpanishLabelTest.test_spanish_prose_without_a_value_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000161, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_spanish_prose_without_a_value_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_english_and_russian_forms_are_unchanged", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_the_english_and_russian_forms_are_unchanged
passed test_redact_french_spanish.SpanishLabelTest.test_the_english_and_russian_forms_are_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_english_and_russian_forms_are_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_spanish_separators_match_the_existing_ones", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_the_spanish_separators_match_the_existing_ones
passed test_redact_french_spanish.SpanishLabelTest.test_the_spanish_separators_match_the_existing_ones (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000171, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_spanish_separators_match_the_existing_ones", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_spanish_words_for_key_and_secret_are_masked", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_the_spanish_words_for_key_and_secret_are_masked
passed test_redact_french_spanish.SpanishLabelTest.test_the_spanish_words_for_key_and_secret_are_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_spanish_words_for_key_and_secret_are_masked", "type": "test_finish"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_bare_value_ending_the_clause_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_bare_value_ending_the_clause_is_masked", "type": "test_start"}
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_bare_value_ending_the_clause_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_bare_value_ending_the_clause_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_double_quoted_label_masks_a_bare_value", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_double_quoted_label_masks_a_bare_value
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_double_quoted_label_masks_a_bare_value (0.000s)
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_double_quoted_label_masks_a_bare_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_quoted_value_is_still_masked", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_quoted_value_is_still_masked
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_quoted_value_is_still_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_quoted_value_is_still_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_separator_is_still_masked", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_separator_is_still_masked
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_separator_is_still_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_separator_is_still_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_that_merely_continues_the_sentence_is_left_alone", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_that_merely_continues_the_sentence_is_left_alone
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_that_merely_continues_the_sentence_is_left_alone (0.000s)
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_that_merely_continues_the_sentence_is_left_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_without_a_value_is_left_alone", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_without_a_value_is_left_alone
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_without_a_value_is_left_alone (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000221, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_without_a_value_is_left_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_single_quoted_label_masks_a_bare_value", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_single_quoted_label_masks_a_bare_value
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_single_quoted_label_masks_a_bare_value (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00014, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_single_quoted_label_masks_a_bare_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_an_unquoted_label_still_masks_a_bare_value", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_an_unquoted_label_still_masks_a_bare_value
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_an_unquoted_label_still_masks_a_bare_value (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_an_unquoted_label_still_masks_a_bare_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_output_without_a_binding_is_unchanged", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_output_without_a_binding_is_unchanged
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_output_without_a_binding_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000175, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_output_without_a_binding_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_the_new_form_is_idempotent_and_carries_one_marker", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_the_new_form_is_idempotent_and_carries_one_marker
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_the_new_form_is_idempotent_and_carries_one_marker (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_the_new_form_is_idempotent_and_carries_one_marker", "type": "test_finish"}
running test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with", "type": "test_start"}
passed test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000644, "status": "passed", "test": "test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with", "type": "test_finish"}
running test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once", "type": "test_start"}
passed test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000783, "status": "passed", "test": "test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced", "type": "test_start"}
running test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced
passed test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001213, "status": "passed", "test": "test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced", "type": "test_finish"}
running test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line", "type": "test_start"}
passed test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000822, "status": "passed", "test": "test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line", "type": "test_finish"}
running test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line", "type": "test_start"}
passed test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000418, "status": "passed", "test": "test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all", "type": "test_start"}
running test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all
passed test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000299, "status": "passed", "test": "test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all", "type": "test_finish"}
running test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows", "type": "test_start"}
passed test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004083, "status": "passed", "test": "test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change", "type": "test_start"}
running test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change
passed test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00049, "status": "passed", "test": "test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change", "type": "test_finish"}
running test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line", "type": "test_start"}
passed test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001159, "status": "passed", "test": "test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line", "type": "test_finish"}
running test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row", "type": "test_start"}
passed test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000543, "status": "passed", "test": "test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows", "type": "test_start"}
running test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows
passed test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000358, "status": "passed", "test": "test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows", "type": "test_finish"}
running test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_start"}
passed test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00019, "status": "passed", "test": "test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_start"}
running test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame
passed test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000163, "status": "passed", "test": "test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_start"}
running test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame
passed test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_start"}
running test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed
passed test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_start"}
running test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed
passed test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_finish"}
running test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_start"}
passed test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000392, "status": "passed", "test": "test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_start"}
running test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape
passed test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000267, "status": "passed", "test": "test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_finish"}
running test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_start"}
passed test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000188, "status": "passed", "test": "test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_start"}
running test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame
passed test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_finish"}
running test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_start"}
passed test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_start"}
running test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour
passed test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_start"}
running test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour
passed test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_start"}
running test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize
passed test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000221, "status": "passed", "test": "test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_start"}
running test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves
passed test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000187, "status": "passed", "test": "test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_start"}
running test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour
passed test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_start"}
running test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours
passed test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000117, "status": "passed", "test": "test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_finish"}
running test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_start"}
passed test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000652, "status": "passed", "test": "test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_start"}
running test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width
passed test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00048, "status": "passed", "test": "test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_start"}
running test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing
passed test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000312, "status": "passed", "test": "test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_finish"}
running test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_start"}
passed test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000346, "status": "passed", "test": "test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_start"}
running test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged
passed test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_finish"}
running test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame
passed test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame (0.000s)
running test_release_audit_installed.CapabilityNoticeTest.test_the_session_opens_and_names_the_unavailable_capability
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.CapabilityNoticeTest.test_the_session_opens_and_names_the_unavailable_capability", "type": "test_start"}
passed test_release_audit_installed.CapabilityNoticeTest.test_the_session_opens_and_names_the_unavailable_capability (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413122, "status": "passed", "test": "test_release_audit_installed.CapabilityNoticeTest.test_the_session_opens_and_names_the_unavailable_capability", "type": "test_finish"}
running test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session", "type": "test_start"}
passed test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session (3.713s)
FORGEL_TEST_EVENT {"duration": 3.712604, "status": "passed", "test": "test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session", "type": "test_finish"}
running test_release_audit_installed.CompatibleEngineTest.test_an_engine_at_the_declared_minimum_starts_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.CompatibleEngineTest.test_an_engine_at_the_declared_minimum_starts_the_session", "type": "test_start"}
passed test_release_audit_installed.CompatibleEngineTest.test_an_engine_at_the_declared_minimum_starts_the_session (3.454s)
FORGEL_TEST_EVENT {"duration": 3.453543, "status": "passed", "test": "test_release_audit_installed.CompatibleEngineTest.test_an_engine_at_the_declared_minimum_starts_the_session", "type": "test_finish"}
running test_release_audit_installed.CompatibleEngineTest.test_starting_the_session_leaves_the_engine_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.CompatibleEngineTest.test_starting_the_session_leaves_the_engine_unchanged", "type": "test_start"}
passed test_release_audit_installed.CompatibleEngineTest.test_starting_the_session_leaves_the_engine_unchanged (3.672s)
FORGEL_TEST_EVENT {"duration": 3.672455, "status": "passed", "test": "test_release_audit_installed.CompatibleEngineTest.test_starting_the_session_leaves_the_engine_unchanged", "type": "test_finish"}
running test_release_audit_installed.InstalledCopyTest.test_installing_again_offline_leaves_one_working_copy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.InstalledCopyTest.test_installing_again_offline_leaves_one_working_copy", "type": "test_start"}
passed test_release_audit_installed.InstalledCopyTest.test_installing_again_offline_leaves_one_working_copy (5.884s)
FORGEL_TEST_EVENT {"duration": 5.884009, "status": "passed", "test": "test_release_audit_installed.InstalledCopyTest.test_installing_again_offline_leaves_one_working_copy", "type": "test_finish"}
running test_release_audit_installed.InstalledCopyTest.test_the_installed_client_starts_by_name_from_an_unrelated_directory
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_client_starts_by_name_from_an_unrelated_directory", "type": "test_start"}
passed test_release_audit_installed.InstalledCopyTest.test_the_installed_client_starts_by_name_from_an_unrelated_directory (3.278s)
FORGEL_TEST_EVENT {"duration": 3.278075, "status": "passed", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_client_starts_by_name_from_an_unrelated_directory", "type": "test_finish"}
running test_release_audit_installed.InstalledCopyTest.test_the_installed_client_states_its_version_from_an_unrelated_directory
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_client_states_its_version_from_an_unrelated_directory", "type": "test_start"}
passed test_release_audit_installed.InstalledCopyTest.test_the_installed_client_states_its_version_from_an_unrelated_directory (0.108s)
FORGEL_TEST_EVENT {"duration": 0.107784, "status": "passed", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_client_states_its_version_from_an_unrelated_directory", "type": "test_finish"}
running test_release_audit_installed.InstalledCopyTest.test_the_installed_copy_ignores_later_edits_to_its_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_copy_ignores_later_edits_to_its_source", "type": "test_start"}
passed test_release_audit_installed.InstalledCopyTest.test_the_installed_copy_ignores_later_edits_to_its_source (3.341s)
FORGEL_TEST_EVENT {"duration": 3.341172, "status": "passed", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_copy_ignores_later_edits_to_its_source", "type": "test_finish"}
running test_release_audit_installed.OneDeclaredMinimumTest.test_the_installation_enforces_the_altered_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.OneDeclaredMinimumTest.test_the_installation_enforces_the_altered_declaration", "type": "test_start"}
passed test_release_audit_installed.OneDeclaredMinimumTest.test_the_installation_enforces_the_altered_declaration (1.326s)
FORGEL_TEST_EVENT {"duration": 1.326197, "status": "passed", "test": "test_release_audit_installed.OneDeclaredMinimumTest.test_the_installation_enforces_the_altered_declaration", "type": "test_finish"}
running test_release_audit_installed.OneDeclaredMinimumTest.test_the_startup_confirmation_enforces_the_same_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.OneDeclaredMinimumTest.test_the_startup_confirmation_enforces_the_same_declaration", "type": "test_start"}
passed test_release_audit_installed.OneDeclaredMinimumTest.test_the_startup_confirmation_enforces_the_same_declaration (3.585s)
FORGEL_TEST_EVENT {"duration": 3.584597, "status": "passed", "test": "test_release_audit_installed.OneDeclaredMinimumTest.test_the_startup_confirmation_enforces_the_same_declaration", "type": "test_finish"}
running test_release_audit_installed.OutsideSourcesTest.test_the_installed_copy_is_the_same_without_its_sources
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.OutsideSourcesTest.test_the_installed_copy_is_the_same_without_its_sources", "type": "test_start"}
passed test_release_audit_installed.OutsideSourcesTest.test_the_installed_copy_is_the_same_without_its_sources (4.169s)
FORGEL_TEST_EVENT {"duration": 4.169016, "status": "passed", "test": "test_release_audit_installed.OutsideSourcesTest.test_the_installed_copy_is_the_same_without_its_sources", "type": "test_finish"}
running test_release_audit_installed.RefusalTest.test_absent_refused_or_unusable_reports_are_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.RefusalTest.test_absent_refused_or_unusable_reports_are_refused", "type": "test_start"}
passed test_release_audit_installed.RefusalTest.test_absent_refused_or_unusable_reports_are_refused (3.795s)
FORGEL_TEST_EVENT {"duration": 3.795436, "status": "passed", "test": "test_release_audit_installed.RefusalTest.test_absent_refused_or_unusable_reports_are_refused", "type": "test_finish"}
running test_release_audit_installed.RefusalTest.test_an_engine_below_the_minimum_names_both_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.RefusalTest.test_an_engine_below_the_minimum_names_both_versions", "type": "test_start"}
passed test_release_audit_installed.RefusalTest.test_an_engine_below_the_minimum_names_both_versions (0.209s)
FORGEL_TEST_EVENT {"duration": 0.209425, "status": "passed", "test": "test_release_audit_installed.RefusalTest.test_an_engine_below_the_minimum_names_both_versions", "type": "test_finish"}
running test_release_audit_installed.RefusalTest.test_an_engine_that_cannot_be_started_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.RefusalTest.test_an_engine_that_cannot_be_started_is_refused", "type": "test_start"}
passed test_release_audit_installed.RefusalTest.test_an_engine_that_cannot_be_started_is_refused (0.160s)
FORGEL_TEST_EVENT {"duration": 0.159857, "status": "passed", "test": "test_release_audit_installed.RefusalTest.test_an_engine_that_cannot_be_started_is_refused", "type": "test_finish"}
running test_release_audit_installed.RefusalTest.test_no_reachable_engine_names_the_minimum_and_the_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.RefusalTest.test_no_reachable_engine_names_the_minimum_and_the_install", "type": "test_start"}
passed test_release_audit_installed.RefusalTest.test_no_reachable_engine_names_the_minimum_and_the_install (0.156s)
FORGEL_TEST_EVENT {"duration": 0.155998, "status": "passed", "test": "test_release_audit_installed.RefusalTest.test_no_reachable_engine_names_the_minimum_and_the_install", "type": "test_finish"}
running test_release_audit_installed.ReleasedSourceTest.test_the_released_source_is_installed_and_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.ReleasedSourceTest.test_the_released_source_is_installed_and_reported", "type": "test_start"}
passed test_release_audit_installed.ReleasedSourceTest.test_the_released_source_is_installed_and_reported (3.940s)
FORGEL_TEST_EVENT {"duration": 3.939876, "status": "passed", "test": "test_release_audit_installed.ReleasedSourceTest.test_the_released_source_is_installed_and_reported", "type": "test_finish"}
running test_release_audit_installed.VersionIdentityTest.test_an_intermediate_version_is_reported_exactly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.VersionIdentityTest.test_an_intermediate_version_is_reported_exactly", "type": "test_start"}
passed test_release_audit_installed.VersionIdentityTest.test_an_intermediate_version_is_reported_exactly (3.167s)
FORGEL_TEST_EVENT {"duration": 3.16687, "status": "passed", "test": "test_release_audit_installed.VersionIdentityTest.test_an_intermediate_version_is_reported_exactly", "type": "test_finish"}
running test_release_audit_installed.VersionIdentityTest.test_changing_only_the_declaration_changes_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.VersionIdentityTest.test_changing_only_the_declaration_changes_the_installed_version", "type": "test_start"}
passed test_release_audit_installed.VersionIdentityTest.test_changing_only_the_declaration_changes_the_installed_version (5.894s)
FORGEL_TEST_EVENT {"duration": 5.89369, "status": "passed", "test": "test_release_audit_installed.VersionIdentityTest.test_changing_only_the_declaration_changes_the_installed_version", "type": "test_finish"}
running test_release_audit_installed.VersionIdentityTest.test_installing_over_an_earlier_copy_reports_the_new_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.VersionIdentityTest.test_installing_over_an_earlier_copy_reports_the_new_version", "type": "test_start"}
passed test_release_audit_installed.VersionIdentityTest.test_installing_over_an_earlier_copy_reports_the_new_version (5.685s)
FORGEL_TEST_EVENT {"duration": 5.684835, "status": "passed", "test": "test_release_audit_installed.VersionIdentityTest.test_installing_over_an_earlier_copy_reports_the_new_version", "type": "test_finish"}
running test_release_audit_installed.VersionIdentityTest.test_installing_twice_from_the_same_source_leaves_one_copy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.VersionIdentityTest.test_installing_twice_from_the_same_source_leaves_one_copy", "type": "test_start"}
passed test_release_audit_installed.VersionIdentityTest.test_installing_twice_from_the_same_source_leaves_one_copy (5.841s)
FORGEL_TEST_EVENT {"duration": 5.84137, "status": "passed", "test": "test_release_audit_installed.VersionIdentityTest.test_installing_twice_from_the_same_source_leaves_one_copy", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words (3.816s)
FORGEL_TEST_EVENT {"duration": 3.815548, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown (3.754s)
FORGEL_TEST_EVENT {"duration": 3.754053, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.96297, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_finish"}
passed test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent (3.963s)
running test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_start"}
forgel answer: no question with id q-next-release
passed test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting (3.847s)
FORGEL_TEST_EVENT {"duration": 3.846565, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once (4.838s)
FORGEL_TEST_EVENT {"duration": 4.837961, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered (4.147s)
FORGEL_TEST_EVENT {"duration": 4.147122, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered (3.898s)
FORGEL_TEST_EVENT {"duration": 3.897668, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project (6.953s)
FORGEL_TEST_EVENT {"duration": 6.952667, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour (9.390s)
FORGEL_TEST_EVENT {"duration": 9.389537, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in (4.166s)
FORGEL_TEST_EVENT {"duration": 4.165859, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_start"}
running test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words
passed test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words (3.903s)
FORGEL_TEST_EVENT {"duration": 3.903181, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message (7.899s)
FORGEL_TEST_EVENT {"duration": 7.898698, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live (32.968s)
FORGEL_TEST_EVENT {"duration": 32.967624, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn (4.302s)
FORGEL_TEST_EVENT {"duration": 4.302151, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_finish"}
running test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_start"}
passed test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize (0.001s)
running test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize
FORGEL_TEST_EVENT {"duration": 0.001217, "status": "passed", "test": "test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_start"}
passed test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize (0.001s)
running test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width
FORGEL_TEST_EVENT {"duration": 0.000548, "status": "passed", "test": "test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width (0.001s)
running test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window
FORGEL_TEST_EVENT {"duration": 0.000756, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window (0.001s)
running test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same
FORGEL_TEST_EVENT {"duration": 0.000639, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same (0.001s)
running test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice
FORGEL_TEST_EVENT {"duration": 0.000676, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice (0.001s)
running test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable
FORGEL_TEST_EVENT {"duration": 0.000695, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable (0.001s)
running test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height
FORGEL_TEST_EVENT {"duration": 0.00082, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height (0.001s)
running test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving
FORGEL_TEST_EVENT {"duration": 0.000568, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving (0.001s)
running test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height
FORGEL_TEST_EVENT {"duration": 0.000656, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height (0.001s)
running test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width
FORGEL_TEST_EVENT {"duration": 0.000704, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width (0.001s)
running test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize
FORGEL_TEST_EVENT {"duration": 0.000637, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_start"}
passed test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00072, "status": "passed", "test": "test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_only_the_closing_border", "type": "test_start"}
running test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_only_the_closing_border
passed test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_only_the_closing_border (0.002s)
running test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window
FORGEL_TEST_EVENT {"duration": 0.002102, "status": "passed", "test": "test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_only_the_closing_border", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_start"}
passed test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001159, "status": "passed", "test": "test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_start"}
running test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize
passed test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize (0.000s)
running test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.000365, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_start"}
passed test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize (0.000s)
running test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border
FORGEL_TEST_EVENT {"duration": 0.000488, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_start"}
passed test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border (0.001s)
running test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact
FORGEL_TEST_EVENT {"duration": 0.000743, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_start"}
passed test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000856, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_start"}
running test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows
passed test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows (0.001s)
running test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.000574, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_start"}
passed test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize (0.001s)
running test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame
FORGEL_TEST_EVENT {"duration": 0.000693, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_start"}
passed test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame (0.006s)
running test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum
FORGEL_TEST_EVENT {"duration": 0.006426, "status": "passed", "test": "test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_start"}
passed test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001227, "status": "passed", "test": "test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_start"}
running test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen
passed test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen (0.002s)
running test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again
FORGEL_TEST_EVENT {"duration": 0.001816, "status": "passed", "test": "test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_start"}
passed test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again (0.001s)
running test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback
FORGEL_TEST_EVENT {"duration": 0.000642, "status": "passed", "test": "test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_start"}
passed test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback (0.001s)
running test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable
FORGEL_TEST_EVENT {"duration": 0.001205, "status": "passed", "test": "test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_start"}
passed test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable (0.004s)
running test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue
FORGEL_TEST_EVENT {"duration": 0.004341, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_start"}
passed test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue (0.001s)
running test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal
FORGEL_TEST_EVENT {"duration": 0.00103, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_start"}
passed test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001369, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_start"}
running test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text
passed test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text (0.003s)
running test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing
FORGEL_TEST_EVENT {"duration": 0.002588, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_start"}
passed test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing (0.001s)
running test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window
FORGEL_TEST_EVENT {"duration": 0.001132, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_start"}
passed test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010633, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_start"}
running test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize
passed test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize (0.002s)
running test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window
FORGEL_TEST_EVENT {"duration": 0.00231, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_start"}
passed test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window (0.001s)
running test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen
FORGEL_TEST_EVENT {"duration": 0.00138, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_start"}
passed test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen (0.003s)
running test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside
FORGEL_TEST_EVENT {"duration": 0.003213, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_start"}
passed test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000813, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_start"}
running test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen
passed test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen (0.003s)
running test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text
FORGEL_TEST_EVENT {"duration": 0.002787, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_start"}
passed test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text (0.001s)
running test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly
FORGEL_TEST_EVENT {"duration": 0.000515, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_start"}
passed test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly (0.002s)
running test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it
FORGEL_TEST_EVENT {"duration": 0.001533, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_start"}
passed test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000614, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_finish"}
running test_retained_text.RetainedFailureTest.test_a_state_read_failure_is_masked_before_it_is_retained
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedFailureTest.test_a_state_read_failure_is_masked_before_it_is_retained", "type": "test_start"}
passed test_retained_text.RetainedFailureTest.test_a_state_read_failure_is_masked_before_it_is_retained (0.059s)
running test_retained_text.RetainedFailureTest.test_repeating_a_retained_failure_display_shows_the_mask
FORGEL_TEST_EVENT {"duration": 0.058617, "status": "passed", "test": "test_retained_text.RetainedFailureTest.test_a_state_read_failure_is_masked_before_it_is_retained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedFailureTest.test_repeating_a_retained_failure_display_shows_the_mask", "type": "test_start"}
passed test_retained_text.RetainedFailureTest.test_repeating_a_retained_failure_display_shows_the_mask (0.058s)
running test_retained_text.RetainedStateTest.test_a_state_read_retains_the_masked_state
FORGEL_TEST_EVENT {"duration": 0.057967, "status": "passed", "test": "test_retained_text.RetainedFailureTest.test_repeating_a_retained_failure_display_shows_the_mask", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedStateTest.test_a_state_read_retains_the_masked_state", "type": "test_start"}
passed test_retained_text.RetainedStateTest.test_a_state_read_retains_the_masked_state (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058324, "status": "passed", "test": "test_retained_text.RetainedStateTest.test_a_state_read_retains_the_masked_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedStateTest.test_repeating_a_retained_state_display_shows_the_mask", "type": "test_start"}
running test_retained_text.RetainedStateTest.test_repeating_a_retained_state_display_shows_the_mask
passed test_retained_text.RetainedStateTest.test_repeating_a_retained_state_display_shows_the_mask (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057053, "status": "passed", "test": "test_retained_text.RetainedStateTest.test_repeating_a_retained_state_display_shows_the_mask", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedStateTest.test_secret_free_state_is_retained_unchanged", "type": "test_start"}
running test_retained_text.RetainedStateTest.test_secret_free_state_is_retained_unchanged
passed test_retained_text.RetainedStateTest.test_secret_free_state_is_retained_unchanged (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057565, "status": "passed", "test": "test_retained_text.RetainedStateTest.test_secret_free_state_is_retained_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedStateTest.test_the_state_is_masked_before_it_is_retained", "type": "test_start"}
running test_retained_text.RetainedStateTest.test_the_state_is_masked_before_it_is_retained
passed test_retained_text.RetainedStateTest.test_the_state_is_masked_before_it_is_retained (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058249, "status": "passed", "test": "test_retained_text.RetainedStateTest.test_the_state_is_masked_before_it_is_retained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_start"}
running test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight
FORGEL_TEST_EVENT {"duration": 0.000306, "status": "passed", "test": "test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_start"}
passed test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight (0.000s)
running test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked
passed test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000218, "status": "passed", "test": "test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_start"}
running test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail
passed test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000553, "status": "passed", "test": "test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_finish"}
running test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_start"}
passed test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input (0.000s)
running test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written
FORGEL_TEST_EVENT {"duration": 0.000168, "status": "passed", "test": "test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_start"}
passed test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000125, "status": "passed", "test": "test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_start"}
running test_screen.CompositionTest.test_the_four_regions_are_separate
passed test_screen.CompositionTest.test_the_four_regions_are_separate (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000152, "status": "passed", "test": "test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_start"}
running test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position
passed test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_finish"}
running test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_start"}
passed test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice (0.000s)
FORGEL_TEST_EVENT {"duration": 7.8e-05, "status": "passed", "test": "test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_start"}
running test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order
passed test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_finish"}
running test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_start"}
passed test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000535, "status": "passed", "test": "test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_start"}
running test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives
passed test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000372, "status": "passed", "test": "test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_finish"}
running test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_start"}
passed test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_start"}
running test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown
passed test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_start"}
running test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal
passed test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000278, "status": "passed", "test": "test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_start"}
running test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again
passed test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000109, "status": "passed", "test": "test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_start"}
running test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it
passed test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000275, "status": "passed", "test": "test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_finish"}
running test_session_stream.FailureTest.test_a_long_refusal_keeps_its_code_when_the_line_wraps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.FailureTest.test_a_long_refusal_keeps_its_code_when_the_line_wraps", "type": "test_start"}
passed test_session_stream.FailureTest.test_a_long_refusal_keeps_its_code_when_the_line_wraps (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061669, "status": "passed", "test": "test_session_stream.FailureTest.test_a_long_refusal_keeps_its_code_when_the_line_wraps", "type": "test_finish"}
running test_session_stream.FailureTest.test_a_refused_request_leaves_the_session_open_and_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.FailureTest.test_a_refused_request_leaves_the_session_open_and_usable", "type": "test_start"}
passed test_session_stream.FailureTest.test_a_refused_request_leaves_the_session_open_and_usable (0.076s)
FORGEL_TEST_EVENT {"duration": 0.075765, "status": "passed", "test": "test_session_stream.FailureTest.test_a_refused_request_leaves_the_session_open_and_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.FailureTest.test_a_structured_refusal_names_its_own_code", "type": "test_start"}
running test_session_stream.FailureTest.test_a_structured_refusal_names_its_own_code
passed test_session_stream.FailureTest.test_a_structured_refusal_names_its_own_code (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061563, "status": "passed", "test": "test_session_stream.FailureTest.test_a_structured_refusal_names_its_own_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.InterruptTest.test_an_answer_is_interrupted_and_the_session_continues", "type": "test_start"}
running test_session_stream.InterruptTest.test_an_answer_is_interrupted_and_the_session_continues
passed test_session_stream.InterruptTest.test_an_answer_is_interrupted_and_the_session_continues (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103687, "status": "passed", "test": "test_session_stream.InterruptTest.test_an_answer_is_interrupted_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.InterruptTest.test_the_keyboard_interrupts_and_the_prompt_takes_the_next_message", "type": "test_start"}
running test_session_stream.InterruptTest.test_the_keyboard_interrupts_and_the_prompt_takes_the_next_message
passed test_session_stream.InterruptTest.test_the_keyboard_interrupts_and_the_prompt_takes_the_next_message (0.098s)
FORGEL_TEST_EVENT {"duration": 0.097923, "status": "passed", "test": "test_session_stream.InterruptTest.test_the_keyboard_interrupts_and_the_prompt_takes_the_next_message", "type": "test_finish"}
running test_session_stream.LanguageTest.test_the_request_reaches_the_engine_unaltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LanguageTest.test_the_request_reaches_the_engine_unaltered", "type": "test_start"}
passed test_session_stream.LanguageTest.test_the_request_reaches_the_engine_unaltered (0.121s)
FORGEL_TEST_EVENT {"duration": 0.120691, "status": "passed", "test": "test_session_stream.LanguageTest.test_the_request_reaches_the_engine_unaltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LanguageTest.test_the_session_speaks_the_owner_language", "type": "test_start"}
running test_session_stream.LanguageTest.test_the_session_speaks_the_owner_language
passed test_session_stream.LanguageTest.test_the_session_speaks_the_owner_language (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061096, "status": "passed", "test": "test_session_stream.LanguageTest.test_the_session_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LargeRequestTest.test_a_multiline_message_is_edited_line_by_line", "type": "test_start"}
running test_session_stream.LargeRequestTest.test_a_multiline_message_is_edited_line_by_line
passed test_session_stream.LargeRequestTest.test_a_multiline_message_is_edited_line_by_line (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052833, "status": "passed", "test": "test_session_stream.LargeRequestTest.test_a_multiline_message_is_edited_line_by_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LargeRequestTest.test_a_multiline_message_is_one_request", "type": "test_start"}
running test_session_stream.LargeRequestTest.test_a_multiline_message_is_one_request
passed test_session_stream.LargeRequestTest.test_a_multiline_message_is_one_request (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060846, "status": "passed", "test": "test_session_stream.LargeRequestTest.test_a_multiline_message_is_one_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LargeRequestTest.test_a_request_of_several_thousand_characters_arrives_whole", "type": "test_start"}
running test_session_stream.LargeRequestTest.test_a_request_of_several_thousand_characters_arrives_whole
passed test_session_stream.LargeRequestTest.test_a_request_of_several_thousand_characters_arrives_whole (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071331, "status": "passed", "test": "test_session_stream.LargeRequestTest.test_a_request_of_several_thousand_characters_arrives_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LiveAnswerTest.test_the_answer_is_shown_as_it_was_written", "type": "test_start"}
running test_session_stream.LiveAnswerTest.test_the_answer_is_shown_as_it_was_written
passed test_session_stream.LiveAnswerTest.test_the_answer_is_shown_as_it_was_written (0.570s)
FORGEL_TEST_EVENT {"duration": 0.57018, "status": "passed", "test": "test_session_stream.LiveAnswerTest.test_the_answer_is_shown_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LiveAnswerTest.test_the_answer_is_visible_before_it_is_complete", "type": "test_start"}
running test_session_stream.LiveAnswerTest.test_the_answer_is_visible_before_it_is_complete
passed test_session_stream.LiveAnswerTest.test_the_answer_is_visible_before_it_is_complete (2.066s)
FORGEL_TEST_EVENT {"duration": 2.065778, "status": "passed", "test": "test_session_stream.LiveAnswerTest.test_the_answer_is_visible_before_it_is_complete", "type": "test_finish"}
running test_session_stream.NonSerialTest.test_the_input_line_stays_usable_while_the_agent_works
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.NonSerialTest.test_the_input_line_stays_usable_while_the_agent_works", "type": "test_start"}
passed test_session_stream.NonSerialTest.test_the_input_line_stays_usable_while_the_agent_works (1.568s)
FORGEL_TEST_EVENT {"duration": 1.567505, "status": "passed", "test": "test_session_stream.NonSerialTest.test_the_input_line_stays_usable_while_the_agent_works", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.NonSerialTest.test_the_next_message_is_accepted_while_an_answer_runs", "type": "test_start"}
running test_session_stream.NonSerialTest.test_the_next_message_is_accepted_while_an_answer_runs
passed test_session_stream.NonSerialTest.test_the_next_message_is_accepted_while_an_answer_runs (3.978s)
FORGEL_TEST_EVENT {"duration": 3.978037, "status": "passed", "test": "test_session_stream.NonSerialTest.test_the_next_message_is_accepted_while_an_answer_runs", "type": "test_finish"}
running test_session_stream.RedactionTest.test_key_material_never_reaches_the_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.RedactionTest.test_key_material_never_reaches_the_screen", "type": "test_start"}
passed test_session_stream.RedactionTest.test_key_material_never_reaches_the_screen (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060516, "status": "passed", "test": "test_session_stream.RedactionTest.test_key_material_never_reaches_the_screen", "type": "test_finish"}
running test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_start"}
passed test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051912, "status": "passed", "test": "test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_start"}
running test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree
passed test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086177, "status": "passed", "test": "test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_start"}
running test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing
passed test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051851, "status": "passed", "test": "test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_finish"}
running test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_start"}
passed test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059788, "status": "passed", "test": "test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_start"}
running test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command
passed test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command (0.201s)
FORGEL_TEST_EVENT {"duration": 0.200705, "status": "passed", "test": "test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_finish"}
running test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_start"}
passed test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060991, "status": "passed", "test": "test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_finish"}
running test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_start"}
passed test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all (0.000s)
running test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again
passed test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again (0.000s)
running test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_finish"}
passed test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why (0.000s)
running test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked
passed test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.8e-05, "status": "passed", "test": "test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_start"}
running test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language
passed test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language (0.000s)
running test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may
passed test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may (0.000s)
running test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else
passed test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052028, "status": "passed", "test": "test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_start"}
running test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open
passed test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053071, "status": "passed", "test": "test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_finish"}
running test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_start"}
passed test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last (0.861s)
FORGEL_TEST_EVENT {"duration": 0.861134, "status": "passed", "test": "test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_finish"}
running test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again
passed test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again (0.000s)
running test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000117, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_finish"}
passed test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name (0.000s)
running test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing
passed test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_finish"}
running test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries
passed test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries (0.000s)
running test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards
passed test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards (0.000s)
running test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered
passed test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered (0.000s)
running test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry
passed test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry (0.000s)
running test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical
passed test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical (0.000s)
running test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart
passed test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart (0.000s)
running test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000186, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_start"}
passed test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once (0.116s)
FORGEL_TEST_EVENT {"duration": 0.116065, "status": "passed", "test": "test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_start"}
running test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads
passed test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054334, "status": "passed", "test": "test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_start"}
running test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind
passed test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056338, "status": "passed", "test": "test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_start"}
running test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing
passed test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing (0.064s)
running test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text
FORGEL_TEST_EVENT {"duration": 0.064176, "status": "passed", "test": "test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_start"}
passed test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087551, "status": "passed", "test": "test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_finish"}
running test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_start"}
passed test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message (0.055s)
running test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message
FORGEL_TEST_EVENT {"duration": 0.054641, "status": "passed", "test": "test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_start"}
passed test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054819, "status": "passed", "test": "test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_start"}
running test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full
passed test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010464, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_start"}
running test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged
passed test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00767, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_start"}
running test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole
passed test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055938, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_start"}
running test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history
passed test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history (0.052s)
running test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion
FORGEL_TEST_EVENT {"duration": 0.051971, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_start"}
passed test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion (0.008s)
running test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen
FORGEL_TEST_EVENT {"duration": 0.008253, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_start"}
passed test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006581, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_start"}
running test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal
passed test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal (1.015s)
FORGEL_TEST_EVENT {"duration": 1.015335, "status": "passed", "test": "test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_finish"}
running test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_start"}
passed test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal (1.520s)
FORGEL_TEST_EVENT {"duration": 1.520195, "status": "passed", "test": "test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_finish"}
running test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_start"}
passed test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004084, "status": "passed", "test": "test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_start"}
running test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions
passed test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006725, "status": "passed", "test": "test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project", "type": "test_start"}
running test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project
passed test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project (0.982s)
FORGEL_TEST_EVENT {"duration": 0.982413, "status": "passed", "test": "test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use (2.278s)
FORGEL_TEST_EVENT {"duration": 2.27753, "status": "passed", "test": "test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure (0.434s)
FORGEL_TEST_EVENT {"duration": 0.434331, "status": "passed", "test": "test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command (1.603s)
FORGEL_TEST_EVENT {"duration": 1.603066, "status": "passed", "test": "test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare (0.054s)
running test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form
FORGEL_TEST_EVENT {"duration": 0.05399, "status": "passed", "test": "test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form (0.310s)
FORGEL_TEST_EVENT {"duration": 0.310122, "status": "passed", "test": "test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054133, "status": "passed", "test": "test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal", "type": "test_finish"}
running test_task_list_view.ListNavigationTest.test_every_task_is_reached_and_the_list_scrolls_compactly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ListNavigationTest.test_every_task_is_reached_and_the_list_scrolls_compactly", "type": "test_start"}
passed test_task_list_view.ListNavigationTest.test_every_task_is_reached_and_the_list_scrolls_compactly (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064073, "status": "passed", "test": "test_task_list_view.ListNavigationTest.test_every_task_is_reached_and_the_list_scrolls_compactly", "type": "test_finish"}
running test_task_list_view.ListNavigationTest.test_moving_up_keeps_the_current_entry_visible
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ListNavigationTest.test_moving_up_keeps_the_current_entry_visible", "type": "test_start"}
passed test_task_list_view.ListNavigationTest.test_moving_up_keeps_the_current_entry_visible (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064942, "status": "passed", "test": "test_task_list_view.ListNavigationTest.test_moving_up_keeps_the_current_entry_visible", "type": "test_finish"}
running test_task_list_view.ScopeTest.test_a_current_release_without_tasks_shows_an_explicit_empty_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ScopeTest.test_a_current_release_without_tasks_shows_an_explicit_empty_state", "type": "test_start"}
passed test_task_list_view.ScopeTest.test_a_current_release_without_tasks_shows_an_explicit_empty_state (0.063s)
running test_task_list_view.ScopeTest.test_a_project_restricts_the_list_and_no_project_does_not
FORGEL_TEST_EVENT {"duration": 0.062801, "status": "passed", "test": "test_task_list_view.ScopeTest.test_a_current_release_without_tasks_shows_an_explicit_empty_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ScopeTest.test_a_project_restricts_the_list_and_no_project_does_not", "type": "test_start"}
passed test_task_list_view.ScopeTest.test_a_project_restricts_the_list_and_no_project_does_not (0.091s)
FORGEL_TEST_EVENT {"duration": 0.091334, "status": "passed", "test": "test_task_list_view.ScopeTest.test_a_project_restricts_the_list_and_no_project_does_not", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ScopeTest.test_a_project_with_no_matching_task_is_empty", "type": "test_start"}
running test_task_list_view.ScopeTest.test_a_project_with_no_matching_task_is_empty
passed test_task_list_view.ScopeTest.test_a_project_with_no_matching_task_is_empty (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062175, "status": "passed", "test": "test_task_list_view.ScopeTest.test_a_project_with_no_matching_task_is_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ScopeTest.test_no_current_release_shows_an_explicit_empty_state", "type": "test_start"}
running test_task_list_view.ScopeTest.test_no_current_release_shows_an_explicit_empty_state
passed test_task_list_view.ScopeTest.test_no_current_release_shows_an_explicit_empty_state (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063552, "status": "passed", "test": "test_task_list_view.ScopeTest.test_no_current_release_shows_an_explicit_empty_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ScopeTest.test_only_the_current_releases_tasks_are_listed", "type": "test_start"}
running test_task_list_view.ScopeTest.test_only_the_current_releases_tasks_are_listed
passed test_task_list_view.ScopeTest.test_only_the_current_releases_tasks_are_listed (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065373, "status": "passed", "test": "test_task_list_view.ScopeTest.test_only_the_current_releases_tasks_are_listed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.StructuredListTest.test_a_plain_surface_keeps_statuses_readable_without_colour", "type": "test_start"}
running test_task_list_view.StructuredListTest.test_a_plain_surface_keeps_statuses_readable_without_colour
passed test_task_list_view.StructuredListTest.test_a_plain_surface_keeps_statuses_readable_without_colour (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055025, "status": "passed", "test": "test_task_list_view.StructuredListTest.test_a_plain_surface_keeps_statuses_readable_without_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.StructuredListTest.test_no_active_marker_appears_when_no_task_is_active", "type": "test_start"}
running test_task_list_view.StructuredListTest.test_no_active_marker_appears_when_no_task_is_active
passed test_task_list_view.StructuredListTest.test_no_active_marker_appears_when_no_task_is_active (0.055s)
running test_task_list_view.StructuredListTest.test_status_colours_are_consistent_and_distinct
FORGEL_TEST_EVENT {"duration": 0.055094, "status": "passed", "test": "test_task_list_view.StructuredListTest.test_no_active_marker_appears_when_no_task_is_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.StructuredListTest.test_status_colours_are_consistent_and_distinct", "type": "test_start"}
passed test_task_list_view.StructuredListTest.test_status_colours_are_consistent_and_distinct (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053178, "status": "passed", "test": "test_task_list_view.StructuredListTest.test_status_colours_are_consistent_and_distinct", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.StructuredListTest.test_the_list_shows_compact_entries_without_requirements", "type": "test_start"}
running test_task_list_view.StructuredListTest.test_the_list_shows_compact_entries_without_requirements
passed test_task_list_view.StructuredListTest.test_the_list_shows_compact_entries_without_requirements (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065144, "status": "passed", "test": "test_task_list_view.StructuredListTest.test_the_list_shows_compact_entries_without_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.TaskDetailTest.test_a_document_wraps_to_the_available_width", "type": "test_start"}
running test_task_list_view.TaskDetailTest.test_a_document_wraps_to_the_available_width
passed test_task_list_view.TaskDetailTest.test_a_document_wraps_to_the_available_width (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065083, "status": "passed", "test": "test_task_list_view.TaskDetailTest.test_a_document_wraps_to_the_available_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.TaskDetailTest.test_a_long_document_scrolls_to_its_end", "type": "test_start"}
running test_task_list_view.TaskDetailTest.test_a_long_document_scrolls_to_its_end
passed test_task_list_view.TaskDetailTest.test_a_long_document_scrolls_to_its_end (0.122s)
FORGEL_TEST_EVENT {"duration": 0.121693, "status": "passed", "test": "test_task_list_view.TaskDetailTest.test_a_long_document_scrolls_to_its_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.TaskDetailTest.test_a_task_without_a_document_states_it_explicitly", "type": "test_start"}
running test_task_list_view.TaskDetailTest.test_a_task_without_a_document_states_it_explicitly
passed test_task_list_view.TaskDetailTest.test_a_task_without_a_document_states_it_explicitly (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063841, "status": "passed", "test": "test_task_list_view.TaskDetailTest.test_a_task_without_a_document_states_it_explicitly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.TaskDetailTest.test_detail_opens_on_selection_and_closes_back_to_the_list", "type": "test_start"}
running test_task_list_view.TaskDetailTest.test_detail_opens_on_selection_and_closes_back_to_the_list
passed test_task_list_view.TaskDetailTest.test_detail_opens_on_selection_and_closes_back_to_the_list (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098405, "status": "passed", "test": "test_task_list_view.TaskDetailTest.test_detail_opens_on_selection_and_closes_back_to_the_list", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.SingleDeclarationTest.test_no_other_product_module_restates_the_engine_floor", "type": "test_start"}
running test_version_report.SingleDeclarationTest.test_no_other_product_module_restates_the_engine_floor
passed test_version_report.SingleDeclarationTest.test_no_other_product_module_restates_the_engine_floor (0.016s)
running test_version_report.SingleDeclarationTest.test_the_engine_floor_is_declared_exactly_once
FORGEL_TEST_EVENT {"duration": 0.015768, "status": "passed", "test": "test_version_report.SingleDeclarationTest.test_no_other_product_module_restates_the_engine_floor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.SingleDeclarationTest.test_the_engine_floor_is_declared_exactly_once", "type": "test_start"}
passed test_version_report.SingleDeclarationTest.test_the_engine_floor_is_declared_exactly_once (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "test_version_report.SingleDeclarationTest.test_the_engine_floor_is_declared_exactly_once", "type": "test_finish"}
running test_version_report.VersionDetectionTest.test_a_command_owns_the_words_after_its_name
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionDetectionTest.test_a_command_owns_the_words_after_its_name", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "test_version_report.VersionDetectionTest.test_a_command_owns_the_words_after_its_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionDetectionTest.test_the_option_before_any_command_is_the_version", "type": "test_start"}
passed test_version_report.VersionDetectionTest.test_a_command_owns_the_words_after_its_name (0.000s)
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "test_version_report.VersionDetectionTest.test_the_option_before_any_command_is_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_client_version_is_the_distribution_version", "type": "test_start"}
running test_version_report.VersionDetectionTest.test_the_option_before_any_command_is_the_version
passed test_version_report.VersionDetectionTest.test_the_option_before_any_command_is_the_version (0.000s)
running test_version_report.VersionReportTest.test_the_client_version_is_the_distribution_version
passed test_version_report.VersionReportTest.test_the_client_version_is_the_distribution_version (0.102s)
FORGEL_TEST_EVENT {"duration": 0.102176, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_client_version_is_the_distribution_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_human_readable_version_output_names_the_engine_floor", "type": "test_start"}
running test_version_report.VersionReportTest.test_the_human_readable_version_output_names_the_engine_floor
passed test_version_report.VersionReportTest.test_the_human_readable_version_output_names_the_engine_floor (0.094s)
FORGEL_TEST_EVENT {"duration": 0.09367, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_human_readable_version_output_names_the_engine_floor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_minimum_is_a_single_well_formed_version_number", "type": "test_start"}
running test_version_report.VersionReportTest.test_the_minimum_is_a_single_well_formed_version_number
passed test_version_report.VersionReportTest.test_the_minimum_is_a_single_well_formed_version_number (0.000s)
running test_version_report.VersionReportTest.test_the_report_carries_the_client_version_and_the_engine_floor
FORGEL_TEST_EVENT {"duration": 0.000349, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_minimum_is_a_single_well_formed_version_number", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_report_carries_the_client_version_and_the_engine_floor", "type": "test_start"}
passed test_version_report.VersionReportTest.test_the_report_carries_the_client_version_and_the_engine_floor (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093181, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_report_carries_the_client_version_and_the_engine_floor", "type": "test_finish"}
running test_version_report.VersionReportTest.test_the_report_is_produced_with_no_engine_installed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_report_is_produced_with_no_engine_installed", "type": "test_start"}
passed test_version_report.VersionReportTest.test_the_report_is_produced_with_no_engine_installed (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096476, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_report_is_produced_with_no_engine_installed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_report_never_runs_the_engine", "type": "test_start"}
running test_version_report.VersionReportTest.test_the_report_never_runs_the_engine
passed test_version_report.VersionReportTest.test_the_report_never_runs_the_engine (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095385, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_report_never_runs_the_engine", "type": "test_finish"}
running test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_start"}
passed test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended (0.375s)
FORGEL_TEST_EVENT {"duration": 0.375214, "status": "passed", "test": "test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_finish"}
running test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_start"}
passed test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion (0.424s)
FORGEL_TEST_EVENT {"duration": 0.423681, "status": "passed", "test": "test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_finish"}
running test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_start"}
passed test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands (0.065s)
running test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place
FORGEL_TEST_EVENT {"duration": 0.064674, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_start"}
passed test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065398, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
passed test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069064, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work
passed test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064039, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are
passed test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067447, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged
passed test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065358, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown
passed test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062532, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area
passed test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area (0.072s)
FORGEL_TEST_EVENT {"duration": 0.072477, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window
passed test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063835, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied
passed test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065867, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work
passed test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065683, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered
passed test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered (0.079s)
FORGEL_TEST_EVENT {"duration": 0.078666, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open (1.004s)
FORGEL_TEST_EVENT {"duration": 1.003615, "status": "passed", "test": "test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns (5.248s)
FORGEL_TEST_EVENT {"duration": 5.248411, "status": "passed", "test": "test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current (2.735s)
FORGEL_TEST_EVENT {"duration": 2.734897, "status": "passed", "test": "test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered (1.716s)
FORGEL_TEST_EVENT {"duration": 1.715972, "status": "passed", "test": "test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen (2.669s)
FORGEL_TEST_EVENT {"duration": 2.668771, "status": "passed", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal (2.756s)
FORGEL_TEST_EVENT {"duration": 2.756015, "status": "passed", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport (2.728s)
FORGEL_TEST_EVENT {"duration": 2.727973, "status": "passed", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen (3.198s)
FORGEL_TEST_EVENT {"duration": 3.197785, "status": "passed", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal (10.168s)
FORGEL_TEST_EVENT {"duration": 10.168236, "status": "passed", "test": "test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_finish"}
running test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_start"}
passed test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing (0.001s)
running test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written
FORGEL_TEST_EVENT {"duration": 0.000601, "status": "passed", "test": "test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_start"}
passed test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written (0.001s)
running test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself
FORGEL_TEST_EVENT {"duration": 0.000708, "status": "passed", "test": "test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_start"}
passed test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself (0.001s)
running test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room
FORGEL_TEST_EVENT {"duration": 0.000506, "status": "passed", "test": "test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_start"}
passed test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000268, "status": "passed", "test": "test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_start"}
running test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such
passed test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000605, "status": "passed", "test": "test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_finish"}
running test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again
passed test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again (0.000s)
running test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000303, "status": "passed", "test": "test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
passed test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066356, "status": "passed", "test": "test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
running test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
passed test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058776, "status": "passed", "test": "test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_start"}
running test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were
passed test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060279, "status": "passed", "test": "test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_start"}
running test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place
passed test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061774, "status": "passed", "test": "test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one
passed test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052722, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_finish"}
running test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062059, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_finish"}
running test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053597, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities
passed test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053639, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state
passed test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058775, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past
passed test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053441, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero
passed test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060849, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_finish"}
running test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058674, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work
passed test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065699, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_finish"}
running test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068364, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon
passed test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon (0.059s)
running test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history
FORGEL_TEST_EVENT {"duration": 0.058587, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059174, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays
passed test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076429, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept
passed test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept (0.058s)
running test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives
FORGEL_TEST_EVENT {"duration": 0.057879, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055513, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives
passed test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives (0.059s)
running test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work
FORGEL_TEST_EVENT {"duration": 0.059261, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work (0.060s)
FORGEL_TEST_EVENT {"duration": 0.06018, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_finish"}
running test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053359, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_start"}
running test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it
passed test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it (0.000s)
running test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry
FORGEL_TEST_EVENT {"duration": 0.000198, "status": "passed", "test": "test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_start"}
passed test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry (0.000s)
running test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts
FORGEL_TEST_EVENT {"duration": 0.000213, "status": "passed", "test": "test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_start"}
passed test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts (0.000s)
running test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state
FORGEL_TEST_EVENT {"duration": 0.000117, "status": "passed", "test": "test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_start"}
passed test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state (0.000s)
running test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named
passed test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named (0.000s)
running test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero
passed test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero (0.000s)
running test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part
passed test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part (0.000s)
running test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_start"}
passed test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows (0.000s)
running test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language
passed test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
running test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_start"}
passed test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000671, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_finish"}
running test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_start"}
passed test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000177, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.4e-05, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_finish"}
running test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner
passed test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner (0.000s)
running test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_start"}
passed test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window (0.000s)
running test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows
FORGEL_TEST_EVENT {"duration": 0.00014, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_start"}
passed test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows (0.000s)
running test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight
FORGEL_TEST_EVENT {"duration": 0.000397, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000359, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_finish"}
passed test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight (0.000s)

----------------------------------------------------------------------
Ran 1163 tests in 871.326s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 1163, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/code && python3 -m unittest discover -s tests 2>&1 | tail -80 — Run the full test suite to see the current failures
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the full test suite to see the current failures
- context_page: obs-600 page 81 — Read failure details from the full suite output
- context_page: obs-600 page 82 — Read failure details from the full suite output
- context_page: obs-600 page 83 — Read failure details from the full suite output
- read_file: tests/fake_daemon.py — Inspect the fake daemon harness
- read_file: forgel_code/daemon.py — Inspect daemon channel error mapping
- read_file: tests/test_cli_help_description.py — Inspect help description assertions
- read_file: tests/test_stub_contract.py — Inspect stub contract tests
- read_file: tests/fake_daemon.py — Read the fake daemon harness implementation
- read_file: forgel_code/daemon.py — Read the rest of daemon.py
- read_file: tests/test_stub_contract.py — Read the rest of stub contract tests
- search_files: os\.environ|def start_daemon|class FakeDaemon|FIXTURE|fixture|handler @ tests/fake_daemon.py — Locate environment-dependent fixture selection and daemon startup
- search_files: RELEASED_DESCRIPTION|description=|daemon's HTTP API @ forgel_code/cli.py — Locate help description in cli.py
- search_files: def _structured_message|class EngineError|def ensure_daemon|daemon_direct @ forgel_code/engine.py — Locate structured error message construction
- read_file: tests/fake_daemon.py — Read the daemon server implementation and start_daemon helper
- read_file: forgel_code/engine.py — Read the engine module
- read_file: forgel_code/cli.py — Read the CLI parser description
- read_file: tests/fake_daemon.py — Read the stub fixture handler
- read_file: tests/fake_daemon.py — Read daemon dispatch and start_daemon
- read_file: forgel_code/cli.py — Read CLI command execution and output handling
- search_files: say\.log|STREAM_SAY_LOG|STREAM_LOG @ forgel_code — Locate say.log references
- search_files: def _run_client|def run|def main|operation_request|task_not_found|select_task|missing_engine_command @ forgel_code/cli.py — Locate CLI main operation flow
- read_file: forgel_code/cli.py — Read CLI main flow
- search_files: say\.log @ tests — Find where say.log is created
- read_file: forgel_code/compat.py — Read engine version confirmation
- read_file: forgel_code/cli.py — Read CLI imports and helpers
- run: ['python3', '-c', "import re, pathlib\nfor p in sorted(pathlib.Path('tests').glob('*.py')):\n    t=p.read_text()\n    if 'start_daemon' in t:\n        print(p.name, len(re.findall(r'start_daemon', t)))"] — List tests using the daemon harness
- search_files: STREAM_SCRIPT|STREAM_SAY_LOG|STREAM_LOG|STREAM_QUESTIONS|STREAM_ANSWER_LOG @ tests — Find streaming fixture env usage across tests
- search_files: os\.environ\[|os\.environ\.update|os\.environ\.pop|patch\.dict\(os\.environ @ tests — Find ambient environment manipulation in tests
- search_files: start_daemon\( @ tests — List how tests start the daemon and configure fixtures
- search_files: class InteractiveSession|def stop|def close|Thread\(|_thread|background|refresh @ forgel_code/interactive.py — Inspect interactive session lifecycle and threads
- search_files: Thread\(|run_session|interactive\.run|InteractiveSession|\.join\(|open_session @ tests — Find sessions started in background threads by tests
- read_file: forgel_code/interactive.py — Inspect interactive refresh and background reads
- read_file: forgel_code/interactive.py — Inspect worker thread and session termination
- read_file: tests/test_idle_session.py — Inspect idle session test setup and teardown
- read_file: tests/test_in_flight_indicator.py — Inspect in-flight indicator setup and the failing test
- search_files: hello agent @ tests — Find which test sends 'hello agent'
- read_file: forgel_code/interactive.py — Read interactive run() lifecycle end
- read_file: tests/test_idle_session.py — Read the idle session stalled-work test
- read_file: tests/test_release_audit_installed.py — Read installed release audit test setup
- read_file: tests/test_release_audit_installed.py — Read compatible engine installed release audit test
- search_files: "projects"|read_daemon_state|def state_snapshot|def follow_project_work|def resolve_active_project|daemon\.call|\.stream\( @ forgel_code/interactive.py — Find interactive code that issues projects requests
- search_files: threading\.Thread\( @ tests — Find background threads created by tests
- search_files: LEAVING_GRACE|IDLE_STATE_INTERVAL|def end_requests|def join_state_reader|def wait_for_idle @ forgel_code/interactive.py — Inspect session shutdown timing
- read_file: tests/test_idle_session.py — Read idle session fixture handler and helpers
- read_file: tests/test_actions.py — Read test_actions setup and teardown environment handling
- read_file: tests/test_release_audit_session.py — Read whole-session terminal harness
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed'] — Check whether the installed audit module passes alone
- read_file: forgel_code/interactive.py — Read join_state_reader
- read_file: forgel_code/interactive.py — Read wait_for_idle and end_requests
- search_files: def _write_engine|def open\(|InteractiveSession\(|\.run\(\)|wait_for_exit|thread\.join|stop\(\) @ tests/test_idle_session.py — Find idle session creations and cleanup in tests
- read_file: tests/fake_daemon.py — Read idle fixture handler
- read_file: forgel_code/stream.py — Read streaming request and interruption code
- read_file: forgel_code/interactive.py — Read interactive answer method
- search_files: interactive\.run\(|session\.run\(|def run\(self\)|\.start\(\) @ tests — Find tests that run the interactive loop
- read_file: tests/test_live_activity.py — Read live activity session thread test
- read_file: tests/test_release_audit_installed.py — Read installed audit interactive thread test
- read_file: tests/test_harness_isolation.py — Read harness isolation tests
- run: ['python3', '-m', 'unittest', 'tests.test_idle_session', 'tests.test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session'] — Check whether idle-session tests leak background work into later daemon tests
- search_files: Popen|pty\.|forkpty|TerminalSession\( @ tests — Find tests that launch long-lived client subprocesses
- run: ['python3', '-m', 'unittest', 'tests.test_actions', 'tests.test_prompt_echo', 'tests.test_proposal', 'tests.test_questions', 'tests.test_live_work', 'tests.test_live_activity', 'tests.test_live_order', 'tests.test_work_as_it_moves', 'tests.test_work_section', 'tests.test_task_list_view', 'tests.test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session'] — Find which interactive suites leak background work into a later daemon test
- read_file: tests/test_live_work.py — Inspect live work test setup
- read_file: tests/test_slash.py — Inspect slash test setup
- read_file: tests/test_cli.py — Inspect CLI test setup
- read_file: tests/test_no_daemon.py — Read no-daemon tests
- read_file: tests/test_prompt_echo.py — Read prompt echo env setup and restore
- read_file: tests/test_proposal.py — Read proposal env setup and restore
- read_file: tests/test_questions.py — Read questions env setup and restore
- read_file: tests/test_work_as_it_moves.py — Read moving work env setup and restore
- search_files: self\.previous = None|if self\.previous is not None @ tests — Find tests whose environment restore may be polluted
- search_files: self\.previous = dict\(os\.environ\)|saved = dict\(os\.environ\)|os\.environ\.update\(self\.env\) @ tests — Find environment save/restore patterns across tests
- read_file: tests/test_questions.py — Read second questions env setup
- read_file: tests/test_minimum_engine.py — Read minimum engine env setup
- read_file: tests/test_session_stream.py — Read session stream env setup
- read_file: tests/test_live_work.py — Read second live work env setup
- read_file: tests/test_project.py — Read project test setup and env use
- read_file: tests/test_conversation.py — Read conversation env setup
- read_file: tests/test_localization.py — Read localization env setup
- read_file: tests/test_interactive.py — Read interactive test env setup
- search_files: class Runner|def interrupt|def join|def running @ forgel_code/stream.py — Inspect stream runner interruption
- search_files: def forward_command|def daemon_call|def daemon_read|def daemon_command|def daemon_stream @ forgel_code/interactive.py — Inspect how interactive forwards commands and reads daemon
- read_file: forgel_code/stream.py — Read stream Runner implementation
- read_file: forgel_code/interactive.py — Read interactive forward_command
- read_file: forgel_code/interactive.py — Read interactive daemon_read and call helpers
- search_files: LIVE_STATE_INTERVAL|def follow_work|def read_daemon_state|def read_session_state @ forgel_code/interactive.py — Inspect follow work polling interval and daemon reads
- read_file: forgel_code/stream.py — Read stream Runner completion and error mapping
- read_file: forgel_code/interactive.py — Read follow_work and follow_project_work
- read_file: tests/test_slash.py — Inspect slash test payload environment mutations
- read_file: tests/test_task_list_view.py — Inspect task list view env handling
- read_file: tests/test_startup_history.py — Inspect startup history daemon setup
- read_file: tests/test_project.py — Inspect project test env mutations
- search_files: did not complete the request|the engine said|show_failure|def failure_message|next step: @ forgel_code — Find failure message rendering code
- search_files: the engine is down|the engine broke|next step: @ tests — Inspect failure assertions in the failing tests
- read_file: forgel_code/interactive.py — Read failure wording templates
- read_file: forgel_code/interactive.py — Read show_failure implementation
- read_file: tests/test_interactive.py — Read failure wording test expectation
- read_file: tests/test_session_stream.py — Read session stream error test
- search_files: engine reported|the engine said|daemon: engine|reported code= @ tests — Find expectations on structured failure wording
- read_file: tests/test_actions.py — Read failing action failure test
- read_file: tests/test_proposal.py — Read failing proposal failure tests
- read_file: tests/test_prompt_echo.py — Read failing prompt echo test
- search_files: task_closed|structured-error|already closed|engine_error|code= @ tests — Find expectations on structured error payloads and wording
- read_file: tests/test_cli.py — Read CLI structured error wording expectations
- read_file: tests/test_cli.py — Read CLI failure wording expectations
- read_file: tests/test_cli_extra.py — Read CLI extra failure expectations
- search_files: daemon is unavailable|Unavailable|forgel daemon --ensure|unavailable @ tests — Find tests asserting daemon unavailable wording
- search_files: operation_error|_structured_message|failure\( @ forgel_code — Locate failure construction paths
- read_file: tests/test_live_work.py — Read live work failure display test
- read_file: tests/test_idle_session.py — Read idle session failure display test
- read_file: tests/test_interactive.py — Read interactive failure display tests
- read_file: tests/test_release_audit_session.py — Read release audit session failure display test
- search_files: unknown_project @ tests/fake_daemon.py — Find unknown_project error fixture in daemon harness
- search_files: unknown_project|SESSION_STUB_REJECT_USE @ forgel_code — Find unknown_project handling in client
- read_file: forgel_code/interactive.py — Read on_finish failure handling in interactive
- search_files: show_failure\(|\.human|Result\(.*error|exc\.message @ forgel_code — Find all points where failure messages are shown
- search_files: from \.daemon import|from \.engine import|from \.stream import @ forgel_code/interactive.py — Check interactive imports
- search_files: def notice @ forgel_code/interactive.py — Check notice masking behavior
- read_file: forgel_code/interactive.py — Read state snapshot failure display
- read_file: forgel_code/interactive.py — Read call failure display
- search_files: delivery_handler|startup_handler|stream_handler|stub_handler|redact_reply_handler|response_handler @ tests — Find external handler references used by tests
- search_files: os\.environ @ tests/fake_daemon.py — List all environment reads in fake daemon
- read_file: tests/fake_daemon.py — Read streaming fixture helpers for env binding changes
- read_file: tests/fake_daemon.py — Read startup and redact handlers
- read_file: tests/fake_daemon.py — Read startup handler details
- edit_file: tests/fake_daemon.py — Bind each request to its daemon instance's fixture environment
- edit_file: tests/fake_daemon.py — Use the request's fixture environment in streaming helpers
- edit_file: tests/fake_daemon.py — Use the request's fixture environment in streamed say
- edit_file: tests/fake_daemon.py — Use the request's fixture environment for the answer log
- edit_file: tests/fake_daemon.py — Use the request's fixture environment in the streamed handler
- edit_file: tests/fake_daemon.py — Read kept questions from the daemon's own fixture environment
- edit_file: tests/fake_daemon.py — Bind stub fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind conversation fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind idle fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind activity fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind indicator fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind live work fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind moving work fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind section fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind place fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind session fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind task list fixture reads to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind startup answer fixture to the daemon instance environment
- edit_file: tests/fake_daemon.py — Bind redact fixture to the daemon instance environment
- edit_file: tests/fake_daemon.py — Select the fixture handler from the daemon instance's own environment
- edit_file: tests/fake_daemon.py — Give each daemon instance its own fixture environment
- edit_file: tests/fake_daemon.py — Attach the daemon instance's fixture environment to each request
- edit_file: tests/fake_daemon.py — Let tests bind their fixture environment to the daemon at startup
- search_files: os\.environ @ tests/fake_daemon.py — Verify no request handler reads the ambient environment anymore
- read_file: tests/test_release_audit_session.py — Check delivery handler uses only its bound environment
- search_files: os\.environ @ tests/test_startup_history.py — Find startup history env use to bind fixture env
- read_file: tests/test_cli_extra.py — Read CLI extra setup for env binding
- read_file: tests/test_engine_confirmation.py — Read engine confirmation setup for env binding
- search_files: os\.environ|self\.env\[ @ tests/test_paste.py — Find paste env usage
- search_files: os\.environ|self\.env\[ @ tests/test_live_activity.py — Find live activity env usage
- search_files: os\.environ|self\.env\[ @ tests/test_live_order.py — Find live order env usage
- search_files: os\.environ|self\.env\[ @ tests/test_live_work.py — Find live work env usage
- search_files: os\.environ|self\.env\[ @ tests/test_prompt_echo.py — Find prompt echo env usage
- search_files: os\.environ|self\.env\[ @ tests/test_in_flight_indicator.py — Find in-flight indicator env usage
- read_file: tests/test_paste.py — Read paste test setup
- search_files: os\.environ|self\.env\[ @ tests/test_project.py — Find all project test environment mutations
- search_files: os\.environ|self\.env\[ @ tests/test_slash.py — Find all slash test environment mutations
- search_files: os\.environ|self\.env\[ @ tests/test_work_section.py — Find work section environment mutations
- search_files: os\.environ|self\.env\[ @ tests/test_work_as_it_moves.py — Find moving work environment mutations
- search_files: os\.environ|self\.env\[ @ tests/test_questions.py — Find questions environment mutations
- read_file: tests/test_work_as_it_moves.py — Read terminal moving work test setup
- read_file: tests/test_work_section.py — Read direct project switch test
- read_file: tests/test_questions.py — Read questions path env test
- read_file: tests/test_minimum_engine.py — Read second minimum engine class
- search_files: os\.environ|self\.env\[ @ tests/test_session_stream.py — Find session stream environment mutations
- edit_file: tests/test_actions.py — Bind the actions fixture environment to its daemon instance
- edit_file: tests/test_actions.py — Keep the original environment when a test opens more than one session
- edit_file: tests/test_proposal.py — Bind the proposal fixture environment to its daemon instance
- edit_file: tests/test_proposal.py — Keep the original environment when a test opens more than one session
- edit_file: tests/test_questions.py — Bind the questions fixture environment to its daemon instance
- edit_file: tests/test_questions.py — Keep the original environment when a test opens more than one session
- edit_file: tests/test_questions.py — Do not overwrite the saved environment after the session already set it
- edit_file: tests/test_minimum_engine.py — Bind the minimum-engine fixture environment to its daemon instance
- edit_file: tests/test_minimum_engine.py — Keep the original environment when the fixture is applied more than once
- edit_file: tests/test_session_stream.py — Bind the streaming fixture environment to its daemon instance
- edit_file: tests/test_cli.py — Bind the CLI fixture environment to its daemon instance
- edit_file: tests/test_cli_extra.py — Bind the CLI process fixture environment to its daemon instance
- edit_file: tests/test_engine_confirmation.py — Bind the confirmation fixture environment to its daemon instance
- edit_file: tests/test_conversation.py — Bind the conversation fixture environment to its daemon instance
- edit_file: tests/test_interactive.py — Bind the interactive fixture environment to its daemon instance
- edit_file: tests/test_localization.py — Bind the localization fixture environment to its daemon instance
- edit_file: tests/test_stub_contract.py — Bind the stub contract fixture environment to its daemon instance
- edit_file: tests/test_stub_contract.py — Keep the subprocess environment out of the process-wide environment
- edit_file: tests/test_cli_extra.py — Keep the subprocess environment out of the process-wide environment
- read_file: tests/test_startup_history.py — Read startup history answer fixture test
- read_file: tests/test_project.py — Read project fail toggle tests
- read_file: tests/test_project.py — Read project resolution error tests
- read_file: tests/test_task_list_view.py — Check task list view setup binding location
- edit_file: tests/test_paste.py — Bind the paste fixture environment to its daemon instance
- edit_file: tests/test_live_activity.py — Bind the live activity fixture environment to its daemon instance
- edit_file: tests/test_live_order.py — Bind the live order fixture environment to its daemon instance
- edit_file: tests/test_live_work.py — Bind the live work fixture environment to its daemon instance
- edit_file: tests/test_live_work.py — Mirror the chosen project into the daemon's own fixture environment
- edit_file: tests/test_live_work.py — Bind the captured stream fixture environment to its daemon instance
- edit_file: tests/test_prompt_echo.py — Bind the prompt echo fixture environment to its daemon instance
- edit_file: tests/test_in_flight_indicator.py — Bind the indicator fixture environment to its daemon instance
- read_file: tests/test_live_activity.py — Read live activity setup exact text
- read_file: tests/test_live_order.py — Read live order setup exact text
- read_file: tests/test_work_section.py — Read work section setup exact text
- read_file: tests/test_work_as_it_moves.py — Read moving case setup exact text
- edit_file: tests/test_live_activity.py — Bind the live activity fixture environment to its daemon instance
- edit_file: tests/test_live_order.py — Bind the live order fixture environment to its daemon instance
- edit_file: tests/test_work_section.py — Bind the work section fixture environment to its daemon instance
- edit_file: tests/test_work_section.py — Mirror the chosen project into the daemon's own fixture environment
- edit_file: tests/test_work_section.py — Mirror the test's project fixture into the daemon instance
- edit_file: tests/test_work_as_it_moves.py — Bind the moving work fixture environment to its daemon instance
- edit_file: tests/test_work_as_it_moves.py — Mirror the chosen project into the daemon's own fixture environment
- edit_file: tests/test_work_as_it_moves.py — Bind the terminal moving work fixture environment to its daemon instance
- edit_file: tests/test_task_list_view.py — Bind task list fixtures to the daemon instance and mirror payload updates
- edit_file: tests/test_slash.py — Bind the slash fixture environment to its daemon instance
- edit_file: tests/test_slash.py — Mirror the slash response fixture into the daemon instance
- edit_file: tests/test_slash.py — Mirror the cleared slash response fixture into the daemon instance
- edit_file: tests/test_project.py — Bind the project fixture environment to its daemon instance
- edit_file: tests/test_project.py — Mirror the project resolution failure fixture into the daemon instance
- edit_file: tests/test_project.py — Mirror the folder failure fixture into the daemon instance
- edit_file: tests/test_project.py — Mirror the source failure fixture into the daemon instance
- edit_file: tests/test_project.py — Mirror the folder failure fixture into the daemon instance
- edit_file: tests/test_project.py — Mirror the engine failure fixture into the daemon instance
- edit_file: tests/test_project.py — Mirror the operation failure fixture into the daemon instance
- edit_file: tests/test_startup_history.py — Bind the startup answer fixture to its daemon instance
- edit_file: tests/test_idle_session.py — Bind the idle session fixture environment to its daemon instance
- edit_file: tests/test_idle_session.py — Leave no in-flight or background session work behind when an idle session test ends
- edit_file: forgel_code/cli.py — Keep the released help description the client printed before
- edit_file: forgel_code/interactive.py — Show the owner the clear failure message instead of the structured envelope
- edit_file: forgel_code/interactive.py — Keep a read failure deduplicated by the same readable statement the owner sees
- read_file: forgel_code/interactive.py — Read interactive module header for helper placement
- edit_file: forgel_code/interactive.py — Provide a readable failure statement for the interactive session
- run: ['python3', '-m', 'unittest', 'tests.test_stub_contract', 'tests.test_cli_help_description', 'tests.test_actions.UnfinishedActionTest', 'tests.test_prompt_echo.TypingWhileTheEngineWorksTest', 'tests.test_proposal.UndecidedProposalTest'] — Verify the failure wording, help text and stub contract fixes
- run: ['python3', '-m', 'unittest', 'tests.test_cli', 'tests.test_cli_extra', 'tests.test_engine_confirmation', 'tests.test_project', 'tests.test_conversation', 'tests.test_localization', 'tests.test_slash', 'tests.test_task_list_view', 'tests.test_minimum_engine', 'tests.test_session_stream'] — Verify the env-bound daemon fixtures in the client suites
- context_page: obs-829 page 17 — List failures from the grouped test run
- context_page: obs-829 page 18 — List failures from the grouped test run
- context_page: obs-829 page 19 — List failures from the grouped test run
- read_file: tests/test_engine_confirmation.py — Read engine confirmation test helpers and assertions
- search_files: FORGEL_STUB|daemon\. @ tests/test_engine_confirmation.py — Check fixture keys used by confirmation tests
- edit_file: tests/test_engine_confirmation.py — Keep the engine log out of the daemon's fixture environment
- run: ['python3', '-m', 'unittest', 'tests.test_paste', 'tests.test_live_activity', 'tests.test_live_order', 'tests.test_live_work', 'tests.test_work_section', 'tests.test_work_as_it_moves', 'tests.test_startup_history', 'tests.test_idle_session', 'tests.test_in_flight_indicator', 'tests.test_interactive', 'tests.test_questions', 'tests.test_proposal', 'tests.test_actions', 'tests.test_prompt_echo', 'tests.test_engine_confirmation'] — Verify all session suites after binding fixtures and cleaning up background work
- search_files: \.submit\(|\.handle\(|\.speak\( @ tests — Find tests that start session requests directly
- search_files: interactive\.InteractiveSession\( @ tests — Locate every test-created interactive session to attach teardown
- edit_file: tests/fake_daemon.py — Provide a common teardown for tests that open an interactive session
- search_files: from tests\.fake_daemon import @ tests — List daemon harness imports to extend with close_session
- read_file: tests/test_in_flight_indicator.py — Read indicator session creation
- read_file: tests/test_live_activity.py — Read live activity session creation
- read_file: tests/test_live_order.py — Read live order session creation
- read_file: tests/test_work_section.py — Read work section session creation
- read_file: tests/test_work_as_it_moves.py — Read moving work session creation
- read_file: tests/test_paste.py — Read paste session creation
- read_file: tests/test_session_stream.py — Read session stream session helper
- read_file: tests/test_conversation.py — Read conversation session helper
- read_file: tests/test_minimum_engine.py — Read minimum engine session helper
- read_file: tests/test_project.py — Read project direct session helper
- read_file: tests/test_prompt_echo.py — Read prompt echo session setup
- read_file: tests/test_live_work.py — Read live work open helper
- edit_file: tests/test_actions.py — Import the session teardown helper
- edit_file: tests/test_actions.py — End every session request before the test finishes
- edit_file: tests/test_proposal.py — Import the session teardown helper
- edit_file: tests/test_proposal.py — End every session request before the test finishes
- edit_file: tests/test_questions.py — Import the session teardown helper
- edit_file: tests/test_questions.py — End every session request before the test finishes
- edit_file: tests/test_session_stream.py — Import the session teardown helper
- edit_file: tests/test_session_stream.py — End every session request before the test finishes
- edit_file: tests/test_conversation.py — Import the session teardown helper
- edit_file: tests/test_conversation.py — End every session request before the test finishes
- edit_file: tests/test_minimum_engine.py — Import the session teardown helper
- edit_file: tests/test_minimum_engine.py — End every session request before the test finishes
- edit_file: tests/test_paste.py — Import the session teardown helper
- edit_file: tests/test_paste.py — End every session request before the test finishes
- edit_file: tests/test_prompt_echo.py — Import the session teardown helper
- edit_file: tests/test_prompt_echo.py — End the session's request before the test finishes
- edit_file: tests/test_in_flight_indicator.py — Import the session teardown helper
- edit_file: tests/test_in_flight_indicator.py — End the session's request before the test finishes
- edit_file: tests/test_live_work.py — Import the session teardown helper
- edit_file: tests/test_live_work.py — End the session's request before the test finishes
- edit_file: tests/test_live_activity.py — Import the session teardown helper
- edit_file: tests/test_live_activity.py — End the session's request before the test finishes
- edit_file: tests/test_live_order.py — Import the session teardown helper
- edit_file: tests/test_live_order.py — End the session's request before the test finishes
- edit_file: tests/test_work_section.py — Import the session teardown helper
- edit_file: tests/test_work_section.py — End the session's request before the test finishes
- edit_file: tests/test_work_as_it_moves.py — Import the session teardown helper
- edit_file: tests/test_work_as_it_moves.py — End the session's request before the test finishes
- edit_file: tests/test_project.py — Import the session teardown helper
- edit_file: tests/test_project.py — End the direct session's request before the test finishes
- read_file: tests/test_interactive.py — Read interactive test direct session usage
- read_file: tests/test_interactive.py — Read interactive test quit handler session usage
- read_file: tests/test_live_activity.py — Read idle activity thread cleanup
- read_file: tests/test_live_work.py — Read captured stream session creation
- run: ['python3', '-m', 'unittest', 'tests.test_proposal', 'tests.test_questions', 'tests.test_actions', 'tests.test_prompt_echo', 'tests.test_in_flight_indicator', 'tests.test_live_work', 'tests.test_live_activity', 'tests.test_live_order', 'tests.test_work_section', 'tests.test_work_as_it_moves', 'tests.test_paste', 'tests.test_conversation', 'tests.test_session_stream', 'tests.test_idle_session', 'tests.test_engine_confirmation'] — Verify that no test leaves background session work for a later daemon test
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed', 'tests.test_redact', 'tests.test_redact_descriptor', 'tests.test_redact_french_joined', 'tests.test_redact_french_spanish', 'tests.test_retained_text', 'tests.test_no_daemon'] — Verify the installed release audit and handler-based daemon suites after fixture binding
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Verify the whole-session terminal audit suite after the harness changes
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Prove the whole repository suite passes in one run
- edit_file: tests/test_harness_isolation.py — Mirror the in-flight fixture into the daemon instance this check talks to
- search_files: FORGEL_STUB_SLEEP @ tests — Find any other direct fixture environment writes the bound daemon must see
- run: ['python3', '-m', 'unittest', 'tests.test_harness_isolation'] — Verify the harness isolation test after mirroring the sleep fixture
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Prove the whole repository suite passes in one run after the last fix
- recall: from 390 — Recover the previous attempt's changed-file list for the completion report
- recall: from 300 — Find the previous attempt's report with its changed files
- recall: from 224 — Find the previous attempt's summary or file list near its last step
