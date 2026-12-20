# Task Review: Move this project's own test environment onto the wrapper adapter

- Task: `20261220111927_move-this-project-s-own-test-environment`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T14:44:16+00:00

## Summary

The attributed change is a focused, self-consistent completion of this project's own test environment on the wrapper. It separates the runner's internal event prefix from the wrapper's public event prefix (keeping the public event shape and live-progress consumer untouched), makes the unit adapter preserve a leading `env VAR=value` prefix so the wrapped suite really receives its environment, hardens the wrapper so an adapter that cannot be applied or that raises while translating output turns into a reported, failing run instead of a silent pass, and adds tests that exercise per-test start/finish streaming, ordered start/finish pairing, readable lines, summary agreement with real `Ran N tests` counts, and env-prefix propagation. The declared e2e set and commands are untouched, no test or scenario is removed, skipped or weakened, and no interrupt counter or hard limit is introduced. The adversarial path (adaptation error) is an in-scope robustness detail of the adapter path, not a new interface.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/test_wrapper.py`
- `tests/test_project_test_environment.py`

## Requirements

- R1 — The project's own unit test suite runs through the single test-progress wrapper using an adapter written for that environment and reports as the suite proceeds.: pass — The unit suite is started through the wrapper with the unittest adapter, whose child runner translates each test lifecycle callback to an event flushed immediately; the added tests prove mid-run delivery.
- R2 — Every unit test produces a start report naming the test and running status, and a finish report naming the test, outcome and duration, both as they happen.: pass — The runner emits test_start at startTest and test_finish with status and duration at stopTest; a new test asserts one start before each finish, three starts for three finishes, and non-negative durations.
- R3 — Readable progress lines naming each test and its outcome accompany the structured reports in the same run output.: pass — The runner writes 'running <id>' and '<status> <id> (<duration>)' to stderr as flushed lines; the tests assert these lines appear next to the structured events in the same run.
- R4 — The run closes with a summary whose outcome and counts agree with the individual reports for passed, failed and skipped tests.: pass — A new test with one pass, one failure and one skip asserts summary status failed, counts 1/1/1, and that the count total equals the runner's own 'Ran N tests'.
- R5 — Every declared end-to-end run reports per named scenario through the project's adapter, with start and finish reports carrying identity, outcome and duration while the run is in progress.: pass — The declared e2e commands invoke the wrapper with the forgel-e2e adapter, which translates the scripts' native scenario start/finish reports; the adapter path for scenario events is unchanged and QA's declared e2e runs passed.
- R6 — A declared end-to-end run closes with a summary consistent with its per-scenario reports, and a failing scenario makes the run failing.: pass — The wrapper derives the e2e summary from the collected per-scenario events and marks the run failed when any scenario is failed; the adapter failure path now also cannot mask a failing run as passing.
- R7 — The declared end-to-end runs and their named scenarios are unchanged.: pass — The net change touches only the wrapper and its test file; the declared e2e commands, scenarios and their outcomes are untouched.
- R8 — Output collected while a wrapped run is still going carries the progress reports as produced; live progress lists started/finished items and shows finished only after the closing summary.: pass — The wrapper flushes each event line on emit and live_progress reports 'running' until a summary event is present; the added mid-run reader test observes progress while the child is still alive.
- R9 — A liveness judgement over a wrapped run sees ongoing progress reports as they are produced.: pass — Events are written and flushed one per line as tests finish; the live_progress consumer and the watchdog contract are unchanged by this task, as required by the non-goals.
- R10 — The unit suite and every declared end-to-end run are started only through the single wrapper, each environment through its own adapter.: pass — The unit adapter and the e2e adapter remain separate classes registered under their own adapter names, and the suite declaration in the environment contract runs through the wrapper; the diff does not add any bypass path.
- R11 — No existing test or scenario is deleted, skipped, loosened or replaced; no hard limit or repeat counter that interrupts the development loop is introduced.: pass — The attributed diff only adds tests (no removals), and the wrapper changes add no retry counters, timeouts or limits.
- AC-1/AC-2/AC-3 — unit suite start/finish reports per test, present before the run ends, with human-readable lines and a matching closing summary.: pass — Covered by the added tests: mid-run start/finish observation before process exit, ordered start/finish pairing, status and duration per test, readable lines, and summary counts checked against the runner's own count.
- AC-4/AC-5/AC-6 — declared e2e runs report per scenario as they run, close with a consistent summary reflecting failures, and keep their declared set unchanged.: pass — The e2e adapter and declared commands are untouched by the net change and QA's declared e2e runs passed; the adapter-failure hardening preserves failure visibility.
- AC-7/AC-8 — live progress derived from in-flight output and the liveness check see progress before the run completes.: pass — Line-by-line flushing is unchanged and proven by the mid-run reader test; live_progress reports a run finished only when its summary event is present.
- AC-9/AC-10 — review shows both environments started only through the wrapper with their own adapters, and no test or scenario is removed, skipped or loosened.: pass — Review of the wrapper shows separate unittest and forgel-e2e adapters under the single wrapper entry point, no bypass is added, and the diff contains no test deletions or weakening.

## Blocking

- none

## Test Removals

- none


