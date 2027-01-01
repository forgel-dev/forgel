# Task Spec: Fix the leak of processes and temporary homes left behind by end-to-end and test runs

## Document Information

| Field | Value |
|-------|-------|
| Feature | Fix the leak of processes and temporary homes left behind by end-to-end and test runs |
| Project | — |
| Task | `20270101171659_fix-the-leak-of-processes-and-temporary-` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T17:17:01+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

End-to-end and test runs leave resources behind. A run that is aborted, a test run whose supervision is stopped, a command the liveness watchdog stops, and an engine daemon stopped in the middle of a task all leave running display servers, terminal emulators, engine daemons, detached child processes and temporary home directories. Those leftovers survive the run that started them, belong to no live run, and make the outcome of a later run depend on an earlier one — which breaks the binding rule that state is fully reset between end-to-end scenarios.

**Outcome:** No process and no temporary working directory started by an end-to-end or test run outlives that run. Stopping the supervision of a test run, or stopping the liveness watchdog, ends every descendant it started, including descendants that detached themselves from the run. Stopping the engine daemon ends the process tree of the task it is working on. Every end-to-end and test run removes every process and temporary home it started on normal completion and on interruption or termination. What earlier aborted runs left behind is reaped without an operator action and without disturbing a live run.

## Product Intent

Forgel's binding rules forbid retry limits and retry counters that interrupt the development loop, forbid duration or time budgets, and require state to be fully reset between end-to-end scenarios with a reset cost proportionate to its goal. Leaked displays, terminals, daemons and temporary homes of aborted runs defeat that rule and make verification unreliable, so the runtime must own complete cleanup of every resource a run starts. This is resource cleanup only: no duration or time limit and no new deterministic gate.

## User Experience

An owner or operator who interrupts, stops or aborts an end-to-end or test run, or stops the engine daemon mid-task, finds nothing of that run still running and nothing of it left on disk: no engine daemon, no display server, no terminal emulator, no temporary home directory. A run started afterwards behaves exactly as after a clean exit; the owner never hunts down stray processes or deletes stale temporary directories by hand, and never reruns a scenario because an earlier aborted run changed its outcome.

## Roadmap

—

## Goals

- Every process started by a test or end-to-end run ends before that run ends, whatever way the run ends.
- Descendants that detach from a run are still reached and ended.
- Stopping the engine daemon ends the process tree of the task in progress, not only the daemon.
- Every temporary home a run created is removed when the run ends or is stopped.
- What earlier aborted runs left behind is reaped automatically and never affects a later run.
- Cleanup never breaks a run's own outcome, never touches a live run, and never introduces a duration limit.

## Non-Goals

- No duration or time budget, limit or share of any kind is introduced anywhere, and no run, reset, cleanup or gate is failed or stopped because of how long it takes.
- No new deterministic gate or scenario-level pass/fail rule is added; cleanup never decides whether a run passed.
- No scenario of the declared end-to-end set is removed, narrowed or weakened.
- No change to product behaviour, command surface, engine-to-client interface behaviour, work selection, planning or release policy.
- No change to the behaviour delivered for users by any other product part than resource cleanup.
- No documentation rewrite, and no automated check ever reads a documentation file.

## User Decisions

| — | No explicit user decisions were recorded in this conversation. | — |

## Functional Requirements

- **FR-1**: When supervision of a test command ends, every process that command started has ended, including processes that detached themselves from the run so that a stop aimed at the run's own tree would not reach them.
- **FR-2**: When supervision of a test run is interrupted or terminated, it ends every process the run started — detached descendants included — removes the temporary working directories it created, and reports the run as not successful.
- **FR-3**: When the liveness watchdog stops a command it watches, or when the watchdog is itself stopped, every descendant of that command ends, including descendants that detached from it.
- **FR-4**: A descendant that does not end when asked to stop is still ended, so cleanup always completes; this escalation is part of cleanup and never decides the run's outcome.
- **FR-5**: Cleanup never depends on a descendant remaining attached to the run: a detached descendant is still found and ended.
- **FR-6**: Every temporary working directory created for test supervision or watchdog bookkeeping is removed when its run ends, whether normally or by interruption.
- **FR-7**: Stopping the engine daemon while it works on a task ends every process that task started, including processes that detached from the daemon, so that no process of the stopped task survives the stop.
- **FR-8**: The daemon stop still reports success, and an engine started afterwards takes up work again normally.
- **FR-9**: An engine started after the stop never finds a process of the stopped task still running under another owner.
- **FR-10**: Every end-to-end and test run removes every process and every temporary home it started when it completes normally.
- **FR-11**: Every end-to-end and test run removes every process and every temporary home it started when it is interrupted or terminated, and reports the run as not successful.
- **FR-12**: Processes a run detaches from itself — displays, terminal emulators and engine daemons it started — do not survive the end or the termination of that run.
- **FR-13**: Temporary homes and temporary directories a run created do not survive the end or the termination of that run.
- **FR-14**: A run started after an aborted run sees the same starting state as after a clean run: nothing the aborted run left behind changes its outcome.
- **FR-15**: Temporary homes and orphaned processes left by earlier aborted runs are reaped: homes of runs that no longer run are removed and processes started by such runs that are still alive are ended.
- **FR-16**: Reaping never ends a process and never removes a temporary home that belongs to a currently running test or end-to-end run.
- **FR-17**: Reaping needs no operator action: it happens whenever a test or end-to-end run operates in the same workspace, and it never fails, stops or halts a run.
- **FR-18**: Reaping is repeatable: a second pass right after a completed reaping finds nothing left to reap, and a reaping attempt never changes the outcome of a running run.
- **FR-19**: Existing run outcomes and reporting are preserved: the pass/fail result, exit outcome and structured test-progress reporting stay decided only by the tests and scenarios a run ran, except for the disappearance of leaked resources.
- **FR-20**: No scenario of the declared end-to-end set is removed, narrowed or weakened, and the rule that the cost of a state reset stays proportionate to its goal stays in force.
- **FR-21**: No duration or time budget, limit or share is introduced anywhere; no run, reset, cleanup or gate fails or stops because of how long it takes, and the liveness watchdog stays the only duration protection.
- **FR-22**: No new deterministic gate is added: cleanup adds no pass/fail rule for any scenario, and a run is never failed because cleanup took long or because a leftover was found and removed.
- **FR-23**: The change is limited to resource cleanup: no product behaviour, command surface, engine-to-client interface behaviour or planning behaviour changes.

## User Stories

- As the owner, I want an aborted end-to-end run to leave no daemon, display or terminal running, so that later verification runs measure the product and not the leftovers.
- As the owner, I want a stopped test run to end everything it started, so that no stray process keeps holding files or ports.
- As the owner, I want stopping the engine daemon mid-task to end the task's own processes, so that no orphaned child keeps working after the daemon is gone.
- As the owner, I want leftovers of earlier aborted runs reaped automatically, so that I never clean them up by hand.
- As the owner, I want cleanup that never interferes with a run still live, so that reaping and running work cannot kill each other.
- As the owner, I want cleanup that adds no duration budget and no new gate, so that the development loop stays protected by the liveness watchdog alone.

## Acceptance Criteria

- **AC-1**: {'criterion': 'A supervised test command that starts descendant processes that detach themselves from the run ends with none of those descendants alive.', 'check': 'repository checks'}
- **AC-2**: {'criterion': 'A supervised test run that is interrupted or terminated ends every process it started, detached descendants included, removes its own temporary working directories, and reports itself as not successful.', 'check': 'repository checks'}
- **AC-3**: {'criterion': 'When the liveness watchdog stops a watched command or is itself stopped, every descendant of that command ends, including a detached descendant and one that does not end when asked to stop.', 'check': 'repository checks'}
- **AC-4**: {'criterion': 'The temporary working directories created for test supervision and watchdog bookkeeping no longer exist after their run ends, normally or by interruption.', 'check': 'repository checks'}
- **AC-5**: {'criterion': 'After the engine daemon is stopped while working on a task, no process that task started is alive, including one that detached from the daemon.', 'check': 'repository checks'}
- **AC-6**: {'criterion': 'The daemon stop reports success, and an engine started afterwards takes up work again normally.', 'check': 'repository checks'}
- **AC-7**: {'criterion': 'An end-to-end or test run that reaches normal completion leaves no process and no temporary home it started.', 'check': 'repository checks'}
- **AC-8**: {'criterion': 'An end-to-end or test run that is interrupted or terminated leaves no process and no temporary home it started, including processes the run detached from itself, and reports itself as not successful.', 'check': 'repository checks'}
- **AC-9**: {'criterion': 'A run started after an aborted run produces the same result as after a clean run; nothing the aborted run left changes its outcome.', 'check': 'repository checks'}
- **AC-10**: {'criterion': 'Repeated runs accumulate no temporary homes, processes or other leftovers from the runs before them.', 'check': 'repository checks'}
- **AC-11**: {'criterion': 'Given temporary homes and orphaned processes left by an aborted run, a later run reaps them: those homes are gone and those processes are no longer alive.', 'check': 'repository checks'}
- **AC-12**: {'criterion': 'A reaping pass leaves the processes and temporary homes of a currently running run untouched.', 'check': 'repository checks'}
- **AC-13**: {'criterion': 'A second reaping pass immediately after the first finds nothing left to reap.', 'check': 'repository checks'}
- **AC-14**: {'criterion': "The repository's own checks stay green with no scenario, test or assertion removed, skipped or weakened, and the reset-cost-proportionality rule is still stated and unchanged.", 'check': 'review'}
- **AC-15**: {'criterion': 'Review of the change finds no duration or time budget, limit or share introduced by this work, and no run, reset, cleanup or gate that fails or stops because of how long it took.', 'check': 'review'}
- **AC-16**: {'criterion': 'Review finds no new deterministic gate or scenario-level pass/fail rule added by this work, and no change to product behaviour, command surface or engine-to-client interface behaviour.', 'check': 'review'}
- **AC-17**: {'criterion': "A run's pass/fail result, exit outcome and structured test-progress reporting are decided only by the tests and scenarios it ran, and not by cleanup timing or by a leftover being reaped.", 'check': 'repository checks'}

## Work Packages

### 1. A — Containment of the processes a test run and the liveness watchdog start
- When supervision of a test command ends, every process that command started has ended, including processes that detached themselves from the run so that a stop aimed at the run's own tree would not reach them.
- When supervision of a test run is interrupted or terminated, it ends every process the run started — detached descendants included — removes the temporary working directories it created, and reports the run as not successful.
- When the liveness watchdog stops a command it watches, or when the watchdog is itself stopped, every descendant of that command ends, including descendants that detached from it.
- A descendant that does not end when asked to stop is still ended, so cleanup always completes; this escalation is part of cleanup and never decides the run's outcome.
- Cleanup never depends on a descendant remaining attached to the run: a detached descendant is still found and ended.
- Every temporary working directory created for test supervision or watchdog bookkeeping is removed when its run ends, whether normally or by interruption.
- {'criterion': 'A supervised test command that starts descendant processes that detach themselves from the run ends with none of those descendants alive.', 'check': 'repository checks'}
- {'criterion': 'A supervised test run that is interrupted or terminated ends every process it started, detached descendants included, removes its own temporary working directories, and reports itself as not successful.', 'check': 'repository checks'}
- {'criterion': 'When the liveness watchdog stops a watched command or is itself stopped, every descendant of that command ends, including a detached descendant and one that does not end when asked to stop.', 'check': 'repository checks'}
- {'criterion': 'The temporary working directories created for test supervision and watchdog bookkeeping no longer exist after their run ends, normally or by interruption.', 'check': 'repository checks'}

### 2. B — Stopping the engine daemon ends the active task's process tree
- Stopping the engine daemon while it works on a task ends every process that task started, including processes that detached from the daemon, so that no process of the stopped task survives the stop.
- The daemon stop still reports success, and an engine started afterwards takes up work again normally.
- An engine started after the stop never finds a process of the stopped task still running under another owner.
- {'criterion': 'After the engine daemon is stopped while working on a task, no process that task started is alive, including one that detached from the daemon.', 'check': 'repository checks'}
- {'criterion': 'The daemon stop reports success, and an engine started afterwards takes up work again normally.', 'check': 'repository checks'}

### 3. C — Cleanup of a run on normal completion and on interruption or termination
- Every end-to-end and test run removes every process and every temporary home it started when it completes normally.
- Every end-to-end and test run removes every process and every temporary home it started when it is interrupted or terminated, and reports the run as not successful.
- Processes a run detaches from itself — displays, terminal emulators and engine daemons it started — do not survive the end or the termination of that run.
- Temporary homes and temporary directories a run created do not survive the end or the termination of that run.
- A run started after an aborted run sees the same starting state as after a clean run: nothing the aborted run left behind changes its outcome.
- {'criterion': 'An end-to-end or test run that reaches normal completion leaves no process and no temporary home it started.', 'check': 'repository checks'}
- {'criterion': 'An end-to-end or test run that is interrupted or terminated leaves no process and no temporary home it started, including processes the run detached from itself, and reports itself as not successful.', 'check': 'repository checks'}
- {'criterion': 'A run started after an aborted run produces the same result as after a clean run; nothing the aborted run left changes its outcome.', 'check': 'repository checks'}
- {'criterion': 'Repeated runs accumulate no temporary homes, processes or other leftovers from the runs before them.', 'check': 'repository checks'}

### 4. D — Reaping what earlier aborted runs left behind
- Temporary homes and orphaned processes left by earlier aborted runs are reaped: homes of runs that no longer run are removed and processes started by such runs that are still alive are ended.
- Reaping never ends a process and never removes a temporary home that belongs to a currently running test or end-to-end run.
- Reaping needs no operator action: it happens whenever a test or end-to-end run operates in the same workspace, and it never fails, stops or halts a run.
- Reaping is repeatable: a second pass right after a completed reaping finds nothing left to reap, and a reaping attempt never changes the outcome of a running run.
- {'criterion': 'Given temporary homes and orphaned processes left by an aborted run, a later run reaps them: those homes are gone and those processes are no longer alive.', 'check': 'repository checks'}
- {'criterion': 'A reaping pass leaves the processes and temporary homes of a currently running run untouched.', 'check': 'repository checks'}
- {'criterion': 'A second reaping pass immediately after the first finds nothing left to reap.', 'check': 'repository checks'}

### 5. E — Preservation of behaviour, no duration limit and no new gate
- Existing run outcomes and reporting are preserved: the pass/fail result, exit outcome and structured test-progress reporting stay decided only by the tests and scenarios a run ran, except for the disappearance of leaked resources.
- No scenario of the declared end-to-end set is removed, narrowed or weakened, and the rule that the cost of a state reset stays proportionate to its goal stays in force.
- No duration or time budget, limit or share is introduced anywhere; no run, reset, cleanup or gate fails or stops because of how long it takes, and the liveness watchdog stays the only duration protection.
- No new deterministic gate is added: cleanup adds no pass/fail rule for any scenario, and a run is never failed because cleanup took long or because a leftover was found and removed.
- The change is limited to resource cleanup: no product behaviour, command surface, engine-to-client interface behaviour or planning behaviour changes.
- {'criterion': "The repository's own checks stay green with no scenario, test or assertion removed, skipped or weakened, and the reset-cost-proportionality rule is still stated and unchanged.", 'check': 'review'}
- {'criterion': 'Review of the change finds no duration or time budget, limit or share introduced by this work, and no run, reset, cleanup or gate that fails or stops because of how long it took.', 'check': 'review'}
- {'criterion': 'Review finds no new deterministic gate or scenario-level pass/fail rule added by this work, and no change to product behaviour, command surface or engine-to-client interface behaviour.', 'check': 'review'}
- {'criterion': "A run's pass/fail result, exit outcome and structured test-progress reporting are decided only by the tests and scenarios it ran, and not by cleanup timing or by a leftover being reaped.", 'check': 'repository checks'}

## End-to-end Scope

—

## Scope Boundaries

- Containment of every process started by a supervised test command, including descendants that detach from the run, on normal completion and on interruption or termination.
- Containment by the liveness watchdog when it stops a command it watches or when it is itself stopped.
- Termination of the active task's whole process tree when the engine daemon is stopped.
- Cleanup of every process and temporary home an end-to-end or test run started, on normal completion and on interruption or termination.
- Reaping of temporary homes and orphaned processes of earlier aborted runs without disturbing a live run.
- Preservation of every existing scenario, outcome, progress report and reset-cost rule, with no duration budget and no new deterministic gate.
- No duration or time budget, limit or share of any kind is introduced anywhere, and no run, reset, cleanup or gate is failed or stopped because of how long it takes.
- No new deterministic gate or scenario-level pass/fail rule is added; cleanup never decides whether a run passed.
- No scenario of the declared end-to-end set is removed, narrowed or weakened.
- No change to product behaviour, command surface, engine-to-client interface behaviour, work selection, planning or release policy.
- No change to the behaviour delivered for users by any other product part than resource cleanup.
- No documentation rewrite, and no automated check ever reads a documentation file.

## Risks

- Reaping orphaned processes carries a real danger of ending a process that belongs to a live run, another project or an unrelated program; the conservative failure mode is to leave a leftover, never to end live work.
- A descendant can detach so that a stop aimed at the run's tree misses it, and a run cut short abruptly can never clean up after itself; containment must track descendants, and reaping must cover the abrupt case.
- The engine daemon runs a task's subprocesses through the same containment path; if the daemon stop does not reach both the watchdog-run commands and the sandbox's own process, a task's process tree survives the stop.
- Cleanup touches shared test infrastructure used by every declared end-to-end run, so an over-eager cleanup could hang or fail an existing scenario; no scenario may be weakened to accommodate it.
- Because no duration limit may be introduced, ending a descendant that refuses to stop relies on escalation rather than on a deadline; written carelessly, that escalation could become a budget that fails the run, contradicting the owner's prohibition.
- Existing checks may assert that something a run started is still present afterwards; such assertions must be corrected without weakening their other checks.
- Behaviour visible only when a full end-to-end run is interrupted is proven here by the repository's own checks and later by the release audit's run of the full declared set, so such a regression may surface later rather than in this task's own checks.

## Open Questions

- None.

## Assumptions

- This task adds no named end-to-end scenario of its own and therefore declares no end-to-end command; interrupted runs, stopped supervision, daemon stop and reaping are proven by the repository's own checks on real processes, and the release audit runs the full declared end-to-end set once.
- Interruption and termination are what a program can react to; an abrupt kill by the system cannot be caught and is covered by reaping on the next run.
- Three runtime components own child processes of a run and are in scope for containment: the supervision of a test run, the liveness watchdog and the engine daemon. The programs that start displays, terminals and daemons are the end-to-end and test runs themselves.
- Reaping tells a leftover from a live resource by the run that started it and whether that run still runs; the exact identification is an implementation decision, with the safety of live runs taking priority over completeness of reaping.
- A run cleans up its own resources before it reports its outcome, so a later run never observes a leftover of the run before it.
- The owner's prohibition on any duration or time budget and this cleanup requirement come from the owner's current replan request and are cited by that request, not by a numbered product decision; the prohibition is recorded as its own decision by another task of the same release.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification: containment of processes started by test runs, by the liveness watchdog and by stopping the engine daemon; cleanup on normal completion and on termination; reaping of leftovers of earlier aborted runs; preservation of scenarios with no duration budget and no new gate.
- 1.1.0 — requirements and acceptance grouped into cohesive work packages with integer indices; implementation terms removed from requirements, acceptance, constraints, goals, stories, risks and assumptions; end-to-end declaration emptied because the task adds no named scenario.
- 1.2.0 — work packages declared explicitly with integer indices mapping each requirement and acceptance entry to exactly one package, each package covering at most four acceptance criteria.
- 1.3.0 — every work package given its own title.
- 1.4.0 — remaining references to other product parts and repositories removed from constraints and non-goals.
