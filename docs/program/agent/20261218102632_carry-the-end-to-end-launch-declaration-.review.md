# Task Review: Carry the end-to-end launch declaration into the acceptance repository

- Task: `20261218102632_carry-the-end-to-end-launch-declaration-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T10:43:18+00:00

## Summary

The change moves the writing side of the end-to-end launch declaration into the acceptance repository: a new `write_launch_declaration` in `e2e_layout.py` builds the acceptance contract (the declared e2e commands with the working repository's `PYTHONPATH=src` prefix stripped, the named scenarios matching those commands, the stated e2e requirements and a setup step that installs `forgel==<engine version>`), writes it when the acceptance location is created or an existing acceptance repository is reused, clears only `e2e`, `e2e_scenarios` and `e2e_requires` from the working repository's contract while leaving image, build, setup, services, ports, health, gates and `env` intact, and commits the declaration. `extract_control` now calls the shared helper instead of its local duplication and commits the moved folder together with the narrowed working contract; `render_environment` gained `e2e_scenarios` so the named scenarios are actually serialised; `planner.py` reads the merged e2e contract so planning still sees the declaration once it lives in the acceptance repository. The combined layout is untouched because the helper returns early when no separate acceptance repository exists, repeated preparation short-circuits once the working contract declares no e2e, the doc text states behaviour only, and the declared control-extraction e2e now asserts the acceptance declaration, the installing setup and the emptied working repository. QA and the declared e2e pass, no tests were removed, and no unrelated, temporary or generated file is committed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/adopt.py`
- `src/forgel/e2e_layout.py`
- `src/forgel/environment.py`
- `src/forgel/planner.py`
- `tests/e2e/run_control_e2e.py`
- `tests/test_e2e_layout.py`
- `tests/test_environment.py`

## Requirements

- FR-1 — the launch declaration is written into the acceptance repository both when that location is created and when control is separated out: pass — `ensure_e2e_location` calls `write_launch_declaration` on the new-repository path and on the path reusing an existing acceptance entry; `extract_control` calls the same helper after moving the e2e folder.
- FR-2 — the declaration carries the e2e commands, the named scenarios each exposes, the requirements they state and the acceptance preparation step: pass — `_launch_declaration` copies the commands (source path stripped), remaps `e2e_scenarios` onto the adjusted commands and carries `e2e_requires`; `render_environment` now emits `e2e_scenarios`, which was previously missing from the ordered key list.
- FR-3 — the preparation step installs the engine as an installed version rather than pointing at working-repository sources: pass — Setup becomes `python -m pip install forgel==<engine version>`, the `PYTHONPATH` env entry and the `env PYTHONPATH=src` command prefix are dropped, so the scenarios no longer reference the working repository's sources.
- FR-4 — the acceptance repository holds only the declaration; QA stage logic stays in the engine: pass — Only `environment.yaml` is written into the acceptance repository; no QA code is moved and the engine still owns the QA stage.
- FR-5 — the working repository's settings declare no e2e commands, named scenarios or e2e requirements after the move: pass — `_clear_e2e_declarations` rewrites the working contract with `e2e`, `e2e_scenarios` and `e2e_requires` emptied, and `extract_control` commits that file together with the moved folder.
- FR-6 — every other declaration of the working repository's settings stays intact: pass — The narrowing uses `dataclasses.replace` on the three e2e fields only; image, build, setup, services, ports, health, gates and the remaining `env` entries are preserved.
- FR-7 — preparing the same project again leaves exactly one declaration, in the acceptance repository: pass — The second call finds the working contract with no e2e and returns early, and an existing acceptance declaration is not rewritten, so no duplicate appears; the e2e scenario exercises the repeat.
- FR-8 — a project whose scenarios live in the repository that owns the code keeps its declaration and its declared run: pass — `write_launch_declaration` returns `None` when `e2e_entry` is `None`, so the combined layout and the engine's own project are untouched; the declared environment e2e passes.
- AC-1/AC-2/AC-3 — acceptance repository exposes commands, scenarios, requirements and an installing preparation; no QA logic there: pass — Covered by the written declaration and asserted in `tests/e2e/run_control_e2e.py` via `load_e2e_environment`, with the `property` of the acceptance path also checked.
- AC-4 — the declared run separating control passes, observes the acceptance declaration and a working repository with no e2e runs, with deterministic outcome and state reset: pass — `tests/e2e/run_control_e2e.py` builds a throwaway fixture, runs the real `extract_control`/daemon path, and asserts the acceptance contract contents and the cleared working contract; QA reports the environment e2e passing.
- AC-5/AC-6 — working settings keep all other declarations and repeating the preparation yields one declaration: pass — Field-by-field preservation through `replace` and the early return on a second preparation; both asserted in the accompanying unit and e2e tests.
- AC-7 — the engine's own project keeps its end-to-end commands and named scenarios unchanged and its declared run passes: pass — No code path touches the combined layout; the repository's own declared run executed by QA passes.
- Documentation states behaviour, not volatile implementation detail, and no test reads documentation: pass — `docs/engine-behaviour.md` adds behaviour-level prose about the declaration travelling with the scenarios; no test or guard reads the document.
- Change set integrity: needed files included, no unrelated/temporary/generated files, no test removals: pass — All attributed files serve the change; the planner's switch to the merged e2e contract is required once the working contract stops declaring e2e; the reported test removal list is empty.

## Blocking

- none

## Test Removals

- none


