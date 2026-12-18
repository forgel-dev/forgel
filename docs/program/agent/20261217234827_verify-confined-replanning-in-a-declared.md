# Agent Run: Verify confined replanning in a declared real-run scenario

- Task: `20261217234827_verify-confined-replanning-in-a-declared`
- Status: `done`
- Repository: `main`
- Steps: 54
- Finished: 2026-12-18T00:32:27+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The scenario is named `confined_replan` and is appended to the existing release-session `e2e_scenarios` declaration, adding no separate declared run or user surface.
- Initial fixture state (active and other releases, roadmap, product description, other request and sizing) is prepared through the engine's own record helpers; the replan result and post-replan surrounding state come only from the real studio path.
- The absence of a volume sizing step is observed through the external model bridge role requests plus the unchanged sizing record, without inferring from timing or logs.
- The scenario scripts a changed product answer for the product-agent role so that a regression re-running product refresh changes the recorded product description and fails the scenario.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 54
- Estimated input tokens (all calls): 6791659
- Provider input/output tokens: 8040126 / 58299
- Provider cache hit/miss tokens: 7875456 / 164670
- Estimated prompt at the end: 176653 tokens
- State: not needed

## Specification (`docs/program/specs/20261217234827_verify-confined-replanning-in-a-declared.md`)

# Task Spec: Verify confined replanning in a declared real-run scenario

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify confined replanning in a declared real-run scenario |
| Project | — |
| Task | `20261217234827_verify-confined-replanning-in-a-declared` |
| Plan | `20261217233745_confine-release-replanning-to-the-replan` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T23:48:27+00:00 |
| Source | Plan `20261217233745_confine-release-replanning-to-the-replan` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The rule that replanning an existing release is confined to that release — no volume sizing, no change to the roadmap, the product description, other requests' sizing or any other release, while the owner's added requirements enter the replanned release's new plan — is proven today only by unit-level and planning-level checks. The declared real-run end-to-end set that the release audit executes contains release-work scenarios but none drives a replan through the real studio, so a regression that made a replan re-run sizing or disturb the surrounding state would pass the declared run unnoticed.

**Outcome:** The declared real-run end-to-end set for release work contains a scenario that replans an active release through the real studio with the owner adding requirements to it, and that scenario fails whenever the surrounding state changes or sizing runs again. Its outcome is deterministic and reliably verifiable, state is fully reset between scenarios, and the release audit's declared real run therefore proves confined replanning rather than only recording it.

## Product Intent

Replanning a running release must be a local, contained operation on one release, so that refining it never creates new plans, reshuffles the roadmap or disturbs the product description and other releases; and that guarantee must be proven by the real run the release audit executes, not only by unit tests.

## User Experience

The owner adds requirements to a running release during a replan and the declared real-run check confirms that only that release's plan changed: no sizing step, no roadmap or product-description edit, no change to other releases or other requests' sizing, and the added requirements present in the new plan. The run is deterministic and its scenarios isolated, so a passing run means the same thing every time and any regression makes the run fail.

## Roadmap

—

## Goals

- The declared real run proves that a release replan changes only the replanned release: the owner's added requirements enter its new plan, and no sizing, roadmap, product-description or other-release change occurs.
- The proof comes from a deterministic, isolated scenario, so the release audit's real run fails on any regression of confined replanning instead of relying on unit tests alone.

## Non-Goals

- Changing the confined replanning behaviour itself; it is delivered by the other tasks of this release.
- Adding a new declared end-to-end run, a new declared user surface or a new verification location.
- Changing the roadmap, the product description, request sizing or any other release's records.
- Removing or weakening existing end-to-end scenarios or unit tests that cover replanning.
- Introducing hard limits or retry counters that interrupt the development loop.
- Any automated check that reads documentation text; documentation stays review-only.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-103: Replanning an existing release is fully confined to that release: no sizing, no recalculation or change of the roadmap, the product description, other requests' sizing or any other release; the requirements added during the replan belong to the replanned release and must enter its new plan; roadmap entries and the sizing of other requests stay untouched. | Owner's requirement 1 as recorded in docs/program/decisions.md (D-103) |
| — | D-019 and D-020: verification must be a real end-to-end run, and verification on stubs or simulated input does not count as evidence. | Recorded user decision log (D-019, D-020); reaffirmed by the project's binding end-to-end verification rules |
| — | D-051: real end-to-end verification remains mandatory and must fail on a regression. | Recorded user decision log (D-051); project end-to-end verification rules |
| — | D-023: tests that read documentation text are forbidden; documentation correctness is judged by review. | Recorded user decision log (D-023) |
| — | Binding end-to-end rules: every end-to-end scenario must have a deterministic, reliably verifiable outcome, and state must be fully reset between scenarios or related groups so that order cannot affect any outcome, with a reset cost proportionate to the goal. | Project and repository instructions (end-to-end verification rules, FORGEL.md, AGENTS.md, runtime process model) |

## Functional Requirements

- **FR-1**: [Confined replan real-run scenario] The declared real-run end-to-end set for release work includes a scenario that replans an active release through the real studio, with the owner adding new requirements to that release during the replan.
- **FR-2**: [Confined replan real-run scenario] That scenario reaches its result through the product's own owner-driven release replanning path and never fabricates the resulting plan or the surrounding state directly.
- **FR-3**: [Confined replan real-run scenario] In that scenario the new plan of the replanned release contains the requirements the owner added during the replan.
- **FR-4**: [Confined replan real-run scenario] In that scenario the product description, the roadmap, the sizing of other requests and every other release are unchanged before and after the replan.
- **FR-5**: [Confined replan real-run scenario] In that scenario the replan starts no volume sizing step.
- **FR-6**: [Confined replan real-run scenario] The scenario fails whenever a replan re-runs sizing, changes the roadmap or the product description, changes another release or another request's sizing, or leaves the owner's added requirements out of the new plan.
- **FR-7**: [Confined replan real-run scenario] The scenario belongs to the already declared real-run set for release work and adds no separate declared run and no separate user surface of its own.
- **FR-8**: [Run determinism, isolation and real stack] The scenario has an outcome that is deterministic and reliably verifiable, and state is fully reset between scenarios or related groups so that the order in which scenarios run cannot change any outcome, with a reset cost proportionate to the goal it serves.
- **FR-9**: [Run determinism, isolation and real stack] The scenario exercises the real studio, its planning roles and its control state, with the external model's answer as the only scripted part and no stub, fake screen, recorded transcript or simulated input standing in for product behaviour.

## User Stories

- As the owner, I want the declared real run to execute a real release replan so that the confined-replan guarantee is proven by the run the release audit performs, not only by unit tests.
- As the owner, I want the run to fail if a replan resizes work or edits the roadmap, the product description or another release, so that confined replanning cannot silently regress.
- As the owner, I want every end-to-end scenario to have a deterministic outcome and isolated state, so that a passing run means the same thing every time.

## Acceptance Criteria

- **AC-1**: [Confined replan real-run scenario] The declared real-run set for release work, executed as declared, exercises the confined replan scenario and it passes.
- **AC-2**: [Confined replan real-run scenario] The scenario's outcome shows the owner's added requirements present in the new plan of the replanned release.
- **AC-3**: [Confined replan real-run scenario] The scenario's outcome shows the product description, the roadmap, other requests' sizing and every other release unchanged across the replan, and shows that no sizing step ran.
- **AC-4**: [Confined replan real-run scenario] A change that makes a replan re-run sizing or edit the roadmap, the product description or another release makes the declared real-run set fail at the confined replan scenario.
- **AC-5**: [Run determinism, isolation and real stack] Running the declared real-run set in different scenario orders yields the same outcome for every scenario, and no state from the confined replan scenario reaches another scenario.

## Work Packages

### 1. Confined replan real-run scenario
- [Confined replan real-run scenario] The declared real-run end-to-end set for release work includes a scenario that replans an active release through the real studio, with the owner adding new requirements to that release during the replan.
- [Confined replan real-run scenario] That scenario reaches its result through the product's own owner-driven release replanning path and never fabricates the resulting plan or the surrounding state directly.
- [Confined replan real-run scenario] In that scenario the new plan of the replanned release contains the requirements the owner added during the replan.
- [Confined replan real-run scenario] In that scenario the product description, the roadmap, the sizing of other requests and every other release are unchanged before and after the replan.
- [Confined replan real-run scenario] In that scenario the replan starts no volume sizing step.
- [Confined replan real-run scenario] The scenario fails whenever a replan re-runs sizing, changes the roadmap or the product description, changes another release or another request's sizing, or leaves the owner's added requirements out of the new plan.
- [Confined replan real-run scenario] The scenario belongs to the already declared real-run set for release work and adds no separate declared run and no separate user surface of its own.
- [Confined replan real-run scenario] The declared real-run set for release work, executed as declared, exercises the confined replan scenario and it passes.
- [Confined replan real-run scenario] The scenario's outcome shows the owner's added requirements present in the new plan of the replanned release.
- [Confined replan real-run scenario] The scenario's outcome shows the product description, the roadmap, other requests' sizing and every other release unchanged across the replan, and shows that no sizing step ran.
- [Confined replan real-run scenario] A change that makes a replan re-run sizing or edit the roadmap, the product description or another release makes the declared real-run set fail at the confined replan scenario.

### 2. Run determinism, isolation and real stack
- [Run determinism, isolation and real stack] The scenario has an outcome that is deterministic and reliably verifiable, and state is fully reset between scenarios or related groups so that the order in which scenarios run cannot change any outcome, with a reset cost proportionate to the goal it serves.
- [Run determinism, isolation and real stack] The scenario exercises the real studio, its planning roles and its control state, with the external model's answer as the only scripted part and no stub, fake screen, recorded transcript or simulated input standing in for product behaviour.
- [Run determinism, isolation and real stack] Running the declared real-run set in different scenario orders yields the same outcome for every scenario, and no state from the confined replan scenario reaches another scenario.

## End-to-end Scope

—

## Scope Boundaries

- A declared real-run scenario in the studio's release-work end-to-end set that replans an active release through the real studio with the owner's added requirements.
- Observations in that scenario of the replanned release's new plan and of the untouched surrounding state (product description, roadmap, other requests' sizing, other releases) and of the absence of a sizing step.
- Failure of that scenario when a replan regresses to re-running sizing or to changing the surrounding state, or when the owner's added requirements are missing from the new plan.
- Deterministic outcome and full state reset between scenarios (or related groups) with a reset cost proportionate to the goal.
- Changing the confined replanning behaviour itself; it is delivered by the other tasks of this release.
- Adding a new declared end-to-end run, a new declared user surface or a new verification location.
- Changing the roadmap, the product description, request sizing or any other release's records.
- Removing or weakening existing end-to-end scenarios or unit tests that cover replanning.
- Introducing hard limits or retry counters that interrupt the development loop.
- Any automated check that reads documentation text; documentation stays review-only.

## Risks

- A scenario that asserts only internal control records could pass while the product behaviour regresses; it must observe the real state after an owner-driven replan.
- Shared control state between release-work scenarios can make the new scenario pass or fail depending on order, which the determinism and state-reset rules forbid.
- The new scenario must not turn the run into a long one: an expensive full reset would violate the proportionate-cost rule and force a different reset approach.
- The scheduled external model answer in the scenario must be arranged so the owner's added requirements deterministically reach the replanned release's new plan; otherwise the outcome is not reliably verifiable.
- A scenario that does not exercise the owner-driven replan path adds no evidence, and duplicating the unit proofs of the confined planning mode would weaken rather than strengthen the run.
- The confined replan scenario must remain part of the declared real-run set the release audit executes; if it falls outside that declared set, the audit's run will not exercise it.

## Open Questions

- None.

## Assumptions

- The confined replanning behaviour (no sizing, no roadmap or product-description change, no other-release change, added requirements entering the new plan) is delivered by the other tasks of this release, so this task adds verification only.
- The plan of this release decided that the verification extends the existing declared release-work end-to-end scenarios rather than introducing a new declared run or surface; the confined replan scenario joins that declared set and is exercised alongside the release-work scenario it extends.
- The declared real-run set already scripts only the external model's answer and already resets state between its scenarios; the new scenario follows the same mode and the same reset discipline.
- The owner's added requirements are supplied in the scenario as a clarification of the running release, consistent with the recorded decision that replanning is confined to that release, never as a new product request for sizing.
- The absence of a sizing step is observable in the scenario's outcome (no request sizing run or record produced during the replan), not inferred from timing or logs.
- The untouched-state comparison covers the product description, the roadmap, other requests' sizing and every other release record.
- Unit tests for the confined planning mode and the replan operation already exist from the other tasks of this release and are not replaced by the scenario.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the confined-replanning real-run verification task.
- 1.1.0 — split the requirements and acceptance into two cohesive work packages, removed technical detail from requirements, acceptance, constraints, goals, risks, assumptions and user stories, and kept documentation verification review-only.
- 1.2.0 — gave every work package an explicit title and restated the scenario in product terms.


## Summary

Added the `confined_replan` scenario to the already declared release-work real-run end-to-end set. The scenario prepares a fresh isolated project with an active release, other releases and their tasks, roadmap entries, product description and another request's sizing and request doc; it opens the real `forgel live` studio session on a pseudo-terminal and sends the owner's replan request adding a requirement. The real release replan path runs with only the external model answers scripted by the bridge. The scenario verifies that the new plan of the replanned release contains the added requirement, that no volume sizing step ran, and that the product description, roadmap, other requests' sizing/requirements and every other release and its tasks are unchanged. The scripted planner only carries the added requirement when the replan prompt provides it, and the scripted product update deliberately changes state if a regression re-runs product refresh. Added unit tests covering the scenario declaration, its single declared run, its selectable order, the conditional scripted planner answer, and every regression the facts must fail on. Also updated the environment contract comment and the e2e documentation for the named scenario. Verified the scenario end-to-end with `FORGEL_E2E_SCENARIOS=confined_replan` and in a combined order with `selection_none` (`FORGEL_E2E_SCENARIOS=confined_replan,selection_none`), both green; ran the new and existing relevant unit tests green.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_confined_replan_gate.py`

## Commands

- `["ls", "-la", "tests/e2e"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=selection_none", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=confined_replan", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan_gate", "tests.test_release_selection_gate"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=confined_replan,selection_none", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["sed", "-n", "1,120p", "Makefile"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan_gate", "tests.test_release_selection_gate"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_release_session_e2e.py", "tests/test_confined_replan_gate.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan_gate", "tests.test_release_selection_gate"]` → exit 0

## Final Test Output

```
.................................
----------------------------------------------------------------------
Ran 33 tests in 0.009s

OK

```

## Actions

- bash: ls tests; echo ---; ls tests/e2e 2>/dev/null; echo ---; cat environment.yaml 2>/dev/null | head -80 — Inspect test layout and declared e2e set
- search_files: release_replan|replan @ tests
- run: ['ls', '-la', 'tests/e2e'] — List e2e test folder
- read_file: tests/e2e/README.md
- read_file: environment.yaml
- read_file: tests/e2e/run_release_session_e2e.py
- run: ['ls', 'docs/program/specs'] — List task specs of the current release
- search_files: def run_scenario|SCENARIOS|scenario_name|__main__|def main @ tests/e2e/run_release_session_e2e.py
- read_file: docs/program/specs/20261217234827_confine-the-release-replan-operation-to-.md
- read_file: docs/program/specs/20261217234827_add-a-confined-replanning-mode-to-the-pl.md
- read_file: docs/program/specs/20261217234827_keep-the-replanned-release-s-own-record-.md
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/test_confined_replan.py
- search_files: ^def |^class |^[A-Z_]+ = @ tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: release_replan|replanned|confined @ src/forgel
- search_files: def replan|replan_release|class.*Planner|confined @ src/forgel
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/planner.py
- search_files: def refresh_request @ src/forgel/agent.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/planner.py
- search_files: sizing|def size\(|def current_sizing @ src/forgel/product.py
- search_files: def plan_release @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/product.py
- search_files: PRODUCT_DOC|def save|def load|def render\b|product.md @ src/forgel/product.py
- search_files: releases/\{.*\}/plan|plan\.md|def _release\(|def release_plan @ src/forgel
- search_files: def refresh\( @ src/forgel/product.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/product.py
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/specs.py
- search_files: Task intent: @ src/forgel/specs.py
- search_files: def _plan_id|def new_task_id @ src/forgel
- read_file: src/forgel/specs.py
- read_file: src/forgel/planner.py
- search_files: def _dependency_call @ src/forgel/planner.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/product.py
- search_files: DECISIONS_FILE|def _commit @ src/forgel/product.py
- run: ['ls', 'tests'] — List test modules to see e2e-related unit tests
- search_files: run_release_session_e2e|e2e_scenarios|confined_replan|selection_none|scenario_selection @ tests
- read_file: tests/test_release_selection_gate.py
- read_file: tests/test_e2e.py
- run: ['env', 'FORGEL_E2E_SCENARIOS=selection_none', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Check the release session driver runs an isolated scenario green before extending it
- read_file: src/forgel/planner.py
- search_files: def live|forgel live|class Live|live_session|def cmd_live|"live" @ src/forgel
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/live.py
- read_file: src/forgel/live.py
- search_files: response\.json|response\.txt|bridge @ src/forgel/model.py
- search_files: def handle_outcome|def handle\(|class CommandRouter|classify @ src/forgel
- read_file: src/forgel/outcome.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- search_files: product_agent @ src/forgel/config.py
- search_files: product_agent|FORGEL_PRODUCT @ src/forgel
- search_files: def list_releases @ src/forgel/release_train.py
- search_files: def create_task|def update_task @ src/forgel/tasks.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/tasks.py
- read_file: src/forgel/model.py
- read_file: src/forgel/runtime_model.py
- search_files: IMPLEMENTATION_PATTERNS|IMPLEMENTATION_FIELDS|def requirement_problems @ src/forgel/runtime_model.py
- read_file: src/forgel/runtime_model.py
- edit_file: tests/e2e/run_release_session_e2e.py — Add the confined replan scenario's owner request and scripted external model answers
- edit_file: tests/e2e/run_release_session_e2e.py — Add the isolated confined replan scenario that drives the real studio and verifies the surrounding state
- edit_file: tests/e2e/run_release_session_e2e.py — Register the confined replan scenario so it can be selected and declared
- edit_file: environment.yaml — Add the confined replan scenario to the already declared release-work real-run set
- run: ['env', 'FORGEL_E2E_SCENARIOS=confined_replan', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run the new confined replan declared scenario end to end
- write_file: tests/test_confined_replan_gate.py — Add unit tests for the confined replan scenario declaration and its regression facts
- run: ['python3', '-m', 'unittest', 'tests.test_confined_replan_gate', 'tests.test_release_selection_gate'] — Run the new and existing release e2e gate unit tests
- run: ['env', 'FORGEL_E2E_SCENARIOS=confined_replan,selection_none', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Verify the confined replan scenario is isolated from another declared release scenario and order-independent
- edit_file: tests/e2e/README.md — Document the new confined replan scenario in the e2e documentation
- edit_file: tests/e2e/README.md — Describe the confined replan scenario's observable behavior
- edit_file: environment.yaml — Keep the environment contract comment aligned with the declared scenario
- run: ['sed', '-n', '1,120p', 'Makefile'] — Check project lint and test targets for the changed files
- run: ['python3', '-m', 'unittest', 'tests.test_confined_replan_gate', 'tests.test_release_selection_gate'] — Re-run the task's unit tests after the documentation and contract edits
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_release_session_e2e.py', 'tests/test_confined_replan_gate.py'] — Check the changed Python files compile cleanly
