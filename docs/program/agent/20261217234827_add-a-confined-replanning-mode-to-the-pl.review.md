# Task Review: Add a confined replanning mode to the planner

- Task: `20261217234827_add-a-confined-replanning-mode-to-the-pl`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T23:57:05+00:00

## Summary

The change adds a confined replanning mode to the planner and wires the release replan operation to it. `plan_project` gains a `confined` flag that skips the product-description refresh, skips volume sizing (and therefore roadmap recording), skips `product.release_scope` in favor of the existing release's own scope/title, and builds the new plan from the release description plus the added requirements, while the non-confined path is preserved verbatim (renaming only a local variable to avoid shadowing). `runtime_ops._release_replan` now composes the release request with the owner's added requirements, calls `plan_project(..., confined=True)`, wraps `PlanningError` into a 'no plan was produced' error with no fallback to sizing, and records the added requirements into the release's existing scope after a successful plan. The new unit test exercises confined replanning end to end (sizing/roadmap/product/releases untouched, exactly one plan, added requirements covered, failure path, and unchanged normal request behaviour). QA and the task test command pass; no tests were weakened or removed and no unrelated files are committed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/planner.py`
- `src/forgel/runtime_ops.py`
- `tests/test_confined_replan.py`

## Requirements

- R1/AC-3: Confined plan performs no volume sizing and records no sizing outcome for the added requirements.: pass — The `product.size(...)` and `product.current_sizing(...)` calls in `plan_project` are guarded by `if not confined`; confined mode leaves `sizing` empty and never invokes the sizing path.
- R2/AC-2: The product description is not refreshed by a replan.: pass — The `product.has_product`/`needs_refresh`/refresh block is guarded by `not confined`; the confined branch reads only the existing release and leaves the product description untouched.
- R3/AC-1: The roadmap is neither recalculated nor recorded; existing entries keep content and order.: pass — Roadmap recording happens inside `product.size`, which confined mode skips; `product.release_scope` is also skipped in confined mode, so no roadmap mutation occurs.
- R4/AC-3: No release record other than the replanned one is created or modified; other sizing is unchanged.: pass — Confined mode skips sizing (which would record later releases) and passes the existing `release_id`, so only the replanned release is updated. The added-requirement scope update is confined to the replanned release.
- R5/AC-4: The new plan is derived from the release's description plus the added requirements.: pass — `_release_replan` composes the release request with the added requirements into the goal; the confined planner uses the existing release title as the milestone goal and injects the composed goal (release description + added requirements) plus the previous scope into the plan context.
- R6/AC-4: Every added requirement is covered and the previous scope remains covered.: pass — The confined context binds the plan to the previous scope plus all added requirements, and the release requirements gate judges the plan against the composed goal that includes them; the test verifies tasks cover both the prior scope and the added requirement.
- R7/AC-5: A replan yields exactly one plan (the replanned release's new plan) and no separate release.: pass — Sizing is skipped and `plan_project` is called once with the existing `release_id`, producing only the replanned release's new plan.
- R8/AC-6: An unusable replan changes nothing around it and reports that no plan was produced without sizing or refreshing.: pass — `plan_project` raises `PlanningError` before sizing/refresh/product/roadmap work in confined mode; `_release_replan` catches it and re-raises with a 'no plan was produced; nothing was changed around the replan' message and no fallback to the sizing path. The test covers the failure path.
- R9/AC-7: Planning a non-replan product request keeps its existing behaviour.: pass — The non-confined branch preserves the original refresh, sizing, scope detection and multi-release roadmap recording; only the branch condition and a local variable rename changed. The test verifies the normal request path still refreshes, sizes and records later releases.
- Quality: no unrelated, temporary, debug or generated files; no weakened or deleted tests; no committed secrets.: pass — Attributed files are limited to `src/forgel/planner.py`, `src/forgel/runtime_ops.py`, and the new `tests/test_confined_replan.py`. No test removals were detected and no unrelated files are committed.

## Blocking

- none

## Test Removals

- none


