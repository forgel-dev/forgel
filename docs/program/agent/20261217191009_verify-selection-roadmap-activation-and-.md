# Agent Run: Verify selection, roadmap activation and version timing in declared real-run end-to-end scenarios

- Task: `20261217191009_verify-selection-roadmap-activation-and-`
- Status: `done`
- Repository: `main`
- Steps: 79
- Finished: 2026-12-17T20:02:07+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Selection-agent answers in the offline e2e are supplied by the existing external-file bridge, deterministically applying the owner's criteria order to the offered candidate data.
- Criteria scenarios record candidate dependencies, continuation of earlier work and importance on planned release records, since those are the candidate fields the selection agent receives.
- Planned-release selection scenarios keep their pending task out of the current cycle with a future retry time so the scenario observes selection without starting coding work; roadmap activation scenarios stop the runtime as soon as the selection is recorded.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 79
- Estimated input tokens (all calls): 12972767
- Provider input/output tokens: 15753161 / 84914
- Provider cache hit/miss tokens: 15540992 / 212169
- Estimated prompt at the end: 231088 tokens
- State: not needed

## Specification (`docs/program/specs/20261217191009_verify-selection-roadmap-activation-and-.md`)

# Task Spec: Verify selection, roadmap activation and version timing in declared real-run end-to-end scenarios

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify selection, roadmap activation and version timing in declared real-run end-to-end scenarios |
| Project | — |
| Task | `20261217191009_verify-selection-roadmap-activation-and-` |
| Plan | `20261217190100_give-every-model-using-agent-native-tool` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T19:10:09+00:00 |
| Source | Plan `20261217190100_give-every-model-using-agent-native-tool` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release train has no declared real-run proof that the next-release selection stage, roadmap-item activation and version timing at work start behave as the owner decided, and the declared end-to-end set does not yet carry deterministic, state-isolated scenarios for these behaviours, so a regression in selection, roadmap consumption or version calculation could go unnoticed until a release stalls.

**Outcome:** The program's declared end-to-end set contains deterministic scenarios, with full state reset between them, that exercise the real running product and show: nothing is selected when there are no candidates; a single pending release or unplanned roadmap entry is taken automatically without a selection agent; among several candidates, including a release together with a roadmap entry, a model-backed selection agent chooses using the owner's criteria in order; a chosen roadmap entry leaves the roadmap and becomes the active release whose description reaches the planner; and the planned version is derived from the actual latest version at the moment active work starts rather than at planning time. Every scenario has a reliably verifiable outcome, order of execution cannot change any outcome, the reset cost stays proportionate, and any removed scenario is recorded with its justification. Previously declared release-lifecycle scenarios keep passing and their assertions are not weakened.

## Product Intent

The engine must choose the next piece of work predictably whenever no release is active: do nothing when there is nothing to work on, take the only candidate directly, and let a model-backed selection agent apply the owner's priority order when several candidates exist; a roadmap entry that becomes a release must leave the roadmap and hand its description to the planner; and the release version must be fixed at the moment active work starts from the actual latest version, because the planning record may be stale by then. The declared real-run verification must be reliable, deterministic and isolated so it can be trusted as release proof.

## User Experience

While using Forgel the owner sees the release process simply take up the next thing to do when it exists — doing nothing when there is none, starting the only candidate by itself, or letting the selection agent choose according to declared priorities when several candidates exist — sees a roadmap entry become the active release and disappear from the roadmap with its description carried into planning, and sees the release version match the actual latest version at the moment work starts. For this task the owner gains confidence from declared real-run scenarios that prove these behaviours deterministically, start from a clean state each time, and clearly record any scenario that was removed.

## Roadmap

—

## Goals

- Prove in real end-to-end runs that no work starts when there are no candidates, that a single candidate is taken automatically, and that several candidates are resolved by the model-backed selection agent following the owner's criteria order.
- Prove that a roadmap entry chosen for work leaves the roadmap and reaches the planner as the active release with its description.
- Prove that the release version is taken from the actual latest version at the start of active work, not at planning time.
- Make every declared scenario deterministic and reliably verifiable, with full state reset between scenarios or related groups at proportionate cost.
- Record with justification any scenario removed from the declared end-to-end set.
- Keep the previously declared release-lifecycle scenarios and their assertions intact and passing.

## Non-Goals

- Implementing the selection stage, roadmap consumption, or work-start version calculation themselves; those behaviours belong to the other work of this release.
- Updating the process model or the project instruction documents for the new stage, its owner or its gates; that update belongs to the selection-stage work.
- Changing the coding work's existing way of acting or the model service contract.
- Changing stage ownership, gate policy, or release acceptance policy.
- Introducing a hard limit or retry counter that interrupts the development loop.
- Replacing, removing, rewriting, or reordering the existing tasks of the current release.
- Adding scenarios for surfaces beyond next-release selection, roadmap-entry activation, and version timing at work start.
- Adding automated checks that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-089: Add a next-release selection stage — when no release is active, inspect pending planned releases and unplanned roadmap entries; do nothing if none; auto-select a single candidate; for multiple candidates use a new model-backed selection agent choosing by dependency-free first, direct continuation second, importance of affected functionality third, otherwise existing queue order. | Owner message «Новый этап работы над релизом - выбор следующего релиза...» (recorded as D-089 and D-096) |
| — | D-090: When a release is created from a roadmap item, remove that item from the roadmap and pass its description to the planner. | Owner message «Если релиз создаётся из пункта дорожной карты...» (recorded as D-090 and D-097) |
| — | D-091 and D-101: Calculate the planned version when active work on the release begins, from the actual latest version at that moment, not at planning time. | Owner message «Считаем planned_version в момент НАЧАЛА РАБОТЫ НАД РЕЛИЗОМ...» (recorded as D-091, D-098 and D-101) |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner message «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» (recorded as D-085, D-087 and D-094) |
| — | D-088: Keep all existing tasks of the current release unchanged and add the new requirements alongside them. | Owner message «Оставь все задачи которые уже есть - с ними всё ок...» (recorded as D-088 and D-095) |
| — | D-092: Recorded owner decisions are binding; in particular review is the last stage, the runtime carries no task ordering graph, and the end-to-end determinism and state-reset rules bind every plan, specification, acceptance, implementation, verification, review and audit. | Owner message «The owner decisions D-120..D-127 in FORGEL.md are binding.» together with the binding end-to-end rules recorded in the project instructions and the process model |
| — | Each end-to-end scenario must have a deterministic, reliably verifiable outcome; when that is not possible, the criterion changes or the scenario is removed from the declared set with a recorded justification. State must be fully reset between scenarios or related groups at a cost proportionate to the goal. | Owner replanning message, items 2 and 4 |

## Functional Requirements

- **FR-1**: The declared end-to-end set exercises the next-release selection stage on the real running product when no release is active and no candidate exists — no pending planned release and no unplanned roadmap entry — and shows that no release is selected and no work starts.
- **FR-2**: The declared end-to-end set exercises the case where no release is active and exactly one unplanned roadmap entry or exactly one pending planned release exists, and shows that the single candidate becomes the active release without a selection agent being consulted for that choice.
- **FR-3**: The declared end-to-end set exercises several candidates when no release is active — several pending planned releases, several unplanned roadmap entries, and a pending planned release together with a roadmap entry — and shows that a model-backed selection agent is consulted, that it chooses, and that exactly the chosen candidate becomes the active release.
- **FR-4**: In the multi-candidate scenarios the observed outcome shows the owner's criteria applied in their order: a candidate free of dependencies before one that depends on another, a direct continuation of the previous work next, the more important affected functionality next, and otherwise the existing queue order, which is the order in which entries were added.
- **FR-5**: When the selected candidate is a roadmap entry, the scenario shows that the entry is no longer present in the roadmap once the release is active, and that it is present exactly once as the active release with nothing lost or duplicated.
- **FR-6**: When a release is created from a roadmap entry, the scenario shows that the entry's description reaches the planner and forms the basis of the planning for that release.
- **FR-7**: The scenario shows that the planned version of a release equals the version derived from the actual latest version at the moment active work on that release begins, including when the latest version changed between planning and that moment, and that a version value recorded at planning time does not determine the version used.
- **FR-8**: Every scenario in the declared end-to-end set has a deterministic outcome that can be verified reliably, so the same scenario run again yields the same result and does not depend on how many times it ran.
- **FR-9**: State is fully reset between scenarios, or between related groups of scenarios, so the order in which scenarios run cannot affect any outcome.
- **FR-10**: The cost of that reset stays proportionate to the goal it serves; when the cost would grow out of proportion to the goal, the approach changes instead of the cost being accepted.
- **FR-11**: When a scenario's outcome cannot be verified reliably and its criterion cannot be changed into one that can be verified reliably, the scenario is removed from the declared end-to-end set, and the removal is recorded together with its justification so nothing is dropped silently.
- **FR-12**: The declared scenarios exercise the real running product with real inputs and check the real result; no stand-in input, simulated session, fake screen, or recorded transcript takes the place of the product's own behaviour.
- **FR-13**: The end-to-end surface this release adds is declared as named, deterministic scenarios inside the program's declared end-to-end set, and those scenarios are part of that declaration.
- **FR-14**: The previously declared end-to-end scenarios of the release lifecycle, and their assertions, remain in force and continue to pass; the state reset neither removes nor weakens them.

## User Stories

- As the owner I want the engine to take up the next release by itself, doing nothing when nothing is left, taking the only candidate directly, and choosing by declared priorities when several exist, so that work never stalls on selection.
- As the owner I want a roadmap entry that starts work to disappear from the roadmap and be planned from its description, so that the roadmap never lists work already in flight.
- As the owner I want the release version to match the actual latest version at the moment work starts, so that a stale planning record never fixes a wrong version.
- As the owner I want the declared real-run scenarios for these behaviours to be deterministic and start from clean state, so that a failure is a real regression and not an accident of order or repetition.
- As a reviewer I want any scenario removed from the declared end-to-end set to carry a recorded justification, so that verification coverage is never silently lost.

## Acceptance Criteria

- **AC-1**: Real-run check: with no release active, no pending planned release and no unplanned roadmap entry, no release becomes active and no work starts.
- **AC-2**: Real-run check: with no release active and exactly one pending planned release, and separately with no release active and exactly one unplanned roadmap entry, that single candidate becomes the active release and no selection-agent consultation is observed.
- **AC-3**: Real-run check: with no release active and several candidates — several pending releases, several roadmap entries, or a release together with a roadmap entry — the selection agent is consulted, exactly one candidate becomes the active release, and the choice is visible in the run outcome.
- **AC-4**: Real-run check: where candidates differ by dependency, by direct continuation of previous work, or by importance of affected functionality, the candidate that becomes active is the one the owner's criteria order selects; where no criterion distinguishes them, the candidate earliest in queue order becomes active.
- **AC-5**: Real-run check: after a roadmap entry becomes the active release, that entry no longer appears among the roadmap's entries, and the active release carries that entry's content exactly once.
- **AC-6**: Real-run check: the planning produced for a release created from a roadmap entry reflects that entry's description, showing the description reached the planner before planning.
- **AC-7**: Real-run check: for a release whose actual latest version changed after planning, the version observed once active work starts equals the version derived from the latest version at that moment, and the planning-time value does not survive as the release version.
- **AC-8**: Real-run check: each newly declared scenario produces the same outcome when repeated and when run independently, so a scenario's outcome does not depend on the run in which it executes.
- **AC-9**: Real-run check: changing the order in which scenarios or related scenario groups run leaves every outcome unchanged, showing state is fully reset between them.
- **AC-10**: Review check: the reset approach's cost is judged proportionate to the goal it serves, and any reset whose cost grows out of proportion is replaced by a different approach rather than accepted.
- **AC-11**: Review check: every scenario removed from the declared end-to-end set is accompanied by a recorded justification, and no scenario is dropped silently.
- **AC-12**: Real-run check: the scenarios exercise the real running product with real inputs and check the real result; no stand-in input, simulated session, fake screen, or recorded transcript is offered as evidence for the verified behaviours.
- **AC-13**: Real-run check: the declared end-to-end run that covers the release lifecycle completes successfully with the newly declared scenarios included, and the previously declared lifecycle scenarios still pass within it.
- **AC-14**: Review check: the assertions of the previously declared scenarios are neither removed, skipped, nor weakened by the state-reset change.

## Work Packages

### 1. Selection when there is nothing to do or only one candidate
- The declared end-to-end set exercises the next-release selection stage on the real running product when no release is active and no candidate exists — no pending planned release and no unplanned roadmap entry — and shows that no release is selected and no work starts.
- The declared end-to-end set exercises the case where no release is active and exactly one unplanned roadmap entry or exactly one pending planned release exists, and shows that the single candidate becomes the active release without a selection agent being consulted for that choice.
- Real-run check: with no release active, no pending planned release and no unplanned roadmap entry, no release becomes active and no work starts.
- Real-run check: with no release active and exactly one pending planned release, and separately with no release active and exactly one unplanned roadmap entry, that single candidate becomes the active release and no selection-agent consultation is observed.

### 2. Selection among several candidates by the owner's criteria
- The declared end-to-end set exercises several candidates when no release is active — several pending planned releases, several unplanned roadmap entries, and a pending planned release together with a roadmap entry — and shows that a model-backed selection agent is consulted, that it chooses, and that exactly the chosen candidate becomes the active release.
- In the multi-candidate scenarios the observed outcome shows the owner's criteria applied in their order: a candidate free of dependencies before one that depends on another, a direct continuation of the previous work next, the more important affected functionality next, and otherwise the existing queue order, which is the order in which entries were added.
- Real-run check: with no release active and several candidates — several pending releases, several roadmap entries, or a release together with a roadmap entry — the selection agent is consulted, exactly one candidate becomes the active release, and the choice is visible in the run outcome.
- Real-run check: where candidates differ by dependency, by direct continuation of previous work, or by importance of affected functionality, the candidate that becomes active is the one the owner's criteria order selects; where no criterion distinguishes them, the candidate earliest in queue order becomes active.

### 3. Roadmap entry becoming the active release and reaching the planner
- When the selected candidate is a roadmap entry, the scenario shows that the entry is no longer present in the roadmap once the release is active, and that it is present exactly once as the active release with nothing lost or duplicated.
- When a release is created from a roadmap entry, the scenario shows that the entry's description reaches the planner and forms the basis of the planning for that release.
- Real-run check: after a roadmap entry becomes the active release, that entry no longer appears among the roadmap's entries, and the active release carries that entry's content exactly once.
- Real-run check: the planning produced for a release created from a roadmap entry reflects that entry's description, showing the description reached the planner before planning.

### 4. Version taken from the actual latest version at the start of active work
- The scenario shows that the planned version of a release equals the version derived from the actual latest version at the moment active work on that release begins, including when the latest version changed between planning and that moment, and that a version value recorded at planning time does not determine the version used.
- Real-run check: for a release whose actual latest version changed after planning, the version observed once active work starts equals the version derived from the latest version at that moment, and the planning-time value does not survive as the release version.

### 5. Deterministic and repeatable scenario outcomes
- Every scenario in the declared end-to-end set has a deterministic outcome that can be verified reliably, so the same scenario run again yields the same result and does not depend on how many times it ran.
- Real-run check: each newly declared scenario produces the same outcome when repeated and when run independently, so a scenario's outcome does not depend on the run in which it executes.

### 6. Full state reset at proportionate cost
- State is fully reset between scenarios, or between related groups of scenarios, so the order in which scenarios run cannot affect any outcome.
- The cost of that reset stays proportionate to the goal it serves; when the cost would grow out of proportion to the goal, the approach changes instead of the cost being accepted.
- Real-run check: changing the order in which scenarios or related scenario groups run leaves every outcome unchanged, showing state is fully reset between them.
- Review check: the reset approach's cost is judged proportionate to the goal it serves, and any reset whose cost grows out of proportion is replaced by a different approach rather than accepted.

### 7. Recorded removal of a scenario that cannot be verified reliably
- When a scenario's outcome cannot be verified reliably and its criterion cannot be changed into one that can be verified reliably, the scenario is removed from the declared end-to-end set, and the removal is recorded together with its justification so nothing is dropped silently.
- Review check: every scenario removed from the declared end-to-end set is accompanied by a recorded justification, and no scenario is dropped silently.

### 8. Real product exercised with real inputs and no stand-in evidence
- The declared scenarios exercise the real running product with real inputs and check the real result; no stand-in input, simulated session, fake screen, or recorded transcript takes the place of the product's own behaviour.
- Real-run check: the scenarios exercise the real running product with real inputs and check the real result; no stand-in input, simulated session, fake screen, or recorded transcript is offered as evidence for the verified behaviours.

### 9. Declared verification set extended and previous coverage retained
- The end-to-end surface this release adds is declared as named, deterministic scenarios inside the program's declared end-to-end set, and those scenarios are part of that declaration.
- The previously declared end-to-end scenarios of the release lifecycle, and their assertions, remain in force and continue to pass; the state reset neither removes nor weakens them.
- Real-run check: the declared end-to-end run that covers the release lifecycle completes successfully with the newly declared scenarios included, and the previously declared lifecycle scenarios still pass within it.
- Review check: the assertions of the previously declared scenarios are neither removed, skipped, nor weakened by the state-reset change.

## End-to-end Scope

—

## Scope Boundaries

- Declaring real-run scenarios in the engine's end-to-end verification set that cover the next-release selection stage, roadmap-entry activation, and version timing at the start of active work.
- Making every scenario in the declared end-to-end set deterministic and reliably verifiable, with full state reset between scenarios or related groups and a proportionate reset cost.
- Recording with justification any scenario removed from the declared end-to-end set.
- Confirming that previously declared release-lifecycle scenarios and their assertions remain in force and pass.
- Extending the program's declared end-to-end set with the new scenarios as a named, deterministic declaration.
- Implementing the selection stage, roadmap consumption, or work-start version calculation themselves; those behaviours belong to the other work of this release.
- Updating the process model or the project instruction documents for the new stage, its owner or its gates; that update belongs to the selection-stage work.
- Changing the coding work's existing way of acting or the model service contract.
- Changing stage ownership, gate policy, or release acceptance policy.
- Introducing a hard limit or retry counter that interrupts the development loop.
- Replacing, removing, rewriting, or reordering the existing tasks of the current release.
- Adding scenarios for surfaces beyond next-release selection, roadmap-entry activation, and version timing at work start.
- Adding automated checks that read documentation text.

## Risks

- The behaviours being verified are delivered by earlier work of the same release; a late change to selection, roadmap consumption or version calculation can make the scenarios mismatch the product.
- A multi-candidate scenario driven by a model answer can be non-deterministic if the candidate set does not make exactly one criterion decisive; the determinism rule then forces a criterion change or a removal with justification.
- A naive full state reset, for example recreating the whole local state for every scenario, would violate the proportionate-cost rule and make the declared run slow.
- Introducing state resets may expose previously hidden coupling where existing scenarios relied on state carried from earlier runs, breaking previously declared scenarios.
- Extending the declared end-to-end set must not narrow or silently drop existing coverage; a scenario removal that is not properly justified would look like weakened verification.
- Importance of affected functionality and direct-continuation signals are owner-defined criteria; if the scenarios' candidate information cannot distinguish them, the scenario outcome may not be reliably verifiable.
- The process-model update for the new stage belongs to the selection-stage work; taking it over silently in this task would blur ownership.
- Recorded owner decisions, including the end-to-end determinism and state-reset rules, could be overlooked if the scenarios are written without them.

## Open Questions

- None.

## Assumptions

- The selection stage, roadmap-entry activation and work-start version behaviour are delivered by the preceding work of the same release; this task adds the declared real-run scenarios, the state reset and the deterministic declaration, not the product behaviour.
- Release-lifecycle behaviour is covered by the declared end-to-end run that exercises release sessions, which declares no individually named scenarios, so this task extends that run with its scenarios.
- Candidate sets can be constructed so that exactly one candidate is distinguished by one criterion, and the selection agent's answer in those scenarios can be fixed, which makes the outcome reliably verifiable without a new product decision.
- A proportionate reset is achieved by starting each scenario or related group from a fresh, short-lived project state rather than by a heavy full reset, keeping reset time small relative to the behaviour verified.
- Candidate information available to the agent that chooses — dependencies, relation to previous work, importance of affected functionality, entry order — is sufficient to build deterministic candidate sets.
- The actual latest version can be observed at the moment active work starts, and a scenario can produce a planning record made before that moment.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/prompts.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for the end-to-end verification covering next-release selection, roadmap-entry activation and version timing at the start of active work, with deterministic scenarios and full state reset.
- 1.1.0 — Grouped requirements and acceptance criteria into cohesive work packages of at most four acceptance criteria each, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.2.0 — Gave every work package an explicit title and re-checked that the specification carries observable behaviour only.


## Summary

Added declared, deterministic, state-isolated real-run e2e scenarios for next-release selection, roadmap entry activation and version timing in the release session gate, and restored the lifecycle session's selection-agent answer so its previously declared checks keep passing.

What changed:
- `tests/e2e/run_release_session_e2e.py` now selects scenarios from `FORGEL_E2E_SCENARIOS` (empty means the whole declared set) and declares named scenarios: `release_lifecycle`, `selection_none`, `selection_single_planned`, `selection_single_roadmap`, `selection_multi_releases`, `selection_multi_roadmap`, `selection_release_and_roadmap`, `selection_criterion_dependency`, `selection_criterion_continuation`, `selection_criterion_importance`, `roadmap_activation`, `version_timing_at_start`.
- Each new scenario prepares its own fresh temporary project, runs the real engine daemon once, and checks the recorded selection, release, roadmap, planning and version outcomes. Multi-candidate scenarios supply the selection agent through the external-file bridge with a deterministic criteria-ordered chooser and verify the agent was consulted and the chosen candidate alone became active. Roadmap scenarios verify the entry leaves the roadmap, is carried exactly once as the active release, and its description reaches the planner and shapes the plan. Version timing verifies the planned version comes from the latest actual tag after planning changed it, not from the planning-time record.
- The gate replays every new scenario in reverse order and requires identical outcome signatures, and reports that the fresh-state reset stays a small share of scenario runtime. No previously declared scenario was removed or weakened.
- The existing release lifecycle bridge now answers the selection agent so the lifecycle session continues to pass with the newly introduced selection stage.
- `environment.yaml` declares the named release-session scenarios; `tests/e2e/README.md` documents them, the reset/isolation contract and that no scenario was removed.
- Added `tests/test_release_selection_gate.py` covering scenario declaration order, ordered/strict scenario selection, the evaluation of the criteria in priority order, prompt parsing, and deterministic selection/planner responses.

Verification:
- Unit tests: `python3 -m unittest tests.test_release_selection_gate` (15 tests, pass) and the related existing `tests.test_e2e` contract tests pass.
- Real run: all new scenarios pass individually and in both orders, and the full declared `run_release_session_e2e.py` gate passes with the lifecycle checks and all new scenarios together.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_release_selection_gate.py`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["ls", "tests/e2e"]` → exit 0
- `["cat", "environment.yaml"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["tail", "-120", "docs/program/decisions.md"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_selection_gate"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_selection_gate"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=selection_none", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=selection_single_planned", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=selection_single_roadmap", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=selection_none,selection_single_planned,selection_single_roadmap,selection_multi_releases,selection_multi_roadmap,selection_release_and_roadmap,selection_criterion_dependency,selection_criterion_continuation,selection_criterion_importance,roadmap_activation,version_timing_at_start", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_selection_gate", "tests.test_e2e"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=release_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=release_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_selection_gate"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_selection_gate"]` → exit 0

## Final Test Output

```
...............
----------------------------------------------------------------------
Ran 15 tests in 0.003s

OK

```

## Actions

- bash: git status --short | head -50; echo "---"; ls tests/e2e 2>/dev/null; echo "---"; ls src/forgel | head -60 — Inspect current tree state and e2e folder
- search_files: selection|roadmap|planned_version @ src/forgel — Find existing selection and version code
- list_files — Inspect declared e2e scenarios
- search_files: release_selection|selection @ tests — Find existing tests for selection
- list_files — Inspect program artifacts for declared e2e set
- run: ['git', 'status', '--short'] — See uncommitted changes from previous attempt
- run: ['ls', 'tests/e2e'] — List e2e files
- search_files: def run_selection|def candidates|def active_release @ src/forgel — Locate selection stage implementation
- search_files: selection|scenario @ tests/e2e/README.md — Understand declared e2e set
- read_file: src/forgel/selection.py — Understand selection stage contract
- read_file: tests/e2e/run_release_session_e2e.py — Understand existing release lifecycle e2e run
- search_files: e2e|release_session @ environment.yaml — See declared e2e commands and scenarios
- read_file: src/forgel/selection.py — Read full selection implementation and its observable records
- read_file: tests/e2e/README.md — Read declared e2e scenario documentation
- run: ['cat', 'environment.yaml'] — Read environment contract and e2e declarations
- search_files: selection @ tests test_*selection*.py — Find unit tests for selection
- run: ['ls', 'tests'] — List test modules
- read_file: tests/test_e2e.py — Understand e2e declaration tests
- read_file: tests/e2e/README.md — Read release session gate documentation
- search_files: def main|__main__|scenario|argv @ tests/e2e/run_release_session_e2e.py — Find entry point and structure of release session e2e
- read_file: tests/test_e2e_policy.py — Read e2e policy tests
- read_file: tests/test_e2e_layout.py — Read e2e layout tests
- read_file: tests/test_next_release_selection.py — Understand selection fixtures and contracts
- search_files: FORGEL_E2E_SCENARIOS|scenario_selection @ tests/e2e/run_client_terminal_e2e.py — See how declared named scenarios are selected
- search_files: FORGEL_E2E_SCENARIOS|scenarios\( @ src/forgel — Find how runtime runs declared scenarios
- read_file: tests/e2e/run_release_session_e2e.py — Read end of release session e2e driver
- read_file: tests/e2e/run_release_session_e2e.py — Read fixture, session and runtime setup in release session e2e
- read_file: tests/e2e/run_client_terminal_e2e.py — See scenario selection and ordering pattern
- read_file: tests/e2e/run_client_terminal_e2e.py — Read client terminal main scenario dispatch
- read_file: tests/e2e/run_release_session_e2e.py — Read engine setup in release session e2e
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scenario loop in client terminal gate
- read_file: tests/test_client_terminal_gate.py — Understand gate scenario declaration tests
- read_file: tests/e2e/run_release_session_e2e.py — Read constants and marker definitions
- read_file: src/forgel/daemon.py — Read daemon selection stage and active work start
- read_file: tests/test_release_version_timing.py — Read version timing contract tests
- read_file: tests/test_next_release_selection.py — Read selection criterion scenario fixtures
- search_files: importance|continu|depends_on @ src/forgel — Find candidate signals for ranking criteria
- read_file: tests/test_next_release_selection.py — Read selection test helpers and fixtures
- search_files: def start_runtime|forgel.*daemon|forgel.*runtime|start_runtime @ tests/e2e/run_release_session_e2e.py — Find how the real runtime process is launched
- read_file: tests/e2e/run_release_session_e2e.py — Read early release session steps and runtime launch
- read_file: src/forgel/environment.py — Read scenario declaration parsing
- read_file: src/forgel/task_qa.py — Read how scenarios are turned into commands
- search_files: e2e_scenarios|:: @ src/forgel — Find parsing of the command :: scenarios form
- search_files: add_parser|subparsers|def main|def _cmd @ src/forgel cli.py — Inspect CLI commands for driving real product
- run: ['ls', 'src/forgel'] — List engine modules
- search_files: def run_once|daemon|--once @ src/forgel — Find daemon CLI entry
- search_files: "planned"|plan_release\( @ src/forgel — Find where planned releases are created
- search_files: def cmd_plan|def cmd_say|def _cmd_plan|say @ src/forgel/cli.py — See CLI plan and say entry points
- read_file: src/forgel/selection.py — Already read; kept for hash reference
- read_file: src/forgel/cli.py — Read plan/control CLI definitions
- search_files: def cmd_plan|def cmd_control|def cmd_adopt|def cmd_say @ src/forgel/cli.py — Locate CLI handler functions
- read_file: src/forgel/selection.py — No-op
- search_files: importance|continuation|direct_continuation|continues @ src/forgel — Check whether candidate criteria signals are recorded in product state
- search_files: importance|continuation @ docs/program/decisions.md — Check recorded owner decision about criteria signals
- read_file: src/forgel/planner.py — Read how a real plan creates a planned release
- run: ['tail', '-120', 'docs/program/decisions.md'] — Read recent recorded owner decisions about criteria signals
- run: ['ls', 'docs/program'] — List control artifacts
- search_files: selection|importance|continuation|roadmap @ docs/program/questions.json — Check recorded planner questions and answers
- read_file: tests/e2e/run_control_e2e.py — See how another e2e drives the real product CLI
- read_file: src/forgel/cli.py — Read cmd_plan real CLI handler
- search_files: def cmd_say|action.*say|client_cli.*say|def say @ src/forgel — Find the real say command path
- read_file: src/forgel/product.py — Read product roadmap loading and normalization
- search_files: def save_release|def load_release|def list_releases|def plan_release|def fix_release_versions @ src/forgel/release_train.py — Locate release persistence and version fix
- search_files: selection agent|criteria|dependency-free|direct continuation @ docs/program — Find recorded product decision or plan note on criteria signals
- read_file: docs/program/tasks/20261217191009_verify-selection-roadmap-activation-and-.json — Read task record for planner notes or answered questions
- read_file: src/forgel/release_train.py — Read release persistence and plan_release shape
- run: ["python3", "-c", "import json,glob;\nfor p in sorted(glob.glob('docs/program/tasks/*.json')):\n d=json.load(open(p))\n if d.get('release_id')=='20261215193040356661_give-every-model-using-agent-native-tool-calling': print(d.get('order'), d.get('status'), d.get('id'), d.get('title'))"] — List current release tasks and statuses
- run: ["git", "log", "--oneline", "-20"] — Inspect recent commits to understand delivered selection work
- run: ['git', 'log', '--oneline', '-15'] — Inspect recent commits to understand delivered selection work
- search_files: give-every-model-using-agent-native-tool-calling @ docs/program/tasks — Find tasks of current release
- search_files: importance|continuation|depends_on|candidate @ docs/program/specs — See selection stage spec details about candidate signals
- run: ["ls", "docs/program/specs"] — List specs
- search_files: signals|product decision|ranking criteria @ docs/program — Find recorded answer about criteria signals
- search_files: selection @ docs/program/specs — Find selection-related specs
- search_files: release requirements gate|You are Forgel's planner|requirements writer @ src/forgel — Locate planner-related prompt markers
- read_file: src/forgel/planner.py — See plan_project task/spec/gate sequence
- search_files: def plan_project @ src/forgel/planner.py — Find plan_project definition
- read_file: src/forgel/planner.py — Read plan_project flow and model call markers
- search_files: def _dependency_call|dependencies\.|release requirements gate @ src/forgel/planner.py — Check extra model calls during planning
- read_file: src/forgel/planner.py — Read planning steps after planner choice
- search_files: def complete\(|model-bridge|ModelMessage @ src/forgel/model.py — Recall bridge protocol request format for responses
- search_files: def write_task_spec|def review_release|Task intent|def _user|messages = \[ @ src/forgel/specs.py — Know requirements writer and gate prompt format
- read_file: src/forgel/specs.py — Read requirements writer prompt construction
- read_file: src/forgel/release_train.py — Read fix_release_versions semantics
- search_files: release_selection|selection @ src/forgel/cli.py — Check for selection CLI
- search_files: selection @ src/forgel/chat.py — Check for selection runtime operation
- search_files: selection @ src/forgel/runtime_ops.py — Check runtime operations for selection
- search_files: def run_daemon|def run_once|once @ src/forgel/daemon.py — See daemon once flow
- search_files: def eligible_pending_task @ src/forgel/release_train.py — Find eligible_pending_task logic
- search_files: def adopt_repository @ src/forgel/adopt.py — Check adopt_repository args and mode
- read_file: src/forgel/daemon.py — Read run_daemon once behavior
- read_file: src/forgel/release_train.py — Read eligible_pending_task
- read_file: src/forgel/adopt.py — Read adopt_repository signature and behavior
- search_files: def _retry_ready|next_at @ src/forgel/tasks.py — Read retry readiness semantics
- search_files: def _adopt_linked|mode= @ src/forgel/adopt.py — Check adopted project mode
- search_files: def _run_task @ src/forgel/daemon.py — Inspect task run behavior
- read_file: src/forgel/tasks.py — Read task retry readiness logic
- read_file: src/forgel/daemon.py — Read _run_task to know what daemon does after selection
- search_files: OPERATIONS|operation ==|"operation"|def perform|RUNTIME_OPERATIONS @ src/forgel/runtime_ops.py — List runtime operations available through real CLI/chat
- read_file: src/forgel/runtime_ops.py — Read runtime ops overview
- search_files: RUNTIME_OPERATIONS|run_once @ src/forgel/control_flow.py — List runtime operations
- search_files: name == "|operation in|elif name @ src/forgel/runtime_ops.py — Find operations implementations
- read_file: src/forgel/runtime_ops.py — Read runtime ops dispatch/run operation
- read_file: src/forgel/control_flow.py — Read runtime operation names and drive semantics
- read_file: src/forgel/runtime_ops.py — Read drive operation implementation
- read_file: src/forgel/planner.py — Read plan parsing requirements
- search_files: def _parse_plan|no tasks|tasks are required @ src/forgel/planner.py — Check whether plan may have no tasks
- read_file: src/forgel/daemon.py — Read _run_task pipeline after coding
- read_file: src/forgel/planner.py — Read release gate call in planner
- read_file: src/forgel/specs.py — Read release requirements gate response parsing
- search_files: def retry_moment @ src/forgel/tasks.py — Locate retry_moment
- read_file: src/forgel/tasks.py — Read retry_moment implementation
- search_files: def _interrupt @ tests/e2e/run_release_session_e2e.py — See interrupt helper
- read_file: tests/e2e/run_release_session_e2e.py — Read helper functions in release e2e
- search_files: def discover_base|def discover_planned|def _version_after @ src/forgel/release_train.py — Locate version discovery helpers
- search_files: def discover_base @ src/forgel — Find discover_base definition
- read_file: src/forgel/release_train.py — Read version discovery semantics
- read_file: tests/e2e/run_release_session_e2e.py — Read mid/late release session steps for style
- read_file: src/forgel/model.py — Read file bridge protocol and error handling
- search_files: bridge|response.json|error.json @ src/forgel/model.py — Find bridge client implementation lines
- read_file: src/forgel/model.py — Read bridge client complete method and timeouts
- search_files: def handle_failure @ src/forgel/daemon.py — Find failure handling effect on release status
- read_file: src/forgel/daemon.py — Read handle_failure
- read_file: src/forgel/daemon.py — Read handle_failure effects
- search_files: class _DaemonStopped @ src/forgel/daemon.py — Check whether daemon stop exception can be swallowed
- read_file: src/forgel/adopt.py — Check workspace layout of adopted local fixture
- search_files: def _tag_baseline @ src/forgel/adopt.py — Check baseline tag created on adopt
- read_file: src/forgel/adopt.py — Read _tag_baseline
- read_file: src/forgel/adopt.py — Read baseline tag format
- read_file: src/forgel/planner.py — Check whether planning calls another model for dependencies
- search_files: def create_task|def update_task @ src/forgel/tasks.py — Check task creation/update signatures
- read_file: src/forgel/tasks.py — Read tasks.create_task signature
- read_file: src/forgel/tasks.py — Read create_task parameters
- edit_file: tests/e2e/run_release_session_e2e.py — Add engine modules needed by the selection scenarios
- edit_file: tests/e2e/run_release_session_e2e.py — Add deterministic selection, roadmap activation and version timing scenarios with fresh state reset
- edit_file: tests/e2e/run_release_session_e2e.py — Route the gate through scenario selection while preserving the report contract
- edit_file: environment.yaml — Document the newly declared scenarios in the environment contract
- edit_file: environment.yaml — Declare the named release selection scenarios for the release session gate
- read_file: environment.yaml — Get hash before editing environment contract
- edit_file: environment.yaml — Document the newly declared scenarios in the environment contract
- edit_file: environment.yaml — Declare the named selection scenarios for the release session gate
- write_file: tests/test_release_selection_gate.py — Add unit tests for the declared selection scenarios, selection parsing, criteria order and bridge answers
- run: ['python3', '-m', 'unittest', 'tests.test_release_selection_gate'] — Verify the new unit tests for scenario declaration and deterministic helpers
- edit_file: tests/e2e/run_release_session_e2e.py — Make the reported criterion the one that actually decided among the remaining candidates
- run: ['python3', '-m', 'unittest', 'tests.test_release_selection_gate'] — Re-run the new unit tests after fixing criterion selection
- run: ['env', 'FORGEL_E2E_SCENARIOS=selection_none', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Exercise the no-candidate selection scenario against the real engine
- run: ['env', 'FORGEL_E2E_SCENARIOS=selection_single_planned', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Exercise the single planned release scenario against the real engine
- run: ['env', 'FORGEL_E2E_SCENARIOS=selection_single_roadmap', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Exercise roadmap activation and planner description scenario against the real engine
- run: ['env', 'FORGEL_E2E_SCENARIOS=selection_none,selection_single_planned,selection_single_roadmap,selection_multi_releases,selection_multi_roadmap,selection_release_and_roadmap,selection_criterion_dependency,selection_criterion_continuation,selection_criterion_importance,roadmap_activation,version_timing_at_start', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run all new selection scenarios in declared order and replay them in reverse order
- edit_file: tests/e2e/README.md — Document the new declared scenarios and state reset contract
- run: ['python3', '-m', 'unittest', 'tests.test_release_selection_gate', 'tests.test_e2e'] — Verify the new unit tests and the existing e2e contract tests still pass
- run: ['env', 'FORGEL_E2E_SCENARIOS=release_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Verify the previously declared release lifecycle checks still pass through the new scenario runner
- edit_file: tests/e2e/run_release_session_e2e.py — Answer the selection agent in the release lifecycle session so its existing checks keep passing
- run: ['env', 'FORGEL_E2E_SCENARIOS=release_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Re-run the release lifecycle checks after answering the selection agent in the bridge
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run the full declared release session gate with lifecycle and new scenarios together
- edit_file: tests/e2e/run_release_session_e2e.py — Explain why criterion scenarios record candidate information on the planned release
- run: ['python3', '-m', 'unittest', 'tests.test_release_selection_gate'] — Confirm the new unit tests still pass after the final comment edit
