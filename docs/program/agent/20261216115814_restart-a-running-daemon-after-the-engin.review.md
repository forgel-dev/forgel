# Task Review: Restart a running daemon after the engine is installed or updated

- Task: `20261216115814_restart-a-running-daemon-after-the-engin`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-16T20:47:57+00:00

## Summary

The change makes the one-command installer detect a live daemon of the invoking user's engine home, stop it, start the daemon from the freshly installed tree, verify that the new process actually serves the newly installed engine path, and report the restart; it fails with a message naming the daemon when it cannot be replaced, leaves a reverted installation with the previous daemon restarted, and does nothing when no daemon is running. The engine gains a SIGTERM handler so the daemon stops cleanly and releases its lock, so the replacement is ordered (old process dead, lock free, single new daemon) rather than a hard kill. Documentation is textual and describes behavior only, and the new unit tests exercise real installer runs and a real daemon subprocess, with no test removed or weakened.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/install.md`
- `install.sh`
- `src/forgel/daemon.py`
- `tests/test_daemon_lock.py`
- `tests/test_install.py`

## Requirements

- FR-1/AC-1/AC-2: installing or updating while a daemon runs restarts it on the newly installed version before reporting success, and the installation says so: pass — install.sh runs a daemon step after the reachability check and before removing the backup: daemon-check, daemon-stop, daemon-restart, then an info line naming the old and new pid and the installed version. daemon-restart starts the daemon through the newly placed entry point and verifies the new owner's process arguments carry the newly published launcher path.
- FR-2: after completion the daemon serves the newly installed version and no process keeps serving an older copy: pass — The old process is waited for until it is gone before the new one is started; a new owner whose command line does not carry the newly installed launcher (or that is not alive) is stopped and reported as a failure.
- FR-3: replacement is part of the installation; no manual stop/start/reconfigure: pass — The whole sequence lives inside the installer's install path; the documented owner workflow (`sh install.sh`) is unchanged.
- FR-4/AC-3: repeating an installation at the same version succeeds and leaves one working daemon: pass — The daemon step runs unconditionally in the install path, so a repeat install stops the live daemon and starts exactly one from the re-published tree; ensure (which honors the lock) cannot start a second one.
- FR-5/AC-4: with no daemon running the installation starts none and completes normally: pass — daemon-check prints `none` when the ledger or lock row is absent, stale, or points at a dead local pid; the shell then skips the stop/restart branch entirely.
- FR-6/AC-5: a daemon that does not yield ends the installation in failure naming that daemon: pass — The stop step waits a bounded time and, on failure, reports pid, host and process arguments with a next action; the install then rolls back and exits non-zero. A daemon on another host is likewise reported with its pid and host rather than silently succeeded.
- FR-7/AC-6: in-progress work continues and durable state is neither lost nor duplicated: pass — The daemon now handles SIGTERM by unwinding the current iteration and running its finally block (lock release, signal restoration), leaving the ledger and task records as they were; no durable state is written or reset by the installer, and the restarted daemon continues from the recorded state. Tests cover the lock release on SIGTERM and the state preservation across the replacement.
- FR-8/AC-7: exactly one daemon serves the project after replacement: pass — Stop waits for the old pid to disappear and the existing daemon lock (acquire/release, heartbeat) is untouched, so ensure starts at most one successor.
- Documentation states behavior only and matches the implementation: pass — docs/install.md gains a behavior-level section on restarting a running daemon, repeat installs, no-daemon installs, state preservation and the failure outcome, with no implementation or timing detail.
- No unrelated change, no new interface beyond the requirement, no weakened or deleted tests: pass — The diff touches only the installer, the daemon's signal handling, docs and the two related test modules; no test was removed or relaxed and new tests exercise real installer runs and a real daemon subprocess. The `FORGEL_DAEMON_STALE` helper hook only mirrors the existing timing-override pattern used for daemon tests.

## Blocking

- none

## Test Removals

- none


