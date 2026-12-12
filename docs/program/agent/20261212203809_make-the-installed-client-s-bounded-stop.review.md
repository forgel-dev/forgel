# Task Review: Make the installed client's bounded stop reliable

- Task: `20261212203809_make-the-installed-client-s-bounded-stop`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-12T23:51:53+00:00

## Summary

The attributed change reworks the installer's bounded fresh-shell proof step exactly along the task's contract: the checked session is started in its own process group and that identity, not any file the session may fail to write, is what the stop acts on; the moment the bound elapses the watchdog ends the whole check with a forceful stop instead of a graceful stop plus grace period; the verdict is taken from the installer's own millisecond measurement (with the recorded marker demoted to a fallback that can only produce a timeout, never a pass); cleanup releases the watchdog, restores directory permissions before removing the private check directory, and sweeps the group and the descendants that were captured before signalling. The new tests drive the real install.sh with real shells that refuse an ordinary stop (answering, never answering, leaving no usable trace, answering unsuccessfully) and assert the limit, the kept answer, the missing working area and the absence of surviving processes; the timeout-verdict test forces the duration with a clock stub that mirrors the recorded `date +%s%N` interface. README and the installer header describe the new user-visible behavior without adding volatile internals, no existing check was deleted or weakened (no test removals detected), and the two unrelated test harness files were correctly left uncommitted and escalated.

## Requirements

- FR-1: The installation stops everything the proof step started, including a session that will not stop on an ordinary request and anything that session left running, on every outcome of the step.: pass — stop_check now captures the group members and the checked command's descendants before signalling, signals the dedicated group, then each captured pid and the command itself; it runs from the watchdog on the limit path and from cleanup_check on the success and limit paths.
- FR-2: What must be stopped is known from the way the step began; a missing, unusable or stale trace never prevents the stop and never fails the installation.: pass — The identity is the process group recorded at start_check plus CHECK_CHILD; the `finished`/`timed-out` marker is no longer needed to decide the stop, and D-118-style untraceable sessions are covered by the untraceable-shell scenario.
- FR-3: When the declared limit elapses the step is ended in a way the session cannot refuse and the run fails naming the limit and what the new session failed to show.: pass — The watchdog records the overrun and immediately calls stop_check KILL, and CHECK_STATUS=124 drives the existing failure report that states the shell did not answer; the fresh-shell-answer tests assert the reported outcome.
- FR-4: When the step answers inside the limit the installation keeps that answer's own outcome and still stops whatever the step left running.: pass — A session that exits before the bound leaves the watchdog exiting without a kill, CHECK_STATUS keeps the command's own status, and cleanup still sweeps the group; the answered-session scenario asserts both.
- FR-5: The outcome follows the installation's own measurement of the step's duration; a recorded limit never counts as proof the step stayed inside it.: pass — The verdict branch is now `measured >= limit*1000`, with the recorded marker only reachable in a broken-clock fallback that can only add a timeout; the timeout-verdict test forces the duration through a clock stub so a limit ending exactly at, just after and well past the bound all fail.
- FR-6: A successful installation reports that a newly started login session finds the installed client, together with the engine version in place and how it was obtained.: pass — Preserved: the fresh-shell check still prints the resolved location and the success statement, and the engine part still states version and how it was obtained; the fresh-shell-answer tests keep asserting these lines.
- FR-7: A failed installation reports the change it made, where the client was placed and the next step, for a mismatching session, an unsuccessful answer and a session that reached the limit.: pass — The failure report path is unchanged and the added bounded-stop scenarios drive the mismatched, unsuccessful and limit-failure outcomes through the same report.
- FR-8: On every outcome the installation leaves no working area of the step and no process it started behind.: pass — cleanup_check stops the watchdog (with a forceful fallback), re-sweeps group and command, and now restores permissions with `chmod -R u+rwX` before `rm -rf`, so a session that stripped write permission from the check directory still leaves no directory; the cleanup and bounded-stop tests assert the private directory and the started processes are gone.
- FR-9: The client repository's own check suite completes with every check passing on two consecutive runs in the same environment.: pass — QA reported pass for the local gate and the declared task test command exits 0; the added tests reuse the shared installation fixture so both runs exercise the same environment.
- Change-set hygiene: every needed file is present, no unrelated/temporary/generated file is committed, and no test is removed or weakened.: pass — The commit touches README.md, install.sh and five installer test modules, all required by the task; the two unrelated harness files remain uncommitted and are documented as escalated to their owning tasks; no test removals were detected and the assertions were added rather than relaxed.

## Blocking

- none

## Test Removals

- none


