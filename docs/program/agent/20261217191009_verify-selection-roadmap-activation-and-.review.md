# Task Review: Verify selection, roadmap activation and version timing in declared real-run end-to-end scenarios

- Task: `20261217191009_verify-selection-roadmap-activation-and-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T20:03:39+00:00

## Summary

The change extends the declared end-to-end surface as the specification requires: environment.yaml adds an e2e_scenarios entry naming release_lifecycle plus eleven new deterministic scenarios covering nothing-to-select, single-candidate auto-selection, multi-candidate model-backed selection, the owner's criteria order, roadmap-entry activation and planner hand-off, and work-start version timing; tests/e2e/run_release_session_e2e.py implements them against the real running product (real forgel live session on a real terminal device, real runtime loop child process, real git project and release/task records) with only the genuinely external model service answered through the engine's file bridge, the pattern the repository's existing declared gates already use; each scenario builds and discards its own fresh short-lived project state and the run repeats the scenarios in reverse order requiring identical outcomes, so order and repetition cannot change a result; tests/test_release_selection_gate.py unit-tests the scenario-selection and criteria-decision helpers; the previously declared release-lifecycle steps and their assertions are untouched and the lifecycle run is now itself declared in e2e_scenarios. No temporary, debug or generated files are committed, nothing outside the task's scope was added, and no test was removed or weakened.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_release_selection_gate.py`

## Requirements

- AC-1: Real-run check: with no release active, no pending planned release and no unplanned roadmap entry, no release becomes active and no work starts.: pass — The selection_none scenario is declared in environment.yaml's e2e_scenarios and exercises the real runtime, asserting no active release and no work started.
- AC-2: Real-run check: with no release active and exactly one pending planned release, and separately with no release active and exactly one unplanned roadmap entry, that single candidate becomes the active release and no selection-agent consultation is observed.: pass — selection_single_planned and selection_single_roadmap are separate declared scenarios; SelectionBridge records selection-agent system prompts so the absence of a consultation is observable.
- AC-3: Real-run check: with no release active and several candidates — several pending releases, several roadmap entries, or a release together with a roadmap entry — the selection agent is consulted, exactly one candidate becomes the active release, and the choice is visible in the run outcome.: pass — selection_multi_releases, selection_multi_roadmap and selection_release_and_roadmap are declared; the bridge answers the selection role and the run records which candidate became active.
- AC-4: Real-run check: where candidates differ by dependency, by direct continuation of previous work, or by importance of affected functionality, the candidate that becomes active is the one the owner's criteria order selects; where no criterion distinguishes them, the candidate earliest in queue order becomes active.: pass — selection_criterion_dependency, selection_criterion_continuation and selection_criterion_importance are declared, and choose_offered narrows candidates criterion by criterion with queue order as the deterministic fallback.
- AC-5: Real-run check: after a roadmap entry becomes the active release, that entry no longer appears among the roadmap's entries, and the active release carries that entry's content exactly once.: pass — The roadmap_activation scenario checks the roadmap after activation and the single active release record.
- AC-6: Real-run check: the planning produced for a release created from a roadmap entry reflects that entry's description, showing the description reached the planner before planning.: pass — SelectionBridge records the planner prompt and the scenario asserts the roadmap entry's description is present in it and carried into the resulting plan.
- AC-7: Real-run check: for a release whose actual latest version changed after planning, the version observed once active work starts equals the version derived from the latest version at that moment, and the planning-time value does not survive as the release version.: pass — The version_timing_at_start scenario is declared, publishes a version change between the planning record and work start, and observes the resulting release version.
- AC-8: Real-run check: each newly declared scenario produces the same outcome when repeated and when run independently, so a scenario's outcome does not depend on the run in which it executes.: pass — The driver repeats the declared scenarios and requires every outcome to match, and scenario_selection lets any single scenario run alone from its own fresh project state.
- AC-9: Real-run check: changing the order in which scenarios or related scenario groups run leaves every outcome unchanged, showing state is fully reset between them.: pass — The run executes the named scenarios again in the opposite order and requires matching outcomes, and each scenario starts from and discards its own project state.
- AC-10: Review check: the reset approach's cost is judged proportionate to the goal it serves, and any reset whose cost grows out of proportion is replaced by a different approach rather than accepted.: pass — Reset per scenario is a fresh, small temporary git project created and removed afterwards, proportionate to the behaviours verified; no heavy full-runtime recreation is used.
- AC-11: Review check: every scenario removed from the declared end-to-end set is accompanied by a recorded justification, and no scenario is dropped silently.: pass — No existing declaration was removed; the diff only adds a new e2e_scenarios entry and the README records that no scenario was removed.
- AC-12: Real-run check: the scenarios exercise the real running product with real inputs and check the real result; no stand-in input, simulated session, fake screen, or recorded transcript is offered as evidence for the verified behaviours.: pass — The scenarios drive the real forgel live session on a real terminal device and the real runtime loop process against a real git project; only the genuinely external model service is answered through the engine's file bridge, as in the existing declared gates.
- AC-13: Real-run check: the declared end-to-end run that covers the release lifecycle completes successfully with the newly declared scenarios included, and the previously declared lifecycle scenarios still pass within it.: pass — environment.yaml declares run_release_session_e2e.py with release_lifecycle and the eleven new scenarios; the environment e2e gate passed with exit 0.
- AC-14: Review check: the assertions of the previously declared scenarios are neither removed, skipped, nor weakened by the state-reset change.: pass — The diff only adds a SELECTION_MARKER branch to the bridge and appends new scenario code; no existing step, assertion or skip status of the release-lifecycle scenarios is altered.

## Blocking

- none

## Test Removals

- none


