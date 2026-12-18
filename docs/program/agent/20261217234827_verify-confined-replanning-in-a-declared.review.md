# Task Review: Verify confined replanning in a declared real-run scenario

- Task: `20261217234827_verify-confined-replanning-in-a-declared`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T00:34:06+00:00

## Summary

The task adds a `confined_replan` scenario to the already declared release-work end-to-end set (`tests/e2e/run_release_session_e2e.py`), declares it in `environment.yaml` alongside the existing release-work scenarios, and documents it in `tests/e2e/README.md`. The scenario drives the real `forgel live` chat agent, which issues the real `release_replan` action with the owner's added requirement, and then checks the resulting studio state: the added requirement appears in the replanned release's new plan and its tasks, no sizing model role was consulted, and a before/after snapshot of the product description, roadmap, sizing, other releases, other tasks and existing request records is unchanged. `confined_replan_facts` turns each required regression red (sizing re-run, roadmap/description edit, other-release change, missing added requirement), and the scripted product/sizing answers are set up so that any erroneous invocation of those roles is observable. The new unit test file asserts the scenario is declared once within the existing set, selectable, runnable, and that its facts fail on regressions; nothing reads documentation text. QA and the environment e2e gate (which exercises the scenario through the real studio) pass, scenario state is reset per scenario as the existing driver already does, and no unrelated or temporary files were committed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_confined_replan_gate.py`

## Requirements

- FR-1: the declared real-run set for release work includes a scenario that replans an active release through the real studio with the owner adding requirements: pass — `confined_replan` is added to the existing release-work scenario list in `environment.yaml` and the scenario drives the real studio through the owner message carrying the added requirement.
- FR-2: the scenario reaches its result through the product's own owner-driven replanning path and never fabricates the plan or surrounding state: pass — The scripted external-model answer makes the real chat agent issue the `release_replan` action; the plan, release and surrounding state are produced by the engine, not written by the driver.
- FR-3: the replanned release's new plan contains the owner's added requirements: pass — `confined_replan_facts` requires the added text to appear in the release's new plan and in its task records, with a plan id assigned.
- FR-4: the product description, roadmap, sizing of other requests and every other release are unchanged across the replan: pass — A before/after snapshot covers description (goal, stacks, repositories, decisions and the decisions doc), roadmap, sizing, other releases' files, tasks outside the replanned release and existing request records.
- FR-5: the replan starts no volume sizing step: pass — The bridge records sizing-role prompts and the scenario requires that none were issued for the replan; the sizing answer would additionally perturb the surrounding state if invoked.
- FR-6: the scenario fails whenever a replan re-runs sizing, edits roadmap or product description, changes another release or request sizing, or drops the added requirement: pass — Each of these conditions is an independent boolean fact in `confined_replan_facts`; `ConfinedReplanFactsTest` exercises the red path for each, and the scripted product/sizing answers make any erroneous invocation observable.
- FR-7: the scenario belongs to the already declared set and adds no separate run or user surface: pass — Only the existing `run_release_session_e2e.py` declaration gained the scenario name; a test asserts the scenario is declared in exactly one command.
- FR-8: deterministic outcome and full state reset with proportionate cost: pass — The scenario starts from its own fresh temporary project state and is discarded afterwards, following the driver's established reset discipline; the run executes the scenarios in the opposite order and requires identical outcomes.
- FR-9: the scenario exercises the real studio, its planning roles and control state; only the external model's answer is scripted: pass — The real `forgel live` session, real runtime and real control artifacts are used; the bridge answers model roles only, and the environment e2e gate exercised the scenario successfully.
- AC-1/AC-2/AC-3: executed as declared, the scenario passes and its outcome shows the added requirement in the new plan, surrounding state unchanged and no sizing run: pass — The declared environment e2e gate and the task test command passed in QA, exercising the scenario end to end.
- AC-4: a regression introducing sizing or surrounding-state edits makes the declared set fail at this scenario: pass — Facts and their unit coverage show the failure surface; the scripted sizing and product answers were chosen so a regression is caught rather than masked.
- AC-5: different scenario orders yield the same outcome and no state leaks between scenarios: pass — The driver's fresh-per-scenario project preparation and reverse-order re-run cover this; the new scenario follows the same pattern.
- Non-goals and repository rules: no behaviour change, no new declared run/surface/location, no roadmap/product changes, no weakened or removed tests, no doc-reading tests, no hard limits: pass — The diff touches only `environment.yaml`, `tests/e2e/run_release_session_e2e.py`, `tests/e2e/README.md` and the new unit test; existing scenarios and tests are untouched, and no test reads documentation text.

## Blocking

- none

## Test Removals

- none


