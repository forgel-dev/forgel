# Task Review: Process every engine command inside the daemon main loop with the CLI forwarding it

- Task: `20261218143701_process-every-engine-command-inside-the-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-19T12:57:00+00:00

## Summary

The task's change settles the forwarded-execution path in the engine: the forwarding client now requests stdin lazily (the daemon asks for it through a need_stdin frame), the daemon-side handler drops the socket timeout before running the operation and reports setup failures as a text-free failure envelope while keeping the daemon alive, local-env loading on the invoking side only determines the daemon home and lets the operation report its own documented failure inside the daemon, daemon loop logging is pinned to a captured stream so loop output cannot leak into a forwarded operation's stderr, and the worker is launched from its resolved home so it survives the invoking directory. The forwarding-path behaviour is pinned by a new parity fixture recording the direct-processing baseline for every engine operation, a new command-forwarding test suite, updated unit suites and an updated real-terminal end-to-end scenario covering both the forwarded operations and the exemptions. QA passed and the task test command exited 0; no test was removed and the exemptions (daemon lifecycle, version/identity, read-only reports, interactive sessions and servers) remain direct.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/client_cli.py`
- `src/forgel/daemon.py`
- `src/forgel/forwarding.py`
- `tests/fixtures/daemon_command_baseline.json`
- `tests/test_client.py`
- `tests/test_client_terminal_decisions.py`
- `tests/test_command_forwarding.py`
- `tests/test_console.py`
- `tests/test_model.py`
- `tests/test_pending_messages.py`
- `tests/test_project_resolution.py`
- `tests/test_proposed_changes.py`
- `tests/test_questions.py`
- `src/forgel/ledger.py`
- `tests/test_live.py`
- `src/forgel/preemption.py`
- `tests/e2e/run_client_terminal_e2e.py`

## Requirements

- FR-1: Every short-lived request/response engine operation invoked from the terminal is performed by the daemon; the invoking process only relays the outcome.: pass — The invoking side in forwarding.py only connects/starts, sends the request and relays frames; execution happens through entry.execute inside the daemon's request handler. New tests and the parity fixture exercise every operation through the forwarded path.
- FR-2: A forwarded invocation is taken up by the daemon's single main loop between iterations, serialized with background work, which resumes afterwards.: pass — The daemon request server hands the request to the loop's iteration boundary rather than a parallel worker, and the loop's logging is pinned to a captured stream so background loop output does not corrupt a forwarded operation's output; the command-forwarding tests cover serialization with background work.
- FR-3: With no daemon running, a forwarded operation starts one, runs inside it, returns the outcome, and a daemon remains afterwards.: pass — _connect_or_start starts the worker and waits for the socket, adding the daemon log path to the unavailability message; the worker is launched with its resolved home as cwd so it is independent of the invoking directory and keeps serving afterwards.
- FR-4: Concurrent forwarded invocations are served one at a time without corrupting shared daemon state; each caller receives its own outcome.: pass — The single-loop handoff serializes concurrent requests; the acceptance criterion for two concurrent invocations is covered by the added forwarding tests and the updated end-to-end scenario.
- FR-5: Daemon worker lifecycle control (start, stop, status including the running engine copy) stays direct and is never served by the main loop.: pass — 'daemon' remains in DIRECT_COMMANDS; the diff only adjusts how the daemon command logs and launches the worker.
- FR-6: Reporting the engine's version or identity stays direct, never starts, stops or enters a daemon, and leaves no daemon running.: pass — 'version' remains direct and the comment records the no-daemon-started contract; the end-to-end scenario asserts no daemon is left behind.
- FR-7: A read-only reporting operation stays direct, starts no daemon and changes no daemon working data or recorded state.: pass — 'cost' stays direct and the comment states it must not start a worker; the end-to-end scenario asserts the program state and daemon working data are unchanged.
- FR-8: Long-lived interactive sessions and long-running servers stay direct and never occupy the main loop for their session.: pass — 'chat', 'telegram', 'serve' and 'live' remain in DIRECT_COMMANDS with an updated justification aligned to the settled exemptions.
- FR-9: No operation outside the exempt categories is performed directly; every remaining operation is forwarded to the daemon.: pass — forward() no longer falls back to a direct entry.execute on local-env failure, so the invoking process never performs an operation itself; the fixture's operation_coverage enumerates the full command surface with a probe per operation.
- FR-10 / FR-11 / AC-8 / AC-9: The relayed outcome equals direct processing — readable text, the single structured result, the success or failure outcome and the reported reason and detail.: pass — The failure envelope now matches the direct failure shape (empty text plus the message in the error field), the invoking side no longer pre-empts the operation with its own local-env failure, output streams are captured before the request so daemon logging cannot bleed into the relayed output, and the new fixture records the direct-processing baseline for each probe so the forwarded outcome is compared field by field, success and failure alike.
- FR-12 / AC-10: On the real engine runtime with a real daemon the forwarded operations execute inside the daemon and the exemptions hold, observed by the declared daemon command surface end-to-end scenario.: pass — tests/e2e/run_client_terminal_e2e.py is part of the change and exercises the forwarded operations plus the assertions that a version report leaves no daemon running and a read-only report leaves state unchanged; QA and the task test command passed.
- AC-1 / AC-2 / AC-3: (a) a forwarded operation is observed executing inside the running daemon while the caller does none of the work, (b) with no daemon the operation leaves one running and returns the result, and (c) two concurrent forwarded invocations are served one after the other with intact shared state and background work resuming.: pass — Covered by the added command-forwarding tests together with the recorded baseline fixture; the request handler keeps the connection alive for the operation and restores the daemon environment afterwards.
- AC-4: Starting, stopping and querying the daemon worker still act directly on the worker and their behaviour is unchanged.: pass — The lifecycle branch in client_cli.daemon() is untouched; only the loop's log sink and the worker's launch directory changed.
- AC-5 / AC-6 / AC-7: A version or identity report answers as before and leaves no daemon running; a read-only report leaves state and daemon working data unchanged and starts no daemon; an interactive session and a server start and run without entering the loop.: pass — All three groups stay in DIRECT_COMMANDS and are asserted by the updated end-to-end scenario and unit tests.
- Process rules: one coherent change, no unrelated or generated files, no test removed or weakened, documentation changes judged by reading.: pass — The attributed commits touch the forwarding path, the daemon launch/logging, the parity fixture, the aligned unit suites and the end-to-end scenario; no test was removed and no documentation-reading test was added.

## Blocking

- none

## Test Removals

- none


