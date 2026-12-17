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
