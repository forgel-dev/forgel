# Task Review: Make the installed client's bounded stop reliable

- Task: `20261212203809_make-the-installed-client-s-bounded-stop`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-12T23:57:43+00:00

## Summary

The attributed change meets the specification. install.sh now records the checked shell's process group and its live descendant tree at start/stop time (own_group/group_members/check_processes) so what must be stopped is known from how the step began rather than from a file the shell may never write; the watchdog ends the check with an unconditional KILL the moment the declared limit elapses (no grace period, no trusted 'finished' marker), the verdict comes solely from the installer's own start/end measurement with the recorded overrun used only as a fallback on a host whose clock cannot time the step, the watchdog is reliably reaped, and the private check directory is permission-restored and removed on every path. README wording was updated to match the behaviour without volatile implementation detail, tests/test_install.py, tests/test_install_timeout_verdict.py, tests/test_check_cleanup.py and tests/test_install_fresh_shell_answer.py were adjusted to the new behaviour, and a new tests/test_install_bounded_stop.py exercises the real install.sh against refusing/unanswering/traceless/unsuccessful sessions on both the success and the limit path. No unrelated or generated file entered the commit; the two unrelated worktree files were escalated, not committed; no test was deleted or weakened without justification, and no documentation-reading check was added. QA's deterministic gate (local + environment.yaml, task test command exit 0) is authoritative for the two-consecutive-runs criterion.

## Requirements

- FR-1: the installation stops everything the proof step started, including a session that refuses an ordinary stop and whatever it left running, on every outcome.: pass — install.sh records the checked command's own process group and its live descendants before signalling and stops both the group and each captured pid on the limit path (watchdog stop_check KILL) and on every cleanup path; tests/test_install_bounded_stop.py and test_check_cleanup.py drive a real install.sh against a shell that traps TERM and background children that trap TERM.
- FR-2: what must be stopped follows from how the step began; a missing, unusable or already-ended trace never prevents the stop nor fails the installation.: pass — The awaited-decision/'finished' machinery was removed; CHECK_GROUP and CHECK_CHILD are the identity the check was given at start, and the untraceable-session test deliberately makes the private directory unwritable yet expects the stop and the session's real outcome.
- FR-3: when the limit elapses the step is ended in a way the session cannot refuse and the run fails naming the limit and what the session failed to show.: pass — The watchdog records the overrun only for a clock-unusable host and immediately issues stop_check KILL; measured duration >= limit sets CHECK_STATUS=124 and the existing failure report names the shell, PATH, resolution and next step.
- FR-4: an answer inside the limit keeps its own outcome while whatever the step left running is still stopped.: pass — wait child captures the command's own status; if measured < limit the status is unchanged, and cleanup then stops the group and captured descendants on that path too (covered by the answering-but-refusing test and by test_check_cleanup's success case).
- FR-5: the outcome follows the installation's own measurement; a recorded limit never proves the step stayed inside it.: pass — The verdict is 'measured >= limit*1000'; the timed-out record is consulted only when the host clock yields no usable timestamps, and only to force a timeout, never to force a success. test_install_timeout_verdict.py forces the outcome with a deterministic clock stub.
- FR-6 / AC-7: a successful installation reports that a new login session finds the installed client, with the engine version in place and how it was obtained.: pass — The success path still prints the resolved launcher and the engine version with its provenance (installed/kept/replaced); unchanged by this diff and asserted by the fresh-shell-answer and engine tests.
- FR-7 / AC-8: a failed installation reports the change made, where the client was placed and the next step, for a wrong find, an unsuccessful answer and an elapsed limit.: pass — The failure report path is untouched by the change; the limit path now always reaches it through CHECK_STATUS=124 with the same configuration change, placement and next-step text.
- FR-8 / AC-4: no working area created for the step and no process it started survives on any outcome.: pass — cleanup_check restores permissions (chmod -R u+rwX) before removing the private directory, reaps the watchdog (KILL if it will not answer) and re-stops the group and descendants; the bounded-stop and cleanup tests assert no CHECK_PREFIX entry and no recorded pid survives.
- FR-9 / AC-9: the client repository's own check suite passes on two consecutive runs in the same environment.: pass — QA reported pass on the local and environment.yaml gates and the task test command exited 0; the deterministic gate is authoritative and the diff adds no flaky real-time dependence beyond bounded waits with self-limited stub processes.
- AC-5: a step that overruns and ends on its own before any internal limit is confirmed is reported as a failure, including exactly at and well past the limit.: pass — tests/test_install_timeout_verdict.py forces just-over, at-limit and three-times-limit durations with the clock stub against the real installer and expects the timeout verdict.
- AC-6: a step that finishes inside the limit keeps its own outcome, including an unsuccessful one, and is never reported as having reached the limit.: pass — The in-bound clock case and the shell that answers inside the limit are both asserted to keep their own status and to report no timeout.
- Scope and cleanliness: no unrelated, temporary, debug or generated file committed; every file the task needs is present; no test deleted or weakened without justification; no check that reads documentation.: pass — The commit contains install.sh, README.md and the five installer test files; the two unrelated worktree files were escalated and left uncommitted, the empty .tmp_probe directory is untracked, no test removal was recorded, and the README change is prose only with no test reading it.
- Documentation accuracy: README states behaviour and stable interfaces without volatile implementation detail.: pass — The new paragraph says the check ends at its limit rather than after it, that nothing the checked shell started outlives it, and that no working area is left; it names no timings, structure or environment specifics, and matches the implemented behaviour.

## Blocking

- none

## Test Removals

- none


