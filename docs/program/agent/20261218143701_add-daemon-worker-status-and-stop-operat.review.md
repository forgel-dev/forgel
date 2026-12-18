# Task Review: Add daemon worker status and stop operations to the engine

- Task: `20261218143701_add-daemon-worker-status-and-stop-operat`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T14:51:22+00:00

## Summary

The attributed change adds the two missing worker lifecycle operations to the engine: `daemon_status` and `stop_daemon` in src/forgel/daemon.py, exposed through the human CLI (src/forgel/cli.py) and the machine-readable client surface (src/forgel/client.py, src/forgel/client_cli.py), with the worker's installed engine version recorded and read back from the ownership record in src/forgel/ledger.py and the new plain-word strings added to both locale files. The implementation answers both operations from the engine's own recorded ownership rather than from a running worker, never starts a worker in either path, treats no-worker as a successful answer, verifies ownership before signalling (excluding the requester and unrelated processes by command-line and home matching), waits for the worker to actually exit and reports a non-success outcome with a reason when it cannot, and leaves the existing start path and every other client-facing operation untouched. New tests cover the lifecycle in tests/test_daemon_lifecycle.py, no test was removed or weakened, no documentation file was changed, and no unrelated, temporary or generated file is in the change set. Only minor, non-blocking observations remain: the state answer trusts the recorded pid without the same ownership confirmation stop performs (mitigated by the heartbeat freshness window), and the failure envelopes in the client surface set placeholder `running` values.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/cli.py`
- `src/forgel/client.py`
- `src/forgel/client_cli.py`
- `src/forgel/daemon.py`
- `src/forgel/ledger.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `tests/test_daemon_lifecycle.py`

## Requirements

- FR-1 / AC-1: state request yields an explicit answer distinguishing a running worker from no worker, successful when none runs: pass — daemon_status returns running=True/False; when no live owner is recorded it returns running=False and the CLI returns 0 with the stopped message.
- FR-2 / AC-2: when running, the state answer names the installed engine version the worker runs from: pass — The worker records its version at start via _worker_version() and daemon_status reports it; a prior worker without a recorded version is still reported running with the running_unknown wording.
- FR-3: state with no worker is a successful, defined answer, never an unknown operation: pass — --status is parsed and dispatched before any worker path and returns exit 0 with a defined message.
- FR-4 / AC-3: state is read-only: pass — daemon_status only reads the lock owner and probes liveness; it never signals, spawns or mutates state.
- FR-5 / AC-5: stop ends the engine's own worker and reports the outcome; a following state reports not running: pass — stop_daemon signals the owned worker, waits for exit and reports stopped with a following state returning running=False.
- FR-6 / AC-6: stop with no worker succeeds stating nothing was stopped, is repeatable and starts nothing: pass — No owner yields ok=True, stopped=False, running=False; the operation is idempotent and never spawns.
- FR-7 / AC-7: stop affects only the engine's own worker, never another instance's, an unrelated process or the requester: pass — _is_own_worker confirms the candidate's command line is the engine daemon for this home and explicitly rejects --status/--stop/--ensure invocations, so the requesting process and unrelated processes are excluded; the ownership record is per home. Another engine instance's home does not match.
- FR-8 / FR-11 / AC-9 / AC-10: neither state nor stop starts a worker; a later start starts a fresh one; existing start behaviour unchanged: pass — Both branches return before the ensure path, and the ensure path itself is unchanged apart from the conflict guard.
- FR-9 / AC-8: a stop that cannot end the worker reports failure with a reason and a non-success completion: pass — stop_daemon returns ok=False with a reason when the worker does not exit within the limit, and both CLI surfaces print the failure reason and return 1.
- FR-10: state and stop are answered by the engine itself even with no worker or no active worker processing: pass — Both operations run in the engine process through the ledger and process checks; nothing is forwarded to a worker loop.
- FR-12 / AC-11: start, state and stop are all recognised, none refused as an unknown operation: pass — The parser gains --status and --stop alongside --ensure on both the legacy CLI and the client parser.
- FR-13 / AC-12: every other client-facing operation keeps its current processing and answer: pass — The change is additive; the only behavioural touch is a conflict guard when more than one lifecycle flag is given, which existing invocations do not trigger.
- FR-14 / AC-13: each new operation yields one outcome distinguishing success from failure with the operation kind and failure reason: pass — The machine-readable surface returns one flat envelope with ok, kind=daemon, operation=status|stop and the failure reason, and exits non-zero on failure.
- FR-15 / AC-14: human-readable output states the worker state or the failure reason in plain words: pass — New English and Russian strings cover running, running with unknown version, stopped, stopped successfully, nothing to stop, status/stop failure and the conflicting-flags message.
- AC-15 / non-goal: no documentation changed: pass — The change set touches only engine modules, locale data and tests; no documentation file is modified.
- AC-16: no existing check removed, skipped or weakened: pass — No test removal was recorded and the change adds tests/test_daemon_lifecycle.py without altering existing assertions.
- Change hygiene: every needed file present, no unrelated, temporary, debug or generated file: pass — daemon.py holds the operations, ledger.py the ownership record, cli.py/client.py/client_cli.py expose them, the two locale files carry the wording, and the new test module verifies them; nothing extraneous is attributed.

## Blocking

- none

## Test Removals

- none


