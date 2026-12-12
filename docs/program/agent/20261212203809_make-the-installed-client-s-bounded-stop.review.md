# Task Review: Make the installed client's bounded stop reliable

- Task: `20261212203809_make-the-installed-client-s-bounded-stop`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-12T23:45:24+00:00

## Summary

The attributed commit changes the fresh-shell proof step in `install.sh` so that the bound is enforced by a single non-refusable stop: the former graceful TERM plus grace period, the `await_decision` wait and the `finished` record are removed, the watchdog ends the whole check at the limit, and the verdict is taken purely from the installer's own elapsed-time measurement, with the on-disk `timed-out` record read only as a fallback for a host whose clock cannot time the step. The set of processes to stop is derived from the identity recorded when the check began (its own process group, its members and the checked command's descendants, with the installer's own group explicitly excluded and the list captured before any signal is sent), so no record the checked command may have failed to write is needed to find them; cleanup additionally force-stops a watchdog that does not answer and restores directory permissions before removing the check's working area, covering the success, the unsuccessful-answer, the limit and the missing-trace outcomes. `README.md` is updated to describe the new behaviour (stop at the limit rather than after it, nothing the checked shell started outlives the check, no working area left behind) as behaviour text without volatile implementation details, and the attributed tests (`test_check_cleanup.py`, `test_install.py`, plus the new `test_install_bounded_stop.py`, `test_install_fresh_shell_answer.py`, `test_install_timeout_verdict.py`) extend the existing suite rather than weaken it. No test was removed, the two uncommitted session-test files were correctly left uncommitted as belonging to other tasks, and QA plus the task test command report a pass.

## Requirements

- FR-1: On every outcome the installation stops everything the proof step started, including a session that refuses an ordinary stop and what it left running.: pass — The watchdog now issues a forceful stop of the whole check when the bound elapses, and `cleanup_check` calls `stop_check` on the answering path as well, so both the success and the limit path stop the group, its members and the descendants.
- FR-2: What must be stopped is known from how the step began; a missing, unusable or stale trace never prevents the stop and never fails the installation.: pass — `check_processes`/`group_members` build the target list from the recorded group identity and the live descendants, taken before anything is signalled; no decision reads the on-disk record to determine what to stop.
- FR-3: When the declared limit elapses the step is ended in a way the session cannot refuse, and the run fails naming the limit and what the new session failed to show.: pass — The previous TERM-then-grace sequence is replaced by an immediate forceful stop after `timed_out` is written, and the measured-time branch sets status 124, which flows into the existing limit failure report.
- FR-4: A session answering inside the limit keeps its own outcome while whatever it left running is still stopped.: pass — The measurement branch only overrides the status when the elapsed time reached the limit; `cleanup_check` still stops the check's processes and removes its working area on that path.
- FR-5: The outcome follows the installation's own measurement; a limit recorded inside the run is never read as proof the step stayed inside it.: pass — The verdict branch checks `measured >= limit*1000` first and only consults `timed_out` when the clock is unusable (`started`/`ended` zero), so a record can never be used to assert the step stayed inside its bound.
- FR-6: A successful installation reports that a new login session finds the installed client, the engine version and how it was obtained.: pass — The success reporting path is untouched by the diff apart from comment/README wording, and the README describes it consistently with the shipped behaviour.
- FR-7: A failed installation reports the change made, where the client was placed and the next step, for the wrong-thing, unsuccessful-answer and limit cases.: pass — The limit path still converges on status 124 and the existing failure report; the diff leaves the failure-reporting code and its descriptions intact.
- FR-8: On every outcome — success, unsuccessful answer, elapsed limit and missing trace — no working area of the step and no process it started is left behind.: pass — `cleanup_check` now force-stops an unresponsive watchdog and restores permissions with `chmod -R u+rwX` before `rm -rf`, so even a check that wrote nothing usable leaves no directory behind.
- FR-9 / AC-9: The client repository's own check suite passes with every check green on two consecutive runs in the same environment.: pass — QA reports a pass for the local and environment gate and the task test command exits 0; no check was removed or weakened in the attributed diff.
- AC-1: A probed session that never answers and refuses an ordinary stop ends inside the limit, fails naming the limit, and leaves nothing running.: pass — Covered by the forceful stop at the bound plus the measurement-based 124 verdict, with cleanup stopping the group and its members.
- AC-2: A session that refuses an ordinary stop but answers inside the limit keeps that answer's outcome and leaves nothing running.: pass — The measurement branch keeps the command's own status inside the limit and cleanup runs on that path too.
- AC-3: A session leaving no usable trace still has everything it started stopped and ends on its real outcome.: pass — The stop target is derived from the recorded group identity and live descendants, not from any record the session writes.
- AC-4: No process started by the step survives on the passing or any failing path, and no working area remains.: pass — Forceful group and per-process stops run on both the success and the limit path; the working directory is permission-restored and removed unconditionally.
- AC-5: A step that overruns the limit and ends on its own is reported as a failure naming the limit, including at exactly the limit and well past it.: pass — `measured >= limit*1000` sets status 124 regardless of how the command exited, so the ordering of its own exit and the bound cannot turn an overrun into a success.
- AC-6: A step finishing inside the limit keeps its own outcome, including an unsuccessful one, and is never reported as having reached the limit.: pass — The 124 assignment is guarded solely by the elapsed-time comparison; the own status from `wait` is otherwise preserved.
- AC-7: A successful installation reports that a new login session finds the installed client together with the engine version in place.: pass — Success reporting code is unchanged and the README documents it as before.
- AC-8: A failed installation reports the change, the placement and the next step for the wrong-thing, unsuccessful-answer and limit causes.: pass — Failure reporting is untouched, and the limit cause still reaches it through the 124 status.
- Documentation states behaviour and stable interfaces only, never volatile detail such as the removed grace period or timings.: pass — The README and the installer header now describe stopping at the limit and the absence of leftovers without naming the internal grace period or any timing constant; the stale grace-period wording was removed rather than kept.
- No test was removed, skipped or weakened, and no check reads a documentation file.: pass — The harness reports no test removals in the attributed commit; the diff adds bounded-stop, fresh-shell-answer and timeout-verdict tests rather than relaxing existing ones.
- Only the files this task needs are committed; the two unrelated session-test files are not attributed.: pass — The commit touches README, install.sh and the installer-related tests only; `tests/test_release_audit_session.py` and `tests/test_slash.py` were left uncommitted for their owning tasks, as their justification states.

## Blocking

- none

## Test Removals

- none


