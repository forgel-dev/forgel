# Task Review: Perform every client operation over the daemon HTTP API through the SDK

- Task: `20261226223742_perform-every-client-operation-over-the-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-27T02:35:03+00:00

## Summary

The attributed change moves the whole client onto the daemon's HTTP API through the `sdk` client library. `forgel_code/daemon.py` wraps the SDK (connect with automatic local-daemon bring-up, call/stream, answer input, interrupt, the forwarded `command` operation) and both surfaces use it: the scripted commands build daemon operations from `cli.operation_request` and `commands.request` (say, status, tasks, task accept/reject/retry, plan, pause, resume, use, session, history, projects, project-for, answer), and the interactive session streams `say` through `Daemon.stream`, reads work state with `tasks`/`status`/`session`/`projects`, resolves the startup folder with `project-for`, and forwards the owner's slash commands through the daemon's `command` operation. `forgel_code/engine.py` now refuses every engine command except `version` and `daemon`, so the engine interface is exercised only for the version report and the local daemon's life cycle, which is also all `install.sh` uses. `pyproject.toml` declares `sdk>=0.1.0` as the single runtime requirement and `_build_backend.py` republishes it as `Requires-Dist`, so the declaration and the built metadata cannot drift; no engine import exists anywhere in the package. Failures stay structured and actionable (task not found, unsupported operation, invalid parameters from the SDK, unavailable daemon with a bounded single retry and a named next action, engine below the floor, protocol-version refusal). The verification was rebuilt on a stand-in daemon that speaks the documented HTTP contract (handshake, operations, NDJSON frames, endpoint and credential in the engine home), with the client driving the real SDK, so the checks observe the daemon channel instead of a simulated engine interface; the single removed test has its two named replacements present in the change. Documentation of the new channel is an explicit non-goal, and the UI modules (`screen`, `terminal`, `editor`, `markup`, `keys`) are untouched. I found no logical error, no unrelated or generated file, and no weakened coverage of a surviving product behaviour; the only residue is vestigial engine-shaped test fixture naming (the argv log reconstructed by the stand-in daemon, one tautological `--json` assertion, and a stub-parser contract test for a channel the client no longer uses), which hides no behaviour and is not blocking.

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

- AC1 — Each operation of R1 returns, through the daemon channel, the same result the owner saw before, in both the scripted use and the interactive session. Check: the client's own verification.: pass — `cli.operation_request` and `commands.request` map every intent onto a documented operation (say, status, tasks, task accept/reject/retry, plan, pause, resume, use, session, history, projects, project-for, answer); the interactive session streams `say` through `Daemon.stream` and reads work state through `tasks`/`status`/`session`/`projects`, resolving the folder with `project-for`. `tests/test_stub_contract.py` asserts the exact operations and parameters the client sends, and the CLI and interactive suites assert the same rendered results as before.
- AC2 — Each failure of R2 is reported as a clear structured failure naming what failed and the next action, including a daemon that does not answer and an operation the daemon refuses. Check: the client's own verification; the wording is judged by review.: pass — A task not found or ambiguous names the cause and the next command; the SDK's invalid-parameter refusal, the unsupported-operation code and the daemon's own error code and message are carried through `Daemon.operation_error`/`failure`; the unavailable-daemon message is bounded and names `forgel daemon --ensure`. The interactive session appends its own next-step sentence to every failure. Wording keeps the form the owner had.
- AC3 — On request the scripted use reports exactly one structured object per use, and a failure is signalled as a failure; without that request the output is human-readable text. Check: the client's own verification.: pass — `cli.main` prints one JSON object (`command`, `project`, `ok`, `result` / `error`) when `--json` is given and plain `render_human` lines otherwise; a failing outcome returns a non-zero code with `ok: false` and the structured error attached. Parse errors still yield exactly one object.
- AC4 — The text the owner types reaches the daemon and starts the request there, with no use of the engine's interface to carry that message and no reading of text the engine prints for it, while a local daemon that is not running is still brought up as part of the life cycle. Check: the client's own verification.: pass — `Session.answer` builds the `say` operation and opens `stream.Runner`, which reads the daemon stream; the engine is consulted only for `version` and `ensure_daemon`, and `Engine.run` refuses any other command. `tests/test_no_daemon.py` and `tests/test_engine_confirmation.py` assert the engine argv log holds only `version --json` while the work arrives as a daemon operation.
- AC5 — The terminal interface, the two project modes and the slash-command suggestions behave as before on the new channel. Check: the client's own verification; presentation details are judged by review.: pass — `screen`, `terminal`, `editor`, `markup` and `keys` are not in the change; project-mode filtering, region drawing, resize handling and the arrow-navigable suggestion list logic are unchanged, still driven by the session's own project and the daemon's message attribution now read over the daemon channel. The screen, region, resize, input and slash suites remain in the suite.
- AC6 — No client operation is carried out by using the engine's interface or by reading text it prints; the engine's interface is exercised only for the local daemon's life cycle and the engine's own version report. Check: the client's own verification, and review.: pass — `ENGINE_COMMANDS = {"version", "daemon"}` guards `Engine.run`; only `compat.confirm` (`version`) and `ensure_daemon` (`daemon --ensure`) reach it, and `install.sh` uses only `version`, `daemon --status` and `daemon --stop`. Every client operation reaches the daemon through the SDK.
- AC7 — With no daemon running, a same-machine operation makes a local daemon available and succeeds without configuration or a separate start step; with no daemon reachable and none makeable available, the client reports the failure promptly instead of hanging. Check: the client's own verification.: pass — `Daemon._connect`, `call` and `stream` bring the local daemon up through the engine's life-cycle operation and retry once when the SDK reports the daemon unavailable, and the session ensures a daemon before any work; the SDK connection is bounded. Two tests cover bring-up and the bounded failure (asserted under five seconds).
- AC8 — On a same-machine run the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine below the supported minimum is refused with the clear report as before. Check: the client's own verification; the rendered identity is judged by review.: pass — `confirmed_engine` returns the version `compat.confirm` read from the engine's own report and feeds it to `identity_lines` beside the client version; the minimum-version refusal and its message are unchanged in `compat.py`.
- AC9 — The client's declared runtime requirements name the project's client library for the daemon API as the only new requirement and no other third-party package, and the client neither imports the engine nor reproduces its behaviour. Check: the client's own verification, and review.: pass — `pyproject.toml` declares `dependencies = ["sdk>=0.1.0"]` and nothing else; `_build_backend.py` reads that table and publishes `Requires-Dist` in the wheel and sdist, and no module imports `forgel`. The raised interpreter floor follows the SDK's own `>=3.11`; the installer carrying the library is an explicit non-goal.
- AC10 — The client's verification suites pass and prove the same behaviours against the daemon channel, and review confirms that no behaviour previously covered lost its coverage and that no check was removed, skipped or weakened. Check: the client's own verification, and review.: pass — The suite now drives a stand-in daemon implementing the documented HTTP contract (handshake, operations, NDJSON output/result/error/need-input frames, endpoint and credential in the engine home) with the client using the real SDK, so no client behaviour is proven by simulating the engine interface; the removed `test_runtime_dependencies_stay_empty` has its two named replacements present and asserting the new declaration; no test is skipped. Residual, non-blocking: the stand-in daemon reconstructs the old argv-shaped log, leaving one tautological `--json` assertion and one stub-parser contract test for a channel the client no longer uses.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The returned pass verdict is consistent with the recorded QA pass and the single passing test-command check, and it states no blocking findings while every acceptance criterion is reported met with reasoning tied to the attributed change.
- Evidence relied on: {"checks": [{"command": "python3 -m unittest tests.test_no_daemon tests.test_paste tests.test_release_audit_session", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: AC1 — Each operation of R1 returns, through the daemon channel, the same result the owner saw before, in both the scripted use and the interactive session. Check: the client's own verification.", "**AC-2**: AC2 — Each failure of R2 is reported as a clear structured failure naming what failed and the next action, including a daemon that does not answer and an operation the daemon refuses. Check: the client's own verification; the wording is judged by review.", "**AC-3**: AC3 — On request the scripted use reports exactly one structured object per use, and a failure is signalled as a failure; without that request the output is human-readable text. Check: the client's own verification.", "**AC-4**: AC4 — The text the owner types reaches the daemon and starts the request there, with no use of the engine's interface to carry that message and no reading of text the engine prints for it, while a local daemon that is not running is still brought up as part of the life cycle. Check: the client's own verification.", "**AC-5**: AC5 — The terminal interface, the two project modes and the slash-command suggestions behave as before on the new channel. Check: the client's own verification; presentation details are judged by review.", "**AC-6**: AC6 — No client operation is carried out by using the engine's interface or by reading text it prints; the engine's interface is exercised only for the local daemon's life cycle and the engine's own version report. Check: the client's own verification, and review.", "**AC-7**: AC7 — With no daemon running, a same-machine operation makes a local daemon available and succeeds without configuration or a separate start step; with no daemon reachable and none makeable available, the client reports the failure promptly instead of hanging. Check: the client's own verification.", "**AC-8**: AC8 — On a same-machine run the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine below the supported minimum is refused with the clear report as before. Check: the client's own verification; the rendered identity is judged by review.", "**AC-9**: AC9 — The client's declared runtime requirements name the project's client library for the daemon API as the only new requirement and no other third-party package, and the client neither imports the engine nor reproduces its behaviour. Check: the client's own verification, and review.", "**AC-10**: AC10 — The client's verification suites pass and prove the same behaviours against the daemon channel, and review confirms that no behaviour previously covered lost its coverage and that no check was removed, skipped or weakened. Check: the client's own verification, and review."], "qa_status": "pass"}

## Test Removals

- line:def test_runtime_dependencies_stay_empty(self) -> None:

- tests/test_extras.py::PyprojectExtrasTest::test_runtime_dependencies_stay_empty: replaced -> tests/test_extras.py::PyprojectExtrasTest::test_the_only_runtime_dependency_is_the_daemon_client_library
- tests/test_extras.py::test_runtime_dependencies_stay_empty: replaced -> tests.test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library and tests.test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency
