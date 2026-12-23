# Task Review: Make the engine unit suite green for this release

- Task: `20261223000055_make-the-engine-unit-suite-green-for-thi`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-23T10:30:29+00:00

## Summary

The attributed change repairs the daemon's request-serving and loop paths so an internal failure while carrying out a request is answered with the contract's error outcome instead of the caller being dropped and the daemon dying: DaemonRequestServer gains an answer_failure path used by both its own request handling and the preemption Controller's step-boundary handling, request tracking no longer blocks a request, and a failed run_once iteration is logged in run_daemon so the loop keeps serving. Only src/forgel/daemon.py, src/forgel/forwarding.py, src/forgel/preemption.py and a new tests/test_daemon_request_failures.py module are in the change; no existing test file is touched, so nothing was removed, skipped, disabled or weakened, and the new checks assert the error code, the echoed request id and operation, the survival of the loop and the log of the failed iteration, which would fail again if the handlers were removed. The QA unit gate and the task test command pass, no repeat counter or hard limit interrupting the development loop is introduced, and no release behaviour or binding decision is reverted.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/daemon.py`
- `src/forgel/forwarding.py`
- `src/forgel/preemption.py`
- `tests/test_daemon_request_failures.py`

## Requirements

- The engine project's complete unit suite passes with no failure and no error after this release's changes, every existing check having run — judged by the project's unit gate.: pass — QA reports the unit gate and the task test command pass (exit 0); that deterministic verdict is authoritative. The change adds one new test module and modifies no existing test file, so no existing check is skipped, filtered or prevented from running.
- Reviewing the change set shows that no existing unit check was removed, skipped, disabled or weakened: assertions and exercised behaviour are at least as strong as before, and no check was made to pass by bypassing what it protects — judged by review of the change set.: pass — The attributed diff edits no pre-existing test file; tests/test_daemon_request_failures.py is new. There are no deleted assertions, no skip or disable decorators, and no mocked-out coverage that would let a check pass without exercising its behaviour. Test-removal analysis reports none.
- Reviewing the change set shows every repaired failure was traced to a fixed cause, or, where the release deliberately changed the behaviour, that the check asserts the new intended behaviour at least as strongly; the release's intended behaviour is not reverted and unrelated behaviour is untouched — judged by review of the change set.: pass — The failures share one cause on the daemon request path: an exception raised while serving a request escaped the loop and left the caller without an outcome. The fix answers the caller with daemon API's INTERNAL_ERROR frame, logs the failure and keeps the main loop serving (forwarding.py, preemption.py), makes request tracking non-blocking for the operation, and keeps run_daemon advancing past a failed iteration (daemon.py). All edits sit in that request/iteration path, no native-tool-calling or other release behaviour is reverted, and no unrelated module is touched.
- Any behaviour repaired so the suite passes is backed by evidence that would fail if the defect returned — judged by review of the change set.: pass — The new module catches a reverted repair: it drives the real DaemonRequestServer over its Unix socket and asserts the internal-error code, the message carrying the raising cause, and the echoed request_id and operation; it asserts a later request is still served by the same running loop; it asserts an OSError while serving is answered rather than dropped; it exercises the step-boundary path through preemption.daemon_scope and Controller.drain; and it asserts run_daemon completes its remaining cycles and logs the failed iteration.
- Scope and constraints: the change stays within fixing the failing unit checks and their causes, adds no product functionality, introduces no repeat counter or hard limit interrupting the development loop, and commits no unrelated, temporary, debug or generated file.: pass — Only the three daemon-path modules and the new test module are committed; the added try/except paths are the failure-handling repair, answer_failure is an internal helper of DaemonRequestServer used by the same package's Controller, Exception is caught rather than BaseException so interrupts and signals still stop the loop, and no attempt counters or bounds are added.

## Blocking

- none

## Test Removals

- none


