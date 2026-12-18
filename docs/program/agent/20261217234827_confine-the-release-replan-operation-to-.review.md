# Task Review: Confine the release replan operation to its release

- Task: `20261217234827_confine-the-release-replan-operation-to-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T00:27:18+00:00

## Summary

The attributed change is test-only: it extends the existing confined-replan unit tests with a before/after capture of everything outside the replanned release (product.json, product.md, roadmap milestones, sizing, decisions, the stored request records, every other release's recorded files and every task not belonging to the replanned release), adds fixtures for a stored other request and a running task in another release, and asserts both the added requirement reaching the replanned release's new plan and the surrounding state staying byte-identical. The added assertions are strictly stronger than what existed, no assertion or test was removed, and the fixture reads only generated program state artifacts (product record, request records, other release records), not instructional documentation, so D-106 is not engaged. QA and the task's test command report pass, and the change carries nothing outside the requirements.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `tests/test_confined_replan.py`

## Requirements

- FR-1: replanning starts no volume sizing and records no new sizing anywhere for the product: pass — The added `_surrounding_state` captures the product's sizing record and the product record text; `_assert_surrounding_unchanged` compares both before and after the replan, and the test additionally asserts the added text is absent from the product record.
- FR-2: the product description (goal, stacks, repository responsibilities, decisions) is unchanged by a replan: pass — Both the raw product record text and the parsed decisions are captured before the replan and compared byte-for-byte afterwards.
- FR-3: the roadmap is unchanged (title, functionality, status, release link, request identity): pass — The roadmap milestone list is captured in the surrounding state and compared, in addition to the pre-existing roadmap comparison; the raw product record comparison also covers request identity fields.
- FR-4: other requests' sizing and every other release's record, tasks and state are unchanged: pass — A running task is now created in the other release as a fixture, and the surrounding state includes every other release's recorded files and every task whose release is not the replanned one, compared after the replan.
- FR-5: stored requirements of other requests are not rewritten: pass — A stored other-request record is created in setUp; its text is captured before and checked unchanged afterwards (a deleted or rewritten record fails the assertion).
- FR-6: the owner's added requirements appear in the replanned release's new plan: pass — Two tests now assert the added requirement string is present in the replanned release's new plan document; the plan review fixture already covers it.
- FR-7: the replanned release keeps its identity and fields and completed tasks stay completed: pass — Covered by the existing confined-replan tests in the same file, which the change preserves and strengthens without removing any assertion.
- FR-8 / AC-7: the project's own verification compares surrounding state before and after a replan and shows it identical: pass — `_surrounding_state` plus `_assert_surrounding_unchanged` implement exactly this before/after comparison and are invoked in both replan tests.
- Non-goals: no roadmap editing from a replan, no new plans for other releases, no hard limits or retry counters, no test that verifies documentation text: pass — The change adds no production code, no limit or counter, and touches no roadmap-editing behaviour; the files it reads are engine-written program state records, not instructional documentation.

## Blocking

- none

## Test Removals

- none


