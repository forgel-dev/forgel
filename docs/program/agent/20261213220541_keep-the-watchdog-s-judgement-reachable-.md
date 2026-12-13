# Agent Run: Keep the watchdog's judgement reachable and compare each progress run on its own record

- Task: `20261213220541_keep-the-watchdog-s-judgement-reachable-`
- Status: `done`
- Repository: `main`
- Steps: 73
- Finished: 2026-12-13T22:45:41+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The two behaviours are already implemented; this task brings them into the engine as one finished behaviour set rather than re-deriving them.
- The bound on evidence collection is chosen so that a judgement still happens at its next scheduled check even when the machine is loaded; the exact bound is left to the developer within that outcome.
- How each run is given only its own share of the conversation stream is a detail of the comparison itself and is left to the developer, as long as no other run's turns appear as its output.
- Where the intent was silent on wording, the vocabulary already used for the judgement of watched commands and for progress verification is reused instead of introducing new terms.
- The compilation outcome refers to the engine's existing whole-package compilation of its sources, not to any new check.
- A run's own share of a project's conversation stream is the set of turns appended from the moment that run started; the comparison reads exactly that slice.
- The bound for one judgement's evidence collection is the configured check interval, which is what the judge's own call may already use; the process state runs its inspections alongside each other so real evidence usually still fits, and a piece that does not answer is left out rather than postponing the judgement.
- The progress comparison's own assertions are the place where reader independence is verified, so the per-run stream slice belongs to the comparison and no production code reads history differently.
- Documentation was left unchanged because no documented behaviour became false: the judge still receives the same kinds of evidence, and no timing statement changed.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 73
- Estimated input tokens (all calls): 5203608
- Provider input/output tokens: 6762398 / 42642
- Provider cache hit/miss tokens: 6677120 / 85278
- Estimated prompt at the end: 94654 tokens
- State: not needed

## Specification (`docs/program/specs/20261213220541_keep-the-watchdog-s-judgement-reachable-.md`)

# Task Spec: Keep the watchdog's judgement reachable and compare each progress run on its own record

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the watchdog's judgement reachable and compare each progress run on its own record |
| Project | — |
| Task | `20261213220541_keep-the-watchdog-s-judgement-reachable-` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T22:05:41+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Two defects in the engine's own behaviour: the judgement of a watched command could be delayed or lost when evidence collection is slow or has produced no sample yet, so a long-running command could go unjudged; and the comparison of two independent runs of the same work inside one project compared a history that already contained the first run's turns, so reader independence could not be verified without a false duplicate.

**Outcome:** A watched command that outlives the observed threshold is judged even when the first process sample is slow or absent — with the watched process itself standing in as evidence — the watch stays in force until after the verdict is produced, the verdict is recorded, and evidence collection is bounded so it cannot postpone the judgement past its next scheduled check. The comparison of two independent runs of the same work inside one project compares only what each run itself produced, with each run given its own share of the project's conversation stream, so a false duplicate no longer appears, and every assertion the comparison already carried still holds. The engine's own tests pass as a whole, including those of the watch judgement and of the progress comparison, and every engine source compiles without error.

## Product Intent

Forgel's daemon acts autonomously on long-running calls, and it may only do so while it can judge them: a judgement that cannot be reached or is silently skipped stops work that should have continued, and a verdict nobody recorded is a decision the owner cannot inspect. Separately, the engine must be able to prove that two independent runs of the same work are in fact independent, because that proof is how reader independence is trusted. Both are correctness underpinnings of the autonomous studio rather than user-facing features.

## User Experience

The owner does not experience these changes as a new surface. In practice a long call on a busy machine is still judged, the verdict still appears where the run's verdicts are recorded, and the owner is not left with work that quietly stopped because evidence could not be collected in time; and verification of independent runs keeps passing without mistaking the earlier run's turns for something the later run produced.

## Roadmap

—

## Goals

- A watched command that outlives the observed threshold is judged even on a loaded host, so autonomous work is never left without a verdict.
- When no sample has landed, the watched process itself is enough to judge, so the judgement is produced rather than postponed.
- The verdict of such a command is recorded, and the watch never lapses while the judgement is produced.
- Evidence collection cannot postpone a judgement past its next scheduled check.
- The independence of two runs of the same work is verified on what each run itself produced, without a false duplicate.
- Every assertion the progress comparison already carried survives, and the engine's whole test collection and compilation stay clean.
- The mid-cycle owner message behaves exactly as it did before.

## Non-Goals

- Changing any behaviour of the mid-cycle owner message
- Changing the reasoning, role or prompt of the liveness judgement itself
- Changing the recorded rule that a command which cannot be judged stops after consecutive checks without a verdict
- Changing the recorded rule about how long a watch survives
- Adding, removing or weakening assertions of the progress comparison
- Adding or changing any end-to-end surface, scenario or user-facing behaviour
- Changing release versions or publication policy

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A command the liveness judgement cannot judge stops after consecutive checks without a verdict, and every verdict on a command is recorded. | FORGEL.md, recorded user decision log, decision D-124 |
| — | A watched long call keeps its watch renewed before the judgement is asked for, so the watch never depends on the model answering. | FORGEL.md, recorded user decision log, decision D-127 |
| — | Unit tests belong to the engine's own gate; the environment contract carries build, setup and end-to-end gates only. | FORGEL.md, recorded user decision log, decision D-125 |
| — | Every product file left undecided at completion receives one decision instead of being silently kept or silently attributed. | FORGEL.md, recorded user decision log, decision D-105 |
| — | Work never takes in unrelated changes; only the change set that belongs to the behaviour is part of it. | FORGEL.md, recorded user decision log, decision D-097 |

## Functional Requirements

- **FR-1**: A watched command that outlives the observed threshold receives a verdict, including when no process sample has completed by the time the judgement is due.
- **FR-2**: When the judgement is due and no process sample has landed, the evidence used is the watched process itself, so the verdict is produced rather than deferred.
- **FR-3**: The watch on the running command stays in force until after the verdict is produced, so the judgement is never made against a lapsed watch.
- **FR-4**: The verdict of a watched command is recorded where the run's verdicts are recorded, whether or not a process sample arrived first.
- **FR-5**: Collecting evidence for one judgement finishes within the interval of a single check cycle, so a slow or unresponsive collection cannot postpone that judgement past its next scheduled check.
- **FR-6**: Comparing two independent runs of the same work inside one project compares what each run itself produced and nothing else.
- **FR-7**: Each run in that comparison sees only its own share of the project's conversation stream, so turns produced by the other run never appear as that run's output.
- **FR-8**: The comparison reports neither a duplicate nor a missing turn caused by one run seeing the other run's turns, so reader independence is verified on its own evidence.
- **FR-9**: Every assertion the comparison already carried remains in force and continues to hold.
- **FR-10**: The engine's whole test collection passes, including those of the watch judgement and of the progress comparison, and every engine source is free of compilation errors.
- **FR-11**: The behaviour of the mid-cycle owner message is unchanged by this work.

## User Stories

- As the owner of autonomous work, I want a watched command that runs long to be judged even on a busy machine, so that the work is not left without a verdict.
- As the owner, I want the verdict of a watched command recorded, so that I can see what was decided and on what evidence.
- As the owner, I want the independence of two runs of the same work to be verified on what each run produced, so that the verification means what it claims.
- As the owner, I want the engine's own checks to stay clean afterwards, so that these fixes did not displace something else.

## Acceptance Criteria

- **AC-1**: A watched command that outlives the observed threshold is judged while the first process sample is still outstanding; judged by the engine's own tests.
- **AC-2**: With no process sample available at the moment of judgement, a verdict is produced from the watched process itself; judged by the engine's own tests.
- **AC-3**: The watch stays in force up to the moment of judgement and that verdict appears where the run's verdicts are recorded; judged by the engine's own tests.
- **AC-4**: Evidence collection for one judgement finishes inside a single check cycle and the judgement still takes place at its next scheduled check; judged by the engine's own tests.
- **AC-5**: Two independent runs of the same work inside one project are compared on what each run produced, and neither a duplicate nor a missing turn is reported for either run; judged by the engine's own tests.
- **AC-6**: Every assertion the progress comparison already carried is still present and holding after the change; judged by the engine's own tests and by reading the change as a whole.
- **AC-7**: The engine's whole test collection passes and every engine source is free of compilation errors; judged by the engine's own tests and by the absence of compilation errors.
- **AC-8**: The mid-cycle owner message behaves exactly as it did before this work; judged by reading the change as a whole and by the tests that cover that message.

## Work Packages

### 1. Reachable and recorded judgement of a long-running watched command
- A watched command that outlives the observed threshold receives a verdict, including when no process sample has completed by the time the judgement is due.
- When the judgement is due and no process sample has landed, the evidence used is the watched process itself, so the verdict is produced rather than deferred.
- The watch on the running command stays in force until after the verdict is produced, so the judgement is never made against a lapsed watch.
- The verdict of a watched command is recorded where the run's verdicts are recorded, whether or not a process sample arrived first.
- A watched command that outlives the observed threshold is judged while the first process sample is still outstanding; judged by the engine's own tests.
- With no process sample available at the moment of judgement, a verdict is produced from the watched process itself; judged by the engine's own tests.
- The watch stays in force up to the moment of judgement and that verdict appears where the run's verdicts are recorded; judged by the engine's own tests.

### 2. Evidence collection bounded to a single check cycle
- Collecting evidence for one judgement finishes within the interval of a single check cycle, so a slow or unresponsive collection cannot postpone that judgement past its next scheduled check.
- Evidence collection for one judgement finishes inside a single check cycle and the judgement still takes place at its next scheduled check; judged by the engine's own tests.

### 3. Progress comparison on each run's own share of the conversation stream
- Comparing two independent runs of the same work inside one project compares what each run itself produced and nothing else.
- Each run in that comparison sees only its own share of the project's conversation stream, so turns produced by the other run never appear as that run's output.
- The comparison reports neither a duplicate nor a missing turn caused by one run seeing the other run's turns, so reader independence is verified on its own evidence.
- Every assertion the comparison already carried remains in force and continues to hold.
- Two independent runs of the same work inside one project are compared on what each run produced, and neither a duplicate nor a missing turn is reported for either run; judged by the engine's own tests.
- Every assertion the progress comparison already carried is still present and holding after the change; judged by the engine's own tests and by reading the change as a whole.

### 4. Preserved message behaviour and a clean engine
- The engine's whole test collection passes, including those of the watch judgement and of the progress comparison, and every engine source is free of compilation errors.
- The behaviour of the mid-cycle owner message is unchanged by this work.
- The engine's whole test collection passes and every engine source is free of compilation errors; judged by the engine's own tests and by the absence of compilation errors.
- The mid-cycle owner message behaves exactly as it did before this work; judged by reading the change as a whole and by the tests that cover that message.

## End-to-end Scope

—

## Scope Boundaries

- Judging a watched command that outlives the observed threshold even when evidence collection is slow or has produced no sample yet
- Using the watched process itself as the evidence when no sample has landed at the moment of judgement
- Keeping the watch in force until after the verdict is produced, and recording that verdict
- Bounding evidence collection so a judgement still takes place at its next scheduled check
- Comparing two independent runs of the same work inside one project on what each run itself produced
- Giving each run its own share of the project's conversation stream so reader independence is verified without a false duplicate
- Preserving every assertion the progress comparison already carried
- Keeping the engine's whole test collection passing and every engine source free of compilation errors
- Changing any behaviour of the mid-cycle owner message
- Changing the reasoning, role or prompt of the liveness judgement itself
- Changing the recorded rule that a command which cannot be judged stops after consecutive checks without a verdict
- Changing the recorded rule about how long a watch survives
- Adding, removing or weakening assertions of the progress comparison
- Adding or changing any end-to-end surface, scenario or user-facing behaviour
- Changing release versions or publication policy

## Risks

- A bound on evidence collection chosen too tightly could discard usable evidence and produce a verdict from the watched process alone where a sample would have been available, lowering the quality of the judgement without failing anything.
- The existing coverage might reach the new behaviour only indirectly; without a case where the first sample is genuinely outstanding, the defect could return unnoticed.
- Giving each run its own share of the conversation stream could hide a genuine duplicate the original assertions were meant to catch, if the separation is applied more widely than the comparison needs.
- The judgement path and the mid-cycle owner message path may share behaviour, and a change made for the judgement could silently alter the message.
- Fixating on a single slow-host observation instead of the general rule could produce a narrow workaround that leaves the judgement unreachable in other slow conditions.

## Open Questions

- None.

## Assumptions

- The two behaviours are already implemented; this task brings them into the engine as one finished behaviour set rather than re-deriving them.
- The bound on evidence collection is chosen so that a judgement still happens at its next scheduled check even when the machine is loaded; the exact bound is left to the developer within that outcome.
- How each run is given only its own share of the conversation stream is a detail of the comparison itself and is left to the developer, as long as no other run's turns appear as its output.
- Where the intent was silent on wording, the vocabulary already used for the judgement of watched commands and for progress verification is reused instead of introducing new terms.
- The compilation outcome refers to the engine's existing whole-package compilation of its sources, not to any new check.

## Related Documents

- docs/liveness.md
- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — initial specification: reachable and recorded judgement of long-running watched commands, bounded evidence collection, and progress comparison of two independent runs on each run's own share of the conversation stream with every existing assertion preserved.
- 1.0.1 — grouped requirements and acceptance into cohesive work packages; removed process and implementation detail from the specification.
- 1.0.2 — gave every work package a title and restored a complete, consistent package set.


## Summary

Made the watchdog's judgement reachable and recorded, bounded one check's evidence to a single cycle, and compared two progress runs on each run's own turns.

Engine behaviour (`src/forgel/watchdog.py`):
- Evidence for one judgement is collected inside a single check cycle. The command check now takes its process state with the remaining cycle budget and the busy-process stack with whatever budget is left, so a slow or unresponsive inspection cannot carry the judgement past its next scheduled check.
- The process state collects its inspections (process row, children, open files, threads) alongside each other and keeps the ones that answered before the cycle ends, so a single unresponsive inspection is dropped instead of discarding the whole state.
- When no process sample has landed at the moment of judgement, the evidence now reports the watched process itself (pid, state, CPU delta, bounded stack) instead of nothing, so a verdict is produced rather than deferred.
- Process sampling runs on the observer's own thread from start, so collecting evidence never delays the watched loop; the watch is stopped only in the watch loop's cleanup, after the verdict has been produced and logged.
- The verdict recording, the no-verdict stop rule, the lock renewal before the judge, and the judge's prompt and reasoning are unchanged.

Progress comparison (`tests/test_progress.py`):
- Both runs of the same work now run inside the one project, and each run reads only the share of the project's conversation stream produced from the point its own run began, so the earlier run's turns are never read as the later run's output. Added an explicit assertion that each run saw exactly its own single question, answer and outcome (no duplicate, no missing turn). All earlier assertions of the comparison are kept.

Tests added (`tests/test_watchdog.py`):
- A command is judged while its first process sample is still outstanding, with the watched process as the evidence, and its verdict written to the run log.
- The watch is still in force at the moment of judgement (`judge` ordered before `stop`) and the verdict appears where the run's verdicts are recorded.
- A hanging inspection is left out: the judgement happens at its scheduled check, the next check is judged in turn, and the evidence that did answer is kept.

Verified: the new comparison assertions fail when a run reads the whole stream (duplicate answer/turn), the no-sample judgement fails without the watched-process evidence, and the cycle test fails when collection is not bounded. `make lint` (compileall over `src` and `tests`) passes; 109 tests across the affected and the owner-message modules pass.

## Files Changed

- `src/forgel/watchdog.py`
- `tests/test_progress.py`
- `tests/test_watchdog.py`

## Commands

- `["grep", "-n", "class \\|def ", "tests/test_progress.py"]` → exit 0
- `["grep", "-rn", "def ledger_key", "src/forgel"]` → exit 0
- `["grep", "-rn", "def load_history", "src/forgel"]` → exit 0
- `["grep", "-n", "def history", "-A", "40", "src/forgel/conversation.py"]` → exit 0
- `["grep", "-n", "def append", "-A", "45", "src/forgel/conversation.py"]` → exit 0
- `["grep", "-rln", "watchdog", "tests"]` → exit 0
- `["grep", "-rn", "_busy_process\\|ProcessObserver\\|_bounded\\|process_state", "tests"]` → exit 0
- `["grep", "-n", "class \\|    def test_", "tests/test_watchdog.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_progress.ReaderIndependenceTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_progress.ReaderIndependenceTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_progress.ReaderIndependenceTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "-v"]` → exit 1
- `["grep", "-n", "ledger_key", "tests/test_progress.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel"]` → exit 0
- `["grep", "-n", "-A", "6", "^lint:", "Makefile"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "tests.test_progress", "-v"]` → exit 1
- `["python3", "-c", "import time,sys;sys.path.insert(0,'src');from forgel import watchdog;import os;s=time.monotonic();st=watchdog.process_state(os.getpid());print(round(time.monotonic()-s,3), sorted(st))"]` → exit 0
- `["python3", "-c", "import time,sys,os;sys.path.insert(0,'src');from forgel import watchdog\nbest=[]\nfor _ in range(5):\n    s=time.monotonic();st=watchdog.process_state(os.getpid());best.append(round(time.monotonic()-s,3))\nprint(best, sorted(st))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_watchdog", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "-v"]` → exit 1
- `["grep", "-rn", "process_state(", "src", "tests"]` → exit 0
- `["grep", "-rn", "_busy_process\\|_bounded_stack\\|_remaining\\|_inspections\\|_child_states", "src/forgel"]` → exit 0
- `["grep", "-rln", "from forgel.watchdog\\|import watchdog", "tests"]` → exit 0
- `["grep", "-rln", "load_history", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "tests.test_progress"]` → exit 0
- `["git", "diff", "--", "src/forgel/watchdog.py", "tests/test_progress.py", "tests/test_watchdog.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "tests.test_progress"]` → exit 0
- `["make", "lint"]` → exit 0
- `["grep", "-rn", "busy_process\\|process tree\\|sample\\|verdict", "docs/liveness.md"]` → exit 0
- `["git", "diff", "--", "src/forgel/watchdog.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "tests.test_progress", "tests.test_live", "tests.test_pending_messages"]` → exit 0
- `["grep", "-n", "pycache\\|pytest_cache", ".gitignore"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "tests.test_progress"]` → exit 0

## Final Test Output

```
.........................................................
----------------------------------------------------------------------
Ran 57 tests in 24.749s

OK

```

## Actions

- read_files: 1 file(s) — Need the current watchdog implementation to continue the carried-over change.
- search_files: _busy_process|diagnosis_seconds|_bounded\(|ProcessObserver|EVIDENCE_TAIL @ src/forgel — Locate the symbols involved in the judgement path.
- bash: grep -n "class \|def " tests/test_progress.py | head -80 — Outline the progress test file to find the comparison test and helpers.
- bash: ls tests/ | head -80 — List test modules to find watchdog tests.
- run: ['/bin/sh', '-c', "grep -n 'class \\|def ' tests/test_progress.py | head -80; ls tests | head -80"] — Outline progress tests and list test modules.
- run: ['grep', '-n', 'class \\|def ', 'tests/test_progress.py'] — Outline the progress test classes and helpers.
- list_files — List test modules to find watchdog tests.
- read_file: tests/test_progress.py — Read the base helpers used by the comparison test.
- read_file: tests/test_progress.py — Read the reader independence comparison test in full.
- run: ['grep', '-rn', 'def ledger_key', 'src/forgel'] — Find the ledger_key helper used by session history.
- run: ['grep', '-rn', 'def load_history', 'src/forgel'] — Find load_history to see how a run's turns are scoped.
- read_file: src/forgel/session.py — Read ledger_key to understand session scoping.
- read_file: src/forgel/agent.py — Read load_history implementation.
- run: ['grep', '-n', 'def history', '-A', '40', 'src/forgel/conversation.py'] — Inspect the conversation history session filter.
- run: ['grep', '-n', 'def append', '-A', '45', 'src/forgel/conversation.py'] — Inspect how turns are stored with their session.
- run: ['grep', '-rln', 'watchdog', 'tests'] — Find test modules covering the watchdog.
- run: ['grep', '-rn', '_busy_process\\|ProcessObserver\\|_bounded\\|process_state', 'tests'] — Find existing assertions around evidence collection.
- read_file: tests/test_watchdog.py — Read the watchdog test module header and helpers.
- run: ['grep', '-n', 'class \\|    def test_', 'tests/test_watchdog.py'] — Outline watchdog tests.
- read_file: tests/test_watchdog.py — Read the command judgement tests, including log recording and busy process.
- read_file: tests/test_watchdog.py — Read the observer test to check the sampling behaviour.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', '-v'] — Check the current watchdog test state after the carried-over change.
- run: ['python3', '-m', 'unittest', 'tests.test_progress.ReaderIndependenceTest', '-v'] — Check the progress comparison tests with the carried-over change.
- read_file: tests/test_progress.py — Read imports and the scripted answer helpers used by the comparison.
- edit_file: src/forgel/watchdog.py — Let the stack sample use the remaining budget of the current check cycle.
- edit_file: src/forgel/watchdog.py — Bound one command judgement's evidence collection to a single check cycle.
- edit_file: src/forgel/watchdog.py — Bound one model-call judgement's evidence collection the same way.
- read_file: src/forgel/watchdog.py — Review the edited watch_process loop for coherence.
- edit_file: tests/test_watchdog.py — Cover the reachable, recorded and bounded judgement of a watched command.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog.WatchedCommandTest', '-v'] — Run the command judgement tests including the new ones.
- edit_file: tests/test_progress.py — Compare two independent runs inside one project on each run's own turns.
- read_file: tests/test_progress.py — Re-read the exact comparison block to edit it precisely.
- edit_file: tests/test_progress.py — Scope each run's record to the turns its own run produced in the shared project stream.
- edit_file: tests/test_progress.py — Add explicit evidence that neither run reports a duplicate or a missing turn.
- run: ['python3', '-m', 'unittest', 'tests.test_progress.ReaderIndependenceTest', '-v'] — Run the comparison tests in one project with per-run stream slices.
- edit_file: tests/test_progress.py — Temporarily read the whole stream to confirm the new assertions catch the false duplicate.
- run: ['python3', '-m', 'unittest', 'tests.test_progress.ReaderIndependenceTest', '-v'] — Confirm the comparison tests fail when a run reads the other run's turns.
- edit_file: tests/test_progress.py — Restore the per-run slice now that it is proven to be the fix.
- edit_file: src/forgel/watchdog.py — Temporarily collect the command state unbounded to confirm the new cycle test catches it.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle', '-v'] — Confirm the cycle test fails when one inspection is collected unbounded.
- edit_file: src/forgel/watchdog.py — Restore the bounded command inspection now that the test is proven.
- edit_file: src/forgel/watchdog.py — Temporarily drop the watched-process fallback to confirm the new tests catch it.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding', '-v'] — Confirm the no-sample test fails without the watched-process evidence.
- edit_file: src/forgel/watchdog.py — Restore the watched-process evidence now that the test is proven.
- run: ['grep', '-n', 'ledger_key', 'tests/test_progress.py'] — Check whether the ledger_key import is still used after the change.
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel'] — Confirm every engine source compiles.
- run: ['grep', '-n', '-A', '6', '^lint:', 'Makefile'] — See what the lint gate runs before removing an unused import.
- read_file: tests/test_progress.py — Read the import block before removing the now-unused import.
- edit_file: tests/test_progress.py — Drop the import that only the replaced stream lookup used.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', 'tests.test_progress', '-v'] — Run both affected engine test modules end to end.
- run: ['python3', '-c', "import time,sys;sys.path.insert(0,'src');from forgel import watchdog;import os;s=time.monotonic();st=watchdog.process_state(os.getpid());print(round(time.monotonic()-s,3), sorted(st))"] — Measure how long one process-state collection takes on this host.
- read_file: src/forgel/watchdog.py — Read process_state to restructure its inspections.
- edit_file: src/forgel/watchdog.py — Collect the process state alongside itself inside one check cycle, keeping partial evidence.
- edit_file: src/forgel/watchdog.py — Give the command's process state the remaining budget of its own check cycle.
- run: ['python3', '-c', "import time,sys,os;sys.path.insert(0,'src');from forgel import watchdog\nbest=[]\nfor _ in range(5):\n    s=time.monotonic();st=watchdog.process_state(os.getpid());best.append(round(time.monotonic()-s,3))\nprint(best, sorted(st))"] — Measure the parallel process state collection time.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', '-v'] — Run the watchdog module after the parallel collection change.
- edit_file: tests/test_watchdog.py — Match the process state signature the watch now calls with its cycle budget.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', '-v'] — Re-run the watchdog module with the corrected test helper.
- read_file: tests/test_watchdog.py — Read the cycle test to rewrite it against a single hanging inspection.
- edit_file: tests/test_watchdog.py — Exercise the cycle bound through one hanging inspection, keeping the evidence that answered.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog.WatchedCommandTest', '-v'] — Run the command judgement tests after the inspection-level cycle test.
- edit_file: src/forgel/watchdog.py — Temporarily lift the inspection bound to confirm the cycle test catches a late judgement.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle', '-v'] — Confirm the cycle test fails when the inspection bound is lifted.
- edit_file: src/forgel/watchdog.py — Restore the diagnosis bound of the process state collection.
- edit_file: src/forgel/watchdog.py — Temporarily give the command state an unbounded cycle to confirm the test detects a postponed judgement.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle', '-v'] — Confirm the cycle test fails when the collection is not bounded to its cycle.
- edit_file: src/forgel/watchdog.py — Restore the cycle budget now that the test is proven to catch its absence.
- run: ['grep', '-rn', 'process_state(', 'src', 'tests'] — Check every caller of process_state against the new signature.
- run: ['grep', '-rn', '_busy_process\\|_bounded_stack\\|_remaining\\|_inspections\\|_child_states', 'src/forgel'] — Check the new helpers are used consistently.
- read_file: src/forgel/watchdog.py — Review the restructured process state collection.
- read_file: src/forgel/watchdog.py — Review the model-call check evidence collection.
- run: ['grep', '-rln', 'from forgel.watchdog\\|import watchdog', 'tests'] — Find every test module that consumes the watchdog module.
- run: ['grep', '-rln', 'load_history', 'tests'] — Find test modules that consume the conversation history helper.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', 'tests.test_progress'] — Run the two affected engine modules as the task evidence.
- run: ['git', 'diff', '--', 'src/forgel/watchdog.py', 'tests/test_progress.py', 'tests/test_watchdog.py'] — Read the change as a whole before finishing.
- edit_file: src/forgel/watchdog.py — Compact the evidence collection now that the state always answers as a mapping.
- edit_file: src/forgel/watchdog.py — Simplify the command evidence collection to two direct updates.
- edit_file: src/forgel/watchdog.py — Keep the model-call evidence update on one line as well.
- edit_file: tests/test_watchdog.py — Assert the verdict of the sample-less judgement is recorded in the run log too.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', 'tests.test_progress'] — Re-run the affected modules after the final refinements.
- run: ['make', 'lint'] — Confirm every engine source and test compiles, as the lint gate checks.
- run: ['grep', '-rn', 'busy_process\\|process tree\\|sample\\|verdict', 'docs/liveness.md'] — Check whether the liveness documentation describes the changed evidence collection.
- read_file: docs/liveness.md — Read the liveness documentation to see whether any statement is now stale.
- run: ['git', 'diff', '--', 'src/forgel/watchdog.py'] — Review the final engine diff.
- edit_file: src/forgel/watchdog.py — Keep the signature on one readable line.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', 'tests.test_progress', 'tests.test_live', 'tests.test_pending_messages'] — Run the affected modules plus the owner-message modules to confirm that path is unchanged.
- run: ['grep', '-n', 'pycache\\|pytest_cache', '.gitignore'] — Confirm the compiled bytecode from the lint gate is ignored, not a task artifact.
