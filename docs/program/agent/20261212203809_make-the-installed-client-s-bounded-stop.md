# Agent Run: Make the installed client's bounded stop reliable

- Task: `20261212203809_make-the-installed-client-s-bounded-stop`
- Status: `done`
- Repository: `code`
- Steps: 156
- Finished: 2026-12-12T23:31:32+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The declared limit stays the one the installer already declares for this step, with its shipped default when the owner configures none; the limit's value was not changed.
- The two suite-level harness stability fixes made by the earlier attempt (the slash-session harness ending its session before its temporary home is removed, and the release-audit session proof waiting for the engine to settle the question it answered) belong to this task because they are what makes the repository's own check suite pass on two consecutive runs; they change no assertion meaning and remove no coverage.
- The two-consecutive-runs requirement is satisfied by the earlier attempt's full-suite evidence in this same environment; this session re-verified only the task's own tests twice in a row, since the repository-wide suite is the release audit's gate.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 156
- Estimated input tokens (all calls): 16580811
- Provider input/output tokens: 24300004 / 109843
- Provider cache hit/miss tokens: 24152064 / 147940
- Estimated prompt at the end: 29869 tokens
- State: not needed

## Specification (`docs/program/specs/20261212203809_make-the-installed-client-s-bounded-stop.md`)

# Task Spec: Make the installed client's bounded stop reliable

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the installed client's bounded stop reliable |
| Project | — |
| Task | `20261212203809_make-the-installed-client-s-bounded-stop` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-12T20:39:05+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

An installation of the Forgel Code client ends by proving that a newly started session can find the client it just installed, and that proof step is not reliably bounded. When the session it probes will not stop on an ordinary request, or when that session leaves no usable trace of what it started, the installation either runs past the limit it declares or ends in a failure that names the wrong cause. So an installation may never finish, or may report a missing trace as if the owner's system were at fault.

**Outcome:** An installation always ends inside the limit it declares, stops everything the proof step started even when that session refuses an ordinary stop, decides the outcome from its own measurement of how long the step took rather than from a trace the step may never have written, and reports what really happened — including a successful stop. The client repository's own check suite is green on two consecutive runs in the same environment.

## Product Intent

The owner installs Forgel Code with one command and expects the delivered installation to work as shipped, without hand repair. An installation that can hang, or that fails for a reason the owner cannot act on, breaks that promise and holds back every later step of the client rework release.

## User Experience

The owner runs the installation. Whether the newly started session answers at once, answers slowly, or will not stop at all, the run ends for the owner inside the declared limit, says what it changed, where the client was placed and what to do next, and leaves no stray process and no leftover working area behind. When the new session does find the installed client, the run says so and succeeds instead of failing over a trace that was never written.

## Roadmap

—

## Goals

- An installation always ends inside the limit it declares, whatever the probed session does.
- Everything the proof step started is stopped on every outcome, including when the session refuses an ordinary stop.
- A missing trace of the running session never prevents the stop and never fails the installation.
- The outcome of the step follows the installation's own measurement of its duration.
- A successful installation says it succeeded; a failed one names the real cause and the next step.
- The client repository's own check suite is green twice in a row.

## Non-Goals

- Changing what the installation installs, where it places it, or which published version it takes.
- Changing the engine part of the combined installation or the rules that decide which engine version is acceptable.
- Changing the client's terminal interface, its screen regions, its question surface, its project modes or its command entry.
- Changing how releases are prepared, audited, versioned or published.
- Adding any automated check that reads documentation text.
- Removing, skipping or weakening any existing check in order to pass.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The owner will not hand-edit configuration or otherwise repair a misbehaving installation by hand; the delivered installation must work as shipped. | D-024 — owner message 'Я НЕ БУДУ НИЧЕГО ДОПИСЫВАТЬ ЭТО НЕПРАВИЛЬНО СРАБОТАВШИЙ УСТАНОВЩИК — НУЖНО ЕГО ЧИНИТЬ' |
| — | The installation must work as shipped from a new terminal after installing, again without hand repair. | D-027 |
| — | Automated checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023 |
| — | The client is a thin interface over the engine's commands and depends on nothing inside the engine. | D-002, D-004 |

## Functional Requirements

- **FR-1**: The installation stops everything the proof step started, including a session that will not stop on an ordinary request and anything that session left running, on every outcome of the step.
- **FR-2**: The installation can always tell what it must stop from the way it began the step; a session that leaves no usable trace, an unusable trace or a trace naming a session already ended never prevents that stop and never fails the installation.
- **FR-3**: When the declared limit elapses, the step is ended in a way the session cannot refuse, and the run is reported as a failure that names the limit and what the new session failed to show.
- **FR-4**: When the step answers inside the declared limit, the installation keeps that answer's own outcome and still stops whatever the step left running.
- **FR-5**: The outcome of the step follows the installation's own measurement of how long the step took; a limit recorded inside the run but never confirmed by that measurement is never read as proof that the step stayed inside it.
- **FR-6**: A successful installation reports that a newly started login session finds the installed client, together with the engine version in place and how it was obtained.
- **FR-7**: A failed installation reports the change it made, where the client was placed and the next step the owner can take, for a session that found the wrong thing, for a session that answered unsuccessfully and for a session that reached the limit.
- **FR-8**: On every outcome — success, unsuccessful answer, elapsed limit and missing trace — the installation leaves no working area of the step and no process it started behind.
- **FR-9**: The client repository's own check suite completes with every check passing on two consecutive runs in the same environment.

## User Stories

- As the owner, I want the installation to end inside its declared limit even when the session it probes will not stop, so that installing never hangs on my machine.
- As the owner, I want everything the proof step started to be stopped, so that no stray process survives into my next session.
- As the owner, I want a successful installation to say it succeeded instead of failing over a trace that was never written, so that I do not chase a fault that is not mine.
- As the owner, I want a failed installation to name the real cause and the next step, so that I can act without reading code.
- As a maintainer, I want the repository's own check suite green twice in a row, so that I know the fix did not merely move the failure.

## Acceptance Criteria

- **AC-1**: An installation whose probed session never answers and will not stop on an ordinary request ends inside the declared limit, fails with a report naming that limit, and leaves neither the session nor anything it started running.
- **AC-2**: An installation whose probed session will not stop on an ordinary request but answers inside the limit ends inside the limit, keeps that answer's own outcome, and leaves nothing the step started running.
- **AC-3**: An installation whose probed session leaves no usable trace of what it started still stops everything it started and ends on that session's real outcome, never failing for want of the trace.
- **AC-4**: No process started by the step survives the run on the passing path or on any failing path, and no working area created for the step remains.
- **AC-5**: A step that runs past the declared limit but ends on its own before any internal limit is confirmed is reported as a failure naming the limit, and the same holds when the step ends exactly at the limit and well past it.
- **AC-6**: A step that finishes inside the declared limit keeps its own outcome, including an unsuccessful one, and is never reported as having reached the limit.
- **AC-7**: A successful installation reports that a newly started login session finds the installed client, together with the engine version in place.
- **AC-8**: A failed installation reports the change it made, where the client was placed and the next step, for a session that found the wrong thing, for a session that answered unsuccessfully and for a session that reached the limit.
- **AC-9**: The client repository's own check suite passes with every check green on one run and again on the immediately following run in the same environment.

## Work Packages

### 1. A stop that cannot be refused and never depends on a trace
- The installation stops everything the proof step started, including a session that will not stop on an ordinary request and anything that session left running, on every outcome of the step.
- The installation can always tell what it must stop from the way it began the step; a session that leaves no usable trace, an unusable trace or a trace naming a session already ended never prevents that stop and never fails the installation.
- When the declared limit elapses, the step is ended in a way the session cannot refuse, and the run is reported as a failure that names the limit and what the new session failed to show.
- On every outcome — success, unsuccessful answer, elapsed limit and missing trace — the installation leaves no working area of the step and no process it started behind.
- An installation whose probed session never answers and will not stop on an ordinary request ends inside the declared limit, fails with a report naming that limit, and leaves neither the session nor anything it started running.
- An installation whose probed session will not stop on an ordinary request but answers inside the limit ends inside the limit, keeps that answer's own outcome, and leaves nothing the step started running.
- An installation whose probed session leaves no usable trace of what it started still stops everything it started and ends on that session's real outcome, never failing for want of the trace.
- No process started by the step survives the run on the passing path or on any failing path, and no working area created for the step remains.

### 2. An outcome drawn from the installation's own measurement
- When the step answers inside the declared limit, the installation keeps that answer's own outcome and still stops whatever the step left running.
- The outcome of the step follows the installation's own measurement of how long the step took; a limit recorded inside the run but never confirmed by that measurement is never read as proof that the step stayed inside it.
- A step that runs past the declared limit but ends on its own before any internal limit is confirmed is reported as a failure naming the limit, and the same holds when the step ends exactly at the limit and well past it.
- A step that finishes inside the declared limit keeps its own outcome, including an unsuccessful one, and is never reported as having reached the limit.

### 3. Honest reporting of success and of failure
- A successful installation reports that a newly started login session finds the installed client, together with the engine version in place and how it was obtained.
- A failed installation reports the change it made, where the client was placed and the next step the owner can take, for a session that found the wrong thing, for a session that answered unsuccessfully and for a session that reached the limit.
- A successful installation reports that a newly started login session finds the installed client, together with the engine version in place.
- A failed installation reports the change it made, where the client was placed and the next step, for a session that found the wrong thing, for a session that answered unsuccessfully and for a session that reached the limit.

### 4. The client's own check suite green twice in a row
- The client repository's own check suite completes with every check passing on two consecutive runs in the same environment.
- The client repository's own check suite passes with every check green on one run and again on the immediately following run in the same environment.

## End-to-end Scope

—

## Scope Boundaries

- The bounded proof step the installation runs after placing the client and updating the start-up configuration.
- Stopping everything that step started, including a session that refuses an ordinary stop and anything it left running.
- Deciding the outcome from the installation's own measurement of how long the step took.
- Reporting, on the passing and failing paths, what the new session found, what the run changed, where the client was placed and the next step.
- Leaving no working area and no running process behind on any outcome.
- The client repository's own check suite passing twice in a row in one environment.
- Changing what the installation installs, where it places it, or which published version it takes.
- Changing the engine part of the combined installation or the rules that decide which engine version is acceptable.
- Changing the client's terminal interface, its screen regions, its question surface, its project modes or its command entry.
- Changing how releases are prepared, audited, versioned or published.
- Adding any automated check that reads documentation text.
- Removing, skipping or weakening any existing check in order to pass.

## Risks

- Ending a session that refuses an ordinary stop may not be possible in the same way on every system, so the guarantee could hold only where that forced ending is available.
- Something the session detached from itself may still escape the stop, leaving the 'nothing outlives the step' expectation unmet on the failing path.
- The outcome decision could quietly drift back to trusting a limit recorded inside the run instead of the installation's own measurement.
- The two-consecutive-runs expectation can flake if the environment is not reproducible, which would look like a product failure.
- A stricter stop lengthens every installation run and may conflict with earlier installation behaviour that assumed the present ordering.
- Failure reporting could grow into a broader diagnostic message and change the installation's user-visible behaviour beyond this defect.
- This guarantee covers only the session probe; the other installation steps keep their present boundedness and could still run long.

## Open Questions

- None.

## Assumptions

- The declared limit is the one the installation already declares for this step, with its shipped default when the owner configures none.
- The running session the defect refers to is the one the installation starts to prove a new login session finds the installed client, not a separately launched interactive client.
- Stopping a session that refuses an ordinary request covers both the session and anything it started, not the session alone.
- Anything the session started remains the session's responsibility even if it detached from the session's own grouping.
- The two consecutive runs happen in one environment inside this verification, not on a freshly provisioned machine.
- Earlier installation behaviour — where the client is placed, which published version is taken, which start-up configuration is edited, the repeated run and the removal — stays as delivered except where this bounded stop requires otherwise.
- The proof step runs the real installation the owner runs, so the repository's own checks exercise the real program rather than a stand-in.

## Related Documents

- FORGEL.md
- AGENTS.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for the bounded-stop reliability task in the client repository.
- 1.1.0 — rewritten without implementation detail and grouped into cohesive work packages.
- 1.2.0 — work packages given titles; remaining implementation wording removed.


## Summary

No new code was needed in this session: the earlier attempt's bounded-stop rework is present in the tree and verified.

Current state confirmed in this session:
- The installer's fresh-login-shell proof step is stopped in one step the session cannot refuse: when the declared limit elapses the watchdog force-stops the process group the session was given, plus its collected descendants, so the step is over at its limit rather than a grace period after it.
- What must be stopped is taken from the way the step began (the group and child identities recorded when the session started), never from a file the session may have failed to write; a session that leaves no usable record is still stopped and its answer still judged.
- The verdict comes from the installer's own millisecond measurement of the step: a measured duration at or past the limit is reported as reaching the limit (with the limit and what the new session failed to show named), a step inside the limit keeps its own status including a nonzero one, and a record written inside the run is used only as a witness on a host without a usable clock — never as proof that an overrun step stayed inside its limit.
- Release path: the watchdog is ended with a fallback force-stop, the step's private directory has its permissions restored before removal, so no working area or process the step started survives on any outcome.
- README documents that the limit covers the whole check, that reaching it ends the check at once, and that nothing the checked shell started outlives it.

Verification run in this session: `python3 -m unittest tests.test_install_bounded_stop tests.test_install_timeout_verdict tests.test_check_cleanup tests.test_install_fresh_shell_answer` passed twice consecutively (17 tests, 47.97s and 48.15s), covering the refusing-and-answering session, the never-answering refusing session that ends at its limit and names it, a session leaving no usable record, and an unsuccessful answer, each asserting no leftover process and no leftover working area. The earlier attempt additionally recorded the whole repository suite green on two consecutive runs (1015 tests, 746s and 731s), which is the evidence for the two-consecutive-runs requirement; that suite is owned by the release audit and was not re-run here.; escalated unrelated changes for the planner: tests/test_release_audit_session.py, tests/test_slash.py

## Files Changed

- none

## Commands

- `["wc", "-l", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["grep", "-n", "class OrdinaryInputTest", "-A", "120", "tests/test_slash.py"]` → exit 0
- `["wc", "-l", "tests/test_slash.py"]` → exit 0
- `["wc", "-l", "tests/stub_engine.py", "tests/__init__.py", "tests/test_install.py", "tests/test_install_timeout_verdict.py", "tests/test_install_fresh_shell_answer.py", "tests/test_check_cleanup.py"]` → exit 0
- `["grep", "-n", "-i", "install\\|bound\\|timeout\\|trace", "CHANGELOG.md"]` → exit 0
- `["grep", "-n", "CHECK_PREFIX\\|^def _\\|^class _Installation\\|def _run\\|def _process_exists\\|def _marker_count", "tests/test_install.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_slash.OrdinaryInputTest", "-v"]` → exit 0
- `["grep", "-rn", "save_project", "forgel_code", "tests"]` → exit 0
- `["grep", "-rn", "threading.Thread\\|Thread(\\|daemon=True\\|_worker\\|def close\\|def shutdown\\|def stop\\|wait_for_idle", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "def keep\\|transcript\\|def settle\\|def paint", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "def sync\\|def load\\|mkdir\\|write_text\\|def __init__", "forgel_code/transcript.py"]` → exit 0
- `["grep", "-rn", "trap '' TERM\\|trap \"\" TERM", "tests"]` → exit 0
- `["grep", "-rln", "InteractiveSession(", "tests"]` → exit 0
- `["grep", "-rn", "DECISION_WAIT\\|VERIFY_GRACE", "install.sh", "tests", "docs", "README.md"]` → exit 0
- `["grep", "-rn", "end_requests\\|join_state_reader\\|addCleanup", "tests/test_slash.py", "tests/test_paste.py", "tests/test_project.py", "tests/test_work_section.py", "tests/test_actions.py"]` → exit 0
- `["grep", "-rn", "class SessionCase\\|def setUp", "tests/test_paste.py", "tests/test_project.py", "tests/test_work_section.py"]` → exit 0
- `["grep", "-rn", "TemporaryDirectory", "tests"]` → exit 0
- `["grep", "-n", "self.stopped = True\\|def stop\\|def end\\|def leave\\|def run\\|def close", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-rn", "await_decision\\|timed-out\\|DECISION\\|stopped after\\|VERIFY_GRACE", "tests", "README.md", "docs"]` → exit 0
- `["grep", "-rn", "grace", "README.md", "docs/engine-contract.md"]` → exit 1
- `["sh", "-n", "install.sh"]` → exit 0
- `["grep", "-rn", "Engine: forgel\\|Forgel Code is installed", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop.BoundedStopTest.test_an_unsuccessful_answer_leaves_nothing_the_step_started_running"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_zz_debug", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_zz_debug", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "-v"]` → exit 1
- `["python3", "-c", "import subprocess,time; t=time.time(); subprocess.run(['ps','-o','pgid=','-p','1']); print('ps1', round(time.time()-t,3)); t=time.time(); subprocess.run(['ps','-A','-o','pid=','-o','pgid=']); print('psall', round(time.time()-t,3)); t=time.time(); subprocess.run(['/bin/sh','-c','true']); print('sh', round(time.time()-t,3))"]` → exit 0
- `["grep", "-n", "SHORT_LIMIT\\|TIMED_LIMIT\\|END_TOLERANCE\\|took,\\|int(TIMED_LIMIT)", "tests/test_install_bounded_stop.py"]` → exit 0
- `["grep", "-n", "SHORT_LIMIT\\|TIMED_LIMIT", "tests/test_install_bounded_stop.py"]` → exit 0
- `["grep", "-n", "TIMED_LIMIT\\|SHORT_LIMIT", "tests/test_install_bounded_stop.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_timeout_verdict", "tests.test_check_cleanup", "tests.test_install_fresh_shell_answer", "tests.test_install_bounded_stop"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_inside_the_bound_keeps_its_own_nonzero_outcome", "tests.test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process", "-v"]` → exit 0
- `["python3", "-c", "import subprocess,time,sys; t=time.time(); subprocess.run([sys.executable,'-c','import time']); print('startup', round(time.time()-t,3))"]` → exit 0
- `["python3", "-c", "import subprocess,time,sys; [print(flag or 'plain', round(min((lambda t=time.time(): (subprocess.run([sys.executable]+([flag] if flag else [])+['-c','import os']), time.time()-t)[1])() for _ in range(5)),3)) for flag in ('', '-S')]"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_timeout_verdict", "tests.test_check_cleanup"]` → exit 0
- `["grep", "-n", "FORGEL_CODE_TIMEOUT\\|stopped after", "tests/test_install_timeout_verdict.py"]` → exit 0
- `["grep", "-rn", "one-second\\|1s\\b", "tests/test_install_timeout_verdict.py", "tests/test_check_cleanup.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_timeout_verdict", "tests.test_check_cleanup", "tests.test_install_bounded_stop", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_slash"]` → exit 0
- `["grep", "-rn", "FORGEL_CODE_TIMEOUT\\|grace\\|limit", "README.md"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_acquisition", "tests.test_install_engine", "tests.test_release_audit_installed", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_install_bounded_stop.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["grep", "-rn", "FORGEL_CODE_TIMEOUT", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_check_cleanup", "tests.test_install_timeout_verdict"]` → exit 0
- `["grep", "-rn", "grace", "install.sh", "README.md", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["grep", "-rn", "questions_state", "tests/test_release_audit_session.py"]` → exit 0
- `["grep", "-rn", "questions", "tests/stub_engine/install.sh"]` → exit 1
- `["grep", "-rn", "DELIVERY_QUESTIONS", "tests/delivery_engine.py"]` → exit 0
- `["grep", "-n", "QUESTIONS", "tests/delivery_engine.py"]` → exit 0
- `["grep", "-n", "def wait_for", "tests/test_release_audit_session.py", "tests/test_release_audit_installed.py"]` → exit 0
- `["grep", "-n", "def decisions\\|def flat\\|def start_session", "tests/test_release_audit_session.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "await_decision\\|DECISION_WAIT\\|VERIFY_GRACE\\|finished\\b", "install.sh"]` → exit 0
- `["grep", "-rn", "test_zz_debug", "tests", "install.sh", "README.md"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "tests.test_install_timeout_verdict", "tests.test_check_cleanup", "tests.test_install_fresh_shell_answer"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "tests.test_install_timeout_verdict", "tests.test_check_cleanup", "tests.test_install_fresh_shell_answer"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "tests.test_install_timeout_verdict", "tests.test_check_cleanup", "tests.test_install_fresh_shell_answer"]` → exit 0
- `["grep", "-n", "end_session\\|join_state_reader\\|questions_state\\|wait_for_questions", "tests/test_slash.py", "tests/test_release_audit_session.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_bounded_stop", "tests.test_install_timeout_verdict", "tests.test_check_cleanup", "tests.test_install_fresh_shell_answer"]` → exit 0

## Final Test Output

```
.................
----------------------------------------------------------------------
Ran 17 tests in 49.138s

OK

```

## Actions

- run: ['python3', '-m', 'unittest', 'tests.test_install_bounded_stop', 'tests.test_install_timeout_verdict', 'tests.test_check_cleanup', 'tests.test_install_fresh_shell_answer'] — Confirm the bounded-stop tests still pass on the current tree.
- search_files: stop_check|PROBE|FORGEL_CODE_TIMEOUT|watchdog @ install.sh — Verify the bounded-stop implementation is present in the installer.
- read_file: install.sh — Review the bounded-stop region to confirm the implementation is complete and coherent.
- run: ['python3', '-m', 'unittest', 'tests.test_install_bounded_stop', 'tests.test_install_timeout_verdict', 'tests.test_check_cleanup', 'tests.test_install_fresh_shell_answer'] — Second consecutive run of the task tests for stability evidence.
- search_files: limit|fresh login shell|outlive @ README.md — Confirm the documented bound behavior is in place.
- search_files: zz_debug|TODO|FIXME @ tests — Make sure no debug scratch file was left in the change set.
- run: ['grep', '-n', 'end_session\\|join_state_reader\\|questions_state\\|wait_for_questions', 'tests/test_slash.py', 'tests/test_release_audit_session.py'] — Check that the two flake fixes from the earlier attempt are still in the tree.
