# Agent Run: Restart a running daemon after the engine is installed or updated

- Task: `20261216115814_restart-a-running-daemon-after-the-engin`
- Status: `done`
- Repository: `main`
- Steps: 45
- Finished: 2026-12-16T20:42:14+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A running daemon is discovered in the invoking user's engine home: FORGEL_HOME when set, otherwise ~/.forgel.
- The installer starts the replacement through the existing installed 'forgel daemon --ensure' path, keeping the published command surface and output contract unchanged.
- A daemon that does not stop within a bounded grace period is treated as not yielding, and installation fails naming its pid instead of force-killing it.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 45
- Estimated input tokens (all calls): 4433186
- Provider input/output tokens: 4566381 / 51188
- Provider cache hit/miss tokens: 4481664 / 84717
- Estimated prompt at the end: 127185 tokens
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

The engine installer now restarts a running daemon on the newly installed version as part of installation.

- install.sh discovers a live daemon in the engine home (`FORGEL_HOME` or `~/.forgel`), asks it to stop, starts a new daemon through the installed `forgel` command, and verifies that the live daemon process is serving the newly published launcher path before reporting success. It reports the restart on stderr while keeping stdout as the single version line, leaves installations with no daemon untouched, and fails clearly naming the daemon when it does not stop. On restart failure it rolls back the new installation and restores the previous daemon/launcher.
- src/forgel/daemon.py handles SIGTERM by stopping the loop and releasing the single-daemon lock, so a replaced daemon yields promptly and no stale owner remains.
- docs/install.md documents the behavior: restart on install, same-version reinstall, no-daemon install, state continuation, and failure reporting.
- tests/test_install.py covers upgrade restart, same-version reinstall, no-daemon install, non-yielding daemon failure, single-daemon enforcement, and durable state preservation.
- tests/test_daemon_lock.py covers SIGTERM stopping the daemon and releasing the lock.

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

## Final Test Output

```
...................................
----------------------------------------------------------------------
Ran 35 tests in 171.064s

OK

```

## Actions

- bash: ls -la; ls -la scripts 2>/dev/null; find . -maxdepth 2 -name "install*" -o -maxdepth 2 -name "*.sh" | grep -v node_modules | head -50 — Find the engine installer and repository structure
- search_files: daemon.*(pid|stop|start) @ src/forgel — Locate daemon lifecycle implementation
- run: ['find', '.', '-maxdepth', '2', '-name', '*.sh'] — Locate shell scripts including installer
- search_files: def .*daemon|daemon.*start|start_daemon|stop_daemon @ src/forgel — Find daemon start/stop functions
- read_file: docs/install.md — Read install documentation for the contract
- read_file: install.sh — Read the installer implementation
- read_file: src/forgel/daemon.py — Read daemon acquire/ensure/run lifecycle
- read_file: src/forgel/cli.py — Read daemon CLI commands
- run: ['find', 'tests', '-name', '*install*'] — Find installer tests
- run: ['find', 'tests', '-name', '*daemon*'] — Find daemon tests
- read_file: src/forgel/ledger.py — Read daemon lock API
- read_file: src/forgel/entry.py — Read engine entry point
- search_files: def .*daemon|forgel_launcher|launcher @ src/forgel *.py — Find daemon control helpers
- read_file: tests/test_daemon_lock.py — Understand daemon lock tests and harness
- read_file: tests/test_install.py — Read installer test harness
- search_files: FORGEL_HOME|home.*\.forgel|ledger\.db|\.db @ src/forgel *.py — Find engine home and ledger database location
- read_file: tests/test_install.py — Read remaining installer tests
- read_file: src/forgel/config.py — Read settings and db path
- read_file: src/forgel/client_cli.py — Read client daemon start path
- search_files: daemon @ docs/engine-behaviour.md — Read documented daemon behavior
- search_files: ensure_daemon|subprocess.*daemon|"daemon"|'daemon' @ src/forgel *.py — Find all daemon start sites
- search_files: FORGEL_HOME @ . *.md — Check documentation mentions of FORGEL_HOME and daemon
- search_files: daemon @ docs *.md — Find daemon documentation
- search_files: def run_once|def run_project|def run_task|signal|SIGTERM|KeyboardInterrupt @ src/forgel/daemon.py — Inspect daemon run loop and task execution for graceful shutdown feasibility
- run: ['grep', '-n', 'daemon', 'Makefile', 'README.md', 'CHANGELOG.md'] — Check daemon documentation and Makefile commands
- read_file: src/forgel/daemon.py — Read main daemon loop area
- search_files: def recover_running @ src/forgel *.py — Understand interrupted task recovery
- read_file: Makefile — Read install target in Makefile
- read_file: src/forgel/daemon.py — Read run_once start and signal handling context
- read_file: src/forgel/tasks.py — Read recovery logic for interrupted running tasks
- read_file: src/forgel/config.py — Find Settings.db_path property
- search_files: db_path|CREATE TABLE daemon_lock|daemon_lock @ src/forgel *.py — Locate ledger db filename and schema
- read_file: src/forgel/cli.py — Read CLI settings/home handling
- read_file: src/forgel/config.py — Read db_path definition
- read_file: README.md — Read documented daemon runtime behavior
- read_file: README.md — Read documented daemon start commands
- read_file: src/forgel/ledger.py — Read lock staleness rule to match engine behavior
- search_files: def _lock_stale|def _lock\( @ src/forgel/ledger.py — Read lock connection and stale helper
- read_file: docs/install.md — Review repeating/upgrading and failure safety documentation
- search_files: recover_running|resume_count @ tests — Check existing tests for interrupted task recovery
- read_file: src/forgel/ledger.py — Read ledger schema for daemon_lock in tests
- run: ['uname', '-a'] — Check platform for ps field support
- run: ['ps', '-o', 'args=', '-p', '$$'] — Check ps args field works on this platform
- search_files: ps.*-o|ps -|/proc/|kill\( @ tests *.py — See how existing tests inspect or stop processes
- read_file: tests/test_daemon.py — Read daemon tests for run_daemon usage patterns
- read_file: tests/test_coding_agent.py — Read interrupted task resume test for AC-6 evidence
- read_file: src/forgel/daemon.py — Read daemon imports
- search_files: import signal|import threading @ src/forgel/daemon.py — Check signal/threading imports
- run: ['python3', '-c', "import subprocess,os; print(subprocess.run(['ps','-o','args=','-p',str(os.getpid())],capture_output=True,text=True).stdout)"] — Verify ps args field on this platform
- search_files: subprocess\.(run|Popen)|process\.(kill|terminate)|finally: @ src/forgel/coding_agent.py — Inspect coding agent subprocess handling for interruption safety
- search_files: def _run_task @ src/forgel/daemon.py — See task run lifecycle and record persistence
- search_files: subprocess\.(run|Popen) @ src/forgel *.py — Find subprocess call sites affected by signals
- read_file: src/forgel/daemon.py — Read task execution lifecycle for interruption behavior
- run: ['python3', '-c', 'import re,pathlib; text=pathlib.Path(\'src/forgel/cli.py\').read_text(); print(\'\\n\'.join(re.findall(r\'add_parser\\(\\s*[\\"\\\']([^\\"\\\']+)\', text))[:80])'] — List CLI commands to find project creation path for tests
- search_files: add_parser\( @ src/forgel/cli.py — Find CLI subcommands for project creation
- search_files: def utcnow @ src/forgel *.py — Check timestamp format for test ledger row
- read_file: src/forgel/cli.py — Inspect init/run/status CLI arguments
- read_file: src/forgel/ledger.py — See utcnow timestamp format
- search_files: def cmd_init @ src/forgel/cli.py — Check if init requires network/model and how to create a project
- read_file: src/forgel/cli.py — Read project init behavior for tests
- search_files: def create_task|def create_project @ src/forgel *.py — Check API for creating task record in workspace
- read_file: src/forgel/projects.py — Check project creation side effects for state-survival test
- read_file: src/forgel/tasks.py — Check task creation and state file location
- search_files: model-script @ src/forgel — Check scripted model support for deterministic daemon task test
- search_files: def set_paused|def is_paused @ src/forgel/control.py — Check pause file mechanism for daemon state tests
- read_file: tests/test_tasks.py — Read task recovery test for continuation evidence
- edit_file: src/forgel/daemon.py — Add signal import for graceful stop on SIGTERM
- edit_file: src/forgel/daemon.py — Make the daemon yield to a termination request and release its lock
- edit_file: install.sh — Add imports needed to discover and replace a running daemon
- edit_file: install.sh — Declare daemon restart bounds matching engine defaults
- edit_file: install.sh — Implement daemon discovery, stop and verified restart in the installer helper
- edit_file: install.sh — Expose daemon steps to the installer shell
- search_files: STEP='reachability'|STEP='clean up'|rm -f "\$BACKUP"|^BIN_CREATED|^PY='' @ install.sh — Locate install flow lines to edit
- read_file: install.sh — Read install flow around launcher, reachability and cleanup
- edit_file: install.sh — Track whether the previous daemon was stopped before a failed restart
- edit_file: install.sh — Restart a running daemon after installing the new engine and roll back cleanly on failure
- edit_file: docs/install.md — Document the running-daemon behavior and failure outcome
- read_file: src/forgel/control.py — Read pause file location and format
- run: ['ls', 'tests'] — Check tests package layout for sys.path setup
- search_files: sys\.path|PYTHONPATH @ tests *.py — Find how tests import forgel package
- read_file: Makefile — Check how test command sets python path
- read_file: tests/__init__.py — Check test package path insertion
- edit_file: tests/test_install.py — Add test imports for daemon lifecycle verification
- edit_file: tests/test_install.py — Add daemon helpers to installer tests
- edit_file: tests/test_install.py — Add installer tests covering restart, repeat, no-daemon, failure and state preservation
- edit_file: tests/test_daemon_lock.py — Add subprocess imports for daemon signal test
- edit_file: tests/test_daemon_lock.py — Verify a running daemon yields to termination and releases its single-daemon lock
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Check syntax of changed Python and embedded helper
- run: ["python3", "-m", "unittest", "tests.test_daemon_lock", "-v"] — Run daemon lock tests including new SIGTERM behavior
- run: ["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_install_reports_the_version_the_engine_reports", "tests.test_install.InstallerTest.test_install_with_no_daemon_running_starts_none", "-v"] — Smoke-check installer helper still works without a daemon
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_lock', '-v'] — Run daemon lock tests including the new SIGTERM behavior
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_install_with_no_daemon_running_starts_none', 'tests.test_install.InstallerTest.test_upgrade_restarts_a_running_daemon_on_the_new_version', '-v'] — Verify daemon-free install and daemon replacement on upgrade
- edit_file: install.sh — Accept the installed launcher path in either unresolved or resolved form
- edit_file: install.sh — Verify the daemon serves the newly installed launcher path
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_upgrade_restarts_a_running_daemon_on_the_new_version', '-v'] — Verify daemon replacement on upgrade after path handling fix
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_reinstalling_the_same_version_restarts_the_single_daemon', 'tests.test_install.InstallerTest.test_restart_keeps_recorded_state_and_durable_work', '-v'] — Verify same-version reinstall and durable state preservation
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_a_daemon_that_does_not_stop_fails_the_installation', '-v'] — Verify a non-yielding daemon produces a clear failure
- search_files: journal_mode|WAL|sqlite3\.connect @ src/forgel/ledger.py — Check ledger journal mode for read-only access compatibility
- edit_file: tests/test_install.py — Close the fake daemon pipe in test cleanup
- run: ['python3', '-m', 'unittest', 'tests.test_install', '-v'] — Run the full installer test module after all changes
- run: ['sh', '-n', 'install.sh'] — Check the installer shell syntax
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Check Python syntax after the last test edit
