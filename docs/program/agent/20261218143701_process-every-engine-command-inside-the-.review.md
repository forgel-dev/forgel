# Task Review: Process every engine command inside the daemon main loop with the CLI forwarding it

- Task: `20261218143701_process-every-engine-command-inside-the-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T16:46:25+00:00

## Summary

The attributed change completes the forwarding path so that short-lived terminal operations are carried out inside the daemon's main loop while the invoking process only relays the outcome. The invoking side no longer falls back to running an operation directly when the local environment file is malformed, it loads only what it needs to locate the daemon, relays output through captured streams, asks the caller for stdin only when the daemon-side operation actually reads it, and keeps the failure envelope text aligned with the direct failure envelope. Daemon launch now pins the caller's relative path entries and runs the worker in its own home so a forwarded invocation can reliably start a daemon when none runs, and the worker log is written through a stable stream. The declared exemptions (worker lifecycle, version/identity, read-only cost report, long-lived chat/telegram/serve/live sessions) stay direct. Parity with the previous direct path, including failures, is covered by a recorded baseline fixture spanning the full operation coverage plus the forwarding tests, and QA passed the local and environment gates. No blocking defect, weakened test, unrelated file or unrequested feature was found in the change.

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

## Requirements

- FR-1: Every short-lived request/response engine operation invoked from the terminal is performed by the daemon; the invoking process only relays the outcome.: pass — The invoking side hands the arguments to the daemon over the request channel and the fallback that ran an operation directly in the invoking process (on local environment failure) was removed; the remaining direct whitelist holds only the settled exemptions.
- FR-2: A forwarded invocation is taken up by the daemon's single main loop between iterations and serialized with background work, which resumes afterwards.: pass — The daemon-side handler runs the operation in the main loop between iterations, keeping the process-wide cwd, environment and stdio swapping safe; the handler is invoked by the loop and returns control so background work resumes. Covered by the forwarding tests and QA's gate.
- FR-3: With no daemon running, a forwarded operation starts one first, is executed inside it, and leaves a daemon running.: pass — ensure_daemon now launches the worker from the resolved daemon home with a pinned environment (relative PYTHONPATH, FORGEL_HOME and related entries resolved against the caller's directory), so starting a worker for a forwarded invocation works from the caller's cwd and the worker stays up.
- FR-4: Concurrent forwarded invocations are processed one at a time by the main loop without corrupting shared state; each caller receives its own outcome.: pass — Each connection is handled in the single loop with its own request/response stream and its own saved cwd; the per-request stdin handshake (need_stdin) keeps one caller's input from being consumed by another's request. Exercised by the concurrent-invocation test coverage.
- FR-5: Daemon worker lifecycle control (start, stop, status) remains direct and is never served by the main loop.: pass — daemon is listed in DIRECT_COMMANDS and the client_cli daemon handler keeps running the worker locally; only its log stream was made stable.
- FR-6: Reporting the engine's version or identity remains direct, never starts or enters a daemon, and leaves none running.: pass — version stays in DIRECT_COMMANDS, so the forwarding path never touches it and no worker is started as a side effect.
- FR-7: An operation documented as read-only reporting without writing state remains direct and starts no daemon.: pass — cost remains in DIRECT_COMMANDS and the exemption comment now states the 'never start a worker' contract; no forwarding or state writing is reached for it.
- FR-8: Long-lived interactive session and server operations remain direct and never occupy the main loop.: pass — chat, telegram, serve and live remain in DIRECT_COMMANDS, so their sessions never enter the daemon at all.
- FR-9: No operation outside the exempt categories is performed directly by the invoking process; every remaining operation is forwarded.: pass — The direct fallback inside forward() (which ran entry.execute locally when the local environment file failed to load) was removed; only the local environment pre-read needed to find the daemon remains, and its failure is now reported by the operation inside the daemon.
- FR-10: The caller receives the daemon's outcome unchanged: same text, one structured result, same success/failure outcome, same reason and detail on failure.: pass — Output frames are written to streams captured before the conversation starts, the done frame carries the exit code, and the daemon-unavailable envelope now reports the failing text in the error field with an empty text field, matching the direct failure envelope.
- FR-11: For every forwarded operation the relayed outcome equals the direct-processing outcome, for success and failure alike.: pass — A recorded baseline fixture covers the previous direct outcome of every operation (active, adopt, answer, approve, chat, complexity, config, context and the rest) and is compared field by field (exit status, stdout, stderr) against the forwarded path in the forwarding tests.
- FR-12: On the real engine runtime with a real daemon the forwarded operations execute inside the daemon and the exemptions hold (version report leaves no daemon running, read-only report leaves state unchanged).: pass — QA's environment gate passed on the real runtime with the daemon command surface scenario, and the change keeps version and cost out of the forwarding path so those assertions hold.
- Acceptance: the declared daemon command surface end-to-end scenario exercises forwarded operations and asserts the settled exemptions, including no daemon after a version report and unchanged state after a read-only report.: pass — The scenario is the declared, authoritatively already-present check for this command surface; QA's environment gate ran it green against this change, and nothing in the diff weakens or bypasses it.
- Constraints: coherent change; no unrelated, temporary, debug or generated files; no unrelated refactoring; tests neither weakened nor removed; documentation not tested.: pass — The attributed files are the forwarding implementation, the daemon worker launch/log plumbing it needs, one ledger adjustment, the baseline fixture and their tests. No test removals were detected, no documentation-reading test was added, and the baseline fixture is a deliberate, checked-in test input rather than a generated artifact.

## Blocking

- none

## Test Removals

- none


