# Task Review: Keep the engine unit suite green and cleanly exiting

- Task: `20261226172151_keep-the-engine-unit-suite-green-and-cle`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-26T20:22:50+00:00

## Summary

The change removes every source of unbounded open files and of background work outliving the run in the engine itself, and guards both properties with real checks inside the unit suite. Unbounded growth came from the process-wide conversation store cache (a live SQLite connection plus write-log state per project path, never released), per-thread SQLite sessions never reclaimed when a thread ended, daemon request sockets, wake sockets, listener and accept-loop resources not closed on shutdown, and a write-log maintainer thread that never exited. The change makes each conversation operation own and close its store, tracks and closes all connections a store opened (including connections of ended threads, with a thread-owner guard so cross-thread use is still refused), wakes and joins the event-stream sender and the HTTP accept loop on close, closes still-open in-flight sockets, and lets the maintainer thread end with the last store. Two test-only leaks that kept background work past a test (non-daemon model-bridge driver threads and a ten-second hung client thread) are fixed without altering what those tests assert. Two new checks in tests/test_suite_resources.py guard the properties: one samples open descriptors across forty real engine work units and fails on growth beyond slack, on failure to return to baseline, and on growth between the early and late part of the sequence; the other runs a real unittest subprocess exercising the daemon, a live session and a watched command and fails on a timeout or on surviving threads. No test was removed, skipped or weakened, no documentation or end-to-end file was touched, no forced termination, sharding or attempt/retry cap was introduced, and QA and the task test command report a green full run. Only minor non-blocking observations remain (StoreSessions.close_current is left unused; each conversation call now re-prepares and releases its write-log state, the deliberate cost of releasing the resources).

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/conversation.py`
- `src/forgel/daemon_claim.py`
- `src/forgel/event_stream.py`
- `src/forgel/forwarding.py`
- `src/forgel/ledger.py`
- `src/forgel/storage.py`
- `tests/test_model.py`
- `tests/test_storage_sessions.py`
- `tests/test_suite_resources.py`
- `tests/test_watchdog.py`

## Requirements

- **AC-1**: A full execution of the repository's unit suite ends with every test run, no failures, no errors, and an overall successful result.: pass — QA verdict is pass and the task test command exits 0 for the whole suite (unittest discover over tests through the single test-progress wrapper); the new checks are part of that run.
- **AC-2**: Across that full run the count of files and connections held open by the test process stays bounded with no growth as tests execute, and no failure in the run comes from a resource that could not be opened or a command that could not be started for that reason.: pass — The process-wide conversation store cache is gone so each operation closes its store, StoreSessions closes connections of ended threads and every connection on close, the daemon closes request sockets, wake sockets, listener and in-flight connections, and the maintainer thread ends with the last store. The full run is green and the new sequence check asserts no growth and return to baseline.
- **AC-3**: Every test present before the change is still present afterwards and asserts the same behaviour, with nothing removed, skipped or weakened.: pass — No test removals are detected and no skip, expectedFailure or conditional assertion is added. The three edited tests keep their assertions: test_model adds a clean stop/join of the driver thread, test_watchdog replaces a fixed ten-second sleep of the hung client with an event released at cleanup, and the storage session tests only gain cleanup of the prepared store.
- **AC-4**: After the last test completes, the run returns control by itself within the time budget of the repository's unit gate and reports success, with no termination from outside and no need to interrupt it.: pass — The task test command completes with exit 0 through the wrapper; no timeout-kill, os._exit or external termination is added to the engine or the harness, and the new subprocess check fails only on a genuine hang.
- **AC-5**: No background work started by the run survives its end or holds the process after the last test, and the run's own records show the work it started finished with its resources released.: pass — The event-stream sender is woken and joined on subscriber close, the accept thread is woken and joined on server close, the write-log maintainer thread exits when its last store is released, and the two leaking test threads now stop and are joined with an assertion that they ended. The new check requires an empty surviving-thread list from a real daemon/session/command run.
- **AC-6**: The repository's checks fail when the count of open files is made to grow with the number of tests, and fail when the process does not exit after the last test, so neither regression passes silently.: pass — tests/test_suite_resources.py holds two real checks that run in the normal suite: one fails if open descriptors grow with the sequence of work units or do not return to baseline, the other fails on a subprocess timeout or on any surviving thread reported. Neither reads documentation and both exercise the real engine.
- FR-1: When the repository's full unit suite is executed to completion, every test in it runs and the run reports an overall successful result with no failures and no errors.: pass — Covered by the green full run recorded by QA and the task test command.
- FR-2: No test fails, and no command, file, connection or other resource fails to be opened or started, because the test process has used up the number of files and connections it may hold open at once.: pass — The descriptor leaks in the conversation store, per-thread sessions, daemon sockets and maintainer thread are removed at their source, so the run no longer exhausts its descriptor allowance.
- FR-3: The number of files and connections the test process holds open at any moment stays bounded for the whole run: it does not grow with the number of tests already executed, it returns to its earlier level once the work that opened them has ended, and it does not depend on how many tests the suite holds or will hold.: pass — Resources are released when the work that opened them ends, and the new sequence check asserts a bounded level, return to baseline and no growth between early and late samples across forty work units.
- FR-4: The suite becomes green with no loss of coverage: every test that existed before still runs and asserts the same behaviour, and none is removed, skipped, weakened or made conditional to avoid the failure.: pass — No removals or skips; the edited tests retain their assertions and only gain clean thread shutdown or store cleanup.
- FR-5: After the last test finishes, the run ends on its own and returns control to whoever started it, reporting the successful overall result, within the time the runtime already allows for the repository's unit gate and without being ended from outside.: pass — The run exits by itself with exit 0; nothing forces termination and no new time bound is introduced.
- FR-6: No background work started during the run outlives the test that started it or holds the process after the last test: when a test ends, the work it started has ended and the resources that work held are released.: pass — Sender thread, accept thread, maintainer thread and the two leaking test threads now stop and release their resources when their work ends.
- FR-7: The run ends because its work ends: no forced termination from outside and no abandoned still-running work makes the process disappear, and no attempt or retry cap that interrupts the development loop is introduced to shorten the run.: pass — The change adds shutdown wake-ups and bounded joins on threads being torn down, not attempt counters, stop timers or forced exits.
- FR-8: The repository's own automated checks demonstrate both properties and fail when either regresses: one shows the count of open files and connections staying bounded over a long sequence of tests rather than growing with their number, and one shows a full run ending on its own after the last test with no background work surviving it.: pass — tests/test_suite_resources.py provides exactly these two checks and they run inside the repository's unit suite.
- Scope: the change is confined to the engine and its tests, adds no documentation, no end-to-end scenario, no suite sharding, no unrelated refactor and no temporary or generated file.: pass — The attributed files are six engine modules and four test files. The store-cache removal and internal helpers serve the bounded-resource requirement directly. Minor non-blocking notes: StoreSessions.close_current is left defined but unused; each conversation operation re-prepares and releases its write-log state, the deliberate cost of releasing the resources.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The pass verdict is consistent with the recorded evidence: QA reports pass, the task test command exits 0, all acceptance criteria are marked met, and the change contains no blocking issue while adding real resource-bound and clean-exit checks.
- Evidence relied on: {"checks": [{"command": "env PYTHONPATH=src python3 -m unittest tests.test_suite_resources tests.test_storage_sessions tests.test_watchdog tests.test_model tests.test_conversation tests.test_ledger tests.test_command_forwarding tests.test_daemon_event_stream", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: A full execution of the repository's unit suite ends with every test run, no failures, no errors, and an overall successful result.", "**AC-2**: Across that full run the count of files and connections held open by the test process stays bounded with no growth as tests execute, and no failure in the run comes from a resource that could not be opened or a command that could not be started for that reason.", "**AC-3**: Every test present before the change is still present afterwards and asserts the same behaviour, with nothing removed, skipped or weakened.", "**AC-4**: After the last test completes, the run returns control by itself within the time budget of the repository's unit gate and reports success, with no termination from outside and no need to interrupt it.", "**AC-5**: No background work started by the run survives its end or holds the process after the last test, and the run's own records show the work it started finished with its resources released.", "**AC-6**: The repository's checks fail when the count of open files is made to grow with the number of tests, and fail when the process does not exit after the last test, so neither regression passes silently."], "qa_status": "pass"}

## Test Removals

- none


