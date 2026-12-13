# Task Review: Keep the watchdog's judgement reachable and compare each progress run on its own record

- Task: `20261213220541_keep-the-watchdog-s-judgement-reachable-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T22:47:53+00:00

## Summary

The attributed commit implements exactly the behaviour set the specification asks for. In the engine, the observer no longer takes its first sample synchronously on the starting thread (so an unresponsive sampler can no longer keep the watch loop from reaching the judge), evidence collection is bounded by a deadline taken at the start of each check and run through parallel, deadline-joined inspections plus a bounded stack sample, and _busy_process now falls back to the watched process itself when no sample has landed, so a verdict is produced from the watched process rather than deferred. The lock renewal stays before the judge in both watch_process and guard_call, and the observer is still stopped after the verdict, so the watch never lapses under the judgement; the verdict still reaches the run's log. The progress comparison was moved onto each run's own share of the project stream (history read from the point the run began instead of a session-filtered view) and a new assertion-bearing test proves that two runs of the same work in one project each see exactly their own question and answer, with no duplicate and no missing turn; the existing ReaderIndependenceTest assertions remain, no assertion was removed, the developer removed no test, the change stays inside the engine and touches no user-facing surface, and QA reported the whole collection and compilation clean. No temporary, debug or generated product file was committed; the untracked control records belong to the runtime's own completion decision. The only limitation of this review is that the displayed diff was truncated in the middle of the watchdog test additions, so the presence of a dedicated bounded-evidence test was taken from the passing gate rather than read directly.

## Requirements

- FR-1/AC-1: A watched command outliving the threshold is judged even when the first process sample is outstanding.: pass — ProcessObserver.start no longer blocks on an initial _take and the new test patches _sample_tree to stay unanswered until the judge is called; the command is still judged and stopped.
- FR-2/AC-2: With no sample landed, the watched process itself is the evidence, so a verdict is produced instead of deferred.: pass — _busy_process returns a busy_process entry for observer.pid with a bounded stack when observer.busiest() is None; the test asserts busy_process.pid equals evidence pid and an empty samples list.
- FR-3: The watch stays in force until after the verdict is produced.: pass — The observer is stopped only after the diagnoser returns; the new test records the order judge then stop, and renew_lock remains before the diagnoser in watch_process and guard_call.
- FR-4/AC-3: The verdict is recorded where the run's verdicts are recorded, with or without a sample.: pass — The verdict still flows through the existing log path; the tests assert the '[watchdog] hung' verdict line is present, including in the no-sample case.
- FR-5/AC-4: Collecting evidence for one judgement finishes inside a single check cycle.: pass — watch_process and guard_call take a deadline at check start, pass the remaining time to process_state and _busy_process, inspections run concurrently and are joined against that deadline, and stack sampling is wrapped in a bounded call; a slow inspection is dropped instead of postponing the judgement.
- FR-6/FR-7/AC-5: Two runs of the same work inside one project are compared on what each produced, each seeing only its own share of the stream.: pass — _work reads the project history from the index at which its own run began and drops the session-key filter; the new test runs both runs in the same project and asserts each sees exactly its own question and answer.
- FR-8: The comparison reports neither a duplicate nor a missing turn caused by cross-run visibility.: pass — test_neither_run_reads_a_duplicate_or_a_missing_turn asserts asked == ['what is this?'], answer == ['The answer.'] and outcomes == ['completed'] for both runs.
- FR-9/AC-6: Every assertion the comparison already carried remains in force and holding.: pass — Only the helper's history source changed; the existing equality and outcome assertions and the other ReaderIndependenceTest cases are untouched, and no test removal was detected in the attributed commit.
- FR-10/AC-7: The engine's whole test collection passes and every engine source compiles.: pass — QA reported pass for the environment gate and the task test command exited 0; make lint compiles src and tests.
- FR-11/AC-8: The mid-cycle owner message behaviour is unchanged.: pass — No message-handling code was touched; the diff is confined to evidence collection and the observer's sampling thread, and the owner-message tests in test_progress.py are unaffected.
- Constraint: no assertion of the watch judgement or the progress comparison was removed, weakened or skipped.: pass — The diff only adds watchdog tests, extends the comparison helper and adds a comparison test; the no-verdict and lock-renewal rules remain in force.
- Constraint: the change stays inside the engine and is one coherent behaviour set without unrelated files.: pass — Only src/forgel/watchdog.py with its two test files is attributed; the changed code is entirely the judgement reachability, bounded evidence collection and the run-scoped comparison; the uncommitted control records are runtime artifacts outside the commit.

## Blocking

- none

## Test Removals

- none


