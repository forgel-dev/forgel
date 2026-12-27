# Task Review: Perform every client operation over the daemon HTTP API through the SDK

- Task: `20261226223742_perform-every-client-operation-over-the-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-27T11:28:31+00:00

## Summary

The change moves every Forgel Code client operation off the engine command line and onto the daemon's published HTTP API through the released `sdk` client library: the scripted commands (say, status, tasks, task, accept, rework, resume, pause, plan, history, projects, session, use) and the interactive session (message streaming, state reads, project resolution and selection, answering questions, interruption, live work feed, forwarded slash commands) all reach the daemon through `forgel_code/daemon.py`, while the engine binary is exercised only for its `version` report and the `daemon` life-cycle operations, enforced by `Engine.run`'s command allow-list. Same-machine use needs no configuration (the library reads the recorded daemon endpoint and per-user credential), a missing daemon is brought up through `daemon --ensure` and retried once, and an unreachable one fails promptly with a clear message. The dependency boundary is declared correctly (`pyproject.toml` adds `sdk>=0.1.0` as the single runtime requirement and the in-tree build backend republishes it in the wheel/sdist metadata), the client still imports no engine code, and the verification suite runs the client against a stand-in HTTP daemon that speaks the published contract instead of simulating the engine interface. The flagged test removal is properly replaced by two tests present in the change. QA and the task test command pass and no blocking defect was found.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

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

## Requirements

- **AC-1**: AC1 — Each operation of R1 returns, through the daemon channel, the same result the owner saw before, in both the scripted use and the interactive session. Check: the client's own verification.: pass — cli.operation_request and commands.request translate every intent into a documented daemon operation and documented parameters (verified against docs/daemon-api.md and the SDK's OPERATIONS table), and the stand-in daemon's own argv projection of each operation equals the argv the client sent before, so each scripted command renders the same result through render_human. The interactive session reads state, tasks, status, projects, session, project-for and answers through the same channel, and its parsers accept both the legacy and published result shapes (state/status, release object with id/title/status, project object with id/name).
- **AC-2**: AC2 — Each failure of R2 is reported as a clear structured failure naming what failed and the next action, including a daemon that does not answer and an operation the daemon refuses. Check: the client's own verification; the wording is judged by review.: pass — select_task reports a missing or ambiguous task with the next command to run; Daemon._unavailable states that the daemon is unavailable and how to start it, bounded by the SDK's connection timeout; missing_engine_command decides from the daemon's structured code (unsupported_operation etc.), never from message wording; compat.confirm keeps the minimum-version refusal with the install/upgrade line; an SDK operation failure carries its code, message and details into both the JSON envelope and the human error output. Wording names the daemon or the engine executable and the cause.
- **AC-3**: AC3 — On request the scripted use reports exactly one structured object per use, and a failure is signalled as a failure; without that request the output is human-readable text. Check: the client's own verification.: pass — cli.main prints render_human output by default and exactly one JSON object carrying command, project, ok and result or error under --json; failures, including argument-parse errors, exit non-zero; test_cli.py and test_cli_extra.py assert the single-line JSON shape, the failure signalling and the human output.
- **AC-4**: AC4 — The text the owner types reaches the daemon and starts the request there, with no use of the engine's interface to carry that message and no reading of text the engine prints for it, while a local daemon that is not running is still brought up as part of the life cycle. Check: the client's own verification.: pass — InteractiveSession.answer opens a daemon `say` stream carrying the typed text and declares context answer input; no engine process runs for the message and no printed engine text is parsed. Engine.run refuses any command outside {version, daemon}, so an engine call could not carry the message; test_no_daemon.test_client_operations_use_the_engine_only_for_version_and_lifecycle records that the only engine argv is `version --json` while the operation reaches the daemon, and a not-running local daemon is brought up through daemon --ensure and retried.
- **AC-5**: AC5 — The terminal interface, the two project modes and the slash-command suggestions behave as before on the new channel. Check: the client's own verification; presentation details are judged by review.: pass — Screen composition, region drawing, the two project modes (an explicit project shows only its own work; with no project every daemon message is shown unfiltered) and slash suggestions are unchanged in logic; project.resolve now asks the daemon's project-for operation; the existing interactive, slash, resize, redraw, questions, proposal, action, task-list and work-section suites are retained and run against the stand-in daemon. Review of the rendering code found no presentation change.
- **AC-6**: AC6 — No client operation is carried out by using the engine's interface or by reading text it prints; the engine's interface is exercised only for the local daemon's life cycle and the engine's own version report. Check: the client's own verification, and review.: pass — Engine.run's command allow-list permits only `version` and `daemon`; compat.confirm and the identity block use only `version`; daemon.py and interactive.py use only ensure_daemon (daemon --ensure); install.sh uses Engine.run only for daemon --status/--stop/--ensure. Every other operation goes through sdk.connect()/sdk.Client, and no code reads JSON printed by the engine for a client operation.
- **AC-7**: AC7 — With no daemon running, a same-machine operation makes a local daemon available and succeeds without configuration or a separate start step; with no daemon reachable and none makeable available, the client reports the failure promptly instead of hanging. Check: the client's own verification.: pass — Daemon._connect uses sdk.connect() with the SDK's automatic per-user local credential, calls engine.ensure_daemon() and retries once on a connection failure, and otherwise raises the bounded unavailable failure; the interactive session also ensures a daemon at start. test_no_daemon covers the recovery path and the prompt failure (under five seconds, with the actionable message) without configuration or a manual start step.
- **AC-8**: AC8 — On a same-machine run the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine below the supported minimum is refused with the clear report as before. Check: the client's own verification; the rendered identity is judged by review.: pass — interactive.run() sets session.engine_version from compat.confirm(engine), i.e. the engine's `version --json` report, and identity_lines prints the client version beside 'Engine <version>' (or the explicit unavailable line). engine_version_for_identity reads the same report through Engine.run(('version',)) inside the allow-list. An engine below MIN_ENGINE_VERSION yields the refusal with both versions and the install/upgrade instruction.
- **AC-9**: AC9 — The client's declared runtime requirements name the project's client library for the daemon API as the only new requirement and no other third-party package, and the client neither imports the engine nor reproduces its behaviour. Check: the client's own verification, and review.: pass — pyproject.toml declares dependencies = ["sdk>=0.1.0"] and only the `test` extra (pytest) beyond it; _build_backend.py republishes exactly that runtime requirement into the wheel and sdist metadata; no forgel_code module imports forgel and no engine behaviour is reproduced, with the daemon's structured results and failures consumed as published. Requires-Python was raised to >=3.11, which matches the SDK's own floor.
- **AC-10**: AC10 — The client's verification suites pass and prove the same behaviours against the daemon channel, and review confirms that no behaviour previously covered lost its coverage and that no check was removed, skipped or weakened. Check: the client's own verification, and review.: pass — The client's tests start tests/fake_daemon.py, a real loopback HTTP server speaking the published daemon API contract (handshake, operations, NDJSON streams, questions and answer input, interrupt, events) that the released SDK talks to; the engine stub is used only for the version report and lifecycle. All prior test modules are present and extended, and the declared checks (test_no_daemon, test_stub_contract, test_engine_confirmation) now assert the daemon request and the empty engine-argv list. The single flagged removal (test_runtime_dependencies_stay_empty) is justified and its named replacements (test_the_only_runtime_dependency_is_the_daemon_client_library and test_wheel_metadata_declares_the_one_runtime_dependency) are present; the remaining skipTest calls are pre-existing environmental guards. QA and the task test command pass.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The returned pass verdict is consistent with the recorded evidence: QA passed, the task test command passed, and every acceptance criterion is reported met with no blocking findings.
- Evidence relied on: {"checks": [{"command": "python3 -m unittest tests.test_no_daemon tests.test_paste tests.test_release_audit_session", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: AC1 — Each operation of R1 returns, through the daemon channel, the same result the owner saw before, in both the scripted use and the interactive session. Check: the client's own verification.", "**AC-2**: AC2 — Each failure of R2 is reported as a clear structured failure naming what failed and the next action, including a daemon that does not answer and an operation the daemon refuses. Check: the client's own verification; the wording is judged by review.", "**AC-3**: AC3 — On request the scripted use reports exactly one structured object per use, and a failure is signalled as a failure; without that request the output is human-readable text. Check: the client's own verification.", "**AC-4**: AC4 — The text the owner types reaches the daemon and starts the request there, with no use of the engine's interface to carry that message and no reading of text the engine prints for it, while a local daemon that is not running is still brought up as part of the life cycle. Check: the client's own verification.", "**AC-5**: AC5 — The terminal interface, the two project modes and the slash-command suggestions behave as before on the new channel. Check: the client's own verification; presentation details are judged by review.", "**AC-6**: AC6 — No client operation is carried out by using the engine's interface or by reading text it prints; the engine's interface is exercised only for the local daemon's life cycle and the engine's own version report. Check: the client's own verification, and review.", "**AC-7**: AC7 — With no daemon running, a same-machine operation makes a local daemon available and succeeds without configuration or a separate start step; with no daemon reachable and none makeable available, the client reports the failure promptly instead of hanging. Check: the client's own verification.", "**AC-8**: AC8 — On a same-machine run the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine below the supported minimum is refused with the clear report as before. Check: the client's own verification; the rendered identity is judged by review.", "**AC-9**: AC9 — The client's declared runtime requirements name the project's client library for the daemon API as the only new requirement and no other third-party package, and the client neither imports the engine nor reproduces its behaviour. Check: the client's own verification, and review.", "**AC-10**: AC10 — The client's verification suites pass and prove the same behaviours against the daemon channel, and review confirms that no behaviour previously covered lost its coverage and that no check was removed, skipped or weakened. Check: the client's own verification, and review."], "qa_status": "pass"}

## Test Removals

- line:def test_runtime_dependencies_stay_empty(self) -> None:

- tests/test_extras.py::PyprojectExtrasTest::test_runtime_dependencies_stay_empty: replaced -> tests/test_extras.py::PyprojectExtrasTest::test_the_only_runtime_dependency_is_the_daemon_client_library
- tests/test_extras.py::test_runtime_dependencies_stay_empty: replaced -> tests.test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library and tests.test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency
