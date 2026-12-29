# Agent Run: Complete a remote daemon session in Forgel Code and keep the client repository's checks green

- Task: `20261229193413_complete-a-remote-daemon-session-in-forg`
- Status: `done`
- Repository: `code`
- Steps: 219
- Finished: 2026-12-29T23:10:46+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The failure fixture keeps publishing that the ended work is no longer running after the failure; the session, not the fixture, is responsible for naming the task a failed or interrupted request was working on.
- The name settled on is the task the session last saw as in progress during the request (from the live feed or the last work read), which matches the work block behaviour already shown for a same-machine session.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 219
- Estimated input tokens (all calls): 29660031
- Provider input/output tokens: 38670168 / 177385
- Provider cache hit/miss tokens: 38271360 / 398808
- Estimated prompt at the end: 155507 tokens
- State: not needed

## Specification (`docs/program/specs/20261229193413_complete-a-remote-daemon-session-in-forg.md`)

# Task Spec: Complete a remote daemon session in Forgel Code and keep the client repository's checks green

## Document Information

| Field | Value |
|-------|-------|
| Feature | Complete a remote daemon session in Forgel Code and keep the client repository's checks green |
| Project | — |
| Task | `20261229193413_complete-a-remote-daemon-session-in-forg` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-29T20:57:01+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A Forgel Code session opened against a remote daemon must give the owner the same completed experience as a session against a daemon on the same machine: the answer the remote daemon produces has to arrive as it is written, the request has to stay visible as in flight while it runs, and a question raised by the remote daemon's work has to appear to the owner and be answerable so that work does not stall on an invisible question. At the same time the client repository's own set of checks must complete fully green — every check passing, none failing, erroring, skipped or hidden — so the result is proven by the repository's own gate and not by a suite that conceals gaps.

**Outcome:** A Forgel Code session opened against a remote daemon completes the owner's request exactly as a same-machine session does: a typed message reaches that remote daemon and yields its answer, the answer text is on screen while the request is still running, the session shows the request as in flight and keeps the sent message visible for the whole time, and a question raised by the remote daemon is displayed with its own words, its ready-made options and a typed-answer form, and the owner's answer takes effect there so the asking work continues. The client repository's own set of checks then runs to completion with every check passing and none failing, erroring, skipped, marked as an expected failure, removed or weakened, including checks that cover this remote-session behaviour.

## Product Intent

Forgel Code is the real interactive terminal client of the Forgel product: the owner works with a daemon on another machine over the protected remote channel exactly as on the same machine, while the repository's checks truthfully prove each delivered behaviour instead of turning green through skipped or relaxed checks.

## User Experience

The owner starts Forgel Code pointed at a daemon on another machine by an explicit protected address and access token and types a message. The message stays on screen the whole time; as the remote daemon works, the answer appears progressively on the terminal and the session shows that a request is running. When the answer ends, the running indication leaves and the terminal settles on the complete answer. If the work needs a decision, the question appears on the terminal with its own words, the ready-made answers it offers and a form for the owner's own text; the owner picks or types an answer, it reaches the remote daemon for that question, the question leaves the screen and the asking work continues. Nothing on the owner's machine serves the session: no local daemon is started and no local work is recorded for it.

## Roadmap

—

## Goals

- A message typed in a Forgel Code session against a remote daemon yields that daemon's answer, with the answer text appearing while the request is still running.
- While the request runs, the session shows it as in flight and keeps the sent message visible; when the request ends, the running indication clears.
- A question raised by the remote daemon is displayed with its words, its offered answers and a typed-answer form, and the owner's answer takes effect on that daemon so the asking work continues.
- A remote session starts no local daemon, uses no local access record and records no local work.
- The client repository's own checks complete fully green with none skipped, removed or weakened, and cover the remote-session behaviour this task delivers.

## Non-Goals

- Changing the engine, the daemon contract or any engine-side behaviour; this task's change is confined to the client repository.
- Changing how a remote target is supplied, how access tokens are issued or revoked, or the already delivered refusals and statements for an incomplete target, a wrong or revoked token, an unprotected channel, disabled remote access, an unreachable daemon or an incompatible interface version.
- Changing the already delivered terminal behaviour of a same-machine session: screen regions, the work block under the input, concrete work actions, diffs, release history, markup rendering, typing responsiveness, slash commands, project modes, task screens and question screens.
- Changing work stages, gates, release policy or version assignment.
- Adding a new repository, a new client surface, a new messaging channel or a new invocation surface for the client.
- Rewriting user documentation as the substance of this task; documentation correctness stays a matter of reading the text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin UI over the engine's operations; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent verification, review and release approval stay in the engine. | Recorded user decision log, D-002 |
| — | D-004 and D-119: Forgel Code is a Python client installed as forgel-code, follows a Pareto 20/80 scope, imports nothing from the engine, and lives in the public repository code in the organisation forgel-dev. | Recorded user decision log, D-004, D-119 |
| — | D-118 and D-127: Client operations go through the daemon's published interface and its client library; the command line keeps only the daemon's own life-cycle operations. | Recorded user decision log, D-118, D-127 |
| — | D-019, D-020, D-051 and D-071: Real-terminal end-to-end verification is mandatory, must fail on a regression, and no stub, fake screen, recorded transcript or simulated input counts as evidence. | Recorded user decision log, D-019, D-020, D-051, D-071 |
| — | D-122: Every end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Recorded user decision log, D-122 |
| — | D-123 and D-143: Automated checks that read documentation files are forbidden; documentation correctness is established by reading the text. | Recorded user decision log, D-123, D-143 |
| — | D-156: A message sent in Forgel Code stays continuously visible; it must not disappear while the engine accepts it or starts work on it. | Recorded user decision log, D-156 |
| — | D-157: Any user message is taken up at the next completed step of whatever agent is working — one model call, one tool call or one command — at every stage of every agent. | Recorded user decision log, D-157 |
| — | D-158 and D-159: The current project, release and task sit in a two-line block below the input window, updated in real time with the task's concrete stage and the release's stages and task counts. | Recorded user decision log, D-158, D-159 |
| — | D-162: Changes concern Forgel Code mainly, and engine changes are permitted where they are needed for the release's goal. | Recorded user decision log, D-162 |

## Functional Requirements

- **FR-1**: R0 Remote answer: in a session opened against a remote daemon, a message the owner types and sends is carried to that remote daemon, and the answer the remote daemon produces for it is shown as it is written — the answer text becomes visible on the screen while the request is still running, and the screen ends with the complete answer when the request completes.
- **FR-2**: R1 Remote in-flight visibility: from the moment the owner sends the message until the request ends, the session shows the request as in flight with the same running indication a same-machine session shows, and the sent message stays visible on the screen for that whole time; the running indication disappears when the request ends, whether it completed, failed or was interrupted.
- **FR-3**: R2 Remote question: when the work of the remote daemon needs a decision from the owner — either while the owner's own request is running or while the session is waiting at the prompt with nothing sent — the session displays that question with its own words, every ready-made answer it offers and the form for the owner's own text, with the same single-choice, several-choice and typed-answer behaviour as a question of a same-machine session; the answer or choice the owner gives is delivered to the remote daemon for exactly that question, the asking work continues with that decision, and the question leaves the screen.
- **FR-4**: R3 No local service for a remote target: a session opened against a remote daemon starts no local daemon, uses no local access record and records no local work or local state for the session.
- **FR-5**: R4 Fully green checks: every check that the client repository's own set of checks collects runs in the repository's gate and ends with a passing outcome; no check ends as failing, erroring, skipped or an expected failure.
- **FR-6**: R5 Nothing removed or weakened: no existing check of the client repository is deleted, disabled, skipped, marked as an expected failure or rewritten to prove less than it proved before.
- **FR-7**: R6 Remote-session coverage in the checks: the client repository's own checks cover the behaviour this task delivers — the answer written as it arrives in a remote session, the request shown as in flight with the sent message staying visible, and the display of a question raised by the remote daemon with delivery of the owner's answer to that daemon — so the checks fail when any of that behaviour is absent or regresses.

## User Stories

- As the owner working with a daemon on another machine, I want my typed message to be answered with the answer appearing as it is written, so that a remote session behaves like a same-machine session.
- As the owner, I want to see that my request is running and that my message has not vanished while I wait, so that I trust the remote daemon is working on it.
- As the owner, I want a question the remote daemon raises to appear on my terminal with its options and an answer form and my answer to take effect there, so that remote work does not stall on an invisible question.
- As a maintainer, I want the client repository's checks to run fully green with no skipped or weakened check, so that the repository's gate tells the truth about what works.

## Acceptance Criteria

- **AC-1**: A0 In a session opened against a remote daemon, a typed message produces that daemon's answer and part of the answer text is on the screen before the request has ended, with the complete answer present once it has ended.
- **AC-2**: A1 While a request runs in a session opened against a remote daemon, the session shows the request as in flight and the sent message remains on the screen from sending until the request ends; after the request ends the running indication is gone.
- **AC-3**: A2 A question raised by the remote daemon — while a request runs and while the session waits at the prompt — is displayed with its own words, its offered answers and a typed-answer form, its single-choice, several-choice and typed-answer behaviour matches that of a same-machine question, the owner's answer takes effect on the remote daemon for that question, the asking work continues, and the question leaves the screen.
- **AC-4**: A3 A session opened against a remote daemon yields no locally started daemon, no local access record used and no locally recorded work, while the remote daemon performs the work.
- **AC-5**: A4 The client repository's own set of checks runs to completion with every check passing and no check reported as failing, erroring, skipped or an expected failure.
- **AC-6**: A5 No existing check of the client repository has been deleted, disabled, skipped, marked as an expected failure or weakened, and the checks covering the remote-session behaviour fail against a remote session in which the answer is not shown as it arrives, the request is not shown as in flight with the sent message visible, or a raised question is not displayed or its answer not delivered.

## Work Packages

### 1. A remote-daemon session completes the owner's request exactly as a same-machine session does
- R0 Remote answer: in a session opened against a remote daemon, a message the owner types and sends is carried to that remote daemon, and the answer the remote daemon produces for it is shown as it is written — the answer text becomes visible on the screen while the request is still running, and the screen ends with the complete answer when the request completes.
- R1 Remote in-flight visibility: from the moment the owner sends the message until the request ends, the session shows the request as in flight with the same running indication a same-machine session shows, and the sent message stays visible on the screen for that whole time; the running indication disappears when the request ends, whether it completed, failed or was interrupted.
- R2 Remote question: when the work of the remote daemon needs a decision from the owner — either while the owner's own request is running or while the session is waiting at the prompt with nothing sent — the session displays that question with its own words, every ready-made answer it offers and the form for the owner's own text, with the same single-choice, several-choice and typed-answer behaviour as a question of a same-machine session; the answer or choice the owner gives is delivered to the remote daemon for exactly that question, the asking work continues with that decision, and the question leaves the screen.
- R3 No local service for a remote target: a session opened against a remote daemon starts no local daemon, uses no local access record and records no local work or local state for the session.
- A0 In a session opened against a remote daemon, a typed message produces that daemon's answer and part of the answer text is on the screen before the request has ended, with the complete answer present once it has ended.
- A1 While a request runs in a session opened against a remote daemon, the session shows the request as in flight and the sent message remains on the screen from sending until the request ends; after the request ends the running indication is gone.
- A2 A question raised by the remote daemon — while a request runs and while the session waits at the prompt — is displayed with its own words, its offered answers and a typed-answer form, its single-choice, several-choice and typed-answer behaviour matches that of a same-machine question, the owner's answer takes effect on the remote daemon for that question, the asking work continues, and the question leaves the screen.
- A3 A session opened against a remote daemon yields no locally started daemon, no local access record used and no locally recorded work, while the remote daemon performs the work.

### 2. The client repository's own checks run fully green with nothing skipped, removed or weakened
- R4 Fully green checks: every check that the client repository's own set of checks collects runs in the repository's gate and ends with a passing outcome; no check ends as failing, erroring, skipped or an expected failure.
- R5 Nothing removed or weakened: no existing check of the client repository is deleted, disabled, skipped, marked as an expected failure or rewritten to prove less than it proved before.
- R6 Remote-session coverage in the checks: the client repository's own checks cover the behaviour this task delivers — the answer written as it arrives in a remote session, the request shown as in flight with the sent message staying visible, and the display of a question raised by the remote daemon with delivery of the owner's answer to that daemon — so the checks fail when any of that behaviour is absent or regresses.
- A4 The client repository's own set of checks runs to completion with every check passing and no check reported as failing, erroring, skipped or an expected failure.
- A5 No existing check of the client repository has been deleted, disabled, skipped, marked as an expected failure or weakened, and the checks covering the remote-session behaviour fail against a remote session in which the answer is not shown as it arrives, the request is not shown as in flight with the sent message visible, or a raised question is not displayed or its answer not delivered.

## End-to-end Scope

—

## Scope Boundaries

- Completing the owner's request in a Forgel Code session opened against a remote daemon: the answer arriving as it is written, the request shown as in flight with the sent message staying visible, and a question raised by the remote daemon displayed and answerable with the owner's answer taking effect there.
- Keeping a remote-target session free of any local service, local access record or locally recorded work while it serves the remote daemon.
- Making the client repository's own set of checks run fully green with no check failing, erroring, skipped, marked as an expected failure, removed or weakened, and with checks covering the remote-session behaviour of this task.
- Changing the engine, the daemon contract or any engine-side behaviour; this task's change is confined to the client repository.
- Changing how a remote target is supplied, how access tokens are issued or revoked, or the already delivered refusals and statements for an incomplete target, a wrong or revoked token, an unprotected channel, disabled remote access, an unreachable daemon or an incompatible interface version.
- Changing the already delivered terminal behaviour of a same-machine session: screen regions, the work block under the input, concrete work actions, diffs, release history, markup rendering, typing responsiveness, slash commands, project modes, task screens and question screens.
- Changing work stages, gates, release policy or version assignment.
- Adding a new repository, a new client surface, a new messaging channel or a new invocation surface for the client.
- Rewriting user documentation as the substance of this task; documentation correctness stays a matter of reading the text.

## Risks

- The gap in the remote session may lie in shared session machinery, where a fix can regress same-machine behaviour that today's checks guard only as far as their assertions reach.
- The real-terminal remote-daemon scenario does not currently assert the running indication while the request is in flight or a question raised by the remote daemon; those two behaviours rest on the client repository's own checks against a daemon speaking the published contract, so their real-terminal evidence is weaker than for the answer itself.
- When a check's precondition is absent from the gate environment, the requirement of a fully green run cannot be met by leaving the skip in place, and it may not be met at all by checks that by design run the real engine; this must be resolved on the check's premise without weakening what it proves.
- Reading remote state repeatedly while waiting, several simultaneous open connections and reconnection after a lost connection can make checks of in-flight visibility and question display timing-dependent, which the deterministic-outcome rule forbids.
- A remote session that silently falls back to local service when the remote connection fails would still produce a passing answer while violating the remote-target behaviour, so the checks must observe the local side as well as the remote one.
- Making the repository's checks green can tempt a fix that skips or relaxes a check whose premise is outdated; the acceptance forbids it, so the underlying premise must be corrected instead.

## Open Questions

- None.

## Assumptions

- A session opened against a remote daemon is reached through the client's delivered explicit remote target — a protected address and an access token — and the remote daemon is a daemon of this project speaking the published contract.
- The remote daemon's side of the contract, including its question records and its streamed answer events, is the already delivered engine-side behaviour; this task changes only what the client does with them.
- The client repository's gate environment provides the preconditions its conditional checks rely on — an installed engine where a check runs the real engine, the shells a check exercises, the interpreter features it compares — so the requirement of no skipped check is attainable without weakening any check.
- 'The answer arrives as it is written' means answer text is visible on the screen before the request has completed, not only in the final settled screen.
- 'A question raised by the remote daemon' covers both a question reported while the owner's request streams and a question the daemon still holds as pending and reports in the state read while the session waits at the prompt.
- Displaying a question's options, its several-choice marking and its typed-answer form follows the already delivered same-machine question behaviour; this task makes the remote path behave the same way.
- The terminal machinery that shows the in-flight indication, keeps the sent message visible and renders and answers questions is shared between a same-machine and a remote session, so the scenarios that exercise it on a same-machine session also guard it against regression.
- The real-terminal remote-daemon scenario in the engine repository is exercised by the environment against the client installed from this repository; this task does not modify that scenario, and the remote-session behaviours named here are proven by the client repository's own checks against a daemon speaking the published contract.

## Related Documents

- README.md
- docs/engine-contract.md
- CHANGELOG.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — 2026-12-29 — Initial specification for the client repository task: complete a remote-daemon session in Forgel Code and keep the client repository's checks green.
- 1.0.1 — 2026-12-29 — Rewritten as functional requirements only, with titled work packages and integer indices.


## Summary

Fixed the deterministic failure-settlement defect in the client session and kept the remote-session work from the previous attempt.

What failed: tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live timed out waiting for the section to show 'failed: a-1 acme entry point'; the terminal settled on the nameless 'the work failed' wording.

Root cause (found by tracing the real terminal session): a request that ends in failure names the task it was working on only while the session still holds that task. The session forgot it in two ways: `settle_section` relied on `running_task`, which the failure fixture's report of no work in progress cleared before the request settled, and in the release-audit scenario the live feed never reported the task as new (its state already said the task was running from the previous request and only a task removal happened), so `running_task` was never set for that request either. The later state read then returned an empty task list and the section redrew without a name.

Change in forgel_code/interactive.py:
- the session now remembers the task it watched as in progress while the current work runs (`worked_task`), recorded wherever the running task is taken from the live feed or the work read, and cleared when the next work starts or the project changes;
- new `working_task_name()` returns the task the session holds as in progress from its running task, the last work read, or the live feed state;
- `settle_section` settles a failed or interrupted request on the name of the task the work was doing, taken from the running task, the watched task, or the task the work last showed as in progress, so event ordering no longer decides the settlement. The section still states the failure without naming the task as in progress.

Tests: added tests.test_live_work.SettledOutcomeTest.test_a_report_of_no_work_before_the_failure_keeps_the_failed_task_named, which reports the task in progress, then reports no work in progress while the request still runs, then settles the failure, and requires 'failed: t-3 publish the release' with no 'in progress' row. No existing check was removed, skipped or weakened.

Verification: `python3 -m unittest tests.test_remote_target tests.test_release_audit_session` ran green twice consecutively (42 tests each, 116.8 s and 123.5 s); `python3 -m unittest tests.test_live_work tests.test_remote_target tests.test_release_audit_session` green (67 tests); the repository gate `python3 -m unittest discover -s tests` green (1352 tests, 0 failures, 0 errors, 0 skipped).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `forgel_code/interactive.py`
- `tests/delivery_engine.py`
- `tests/fake_daemon.py`
- `tests/test_live_work.py`
- `tests/test_release_audit_session.py`
- `tests/test_remote_target.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-c", "import socket; print(socket.getaddrinfo('localhost', 80, type=socket.SOCK_STREAM))"]` → exit 0
- `["python3", "-c", "import os, sys; print('PYTHONPATH=', os.environ.get('PYTHONPATH')); import importlib.util; s=importlib.util.find_spec('sitecustomize'); print(s); import sitecustomize; print(sitecustomize.__file__)"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(sdk.__file__); print(getattr(sdk,'__version__',None)); print([n for n in dir(sdk) if not n.startswith('_')]); print([n for n in dir(sdk.Client) if not n.startswith('_')])"]` → exit 0
- `["python3", "-c", "import inspect, sdk; import sdk.client as cl; print(inspect.getsource(cl.Client.stream)); print(inspect.getsource(cl.OperationStream))"]` → exit 0
- `["python3", "-c", "import inspect, sdk.client as cl; print(inspect.getsource(cl._stream))"]` → exit 0
- `["python3", "-c", "import inspect, sdk.connection as c; print(inspect.getsource(c._establish_remote)); print(inspect.getsource(c._open_tcp)); print(inspect.getsource(c._open_tls))"]` → exit 1
- `["python3", "-c", "import inspect, sdk.client as cl; print(inspect.getsource(cl._prepare_invocation)); import sdk.connection as c; print(inspect.getsource(c.Connection._post_stream)); print(inspect.getsource(c.Connection._open))"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_remote_target", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_remote_target.RemoteInteractiveTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_remote_target", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_remote_target", "tests.test_release_audit_session"]` → exit 1
- `["python3", "_debug_fail.py"]` → exit 0
- `["python3", "_debug_fail.py"]` → exit 0
- `["python3", "_debug_fail.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 1
- `["tail", "-120", "_debug_trace.log"]` → exit 0
- `["rm", "-f", "_debug_trace.log"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 1
- `["tail", "-60", "_debug_trace.log"]` → exit 0
- `["grep", "-n", "-E", "SETTLE|EVENT|FEEDSTART|FEED snapshot", "_debug_trace.log"]` → exit 0
- `["grep", "-n", "-E", "active=True", "_debug_trace.log"]` → exit 0
- `["grep", "-n", "_capture_operation", "tests/fake_daemon.py"]` → exit 0
- `["grep", "-n", "-A", "25", "def _event_env", "tests/fake_daemon.py"]` → exit 0
- `["grep", "-rn", "the work failed\\|the work was interrupted\\|section_failed_alone", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_work_block", "tests.test_work_section", "tests.test_work_as_it_moves", "tests.test_work_history_and_diffs"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_remote_target", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_remote_target", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "_debug", "forgel_code", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_remote_target", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_remote_target", "tests.test_release_audit_session"]` → exit 0

## Final Test Output

```
running tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_start"}
passed tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged (2.490s)
FORGEL_TEST_EVENT {"duration": 2.48985, "status": "passed", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_start"}
running tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs
passed tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs (2.476s)
FORGEL_TEST_EVENT {"duration": 2.476424, "status": "passed", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing
passed tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing (2.469s)
running tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown
FORGEL_TEST_EVENT {"duration": 2.469457, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown (1.270s)
FORGEL_TEST_EVENT {"duration": 1.269661, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves
passed tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves (2.479s)
FORGEL_TEST_EVENT {"duration": 2.478862, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives (2.478s)
FORGEL_TEST_EVENT {"duration": 2.477578, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it (2.478s)
running tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work
FORGEL_TEST_EVENT {"duration": 2.478266, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work (2.475s)
FORGEL_TEST_EVENT {"duration": 2.474632, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached
passed tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached (2.473s)
FORGEL_TEST_EVENT {"duration": 2.473279, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached
passed tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached (0.000s)
running tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display
passed tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.9e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_finish"}
running tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own
passed tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own (0.000s)
running tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached
passed tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached (0.000s)
running tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated
passed tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it
passed tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
passed tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000162, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work
passed tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work (0.000s)
running tests.test_live_work.SettledOutcomeTest.test_a_report_of_no_work_before_the_failure_keeps_the_failed_task_named
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_a_report_of_no_work_before_the_failure_keeps_the_failed_task_named", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_a_report_of_no_work_before_the_failure_keeps_the_failed_task_named (0.059s)
running tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it
FORGEL_TEST_EVENT {"duration": 0.05859, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_a_report_of_no_work_before_the_failure_keeps_the_failed_task_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it (2.487s)
FORGEL_TEST_EVENT {"duration": 2.48652, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome
passed tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome (3.697s)
FORGEL_TEST_EVENT {"duration": 3.697306, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_finish"}
running tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed (1.273s)
FORGEL_TEST_EVENT {"duration": 1.273317, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted
passed tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted (20.356s)
FORGEL_TEST_EVENT {"duration": 20.356183, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_finish"}
running tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_start"}
passed tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000224, "status": "passed", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_start"}
running tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are
passed tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are (2.477s)
FORGEL_TEST_EVENT {"duration": 2.477488, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
running tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
passed tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (2.471s)
FORGEL_TEST_EVENT {"duration": 2.471211, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104274, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins
passed tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105425, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation (0.156s)
FORGEL_TEST_EVENT {"duration": 0.156072, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104469, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token
passed tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token (0.156s)
FORGEL_TEST_EVENT {"duration": 0.15603, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly
passed tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly (0.154s)
FORGEL_TEST_EVENT {"duration": 0.154428, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token (0.156s)
FORGEL_TEST_EVENT {"duration": 0.155937, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged (0.363s)
FORGEL_TEST_EVENT {"duration": 0.363014, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named (0.207s)
FORGEL_TEST_EVENT {"duration": 0.206707, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon (0.105s)
running tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent
FORGEL_TEST_EVENT {"duration": 0.104625, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104546, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement
passed tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement (0.562s)
FORGEL_TEST_EVENT {"duration": 0.562145, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target (0.611s)
FORGEL_TEST_EVENT {"duration": 0.610889, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target (1.067s)
FORGEL_TEST_EVENT {"duration": 1.066967, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message (0.760s)
FORGEL_TEST_EVENT {"duration": 0.759995, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message (0.155s)
FORGEL_TEST_EVENT {"duration": 0.15468, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks (0.203s)
FORGEL_TEST_EVENT {"duration": 0.203426, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind (0.208s)
FORGEL_TEST_EVENT {"duration": 0.207513, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form (0.204s)
FORGEL_TEST_EVENT {"duration": 0.20401, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives (0.965s)
FORGEL_TEST_EVENT {"duration": 0.965098, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost (0.256s)
FORGEL_TEST_EVENT {"duration": 0.255692, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers (0.154s)
FORGEL_TEST_EVENT {"duration": 0.154394, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer (0.155s)
FORGEL_TEST_EVENT {"duration": 0.154924, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable
passed tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable (0.461s)
FORGEL_TEST_EVENT {"duration": 0.460924, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable", "type": "test_finish"}
running tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused", "type": "test_start"}
passed tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000706, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request", "type": "test_start"}
running tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request
passed tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request (0.018s)
running tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action
FORGEL_TEST_EVENT {"duration": 0.017958, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action", "type": "test_start"}
passed tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003387, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback", "type": "test_start"}
running tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback
passed tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000146, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words (5.413s)
FORGEL_TEST_EVENT {"duration": 5.413227, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown (5.228s)
FORGEL_TEST_EVENT {"duration": 5.228241, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent (4.832s)
FORGEL_TEST_EVENT {"duration": 4.832172, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_start"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting
forgel answer: no question with id q-next-release
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting (4.885s)
FORGEL_TEST_EVENT {"duration": 4.88503, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once (5.795s)
FORGEL_TEST_EVENT {"duration": 5.79549, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_start"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered (4.926s)
FORGEL_TEST_EVENT {"duration": 4.925553, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered (4.778s)
FORGEL_TEST_EVENT {"duration": 4.77821, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project (7.873s)
FORGEL_TEST_EVENT {"duration": 7.873398, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour (10.911s)
FORGEL_TEST_EVENT {"duration": 10.910547, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in (5.232s)
FORGEL_TEST_EVENT {"duration": 5.232327, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words (4.824s)
FORGEL_TEST_EVENT {"duration": 4.824137, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message (6.973s)
FORGEL_TEST_EVENT {"duration": 6.973152, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live (33.815s)
FORGEL_TEST_EVENT {"duration": 33.815078, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn (4.935s)
FORGEL_TEST_EVENT {"duration": 4.934769, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_finish"}

----------------------------------------------------------------------
Ran 67 tests in 171.925s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 67, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: def fail_the_work @ tests/delivery_engine.py — find the failing fixture handler
- search_files: end in failure|failed:|section_failed @ tests/test_release_audit_session.py — locate the failing assertion
- read_file: tests/delivery_engine.py — read fail_the_work handler
- read_file: tests/test_release_audit_session.py — read the failing assertion context
- search_files: running_task|work_outcome|settle_section @ forgel_code/interactive.py — find running_task handling
- read_file: forgel_code/interactive.py — read settle_section
- read_file: forgel_code/interactive.py — read running_task update path
- read_file: forgel_code/interactive.py — read section_lines composition
- read_file: forgel_code/interactive.py — read other running_task update path around 8206
- search_files: def work_section @ forgel_code/screen.py — find work_section
- search_files: def work_section @ forgel_code — find work_section
- read_file: forgel_code/interactive.py — read work_section rendering
- search_files: no task under way|block_lines @ forgel_code/interactive.py — find block lines rendering
- read_file: forgel_code/interactive.py — read block_lines
- read_file: forgel_code/interactive.py — read request settling path
- read_file: forgel_code/interactive.py — read the second settling path
- search_files: def publish|def emit|DELIVERY_LIVE_STATE|def record @ tests/delivery_engine.py — find publish and emit helpers
- read_file: tests/delivery_engine.py — read publish/emit implementation
- search_files: DELIVERY_LIVE_STATE|live_state @ tests — find how the feed reads live state
- search_files: def start_work_feed|def stop_work_feed|def work_feed|def read_daemon_work @ forgel_code/interactive.py — locate work feed machinery
- read_file: forgel_code/interactive.py — read work feed start/stop and follow loop
- read_file: tests/test_release_audit_session.py — read fixture wiring of the delivery engine
- read_file: tests/test_release_audit_session.py — read the delivery handler building feed state
- search_files: DELIVERY|live|live_state|tasks @ tests/fake_daemon.py — see how the fake daemon feeds work state
- read_file: tests/fake_daemon.py — read snapshot capture and feed delivery logic
- read_file: forgel_code/interactive.py — read answer() loop applying feed events during request
- search_files: failed: |interrupted: |work_failed @ tests — find existing expectations around failure settlement
- read_file: tests/test_live_work.py — read existing failure/interruption live-work tests
- read_file: tests/fake_daemon.py — read fake daemon live work handler fail path
- read_file: tests/test_live_work.py — read the live-work fail test
- read_file: forgel_code/interactive.py — read refresh() beginning
- search_files:     def refresh\( @ forgel_code/interactive.py — find refresh definition
- read_file: forgel_code/interactive.py — read refresh()
- search_files: def state_snapshot|def show_state @ forgel_code/interactive.py — locate state_snapshot and show_state
- read_file: forgel_code/interactive.py — read state_snapshot and show_state
- search_files: def read_work|def read_daemon_work|def sync_work @ forgel_code/interactive.py — locate read_work and sync_work
- read_file: forgel_code/interactive.py — read read_work
- read_file: forgel_code/interactive.py — read state fields init
- read_file: forgel_code/interactive.py — read reset location 5161
- read_file: forgel_code/interactive.py — read resets at 9147 and 9196
- read_file: forgel_code/interactive.py — exact text for settle_section edit
- read_file: forgel_code/interactive.py — exact text for running_task set in follow_project_work
- read_file: forgel_code/interactive.py — exact text for running_task set in follow_work
- read_file: forgel_code/interactive.py — exact text for running_task set in apply_feed_display
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- read_file: tests/test_live_work.py — read LiveCase session setup
- search_files: def apply_feed_snapshot|def apply_feed_event|def feed_project_state @ forgel_code/interactive.py — read feed application entry points
- read_file: forgel_code/interactive.py — read apply_feed_snapshot
- read_file: tests/test_live_work.py — read LiveCase helpers
- search_files: def feed_task_entries @ forgel_code/work_feed.py — check task entry field names for feed snapshot
- search_files: def feed_task_entries|def project_key @ forgel_code — find feed_task_entries definition
- read_file: forgel_code/interactive.py — read feed_task_entries
- read_file: forgel_code/project.py — read project_key
- edit_file: tests/test_live_work.py
- run: ['python3', '-m', 'unittest', 'tests.test_live_work', '-v'] — verify the new deterministic unit test and existing live work tests
- run: ['python3', '-m', 'unittest', 'tests.test_remote_target', 'tests.test_release_audit_session'] — first consecutive run of the declared task check command
- read_file: tests/delivery_engine.py — read delivery engine command handling: tasks, status, say
- read_file: tests/fake_daemon.py — read the fake daemon subscription polling loop
- search_files: apply_feed_display\( @ forgel_code/interactive.py — find callers of apply_feed_display
- read_file: forgel_code/interactive.py — read apply_feed_event to see how progress updates tasks
- read_file: tests/fake_daemon.py — read remainder of subscription loop
- search_files: stop_work_feed|start_work_feed @ forgel_code/interactive.py — find where the feed is started and stopped
- read_file: forgel_code/interactive.py — identify the method stopping the work feed
- search_files: def feed_activity_event|def apply_feed_activity @ forgel_code/interactive.py — find feed_activity_event and apply_feed_activity
- read_file: forgel_code/interactive.py — read feed_activity_event
- read_file: forgel_code/interactive.py — read apply_feed_activity
- search_files: def feed_event_tasks @ forgel_code/interactive.py — find feed_event_tasks
- read_file: forgel_code/interactive.py — read feed_event_tasks
- search_files: def feed_progress_task @ forgel_code/interactive.py — find feed_progress_task
- read_file: forgel_code/interactive.py — read feed_progress_task
- read_file: tests/test_release_audit_session.py — read test setup flow before the failing step
- search_files:     def settle\(|def finish_actions @ forgel_code/interactive.py — find settle()
- read_file: forgel_code/interactive.py — read settle()
- search_files: def start_daemon @ tests/fake_daemon.py — find start_daemon signature
- read_file: tests/fake_daemon.py — read start_daemon
- bash: cd /Users/okalistratov/Documents/sites/code && python3 - <<'EOF'
import os, sys, json, time, tempfile
sys.path.insert(0, '.')
from pathlib import Path
from tests import test_release_audit_session as R
from tests.fake_daemon import start_daemon, close_session
from tests.test_live_work import Screen
from forgel_code.engine import Engine
from forgel_code.session import Session
from forgel_code.terminal import Terminal
from forgel_code import interactive

class Dummy:
    def __init__(self):
        self.cleanups = []
        self.addCleanup = self.cleanups.append

tmp = Path(tempfile.mkdtemp())
obs = tmp / "obs"; obs.mkdir()
workplace = obs / "workplace"; workplace.mkdir()
env = dict(os.environ)
env.update({
    "NO_COLOR": "1",
    "FORGEL_CODE_HOME": str(tmp / "session"),
    "DELIVERY_ENGINE_VERSION": "0.5.0",
    "DELIVERY_SAY_LOG": str(obs / "say.log"),
    "DELIVERY_ANSWER_LOG": str(obs / "answer.log"),
    "DELIVERY_OPEN_MARKER": str(obs / "open"),
    "DELIVERY_LIVE_STATE": str(obs / "live.json"),
    "DELIVERY_QUESTIONS": str(obs / "questions.json"),
    "DELIVERY_PROJECTS": str(obs / "projects.json"),
    "DELIVERY_FOLDER_PROJECT": "acme",
    "FORGEL_CODE_TIMEOUT": "60",
})
os.environ.update(env)
dummy = Dummy()
daemon = start_daemon(dummy, tmp / "home", handler=R.delivery_handler(env), env=env)
os.environ["FORGEL_HOME"] = str(daemon.home)
size = (100, 100)
screen = Screen(*size)
session = interactive.InteractiveSession(
    Engine("/bin/false"),
    Session(tmp / "session" / "session.json"),
    screen, screen,
    terminal=Terminal(screen, screen, size=size),
)
session.resolve_active_project()
session.refresh()
print("project", session.project, "entries", session.work_entries)
session.submit("fail the work")
seen = set()
start = time.monotonic()
while time.monotonic() - start < 8:
    time.sleep(0.05)
    key = (session.running_task, session.worked_task, session.work_outcome, tuple(session.section))
    if key not in seen:
        seen.add(key)
        print("%.2f" % (time.monotonic()-start), key, "entries=", [(t.get('id'), t.get('state') or t.get('status')) for t in session.work_entries])
close_session(session)
for fn in dummy.cleanups: fn()
EOF — reproduce the release-audit failure ordering in a scripted session
- write_file: _debug_fail.py — temporary debug script to observe the failure settlement ordering
- run: ['python3', '_debug_fail.py'] — run the debug script
- write_file: _debug_fail.py — extend debug script with full preceding sequence
- run: ['python3', '_debug_fail.py'] — run full-sequence debug
- write_file: _debug_fail.py — rewrite debug script with proper idling between steps
- run: ['python3', '_debug_fail.py'] — run the sequenced debug script
- search_files: class TerminalSession|def start\(|stderr @ tests/test_release_audit_session.py — find TerminalSession subprocess wiring
- search_files: def terminal_environment|def installed @ tests/test_release_audit_installed.py — check env construction
- read_file: tests/test_release_audit_installed.py — read installed() and terminal_environment()
- read_file: forgel_code/interactive.py — read interrupt method start
- search_files: def interrupt @ forgel_code/stream.py — read stream Runner interrupt
- read_file: forgel_code/stream.py — read Runner.interrupt
- read_file: forgel_code/interactive.py — get exact settle_section text for temp trace edit
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live'] — run the failing test with temporary tracing
- run: ['python3', '-c', "import sys; data=open('/Users/okalistratov/Documents/sites/code/_debug_trace.log').read().splitlines(); print(len(data)); print('\n'.join(data[-120:]))"] — inspect the tail of the trace log
- run: ['tail', '-120', '_debug_trace.log'] — inspect the tail of the trace log
- search_files: def drain_work_reports|def apply_work_report @ forgel_code/interactive.py — find work report application during request
- read_file: forgel_code/interactive.py — read drain_work_reports/apply_work_report
- read_file: forgel_code/interactive.py — read the tail of read_work
- search_files: LIVE_STATE_INTERVAL|IDLE_STATE_INTERVAL @ forgel_code — check live state polling intervals
- search_files: def stop\(|def running\(|def drain\(|class WorkFeed @ forgel_code/work_feed.py — inspect WorkFeed lifecycle
- read_file: forgel_code/interactive.py — get drain_work_feed text for temp tracing
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- run: ['rm', '-f', '_debug_trace.log'] — clear the trace log before re-running
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live'] — re-run failing test with feed tracing
- run: ['tail', '-60', '_debug_trace.log'] — inspect trace tail including events and drains
- run: ['grep', '-n', '-E', 'SETTLE|EVENT|FEEDSTART|FEED snapshot', '_debug_trace.log'] — see all non-empty-drain trace lines
- run: ['grep', '-n', '-E', 'active=True', '_debug_trace.log'] — check drains during the active request
- run: ['grep', '-n', '_capture_operation', 'tests/fake_daemon.py'] — find _capture_operation
- read_file: tests/fake_daemon.py — read _capture_operation
- run: ['grep', '-n', '-A', '25', 'def _event_env', 'tests/fake_daemon.py'] — read _event_env
- read_file: forgel_code/interactive.py — read feed_project_state
- read_file: tests/test_release_audit_session.py — read section extraction and assert_compact helpers
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- delete_file: _debug_fail.py — remove temporary debug script
- delete_file: _debug_trace.log — remove temporary trace log
- edit_file: forgel_code/interactive.py
- run: ['grep', '-rn', 'the work failed\\|the work was interrupted\\|section_failed_alone', 'tests'] — find tests expecting the outcome-with-no-name wording
- run: ['python3', '-m', 'unittest', 'tests.test_live_work', 'tests.test_work_block', 'tests.test_work_section', 'tests.test_work_as_it_moves', 'tests.test_work_history_and_diffs'] — check work section tests after the settlement change
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live'] — verify the previously failing release-audit live-progress test
- run: ['python3', '-m', 'unittest', 'tests.test_remote_target', 'tests.test_release_audit_session'] — first consecutive run of the declared check command
- run: ['python3', '-m', 'unittest', 'tests.test_remote_target', 'tests.test_release_audit_session'] — second consecutive run of the declared check command
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — run the repository gate to confirm the product change regresses nothing
- run: ['grep', '-rn', '_debug', 'forgel_code', 'tests'] — confirm no debug leftovers remain in source or tests
- run: ['python3', '-m', 'unittest', 'tests.test_live_work', 'tests.test_remote_target', 'tests.test_release_audit_session'] — confirm the declared test command covering the new test and the task checks passes
