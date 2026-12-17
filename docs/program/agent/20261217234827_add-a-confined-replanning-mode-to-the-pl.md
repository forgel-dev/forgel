# Agent Run: Add a confined replanning mode to the planner

- Task: `20261217234827_add-a-confined-replanning-mode-to-the-pl`
- Status: `done`
- Repository: `main`
- Steps: 38
- Finished: 2026-12-17T23:56:01+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The confined mode is an internal planner option used by the release_replan operation; how owner messages reach the replan and its attachment remain unchanged for the companion task.
- When the existing release has a bounded release scope, its scope is preserved and the added requirements are appended to its release functionality; otherwise the combined description is carried by the release request.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 38
- Estimated input tokens (all calls): 3563756
- Provider input/output tokens: 4205247 / 37930
- Provider cache hit/miss tokens: 4084224 / 121023
- Estimated prompt at the end: 133373 tokens
- State: not needed

## Specification (`docs/program/specs/20261217234827_add-a-confined-replanning-mode-to-the-pl.md`)

# Task Spec: Add a confined replanning mode to the planner

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add a confined replanning mode to the planner |
| Project | — |
| Task | `20261217234827_add-a-confined-replanning-mode-to-the-pl` |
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

Planning a release that is being replanned currently runs the whole new-request pipeline: the product description is refreshed, a volume sizing runs and records its decision and any later releases on the roadmap, and only then is the release planned. Refining a running release therefore creates new plans, reshuffles the roadmap and disturbs the product description and other releases. Planning a replan needs a confined mode that works only from the replanned release and the owner's added requirements.

**Outcome:** Planning a release that is being replanned is a confined operation: no volume sizing is started, the product description is not refreshed, the roadmap is not recalculated or rewritten, no other request's sizing and no other release is touched, and the replanned release's new plan is built from that release and the owner's added requirements, which enter its scope. Planning a new product request that is not a replan behaves exactly as before.

## Product Intent

The owner wants release replanning to be a local, contained operation on one release, so that refining a running release never creates new plans, reshuffles the roadmap or disturbs the product description and other releases.

## User Experience

The owner replans a running release by adding requirements to it and sees only that release's plan change: no sizing step, no roadmap edit, no change to the product description or to other releases, and the requirements the owner added appear in the release's new plan.

## Roadmap

—

## Goals

- A replan of an active release cannot start sizing and cannot touch the roadmap, the product description, other requests' sizing or other releases, while still carrying the owner's added requirements into that release's plan.
- Planning of a new product request keeps working as before.
- A replan that cannot be planned leaves everything around it unchanged and says so.

## Non-Goals

- Preserving the replanned release's own record and the tasks already completed for it; that belongs to a companion task and is neither required nor accepted here.
- How an owner's message reaches the replan and how the replan operation is attached to it; that is a companion change in the same release.
- Adding or changing real-run verification scenarios; that is a companion change in the same release.
- Volume sizing of new requests, owner-driven roadmap maintenance, and the product description's behaviour for new requests.
- Work recorded for later releases: self-contained installation, and model-calling capabilities for remaining roles.
- Any automated check that reads documentation text; documentation correctness is judged by review.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-103: Replanning an existing release is fully confined to that release: no sizing, no recalculation or change of the roadmap, the product description, other requests' sizing or any other release; the requirements added during the replan belong to the replanned release and must enter its new plan; roadmap entries and the sizing of other requests stay untouched. | Owner decision log, requirement 1 of the current request |
| — | D-053: Before planning, the product agent estimates the volume of work and decides whether the request goes to the planner as one release or is split into several. | Owner decision log |
| — | D-056: Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | Owner decision log |
| — | D-057: The agents that work with the owner's decisions, the planner and the auditor, must know the new behaviour and account for the bounded volume of one release, instead of working from the owner's full request. | Owner decision log |
| — | D-119: The project keeps one binding product description that is updated before planning and whose recorded decisions may not be rewritten, narrowed or removed. | Owner decisions recorded in FORGEL.md |
| — | D-091: The planned version is calculated when active work on the release begins, from the actual latest version at that moment, not at planning time. | Owner decision log |
| — | D-085 and D-087: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner decision log |

## Functional Requirements

- **FR-1**: R1. Planning a release that is being replanned performs no volume sizing: it takes no decision about whether the work fits one release or several and records no sizing outcome for the requirements the owner added.
- **FR-2**: R2. Planning a release that is being replanned does not refresh the product description: the product description is neither rewritten nor extended by the replan.
- **FR-3**: R3. Planning a release that is being replanned neither recalculates nor records the roadmap: existing roadmap entries keep their content and their order, and no entry is added or removed by the replan.
- **FR-4**: R4. Planning a release that is being replanned creates and modifies no release record other than the replanned one, and leaves the sizing recorded for every other request or release unchanged.
- **FR-5**: R5. The new plan of the replanned release is derived from that release's own description together with the requirements the owner added during the replan.
- **FR-6**: R6. Every requirement the owner adds during the replan is covered by the new plan: the release's scope after the replan is its previous scope plus the added requirements, and the plan's tasks together deliver all of them.
- **FR-7**: R7. A replan produces exactly one plan, the new plan of the replanned release; the added requirements do not become a separate plan or a separate release.
- **FR-8**: R8. When the owner's added requirements cannot be turned into a usable plan, the replan changes nothing around it - the product description, the roadmap, other requests' sizing and every other release stay as they were - and reports that no plan was produced instead of sizing or refreshing the product description.
- **FR-9**: R9. Planning a product request that is not a replan keeps its existing behaviour: the product description is refreshed, the request is sized, only its first release is planned and the later releases are recorded on the roadmap.

## User Stories

- As the owner, I want replanning a running release to affect only that release so that my refinement does not disturb the roadmap, the product description or other releases.
- As the owner, I want the requirements I add during a replan to appear in that release's plan so that the refinement actually takes effect.
- As the owner, I want a replan that cannot be turned into a usable plan to leave everything else untouched and say so, so that a failed refinement does not silently change the product.
- As the owner, I want planning a brand-new request to still size it and split it over the roadmap, so that the confined replan changes nothing else.

## Acceptance Criteria

- **AC-1**: A1. After a replan of one release in a project that already has roadmap entries and sizing recorded for other requests, the roadmap's content and order and the sizing recorded for every other request are identical to before the replan.
- **AC-2**: A2. After a replan, the product description - its goal, stacks, repository responsibilities and recorded product decisions - is identical to before the replan.
- **AC-3**: A3. After a replan, no sizing decision or sizing outcome exists for the requirements the owner added, and no release record other than the replanned one has been created or changed.
- **AC-4**: A4. The new plan of the replanned release contains tasks whose stated outcomes together cover every requirement the owner added during the replan, while the release's previous scope is still covered.
- **AC-5**: A5. After a replan exactly one plan exists for the work - the new plan of the replanned release - and no separate plan or release has been created for the added requirements.
- **AC-6**: A6. A replan whose added requirements cannot be turned into a usable plan leaves the product description, the roadmap, other requests' sizing and every other release identical to before, and reports that no plan was produced.
- **AC-7**: A7. Planning a new product request that is not a replan still refreshes the product description, sizes the request, plans only its first release and records the later releases on the roadmap.

## Work Packages

### 1. A replan leaves sizing, the product description and the roadmap untouched
- R1. Planning a release that is being replanned performs no volume sizing: it takes no decision about whether the work fits one release or several and records no sizing outcome for the requirements the owner added.
- R2. Planning a release that is being replanned does not refresh the product description: the product description is neither rewritten nor extended by the replan.
- R3. Planning a release that is being replanned neither recalculates nor records the roadmap: existing roadmap entries keep their content and their order, and no entry is added or removed by the replan.
- A1. After a replan of one release in a project that already has roadmap entries and sizing recorded for other requests, the roadmap's content and order and the sizing recorded for every other request are identical to before the replan.
- A2. After a replan, the product description - its goal, stacks, repository responsibilities and recorded product decisions - is identical to before the replan.

### 2. A replan touches no other release or sizing and yields exactly one plan
- R4. Planning a release that is being replanned creates and modifies no release record other than the replanned one, and leaves the sizing recorded for every other request or release unchanged.
- R7. A replan produces exactly one plan, the new plan of the replanned release; the added requirements do not become a separate plan or a separate release.
- A3. After a replan, no sizing decision or sizing outcome exists for the requirements the owner added, and no release record other than the replanned one has been created or changed.
- A5. After a replan exactly one plan exists for the work - the new plan of the replanned release - and no separate plan or release has been created for the added requirements.

### 3. The owner's added requirements enter the new plan of the replanned release
- R5. The new plan of the replanned release is derived from that release's own description together with the requirements the owner added during the replan.
- R6. Every requirement the owner adds during the replan is covered by the new plan: the release's scope after the replan is its previous scope plus the added requirements, and the plan's tasks together deliver all of them.
- A4. The new plan of the replanned release contains tasks whose stated outcomes together cover every requirement the owner added during the replan, while the release's previous scope is still covered.

### 4. An unusable replan changes nothing around it
- R8. When the owner's added requirements cannot be turned into a usable plan, the replan changes nothing around it - the product description, the roadmap, other requests' sizing and every other release stay as they were - and reports that no plan was produced instead of sizing or refreshing the product description.
- A6. A replan whose added requirements cannot be turned into a usable plan leaves the product description, the roadmap, other requests' sizing and every other release identical to before, and reports that no plan was produced.

### 5. A new request keeps its normal planning behaviour
- R9. Planning a product request that is not a replan keeps its existing behaviour: the product description is refreshed, the request is sized, only its first release is planned and the later releases are recorded on the roadmap.
- A7. Planning a new product request that is not a replan still refreshes the product description, sizes the request, plans only its first release and records the later releases on the roadmap.

## End-to-end Scope

—

## Scope Boundaries

- Planning of an existing release that is being replanned: no volume sizing, no product-description refresh, no roadmap recalculation or recording, no change to another request's sizing or to another release.
- The new plan of the replanned release, built from that release and from the requirements the owner added during the replan, which become part of its scope.
- Unchanged behaviour when planning a new product request that is not a replan.
- Preserving the replanned release's own record and the tasks already completed for it; that belongs to a companion task and is neither required nor accepted here.
- How an owner's message reaches the replan and how the replan operation is attached to it; that is a companion change in the same release.
- Adding or changing real-run verification scenarios; that is a companion change in the same release.
- Volume sizing of new requests, owner-driven roadmap maintenance, and the product description's behaviour for new requests.
- Work recorded for later releases: self-contained installation, and model-calling capabilities for remaining roles.
- Any automated check that reads documentation text; documentation correctness is judged by review.

## Risks

- Partial confinement: skipping sizing but still refreshing the product description, or skipping the refresh but still recording roadmap releases from an earlier sizing, would pass a careless check while the roadmap or product record still changes. The proof must cover all four surfaces.
- The new plan may drop some of the owner's added requirements when the planner trims the goal to a bounded release; the acceptance that every added requirement is covered guards this.
- Existing behaviour and sample projects may assume that planning always performs sizing; the confined mode must keep the normal planning expectations intact.
- The real-run verification of a confined replan belongs to a companion task of the same release; if that task does not land, the release-level verification would not exercise the confined replan.
- An unhandled planning failure during a replan must not fall back to the sizing path, or the surrounding state would be mutated on the error path.

## Open Questions

- None.

## Assumptions

- The replanned release is an existing release, and the requirements the owner adds during the replan are the binding scope of that release.
- Surrounding state identical means the product description, the roadmap, the sizing of other requests and the records of all other releases are unchanged in content and order.
- A request's volume sizing both decides whether it fits one release and records any later releases on the roadmap; a replan performs neither.
- The new plan of a replan is produced by the planner working from the replanned release and the owner's added requirements, and that plan becomes the release's plan.
- The owner-facing replan operation and the real-run verification of a confined replan are companion tasks of the same release; this task delivers the confined planning behaviour.
- Planning of a new request remains the normal behaviour whenever the release is not being replanned.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 - initial specification of the confined replanning mode for the planner
- 1.1.0 - removed the claims about preserving the replanned release's own record and its already completed tasks; those belong to a companion task. Acceptance now covers only the confined planning call's consequences.
- 1.2.0 - grouped the requirements and acceptance criteria into cohesive work packages of at most four acceptance criteria each


## Summary

Added a confined replanning mode to the planner and routed release_replan through it. In confined mode plan_project skips product-description refresh, volume sizing, sizing/roadmap recording, and product-derived release-scope resolution; it preserves the existing release's scope, keeps its title, derives the plan from the release description plus the owner's added requirements, and carries the added requirements into the release request and preserved scope. release_replan now passes the combined release description and added requirements to the confined planner and, when planning fails, reports that no plan was produced while leaving the surrounding state unchanged. Normal planning of a new request keeps the existing refresh, sizing, split and roadmap behavior. Added unit tests covering confined replan isolation, unusable-replan failure handling, and unchanged normal planning.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/planner.py`
- `src/forgel/runtime_ops.py`
- `tests/test_confined_replan.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_confined_replan", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner", "tests.test_runtime_ops", "-v"]` → exit 0
- `["grep", "-n", "lint:", "Makefile"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan", "-v"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan"]` → exit 0

## Final Test Output

```
...
----------------------------------------------------------------------
Ran 3 tests in 0.344s

OK

```

## Actions

- search_files: release_replan|replan @ src/forgel — Locate replanning logic in the engine
- list_files — See module layout
- read_file: src/forgel/runtime_ops.py — Read release replan implementation
- search_files: def plan|class Planner|def .*plan @ src/forgel — Find planner entry points
- read_file: src/forgel/planner.py — Read plan_project and its pipeline
- read_file: src/forgel/planner.py — Read the rest of plan_project
- search_files: def (size|current_sizing|release_scope|sizing_statement|scope_statement|needs_refresh|refresh|has_product) @ src/forgel/product.py — Find product sizing and roadmap behavior
- read_file: src/forgel/planner.py — Read remainder of plan_project
- read_file: src/forgel/product.py — Understand sizing and release scope records
- read_file: src/forgel/product.py — Understand sizing behavior and roadmap recording
- read_file: src/forgel/planner.py — Read end of plan_project
- search_files: plan_project\(|_release_replan|release_replan @ tests — Find existing tests around planning and replanning
- read_file: src/forgel/product.py — Read rest of release_scope and scope_statement
- read_file: src/forgel/release_train.py — Read plan_release and release record creation
- read_file: tests/test_runtime_ops.py — Read existing replan tests and setup helpers
- read_file: tests/test_planner.py — Read planner test harness
- search_files: def _requested_changes|def _release\(|def release_task_ids @ src/forgel — Find helpers used by replan
- search_files: product\.refresh|product\.size\(|size\(|needs_refresh|current_sizing|release_scope @ tests/test_planner.py — See existing product tests around planning
- search_files: def plan_release|RELEASES_DIR|def load_release|def save_release|def list_releases @ src/forgel/release_train.py — Locate release persistence functions
- read_file: src/forgel/runtime_ops.py — Read runtime_ops helpers
- read_file: src/forgel/release_train.py — Read release task ids, load/save/list
- read_file: tests/test_planner.py — Read product/sizing planner tests
- search_files: def refresh_request|def mark_request @ src/forgel/agent.py — Locate request refresh used by replan
- read_file: src/forgel/product.py — Read needs_refresh and refresh behavior
- search_files: plan_project\(|release_replan|replan @ src/forgel — See all planner invocations and replan wiring
- list_files — Check sibling specs for companion tasks
- read_file: src/forgel/agent.py — Read refresh_request implementation
- read_file: src/forgel/agent.py — Read mark_request implementation
- search_files: confined|replan @ docs/program/specs — Find sibling specs and relevant plan docs
- read_file: src/forgel/specs.py — Check spec helpers and conversation context
- read_file: src/forgel/runtime_model.py — See planner role mention of replan
- read_file: src/forgel/planner.py — Read planner system prompt and context building
- search_files: def review_release|coverage @ src/forgel/specs.py — Inspect release requirements review and coverage
- read_file: src/forgel/specs.py — Read release review prompt requirements
- read_file: src/forgel/specs.py — Read review_release implementation
- read_file: src/forgel/planner.py — Read rest of context and spec call helper
- read_file: src/forgel/runtime_ops.py — Read runtime_ops dispatch and operation wrappers
- search_files: no plan|PlanningError|failed: @ src/forgel — Find existing reporting of planning failure
- read_file: src/forgel/chat.py — See chat tool error reporting for release_replan
- search_files: run_operation\( @ src/forgel — Find callers handling operation errors
- search_files: PRODUCT_PATH|def load\(|def save\(|product.md|decisions.md @ src/forgel/product.py — See product description persistence and decisions relation
- read_file: src/forgel/product.py — Read product module load/save and context
- search_files: product_agent @ src/forgel — Check product_agent default and config
- read_file: tests/test_planner.py — Read split request tests and setup helpers
- search_files: get\("scope"\)|\["scope"\]|scope= @ src/forgel — See how release scope is used
- read_file: src/forgel/release_train.py — Read render_plan uses scope
- search_files: def scope_statement @ src/forgel/product.py — Find scope_statement text
- read_file: src/forgel/product.py — Read scope_statement rendering
- read_file: src/forgel/agent.py — Read decision recording in request refresh
- read_file: tests/test_runtime_ops.py — Read runtime_ops test setup and _release helper
- search_files: def _dependency_call|def _spec_call @ src/forgel/planner.py — Inspect spec call wrappers and extra model calls
- read_file: src/forgel/planner.py — Read spec call helpers
- search_files: def write_task_spec|def _spec_payload|required @ src/forgel/specs.py — Find minimal spec payload requirements
- edit_file: src/forgel/planner.py — Add confined replanning mode parameter to plan_project
- edit_file: src/forgel/planner.py — Skip product description refresh in confined replanning
- edit_file: src/forgel/planner.py — Skip sizing and roadmap work and preserve release scope in confined mode
- edit_file: src/forgel/runtime_ops.py — Run release replan through the confined planner and preserve added requirements
- edit_file: src/forgel/runtime_ops.py — Extend the replanned release's preserved scope with the added requirements
- read_file: src/forgel/product.py — Read rest of product.refresh validation
- read_file: src/forgel/product.py — Read product.save behavior and side effects
- read_file: src/forgel/model.py — Check ScriptedModelClient behavior
- read_file: src/forgel/product.py — Check product refresh change validation
- write_file: tests/test_confined_replan.py — Add unit tests proving confined replanning and normal planning behavior
- edit_file: tests/test_confined_replan.py — Remove stray draft code and fix normal planning assertion
- run: ['python3', '-m', 'unittest', 'tests.test_confined_replan', '-v'] — Run the new confined replanning tests
- run: ['python3', '-m', 'unittest', 'tests.test_planner', 'tests.test_runtime_ops', '-v'] — Verify existing planner and runtime operation behavior is unchanged
- run: ['grep', '-n', 'lint:', 'Makefile'] — Check what the repository lint target runs
- read_file: tests/test_confined_replan.py — Review the new test file for formatting and issues
- read_file: Makefile — Inspect lint target command
- edit_file: tests/test_confined_replan.py — Import planner entry point at module level
- edit_file: tests/test_confined_replan.py — Wrap a long assertion line
- edit_file: tests/test_confined_replan.py — Wrap a long comprehension line
- edit_file: tests/test_confined_replan.py — Use the module-level planner import
- read_file: tests/test_confined_replan.py — Verify test imports after edits
- read_file: tests/test_confined_replan.py — Verify the end of the new test file
- run: ['python3', '-m', 'unittest', 'tests.test_confined_replan', '-v'] — Re-run the new tests after formatting edits
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint compile check
