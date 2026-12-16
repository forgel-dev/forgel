# Task Review: Remove the unstable no_project scenarios from the declared end-to-end set

- Task: `20261216115814_remove-the-unstable-no-project-scenarios`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-16T12:10:01+00:00

## Summary

The change removes exactly the two unstable no-project terminal scenarios (`no_project` and `project_unfiltered`) from the declared end-to-end scenario set in `environment.yaml` and deletes their implementations from `tests/e2e/run_client_terminal_e2e.py` together with the helpers and imports that only they used, while keeping the shared unfiltered-mode judgement functions that the pre-existing unit tests of no-project behaviour exercise. `tests/e2e/README.md` and the driver docstring are updated so they no longer describe the removed scenarios, and a dedicated paragraph names both removed scenarios and grounds the removal in the deterministic-outcome rule. Every other declared terminal scenario remains declared unchanged, no pre-existing test of no-project behaviour was removed, skipped or weakened, and `tests/test_client_terminal_verify.py` keeps the declaration/implementation consistency checks that make the removed scenarios impossible to declare again. The repository unit gate and the task test command pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/test_client_terminal_verify.py`

## Requirements

- FR-1 / AC-1: the declared end-to-end scenario set of the Forgel Code terminal gate no longer lists the unstable no-project scenarios.: pass — `environment.yaml` drops `no_project` and `project_unfiltered` from `e2e_scenarios`; the corresponding scenario methods are deleted from the terminal driver, so the declared set, the driver and the declaration checks stay well-formed (repository unit gate and task test command passed).
- FR-2 / AC-2: every other previously declared terminal scenario stays declared unchanged.: pass — The remainder of the `e2e_scenarios` list is byte-for-byte identical apart from the two removed names; no other declared scenario, and no other declared e2e command in `environment.yaml`, was touched.
- FR-3 / AC-3: each removed scenario is named and justified, grounded in the deterministic-outcome rule.: pass — `tests/e2e/README.md` names `no_project` and `project_unfiltered`, cites the intermittent failures (the audit of release 20261214184720470682 for `project_unfiltered`, a flip between runs for `no_project`) and states that under the deterministic-outcome rule they were removed rather than redefined.
- FR-4 / AC-4: pre-existing tests of no-project behaviour remain present, unweakened and passing; no test altered or dropped.: pass — `tests/test_client_terminal_project_modes.py` and the unfiltered judgement helpers it imports (`unfiltered_block`, `unfiltered_mode_ok`, `unfiltered_names_no_project`, `unfiltered_attribution_ok`) are untouched; no test removal was flagged, and the test gate passed.
- FR-5 / AC-5: the declared set names only scenarios the gate can execute and the gate is not asked to run an undeclared scenario.: pass — The scenarios were removed from both the declaration in `environment.yaml` and the driver's step implementation, and the declaration checks in `tests/test_client_terminal_verify.py` remain in place and pass.
- FR-6 / AC-6: remaining declared scenarios do not rely on state left by the removed ones and reset their own shared state completely and proportionately.: pass — The removed scenarios were self-contained (`_park_work`/`_park_releases`/`_restore_*` inside their own `try/finally`); the remaining scenarios keep their own parking and restoration, and the shared `_park_work`/`_park_releases` helpers are retained for the project scenarios.
- FR-7 / AC-7: the no-project product behaviour is unchanged and still covered by the pre-existing tests.: pass — No product/client source file is in the diff; only the declaration, the terminal driver's scenario implementations, the reviewable e2e documentation and the scenario declaration test surface changed.
- Constraints: no change to the canonical e2e rules block or instruction documents; no documentation-reading automated check added; no unrelated, temporary or generated file committed.: pass — The attributed diff touches only `environment.yaml`, `tests/e2e/README.md`, `tests/e2e/run_client_terminal_e2e.py` and `tests/test_client_terminal_verify.py`; `FORGEL.md`, `AGENTS.md`, `src/forgel/runtime_model.py` and any volatile implementation documentation are untouched, and no test reads a documentation file.

## Blocking

- none

## Test Removals

- none

- no_project real-terminal scenario step (tests/e2e/run_client_terminal_e2e.py): removed -> No replacement; per the owner's replan the unstable no-project terminal scenarios are removed from the declared end-to-end set, and the pre-existing unit tests of no-project behaviour stay in place.
- project_unfiltered real-terminal scenario step (tests/e2e/run_client_terminal_e2e.py): removed -> No replacement; its three checks failed in the audit of release 20261214184720470682 and passed in other runs, so the scenario was removed from the declared end-to-end set with its justification written down; the pre-existing unit tests of no-project behaviour stay in place.
