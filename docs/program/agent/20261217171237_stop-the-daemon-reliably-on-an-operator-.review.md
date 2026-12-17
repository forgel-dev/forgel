# Task Review: Stop the daemon reliably on an operator interrupt regardless of inherited signal disposition

- Task: `20261217171237_stop-the-daemon-reliably-on-an-operator-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T17:14:58+00:00

## Summary

The change makes run_daemon the single stop path for both SIGINT and SIGTERM: it saves the previously inherited handler for each signal (including an inherited ignore), installs the same stop handler that raises _DaemonStopped, and restores both saved handlers in the existing finally block before releasing the work slot. The new tests in tests/test_daemon_lock.py spawn a real daemon subprocess and prove that an interrupt stops it with exit 0 and frees the slot, that a later run can take the slot, that an inherited ignored interrupt and an inherited ignored terminate no longer prevent the stop, and that the inherited dispositions for both signals are restored after the stop handling ends. Existing daemon and work-slot tests are untouched. Scope matches the specification: no new work-slot rules, no other signals, no CLI or end-to-end changes, and no unrelated files.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/daemon.py`
- `tests/test_daemon_lock.py`

## Requirements

- FR-1 / AC-1: A running daemon that holds the work slot stops promptly with a successful outcome after an interrupt is delivered.: pass — run_daemon now installs the same stop handler on SIGINT as on SIGTERM, so the interrupt takes the existing _DaemonStopped path that logs the stop and returns the cycle count; the new test asserts exit code 0 after sending SIGINT to a real daemon subprocess.
- FR-2, FR-3, FR-4 / AC-2, AC-3: Both the interrupt and the terminate stop the daemon and free the live work slot, and a later run can take the slot.: pass — release_daemon stays in the finally block, so it runs on whichever signal ends the loop; the tests assert daemon_lock_owner() is None right after the stop and that a subsequent run_daemon(once=True) returns one cycle, proving the slot is usable by a later run. The pre-existing terminate test is unchanged and still passes.
- FR-5, FR-6 / AC-4: The daemon accepts the stop on the interrupt and the terminate regardless of the disposition it inherited, including an inherited ignored interrupt.: pass — signal.signal is called unconditionally for both signals, overriding SIG_IGN or a custom inherited handler. Tests cover an inherited ignored SIGINT and an inherited ignored SIGTERM, both stopping with exit 0 and freeing the slot.
- FR-7 / AC-5: The inherited interrupt and terminate behaviour is restored when the stop handling ends.: pass — The handler previously read from getsignal for each signal is stored and re-installed in the finally block; the restoration test sets SIGINT to SIG_IGN and SIGTERM to a custom function, stops the daemon with SIGINT, and verifies both are back afterwards before the process exits 0.
- FR-8 / AC-7: Normal daemon operation and the existing work-slot rules (no start while a live slot is held, heartbeat renewal, retry of a failed renewal, twenty-minute stale window) are preserved.: pass — The diff only touches signal installation and restoration around the existing loop; the pre-existing cases covering each of these behaviours are unchanged and still pass.
- FR-9 / AC-6: The repository's checks include and pass proof that an interrupt stops the daemon and frees the work slot, for the ordinary case and the inherited-ignored case.: pass — Two dedicated SIGINT tests exist, one ordinary (also asserting a later run takes the slot) and one with an inherited ignored interrupt. Each waits for the child to own the lock before signalling; as with the pre-existing terminate test, there is a very small window between lock acquisition and handler installation in which a signal could arrive earlier than the handler, but this matches the established test pattern and the checks pass.
- FR-10: Existing daemon and work-slot tests remain in force and are not removed or weakened.: pass — tests/test_daemon_lock.py only gains an import and new helpers/tests; the existing terminate test and all other cases are intact, and no test removals were detected in the attributed commit.
- Constraints: one engine-repository change, no new limit or counter interrupting development work, no other signal handling, no client-facing or end-to-end changes, no unrelated or temporary files.: pass — The attributed commit contains only src/forgel/daemon.py and tests/test_daemon_lock.py; it adds no counters or limits and does not alter the work-slot ownership, renewal or staleness logic.

## Blocking

- none

## Test Removals

- none


