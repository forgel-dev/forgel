# Agent Run: Restart a running daemon after the engine is installed or updated

- Task: `20261216115814_restart-a-running-daemon-after-the-engin`
- Status: `done`
- Repository: `main`
- Steps: 69
- Finished: 2026-12-17T14:28:03+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A process counts as the Forgel daemon of an engine home when its command line names an engine launcher published under the installation root's versions directory, names the daemon step, and names no different explicit engine home.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 69
- Estimated input tokens (all calls): 6873898
- Provider input/output tokens: 6980131 / 82305
- Provider cache hit/miss tokens: 6821888 / 158243
- Estimated prompt at the end: 112573 tokens
- State: not needed

## Specification (`docs/program/specs/20261216115814_restart-a-running-daemon-after-the-engin.md`)

# Task Spec: Restart a running daemon after the engine is installed or updated

## Document Information

| Field | Value |
|-------|-------|
| Feature | Restart a running daemon after the engine is installed or updated |
| Project | — |
| Task | `20261216115814_restart-a-running-daemon-after-the-engin` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Installing or updating the Forgel engine leaves an already running daemon serving the previously installed copy of the code. The new code does not take effect until the owner stops and starts the daemon by hand, and an installed update can sit unused while the old process keeps doing the work.

**Outcome:** When the engine is installed or updated while a daemon is already running, the installation itself puts that daemon onto the newly installed version, so the new behaviour takes effect without any action by the owner and no process keeps serving an older installed copy. Repeating an installation at the same version is safe, an installation with no daemon running starts none, and the daemon's work in progress and recorded state survive the replacement.

## Product Intent

The owner installs or updates Forgel and immediately gets the newly installed version in use. The owner never repairs an installation by hand and never has to remember that a background daemon is still running old code. Installation must therefore replace a running daemon with the freshly installed copy as part of installing.

## User Experience

The owner runs the engine installation or update as usual and the installation reports that the running daemon was restarted on the newly installed version. Afterwards the daemon behaves according to the new version; the work that was in flight continues; nothing has to be stopped, started or reconfigured by hand. Installing the same version again is equally uneventful and leaves a working daemon.

## Roadmap

—

## Goals

- An engine installation or update replaces an already running daemon with the newly installed version.
- No running process keeps serving an older installed copy after an installation completes.
- The owner needs no manual daemon action after installing or updating.
- Repeating an installation at the same version and installing with no daemon running both stay safe.
- The daemon's work in progress and recorded state survive the replacement.

## Non-Goals

- Restarting a daemon from a client installation or from an installation that installs the engine together with the client
- Changing when or how the daemon is started during normal operation or by owner actions
- Changing daemon scheduling, task ordering, liveness judgement or the sequence of work stages
- Introducing a new background supervisor or operating-system service integration
- Changing the published command surface or the existing output contract of engine commands
- Any change to the Forgel Code client

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-024: The owner will not hand-edit configuration or otherwise repair a misbehaving installation by hand; the delivered installation must work as shipped. | User decision log, D-024 |
| — | D-027: The owner will not hand-edit configuration or otherwise repair a misbehaving installation by hand; the delivered installation must work as shipped, including from a new terminal after install. | User decision log, D-027 |
| — | D-023: Automated checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | User decision log, D-023 |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | User decision log, D-085 |
| — | D-120: Review is the last stage; a task whose independent review passes is done, with no separate acceptance gate. | User decision log, D-120 |

## Functional Requirements

- **FR-1**: When the engine is installed or updated while a daemon is already running, the installation restarts that daemon on the newly installed version before reporting success.
- **FR-2**: After the installation completes, the running daemon serves the newly installed version and no process keeps serving an older installed copy.
- **FR-3**: The replacement happens as part of the installation itself; the owner performs no manual stop, start or reconfiguration of the daemon.
- **FR-4**: Installing the same version again while a daemon is running succeeds and leaves one working daemon on that version, without accumulating extra daemon processes.
- **FR-5**: When no daemon is running at installation time, the installation starts none and completes normally.
- **FR-6**: When the running daemon does not yield to the restart request, the installation ends with a clear failure outcome that names the daemon it could not replace, instead of reporting success while the old copy keeps serving.
- **FR-7**: The restarted daemon continues the work that was in progress when the installation ran, and recorded work and durable state are neither lost nor duplicated by the replacement.
- **FR-8**: After the replacement, exactly one daemon serves the project: no second daemon is started and protection against concurrent duplicate daemons stays in force.

## User Stories

- As the owner, I want installing or updating the engine to restart a running daemon on the new version by itself, so that I never have to remember to restart it and never run old code by accident.
- As the owner, I want installing the same version again to be uneventful, so that repeating an installation does not break the daemon or leave leftover processes.
- As the owner, I want a clear failure message when the running daemon cannot be replaced, so that I am not told the installation succeeded while old code keeps serving.

## Acceptance Criteria

- **AC-1**: With a daemon running an installed version, installing a newer version results in the daemon running the newly installed version, and the previously running daemon no longer serving.
- **AC-2**: The installation that performed the replacement states that the running daemon was restarted on the newly installed version.
- **AC-3**: Installing the same version again while the daemon runs succeeds and leaves exactly one running daemon on that version.
- **AC-4**: An installation performed with no daemon running completes and leaves no daemon running.
- **AC-5**: A running daemon that does not yield to the restart request makes the installation end with a failure outcome that identifies the daemon that could not be replaced.
- **AC-6**: After the replacement, the work that was in progress at installation time continues, and its recorded state is intact with nothing lost and nothing duplicated.
- **AC-7**: After the replacement, only one daemon is serving the project and no second daemon process exists.

## Work Packages

### 1. Installation replaces a running daemon with the newly installed version
- When the engine is installed or updated while a daemon is already running, the installation restarts that daemon on the newly installed version before reporting success.
- After the installation completes, the running daemon serves the newly installed version and no process keeps serving an older installed copy.
- The replacement happens as part of the installation itself; the owner performs no manual stop, start or reconfiguration of the daemon.
- With a daemon running an installed version, installing a newer version results in the daemon running the newly installed version, and the previously running daemon no longer serving.
- The installation that performed the replacement states that the running daemon was restarted on the newly installed version.

### 2. Repeated and daemon-free installations stay safe
- Installing the same version again while a daemon is running succeeds and leaves one working daemon on that version, without accumulating extra daemon processes.
- When no daemon is running at installation time, the installation starts none and completes normally.
- Installing the same version again while the daemon runs succeeds and leaves exactly one running daemon on that version.
- An installation performed with no daemon running completes and leaves no daemon running.

### 3. A daemon that cannot be replaced is reported as a failure
- When the running daemon does not yield to the restart request, the installation ends with a clear failure outcome that names the daemon it could not replace, instead of reporting success while the old copy keeps serving.
- A running daemon that does not yield to the restart request makes the installation end with a failure outcome that identifies the daemon that could not be replaced.

### 4. Work and recorded state continue and only one daemon serves
- The restarted daemon continues the work that was in progress when the installation ran, and recorded work and durable state are neither lost nor duplicated by the replacement.
- After the replacement, exactly one daemon serves the project: no second daemon is started and protection against concurrent duplicate daemons stays in force.
- After the replacement, the work that was in progress at installation time continues, and its recorded state is intact with nothing lost and nothing duplicated.
- After the replacement, only one daemon is serving the project and no second daemon process exists.

## End-to-end Scope

—

## Scope Boundaries

- Installing or updating the engine while a daemon runs restarts that daemon on the newly installed version
- The installed update takes effect immediately after the installation, with no manual daemon action
- No process keeps serving an older installed copy once the installation has finished
- Repeating an installation of the same version while a daemon runs is safe and leaves no extra processes
- An installation with no daemon running leaves no daemon running
- The restarted daemon continues the work it was performing and keeps its recorded state
- The installation reports the restart outcome, and reports clearly when it could not replace the running daemon
- Restarting a daemon from a client installation or from an installation that installs the engine together with the client
- Changing when or how the daemon is started during normal operation or by owner actions
- Changing daemon scheduling, task ordering, liveness judgement or the sequence of work stages
- Introducing a new background supervisor or operating-system service integration
- Changing the published command surface or the existing output contract of engine commands
- Any change to the Forgel Code client

## Risks

- Replacing the daemon can interrupt work in progress; if the replacement discards a task that was mid-run, the change causes a worse defect than the one it fixes.
- A daemon started from a different install location or environment may come back on the old copy, so 'restarted' must be judged by the version actually serving, not merely by a process having started again.
- If the running daemon ignores or hangs on the restart request, a naive replacement leaves two daemons or reports success while the old one keeps serving; the failure path must be observable.
- The installation runs outside the environment where the change is checked, so a defect may only appear on a real machine; the change must be exercised along the real start, stop and replacement path rather than an imagined one.
- Changing the installation path could regress its existing guarantees — one action, safe repetition, moving to a fixed version, uninstall — which the owner relies on and which earlier work had to repair repeatedly.
- The installation path is not covered by the project's declared end-to-end verification, so this task rests on the repository's own checks plus review; the release-level real-terminal gate does not cover it either.

## Open Questions

- None.

## Assumptions

- The engine installation is the single path through which the engine is installed or updated, so the replacement belongs there.
- A running daemon is already discoverable by the installed engine, so the installation can request that it stop and start again on the newly installed version without a new background supervisor.
- Whether the installation stops and starts the daemon or replaces the running process in another way is left to the developer, as long as the newly installed version is the one serving afterwards.
- Repeating an installation of the same version is the case the owner cares about, and it must not leave a daemon serving an older copy simply because the version number did not change.
- The installation is performed by the same user that runs the daemon, which matches how the engine is installed today.
- The daemon's durable state lives outside the installed product code, so replacing the running process does not lose progress.
- The installation path is not covered by the project's declared end-to-end verification, so the evidence for this task is the repository's own checks plus review.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/install.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — initial specification for restarting a running daemon when the engine is installed or updated
- 1.1.0 — grouped requirements and acceptance into cohesive work packages and removed implementation wording
- 1.2.0 — gave each work package a title and removed remaining implementation wording


## Summary

Reworked the installer's daemon replacement to verify daemon identity before signalling, addressing the reviewer feedback.

- install.sh's embedded helper now identifies the lock holder as a Forgel daemon of this installation and engine home before any signal: its command line must name an installed engine launcher under the install root, the `daemon` step, and (when given) the same engine home. A lock whose pid is not that daemon is treated as stale and is never signalled, so `daemon-check` reports no running daemon and `daemon-stop` leaves the process alone.
- The same identity check guards the mismatch path in `daemon-restart`: the replacement pid is signalled on a mismatch only when it is a Forgel daemon published by this installation on this host; otherwise it is left untouched and the installation fails naming the daemon it could not replace.
- The helper's daemon steps now receive the install root alongside the engine home.
- tests/test_install.py: the non-yielding daemon test now drives a real installed daemon patched to ignore SIGTERM (a genuine daemon process of the engine home); added tests proving a lock naming an unrelated process is not signalled and the installation proceeds without a restart, and that a replacement lock naming an unrelated process is not signalled and the installation fails cleanly. Removed the now-unused fake-daemon helper.
- All tests in tests.test_install and tests.test_daemon_lock pass (37 tests).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/install.md`
- `install.sh`
- `src/forgel/daemon.py`
- `tests/test_daemon_lock.py`
- `tests/test_install.py`

## Commands

- `["find", ".", "-maxdepth", "2", "-name", "*.sh"]` → exit 0
- `["find", "tests", "-name", "*install*"]` → exit 0
- `["find", "tests", "-name", "*daemon*"]` → exit 0
- `["grep", "-n", "daemon", "Makefile", "README.md", "CHANGELOG.md"]` → exit 0
- `["uname", "-a"]` → exit 0
- `["python3", "-c", "import subprocess,os; print(subprocess.run(['ps','-o','args=','-p',str(os.getpid())],capture_output=True,text=True).stdout)"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_lock", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_install_with_no_daemon_running_starts_none", "tests.test_install.InstallerTest.test_upgrade_restarts_a_running_daemon_on_the_new_version", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_upgrade_restarts_a_running_daemon_on_the_new_version", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_reinstalling_the_same_version_restarts_the_single_daemon", "tests.test_install.InstallerTest.test_restart_keeps_recorded_state_and_durable_work", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_a_daemon_that_does_not_stop_fails_the_installation", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "-v"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_daemon_lock"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "compileall", "-q", "tests/test_install.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_a_lock_whose_pid_is_not_the_daemon_is_not_signalled", "tests.test_install.InstallerTest.test_a_replacement_that_is_not_the_daemon_is_not_signalled", "tests.test_install.InstallerTest.test_a_daemon_that_does_not_stop_fails_the_installation", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_a_replacement_that_is_not_the_daemon_is_not_signalled", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_upgrade_restarts_a_running_daemon_on_the_new_version", "tests.test_install.InstallerTest.test_reinstalling_the_same_version_restarts_the_single_daemon", "tests.test_install.InstallerTest.test_restart_keeps_recorded_state_and_durable_work", "tests.test_install.InstallerTest.test_install_with_no_daemon_running_starts_none", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_lock", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_daemon_lock"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_daemon_lock"]` → exit 0

## Final Test Output

```
.....................................
----------------------------------------------------------------------
Ran 37 tests in 174.831s

OK

```

## Actions

- read_file: install.sh
- read_file: tests/test_install.py
- read_file: src/forgel/daemon.py
- read_file: tests/test_daemon_lock.py
- search_files: --ensure|--foreground|daemon @ src/forgel/cli.py
- search_files: forgel-launcher|process_args|daemon_lock_owner|def _lock_stale @ src/forgel
- search_files: FORGEL_HOME|--home @ src/forgel/cli.py
- read_file: src/forgel/ledger.py
- read_file: src/forgel/cli.py
- read_file: src/forgel/config.py
- search_files: daemon @ docs/install.md
- read_file: docs/install.md
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: tests/test_install.py
- edit_file: tests/test_install.py
- run: ['sh', '-n', 'install.sh'] — Check the installer shell syntax after edits
- search_files: _fake_daemon @ tests/test_install.py
- read_file: tests/test_install.py
- edit_file: tests/test_install.py
- edit_file: tests/test_install.py
- run: ['python3', '-m', 'compileall', '-q', 'tests/test_install.py'] — Verify the edited test module compiles
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_a_lock_whose_pid_is_not_the_daemon_is_not_signalled', 'tests.test_install.InstallerTest.test_a_replacement_that_is_not_the_daemon_is_not_signalled', 'tests.test_install.InstallerTest.test_a_daemon_that_does_not_stop_fails_the_installation', '-v'] — Run the new daemon identity tests and the non-yielding failure test
- edit_file: tests/test_install.py
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_a_replacement_that_is_not_the_daemon_is_not_signalled', '-v'] — Re-run the replacement identity test after fixing the injected patch
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_upgrade_restarts_a_running_daemon_on_the_new_version', 'tests.test_install.InstallerTest.test_reinstalling_the_same_version_restarts_the_single_daemon', 'tests.test_install.InstallerTest.test_restart_keeps_recorded_state_and_durable_work', 'tests.test_install.InstallerTest.test_install_with_no_daemon_running_starts_none', '-v'] — Verify existing daemon restart and install tests still pass with the identity check
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_lock', '-v'] — Verify the daemon signal and lock tests still pass
- run: ['python3', '-m', 'unittest', 'tests.test_install', 'tests.test_daemon_lock'] — Run the task's declared test command to verify the whole installer and daemon-lock suite
- run: ['sh', '-n', 'install.sh'] — Confirm shell syntax after the daemon call edits
