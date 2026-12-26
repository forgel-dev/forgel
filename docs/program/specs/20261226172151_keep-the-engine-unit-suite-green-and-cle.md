# Task Spec: Keep the engine unit suite green and cleanly exiting

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the engine unit suite green and cleanly exiting |
| Project | — |
| Task | `20261226172151_keep-the-engine-unit-suite-green-and-cle` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T17:32:26+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine repository's full unit test run is not reliable evidence of green work: as the suite executes, the test process accumulates open files and connections until it can no longer open a file or start a command, so tests fail for that reason alone; and background work started during the run can keep the process alive after the last test, so the run never hands control back. Because every task is proven by this repository's unit checks and the release audit runs the suite once, a run that exhausts its capacity to open files or hangs on the way out makes the gate untrustworthy and turns a finished suite into a process that looks busy while nothing progresses.

**Outcome:** The engine repository's full unit suite runs to completion in green, with every test executed and no failures or errors; the run returns control by itself right after the last test finishes, within the time the runtime already allows for the repository's unit gate, with no background work surviving it; and the number of files and connections the test process holds open stays bounded and does not grow with the number of tests executed. Both properties are guarded by the repository's own automated checks, which fail when either regresses, and the green result is reached without removing, skipping or weakening any test.

## Product Intent

Forgel proves each task by its repository's unit gate and runs each repository's unit suite once in the release audit, so the engine's own gate must finish green and terminate by itself: a green run has to mean the work was done and verified, never that the process merely stopped answering, ran out of files to open, or was left hanging by work nobody released.

## User Experience

Whoever runs the engine's unit suite — the owner in a terminal, the runtime during a task's checks, or the release audit — watches the run go through every test, end green, and hand control back by itself. No step fails because the process ran out of files or connections to open, nothing has to be killed to regain the terminal, and progress keeps arriving as the run proceeds instead of stalling. When a run does fail, its complete output is there to read, end included.

## Roadmap

—

## Goals

- The engine repository's full unit suite runs to completion in green with every test executed.
- No test fails because the test process used up the files and connections it may hold open.
- The count of open files and connections held by the test process stays bounded and does not grow with the number of tests.
- The run returns control by itself right after the last test, with no background work surviving it and no termination from outside.
- Both properties are guarded by the repository's own automated checks that fail on regression, with no loss of coverage and with the single test-progress path intact.

## Non-Goals

- Changing what tests assert beyond what releasing resources and ending background work requires; the green result is never obtained by removing, skipping, weakening or making tests conditional.
- Splitting or sharding the suite across several processes or runs to stay under a limit on open files; the property must hold for one run of the whole suite.
- End-to-end verification and its scenarios: this task adds and alters no end-to-end scenario.
- Any other part of the product outside the engine's own code.
- Documentation of internal limits, timings, measurements or other volatile internals, and any automated check that reads documentation.
- Any attempt or retry cap, or stop timer, that interrupts the development loop or turns a genuine hang into a passing run.
- Unrelated speed-ups of the suite, or shortening its total running time beyond what releasing resources requires.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Unit tests belong to each repository's own gate; the release audit runs each repository's unit suite once. | FORGEL.md / AGENTS.md — D-125 |
| — | Any test at any stage runs only through one internal test-progress wrapper that emits structured real-time progress events suitable for the watchdog. | User decision log D-129, D-144 |
| — | Tests stream progress in real time without accumulated buffering, and the project's own test environment is adapted to that single wrapper. | User decision log D-130, D-131, D-145, D-146 |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | User decision log D-085, D-087, D-100, D-104 |
| — | Automated checks that read documentation are forbidden; correctness of documentation is established by review of the text. | User decision log D-023, D-143 |
| — | Full output of commands must reach every role that reads it, entire or page by page with the end reachable; cut-offs by character count are removed and checks must not fix truncation as expected behaviour. | User decision log D-155 |

## Functional Requirements

- **FR-1**: When the repository's full unit suite is executed to completion, every test in it runs and the run reports an overall successful result with no failures and no errors.
- **FR-2**: No test fails, and no command, file, connection or other resource fails to be opened or started, because the test process has used up the number of files and connections it may hold open at once.
- **FR-3**: The number of files and connections the test process holds open at any moment stays bounded for the whole run: it does not grow with the number of tests already executed, it returns to its earlier level once the work that opened them has ended, and it does not depend on how many tests the suite holds or will hold.
- **FR-4**: The suite becomes green with no loss of coverage: every test that existed before still runs and asserts the same behaviour, and none is removed, skipped, weakened or made conditional to avoid the failure.
- **FR-5**: After the last test finishes, the run ends on its own and returns control to whoever started it, reporting the successful overall result, within the time the runtime already allows for the repository's unit gate and without being ended from outside.
- **FR-6**: No background work started during the run outlives the test that started it or holds the process after the last test: when a test ends, the work it started has ended and the resources that work held are released.
- **FR-7**: The run ends because its work ends: no forced termination from outside and no abandoned still-running work makes the process disappear, and no attempt or retry cap that interrupts the development loop is introduced to shorten the run.
- **FR-8**: The repository's own automated checks demonstrate both properties and fail when either regresses: one shows the count of open files and connections staying bounded over a long sequence of tests rather than growing with their number, and one shows a full run ending on its own after the last test with no background work surviving it.

## User Stories

- As the owner, I want the engine's unit suite to end green and hand the terminal back by itself, so that a green run means the suite really passed and I never have to kill a hung process.
- As the runtime, I want a task's unit gate to complete and return on its own, so that progress watching and the release audit judge a finished run instead of a process that looks busy while nothing moves.
- As a developer of the engine, I want files, connections and background work released when the work that opened them ends, so that adding more tests can never make the run fail for lack of resources or refuse to end.

## Acceptance Criteria

- **AC-1**: A full execution of the repository's unit suite ends with every test run, no failures, no errors, and an overall successful result.
- **AC-2**: Across that full run the count of files and connections held open by the test process stays bounded with no growth as tests execute, and no failure in the run comes from a resource that could not be opened or a command that could not be started for that reason.
- **AC-3**: Every test present before the change is still present afterwards and asserts the same behaviour, with nothing removed, skipped or weakened.
- **AC-4**: After the last test completes, the run returns control by itself within the time budget of the repository's unit gate and reports success, with no termination from outside and no need to interrupt it.
- **AC-5**: No background work started by the run survives its end or holds the process after the last test, and the run's own records show the work it started finished with its resources released.
- **AC-6**: The repository's checks fail when the count of open files is made to grow with the number of tests, and fail when the process does not exit after the last test, so neither regression passes silently.

## Work Packages

### 1. A complete green run with bounded open files
- When the repository's full unit suite is executed to completion, every test in it runs and the run reports an overall successful result with no failures and no errors.
- No test fails, and no command, file, connection or other resource fails to be opened or started, because the test process has used up the number of files and connections it may hold open at once.
- The number of files and connections the test process holds open at any moment stays bounded for the whole run: it does not grow with the number of tests already executed, it returns to its earlier level once the work that opened them has ended, and it does not depend on how many tests the suite holds or will hold.
- The suite becomes green with no loss of coverage: every test that existed before still runs and asserts the same behaviour, and none is removed, skipped, weakened or made conditional to avoid the failure.
- A full execution of the repository's unit suite ends with every test run, no failures, no errors, and an overall successful result.
- Across that full run the count of files and connections held open by the test process stays bounded with no growth as tests execute, and no failure in the run comes from a resource that could not be opened or a command that could not be started for that reason.
- Every test present before the change is still present afterwards and asserts the same behaviour, with nothing removed, skipped or weakened.

### 2. The run returns control by itself
- After the last test finishes, the run ends on its own and returns control to whoever started it, reporting the successful overall result, within the time the runtime already allows for the repository's unit gate and without being ended from outside.
- No background work started during the run outlives the test that started it or holds the process after the last test: when a test ends, the work it started has ended and the resources that work held are released.
- The run ends because its work ends: no forced termination from outside and no abandoned still-running work makes the process disappear, and no attempt or retry cap that interrupts the development loop is introduced to shorten the run.
- After the last test completes, the run returns control by itself within the time budget of the repository's unit gate and reports success, with no termination from outside and no need to interrupt it.
- No background work started by the run survives its end or holds the process after the last test, and the run's own records show the work it started finished with its resources released.

### 3. Checks that catch the regression
- The repository's own automated checks demonstrate both properties and fail when either regresses: one shows the count of open files and connections staying bounded over a long sequence of tests rather than growing with their number, and one shows a full run ending on its own after the last test with no background work surviving it.
- The repository's checks fail when the count of open files is made to grow with the number of tests, and fail when the process does not exit after the last test, so neither regression passes silently.

## End-to-end Scope

—

## Scope Boundaries

- Releasing the files, connections and other resources the unit-suite run opens, so the count held by the test process stays bounded and independent of how many tests have executed.
- Ending every piece of background work the run starts before the run ends, so nothing holds the process after the last test.
- The repository's own automated checks that demonstrate both properties and fail when either regresses.
- Keeping the run on the repository's single test-progress path with progress reported as it happens, and keeping the complete run output readable by the roles that read it.
- Changing what tests assert beyond what releasing resources and ending background work requires; the green result is never obtained by removing, skipping, weakening or making tests conditional.
- Splitting or sharding the suite across several processes or runs to stay under a limit on open files; the property must hold for one run of the whole suite.
- End-to-end verification and its scenarios: this task adds and alters no end-to-end scenario.
- Any other part of the product outside the engine's own code.
- Documentation of internal limits, timings, measurements or other volatile internals, and any automated check that reads documentation.
- Any attempt or retry cap, or stop timer, that interrupts the development loop or turns a genuine hang into a passing run.
- Unrelated speed-ups of the suite, or shortening its total running time beyond what releasing resources requires.

## Risks

- Open files and surviving background work may have several independent sources, so fixing one leaves the run failing later in the suite; acceptance must be judged on a complete run, not a partial or short one.
- A fix shown only where many files may be open at once can pass while the leak persists; the property must also be shown where that allowance is small.
- Background work can be hidden by ignoring a request to stop or by being abandoned at exit; making the run end by force or by a stop timer would turn a genuine hang into a false pass and must be rejected in review.
- Releasing resources may change behaviour that the end-to-end scenarios also exercise; a regression there shows up only in the release audit's full end-to-end run, because this task declares no end-to-end scenario.
- The failure may appear only late in the suite, so a check over a short slice can be green while the full run still fails; the check must exercise a long sequence of tests.
- Shortening the run by sharding, deleting or skipping tests would satisfy the exit and resource criteria while destroying the evidence the gate exists for; the coverage criterion and review exist to catch that.
- Releasing a resource at the wrong moment can change what a test observes and produce intermittently red tests instead of a leak, so the suite must stay stable over repeated full runs.

## Open Questions

- None.

## Assumptions

- The full unit suite means the suite the repository's own unit gate runs; the separately declared end-to-end scenarios are outside this task.
- The reported symptoms — the process losing its ability to open files or start commands after enough tests, and background work keeping the process after the last test — are taken as given; locating their sources is part of the work, and only the observable outcome is fixed here.
- The time budget referred to as the bounded time of the run is the one the runtime already applies to the repository's unit gate; this task introduces no new bound.
- Bounded means a level independent of the number of tests executed and returning to that level between tests, not a specific numeric value.
- The machine that runs the suite may permit only a low number of simultaneously open files; the property must hold there, not only where the number is generous.
- No documentation change is expected, since user-facing documentation does not describe internal limits or timings.
- The work may touch behaviour shared with the end-to-end scenarios; this task declares no end-to-end scenario, and the release audit runs the full declared end-to-end set once, where such a regression would surface.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification: the full engine unit suite runs green and returns control by itself with bounded open files and no surviving background work, guarded by the repository's own checks.
- 1.0.1 — requirements and acceptance grouped into three cohesive work packages with titles; wording kept to observable outcomes.
- 1.0.2 — non-goals reworded to remove component and repository names.
