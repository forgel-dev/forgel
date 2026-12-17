# Task Review: Restart a running daemon after the engine is installed or updated

- Task: `20261216115814_restart-a-running-daemon-after-the-engin`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T14:36:09+00:00

## Summary

The change makes the single engine installer replace a running daemon as part of the install: it discovers the live daemon that holds the engine home's lock, verifies it really is an installed engine daemon before signalling it, stops it, starts a new daemon on the freshly published version, and confirms the new process is serving the newly installed launcher, reporting the restart and failing loudly with the daemon's identity when replacement cannot be completed. A rollback path restores the previous entry point and restarts the daemon there when the replacement fails. The daemon now handles the termination request so it releases its lock instead of leaving a stale lock that would block the new daemon. The behaviour is documented and covered by real subprocess-level tests of install.sh plus a daemon test. Non-goals are respected (no client changes, no command-surface or output-contract changes, no supervisor or service integration, no scheduling or stage changes). No test was removed or weakened.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/install.md`
- `install.sh`
- `src/forgel/daemon.py`
- `tests/test_daemon_lock.py`
- `tests/test_install.py`

## Requirements

- FR-1: Installing or updating the engine while a daemon runs restarts that daemon on the newly installed version before reporting success.: pass — install.sh runs a daemon step before cleanup and the final version report: it stops the running daemon and starts one via the installed command, and only then reports success.
- FR-2: After the install, the running daemon serves the newly installed version and no process keeps serving an older copy.: pass — The old daemon is stopped and its exit is waited for; the new daemon's command line is checked to reference the newly published launcher, and a mismatch fails the install instead of reporting success.
- FR-3: Replacement happens as part of the installation; the owner performs no manual daemon action.: pass — The steps are embedded in the installer; no new command or manual step is introduced.
- FR-4: Repeating the same version while a daemon runs succeeds and leaves one working daemon, without extra daemon processes.: pass — The same path runs for an equal-version install: the existing daemon is stopped and a single new one is ensured; the lock protection prevents a second daemon.
- FR-5: With no daemon running, the installation starts none and completes normally.: pass — The daemon step prints none when no live daemon holds the lock and the install proceeds without starting anything.
- FR-6: A daemon that does not yield makes the installation fail with a clear outcome naming the daemon.: pass — A daemon that survives the stop request ends the install unsuccessfully with a message naming its pid, host and command line, and the installation rolls back.
- FR-7: The restarted daemon continues the work in progress and durable state is neither lost nor duplicated.: pass — The daemon's lock is released inside the existing finally block on the termination path, so the replacement leaves the same durable ledger state as a daemon crash, which the engine already recovers from; no new state mutation or duplication is introduced. Residual risk noted: an iteration interrupted mid-flight is aborted as it would be on any abrupt daemon exit.
- FR-8: After the replacement exactly one daemon serves the project and duplicate protection stays in force.: pass — The old process is stopped before the new one is ensured, the lock is released on stop, and the existing lease protection is unchanged.
- AC-1: Upgrading with a running daemon results in the daemon running the new version and the old one no longer serving.: pass — Covered by the installer logic and by subprocess-driven installer tests exercising the real install.sh and a real daemon; QA passed the declared checks.
- AC-2: The installation states that the running daemon was restarted on the newly installed version.: pass — An explicit progress message naming the old and new daemon pids and the installed version is emitted on standard error, preserving the single-line standard output contract.
- AC-3: Reinstalling the same version while the daemon runs leaves exactly one daemon on that version.: pass — Same path as an upgrade; one process is stopped and one is started.
- AC-4: An installation with no daemon running leaves no daemon running.: pass — No daemon branch starts nothing.
- AC-5: A non-yielding daemon makes the installation fail with an outcome identifying it.: pass — Failure message carries pid, host and command line; a test makes the installed daemon ignore the request and asserts the failure.
- AC-6: Work in progress continues and recorded state is intact after the replacement.: pass — The terminated daemon leaves the ledger untouched and releases only its lock; the restarted daemon resumes from the recorded state.
- AC-7: After the replacement only one daemon serves and no second daemon process exists.: pass — Stop-then-start sequence plus the existing single-daemon lease.
- Non-goals: no client change, no new supervisor or service integration, no change to when or how the daemon starts in normal operation, no change to scheduling, liveness or stage order, no change to the published command surface or output contract.: pass — Attributed files are install.sh, src/forgel/daemon.py, docs/install.md and two test files; the daemon change only adds termination handling and lock release; no client or command-surface changes.
- Documentation states behaviour and stable interfaces, without volatile implementation detail, and is accurate.: pass — The new docs/install.md section describes the restart outcome, the no-daemon and repeat cases, and the failure message in behavioural terms only; no timings, internal structure or test details.
- Tests are real, no test was removed or weakened, and no test reads documentation.: pass — No removals reported; new tests drive the real install.sh and a real daemon process with real signals and lock inspection; nothing asserts on documentation text.

## Blocking

- none

## Test Removals

- none


