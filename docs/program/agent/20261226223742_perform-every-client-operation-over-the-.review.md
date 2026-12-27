# Task Review: Perform every client operation over the daemon HTTP API through the SDK

- Task: `20261226223742_perform-every-client-operation-over-the-`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-27T02:07:25+00:00

## Summary

The move onto the daemon API through the SDK is largely complete and well structured: every one-shot and interactive client operation now travels over the loopback daemon API through `sdk`, `Engine.run` is fenced to the engine's `version` and `daemon` life-cycle operations, same-machine access auto-starts a local daemon and reports a bounded actionable failure, the startup identity and minimum-engine refusal are unchanged, and the client declares `sdk>=0.1.0` as its single new runtime requirement with no engine import. The change still fails its central requirement of yielding the results the owner saw before: the answer of an engine command the client forwards (`/plan`, `/status`, `/pause`, `/resume`, `/task`, `/use`, and the scripted `plan --milestone`) is read from the `command` result's `text` field, which the published daemon contract does not define — that result carries only `kind` and `exit_code`, the command's output arriving as streamed output pieces the non-streaming call discards (`src/forgel/daemon_api.py:terminal_frame` with `client_operation=False`; `forgel_code/interactive.py:6151` `forward_command` feeding `reply_text`, which renders `kind: command` / `exit_code: 0`). The client's own verification hides this because its stand-in daemon answers the `command` operation with a `text` the contract never produces (`tests/fake_daemon.py:426-430`), and the real-engine terminal check in `tests/test_paste.py:863` now passes on a daemon-unavailable failure instead of on the message reaching the engine.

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

- **AC-1**: AC1 — Each operation of R1 returns, through the daemon channel, the same result the owner saw before, in both the scripted use and the interactive session. Check: the client's own verification.: fail — say, status, tasks, task detail, accept/rework, plan, pause/resume, projects, session, history, project-for and use are mapped onto documented operations and return structured results. The forwarded engine commands do not: forgel_code/interactive.py:forward_command (line 6151) calls the non-streaming Daemon.call for the `command` operation and takes the answer from reply_text(payload), i.e. the result's `text`, while docs/daemon-api.md (`command`) and the real daemon (src/forgel/daemon_api.py:terminal_frame, client_operation=False) return only `kind: command` and `exit_code`, streaming the output as pieces sdk.Client.call discards. On a real daemon the owner sees 'kind: command / exit_code: 0' after /plan, /status, /pause, /resume, /task and /use. forgel_code/cli.py:operation_request (lines 220-228) has the same defect: `forgel-code plan --milestone ...` returns the bare command envelope instead of the plan result it returned before.
- **AC-2**: AC2 — Each failure of R2 is reported as a clear structured failure naming what failed and the next action, including a daemon that does not answer and an operation the daemon refuses. Check: the client's own verification; the wording is judged by review.: pass — select_task raises task_not_found / ambiguous_task with the next action; missing_engine_command classifies usage codes (unsupported_operation, unknown_action, ...) by structured code rather than message wording, so it is locale-independent; Daemon.operation_error maps the daemon's stable code, message and details; a daemon that does not answer yields 'the Forgel daemon is unavailable: ... Start the local daemon with `forgel daemon --ensure` and try again.'
- **AC-3**: AC3 — On request the scripted use reports exactly one structured object per use, and a failure is signalled as a failure; without that request the output is human-readable text. Check: the client's own verification.: pass — cli.main prints render_human lines by default and exactly one JSON object per use under --json (command, project, ok, result; ok:false with error and engine_error on failure) with a non-zero exit; parse errors and the ValueError from the request mapping still emit one object with exit 2.
- **AC-4**: AC4 — The text the owner types reaches the daemon and starts the request there, with no use of the engine's interface to carry that message and no reading of text the engine prints for it, while a local daemon that is not running is still brought up as part of the life cycle. Check: the client's own verification.: pass — interactive.py:5945 maps the typed text through commands.request("say", ...) and stream.py:715 opens sdk.Client.stream for it, consuming OutputPiece / AnswerInputRequest / OperationResult; no engine process carries the message (Engine.run refuses anything but version/daemon), and Daemon.stream brings a local daemon up via engine.ensure_daemon() before retrying.
- **AC-5**: AC5 — The terminal interface, the two project modes and the slash-command suggestions behave as before on the new channel. Check: the client's own verification; presentation details are judged by review.: fail — The regions, the two project modes, folder-based project resolution through the `project-for` operation and the slash suggestion list are preserved (tests/test_slash.py keeps the highlight and entry behaviour), but the reply the owner sees for an accepted slash command is not: forward_command shows only the `command` envelope's kind/exit_code instead of the command's answer (tests/e2e/run_client_terminal_e2e.py:112,6461 expects the answer 'Daemon resumed').
- **AC-6**: AC6 — No client operation is carried out by using the engine's interface or by reading text it prints; the engine's interface is exercised only for the local daemon's life cycle and the engine's own version report. Check: the client's own verification, and review.: pass — forgel_code/engine.py declares ENGINE_COMMANDS = {version, daemon} and run() raises for anything else; compat.confirm uses ('version',), ensure_daemon/daemon_status/stop_daemon use ('daemon', ...); grep for engine.run yields only compat.py:172, daemon.py:82/157/195 and interactive.py:6450.
- **AC-7**: AC7 — With no daemon running, a same-machine operation makes a local daemon available and succeeds without configuration or a separate start step; with no daemon reachable and none makeable available, the client reports the failure promptly instead of hanging. Check: the client's own verification.: pass — Daemon._connect retries once after engine.ensure_daemon() on sdk.DaemonUnavailableFailure/ConnectionFailure (a missing local endpoint surfaces as RefusedLocalAccessFailure, a DaemonUnavailableFailure) with nothing configured, and then raises the bounded, actionable failure; the SDK bounds connect and requests by DEFAULT_TIMEOUT (10 s).
- **AC-8**: AC8 — On a same-machine run the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine below the supported minimum is refused with the clear report as before. Check: the client's own verification; the rendered identity is judged by review.: pass — interactive.confirmed_engine reads compat.confirm (the engine's own `version` report) and feeds engine_version into identity_lines together with __version__; compat.confirm refuses an old, unconfirmed or unreadable engine with the existing messages, and cli.main confirms before any daemon work.
- **AC-9**: AC9 — The client's declared runtime requirements name the project's client library for the daemon API as the only new requirement and no other third-party package, and the client neither imports the engine nor reproduces its behaviour. Check: the client's own verification, and review.: pass — pyproject.toml declares dependencies = ["sdk>=0.1.0"] and only the `test` extra; _build_backend.py republishes Requires-Dist from that table with requires-python >= 3.11; tests/test_cli.py:NoEngineImportTest keeps the import allowlist to stdlib plus `sdk` and forbids engine imports. The removed test test_runtime_dependencies_stay_empty has its named replacement test_the_only_runtime_dependency_is_the_daemon_client_library present in the same attributed change.
- **AC-10**: AC10 — The client's verification suites pass and prove the same behaviours against the daemon channel, and review confirms that no behaviour previously covered lost its coverage and that no check was removed, skipped or weakened. Check: the client's own verification.: fail — The suites are rebuilt on a stand-in HTTP daemon reached only through sdk and no check was deleted or skipped, but the stand-in answers the `command` operation with a `text` the published contract does not define (`done` at tests/fake_daemon.py:427-430, and the canned FORGEL_STUB_STDOUT payload otherwise) and tests/test_slash.py:452-465 asserts on that invented field, so the forwarded-command behaviour is proven against a non-contract answer. tests/test_paste.py:RealEngineTerminalTest also now runs with FORGEL_CODE_NO_DAEMON=1 and a fresh HOME, so its message never reaches the installed engine and the check passes on 'the Forgel daemon is unavailable' while still claiming the message reached the engine.

## Blocking

- forgel_code/interactive.py (forward_command, line 6151) and forgel_code/cli.py (operation_request, lines 220-228): the answer of a forwarded engine command is read from the `command` result's `text`, which the published daemon contract does not define — the result carries only `kind` and `exit_code` and the output arrives as streamed pieces the non-streaming call discards. On a real daemon the owner sees only 'kind: command / exit_code: 0' after /plan, /status, /pause, /resume, /task and /use, and `forgel-code plan --milestone ...` yields a bare command envelope instead of the plan (AC-1, AC-5).
- tests/fake_daemon.py (lines 426-430 and the canned-payload branch of _stub_handler): the stand-in daemon returns a `text` field for the `command` operation that the daemon API contract does not produce, and tests/test_slash.py:452-465 relies on it, so the client's verification proves the forwarded-command behaviour against a non-contract answer (AC-10).
- tests/test_paste.py (RealEngineTerminalTest.setUp, line 863): with FORGEL_CODE_NO_DAEMON=1 and a fresh HOME the message can never reach the installed engine; the check passes on the daemon-unavailable failure rather than on the engine refusing the message, so a real-stack check lost its premise (AC-10).

## Verdict Gate

- Decision: agree
- Reason: The fail verdict is consistent with the recorded evidence: the client reads a `text` field from the `command` result although the daemon contract returns only `kind` and `exit_code` with streamed output, and the client's tests substitute a non-contract fake response and weaken a real-engine check, so AC-1, AC-5 and AC-10 fail despite the QA command passing.
- Evidence relied on: {"checks": [{"command": "python3 -m unittest discover -s tests", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: AC1 — Each operation of R1 returns, through the daemon channel, the same result the owner saw before, in both the scripted use and the interactive session. Check: the client's own verification.", "**AC-2**: AC2 — Each failure of R2 is reported as a clear structured failure naming what failed and the next action, including a daemon that does not answer and an operation the daemon refuses. Check: the client's own verification; the wording is judged by review.", "**AC-3**: AC3 — On request the scripted use reports exactly one structured object per use, and a failure is signalled as a failure; without that request the output is human-readable text. Check: the client's own verification.", "**AC-4**: AC4 — The text the owner types reaches the daemon and starts the request there, with no use of the engine's interface to carry that message and no reading of text the engine prints for it, while a local daemon that is not running is still brought up as part of the life cycle. Check: the client's own verification.", "**AC-5**: AC5 — The terminal interface, the two project modes and the slash-command suggestions behave as before on the new channel. Check: the client's own verification; presentation details are judged by review.", "**AC-6**: AC6 — No client operation is carried out by using the engine's interface or by reading text it prints; the engine's interface is exercised only for the local daemon's life cycle and the engine's own version report. Check: the client's own verification, and review.", "**AC-7**: AC7 — With no daemon running, a same-machine operation makes a local daemon available and succeeds without configuration or a separate start step; with no daemon reachable and none makeable available, the client reports the failure promptly instead of hanging. Check: the client's own verification.", "**AC-8**: AC8 — On a same-machine run the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine below the supported minimum is refused with the clear report as before. Check: the client's own verification; the rendered identity is judged by review.", "**AC-9**: AC9 — The client's declared runtime requirements name the project's client library for the daemon API as the only new requirement and no other third-party package, and the client neither imports the engine nor reproduces its behaviour. Check: the client's own verification, and review.", "**AC-10**: AC10 — The client's verification suites pass and prove the same behaviours against the daemon channel, and review confirms that no behaviour previously covered lost its coverage and that no check was removed, skipped or weakened. Check: the client's own verification, and review."], "qa_status": "pass"}
- Retained findings:
  - [1] forgel_code/interactive.py (forward_command, line 6151) and forgel_code/cli.py (operation_request, lines 220-228): the answer of a forwarded engine command is read from the `command` result's `text`, which the published daemon contract does not define — the result carries only `kind` and `exit_code` and the output arrives as streamed pieces the non-streaming call discards. On a real daemon the owner sees only 'kind: command / exit_code: 0' after /plan, /status, /pause, /resume, /task and /use, and `forgel-code plan --milestone ...` yields a bare command envelope instead of the plan (AC-1, AC-5). — The forwarded engine commands take their answer from `reply_text(payload)`, i.e. the `command` result's `text`, while the documented daemon `command` result carries only `kind` and `exit_code` and streams output as pieces. The non-streaming call therefore drops the command's output, causing /plan, /status, /pause, /resume, /task, /use and `plan --milestone` to show only the bare command envelope instead of the previous result. This supports the AC-1 and AC-5 failures. (evidence: Recorded verdict references `forgel_code/interactive.py:forward_command` (line 6151) reading `payload['text']`; `forgel_code/cli.py:operation_request` lines 220-228 returning `'command', {'argv': argv}` for `plan --milestone`; `docs/daemon-api.md` `command` contract; `src/forgel/daemon_api.py:terminal_frame` with `client_operation=False`; and the recorded QA run only passing because `tests/fake_daemon.py` supplies an invented `text`.)
  - [2] tests/fake_daemon.py (lines 426-430 and the canned-payload branch of _stub_handler): the stand-in daemon returns a `text` field for the `command` operation that the daemon API contract does not produce, and tests/test_slash.py:452-465 relies on it, so the client's verification proves the forwarded-command behaviour against a non-contract answer (AC-10). — The stand-in daemon fabricates a `text` field for the `command` operation, and `tests/test_slash.py` asserts on that field. That means the forwarded-command tests validate behavior against a response the real daemon contract does not produce, so the verification does not prove the required daemon-channel behavior and AC-10 is not met. (evidence: Recorded verdict cites `tests/fake_daemon.py:426-430` returning a `text` value for the `command` operation, `tests/test_slash.py:452-465` asserting on it, and the documented/real daemon behavior at `src/forgel/daemon_api.py:terminal_frame` returning only `kind` and `exit_code`.)
  - [3] tests/test_paste.py (RealEngineTerminalTest.setUp, line 863): with FORGEL_CODE_NO_DAEMON=1 and a fresh HOME the message can never reach the installed engine; the check passes on the daemon-unavailable failure rather than on the engine refusing the message, so a real-stack check lost its premise (AC-10). — `RealEngineTerminalTest` disables the daemon and uses a fresh HOME, so the typed message cannot reach the installed engine. The check therefore passes on the daemon-unavailable failure while still purporting to verify the message reaching the engine, which is a lost real-stack coverage implication and supports the AC-10 finding. (evidence: Recorded verdict cites `tests/test_paste.py` `RealEngineTerminalTest.setUp` line 863 setting `FORGEL_CODE_NO_DAEMON=1` with a fresh HOME, causing the run to pass on `'the Forgel daemon is unavailable'` rather than the engine's response.)

## Test Removals

- line:def test_runtime_dependencies_stay_empty(self) -> None:

- tests/test_extras.py::PyprojectExtrasTest::test_runtime_dependencies_stay_empty: replaced -> tests/test_extras.py::PyprojectExtrasTest::test_the_only_runtime_dependency_is_the_daemon_client_library
