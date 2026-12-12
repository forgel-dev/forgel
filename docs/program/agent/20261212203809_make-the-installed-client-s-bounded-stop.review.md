# Task Review: Make the installed client's bounded stop reliable

- Task: `20261212203809_make-the-installed-client-s-bounded-stop`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-12T23:33:51+00:00

## Summary

The attributed change reworks the fresh-login-shell proof step in install.sh so that its identity (group plus child pid) is fixed before it starts, the limit is enforced by an immediate forceful stop of that whole group and its descendants rather than by a graceful-then-forceful sequence with a recorded marker, the verdict is taken solely from the installer's own elapsed measurement (with a recorded-overrun fallback only when no clock is available), the watchdog itself is now reaped with a TERM-then-KILL fallback, and even a check directory whose permissions the probed session changed is cleaned up. The README wording was updated to describe the resulting behaviour without volatile internals, and the new/updated tests run the real installer with real (hostile) login shells: an unanswered session that refuses an ordinary stop, a session that refuses it yet answers inside the limit, a session that leaves no usable trace, plus deterministic boundary cases for at-limit, just-after-limit and well-past-limit verdicts, and no-leftover checks on both the success and timeout paths. QA's declared command passed, no test was deleted, and the two escalated working-tree files belong to other tasks as stated. I found no requirement mismatch, no unrequested feature and no weakened check.

## Requirements

- FR-1/AC-1/AC-2: everything the proof step started, including a session that refuses an ordinary stop and what it left running, is stopped on every outcome; a session that never answers ends inside the limit with a failure naming the limit.: pass — stop_check now signals the group the check was given at start plus the descendants captured before signalling, with KILL; the watchdog ends the check forcefully at the limit instead of after a grace period. tests/test_install_bounded_stop.py and tests/test_check_cleanup.py exercise a shell and a background process that trap out TERM and assert both are gone.
- FR-2/AC-3/AC-4: what must be stopped is known from how the step began, never from a trace the session wrote; a missing or unusable trace neither prevents the stop nor fails the run.: pass — The identity is held in CHECK_GROUP/CHECK_CHILD from start_check and no recorded file is consulted for the stop; the untraceable scenario makes the private directory unwritable and still ends on the session's own outcome. chmod before rm removes the leftover working area.
- FR-3/AC-1/AC-5: an elapsed limit ends the step in a way the session cannot refuse and is reported as a failure naming the limit.: pass — The watchdog calls stop_check KILL at the bound; the verdict is 124 through the installer's own measurement. tests/test_install_timeout_verdict.py forces just-after, exactly-at and well-past cases and asserts the failure message.
- FR-4/FR-5/AC-5/AC-6: a step inside the limit keeps its own outcome (including an unsuccessful one) and the verdict follows the installer's own timing, never a recorded marker.: pass — The `finished`/`await_decision` machinery is removed and the verdict is measured before cleanup; the recorded timeout now only matters on a host with no usable clock. The inside-limit and at/over-limit cases are covered by the updated timeout-verdict and fresh-shell-answer tests.
- FR-6/FR-7/AC-7/AC-8: success reports the fresh login shell finding the client together with the engine version and how it was obtained; failure reports the change, the placement and the next step for the wrong-thing, unsuccessful and limit cases.: pass — Reporting paths are unchanged by this diff and remain covered by tests/test_install.py and tests/test_install_fresh_shell_answer.py; the changed verdict path still produces the timeout failure with the limit named.
- FR-8/AC-4: no process started by the step and no working area remain, on the passing and on every failing path.: pass — Cleanup reaps the watchdog (TERM then KILL), stops the group and descendants, and removes the private directory even after permission changes; both the success and timeout scenarios assert the processes disappear and the directory is gone.
- FR-9/AC-9: the client repository's own check suite passes with every check green on two consecutive runs in the same environment.: pass — QA reported the declared command passing (local + environment.yaml); per the process this deterministic gate is authoritative and is not reproduced here.
- Documentation accuracy: the README text that describes the bounded step must state the delivered behaviour and no volatile implementation detail.: pass — The new paragraph states the observable outcome (ends at its limit, stops the session and what it started, no working area left) without timings, bounds, structure or environment specifics.
- No deleted, skipped or weakened check; no test that reads documentation; no unrelated, temporary or generated file in the change.: pass — No test removals were detected; the attributed set (README.md, install.sh and the install/cleanup/verdict tests) is coherent with the task, and the two modified working-tree test files are escalated as belonging to other tasks.

## Blocking

- none

## Test Removals

- none


