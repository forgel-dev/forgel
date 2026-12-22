# Task Review: Prove in a real run and an end-to-end check that no converted role falls back to markup or fixed JSON

- Task: `20261222184152_prove-in-a-real-run-and-an-end-to-end-ch`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T21:23:36+00:00

## Summary

The attributed change adds the declared end-to-end scenario `converted_roles_native_tools` to the existing native-tools e2e driver and to `environment.yaml`'s `e2e_scenarios`, a unit suite for the converted roles, a live-run harness that drives every converted role through its real engine entry with native tools offered, a recorded live-run observation table in `docs/native-tools-real-run.md`, and the corresponding README text. The scenario checks native declaration, ordered structured execution with results fed back, refusal of tool markup and fixed JSON with unlimited re-asking, rejection of stage-outside calls, the textual fallback, and the recorded selection ranking, from fresh state and in a repeated order, and it joins the declared set. The documentation is judged by reading: it names per role the decision call observed, states that no markup or fixed-JSON answer appeared, and claims no run that did not take place. QA and the declared task test command pass, no tests are removed, no product source is touched, and the recorded selection ranking and the existing native paths of the coding, controlling and chat agents are unchanged.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/native-tools-real-run.md`
- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_converted_roles_live.py`
- `tests/e2e/run_planner_gates_native_e2e.py`
- `tests/test_converted_roles_native.py`

## Requirements

- **AC-1**: Each of the eleven converted roles declares only its stage actions through native tool calling and reaches its result from executed structured calls.: pass — The `converted_roles_native_tools` scenario drives all eleven roles (release auditor, task reviewer, release train, prerelease, adoption, repository-initialisation, dependency, watchdog judge, selection agent, quality check, completeness decision) through their real engine entries with native tools offered and asserts the declared stage action set and execution of the returned calls; `tests/test_converted_roles_native.py` covers the same at unit level. QA and the task test command pass.
- **AC-2**: A prose tool-markup reply or a fixed JSON action reply is not accepted as any converted role's result while native calls are available, and the role asks again.: pass — The scenario feeds a tool-markup prose reply and a fixed-JSON action reply per role, requires them not to be accepted, requires the role to ask again, and requires the result to come from a later structured call; the live-run record asserts no such reply appeared.
- **AC-3**: A returned call outside the role's stage-allowed set receives a failed result and the role still reaches its result.: pass — The scenario returns a call naming an action outside the stage-allowed set, asserts a failed result is fed back, and asserts the role still reaches its result rather than stopping, as declared in `environment.yaml` and the e2e README text read by review.
- **AC-4**: The coding agent, the controlling agent and the chat agent keep their existing native behaviour and their existing checks pass unchanged.: pass — No file under `src/` is touched by the attributed change; only docs, the e2e driver, the environment contract and a new unit test file are modified, so those native paths and their checks are unchanged and the gate is green.
- **AC-5**: A recorded real run against the live model service drove each of the eleven roles with native tools offered and each produced structured calls; the record is accepted by review of its text.: pass — `tests/e2e/run_converted_roles_live.py` drives every converted role through its real engine entry with a live native-capable client and aborts if no native-capable model is configured; `docs/native-tools-real-run.md` records the run with its timestamp and per-role structured calls. Documentation correctness is judged by reading the text.
- **AC-6**: The recorded evidence names, per role, the structured call observed and that no markup or fixed-JSON answer appeared, and claims no run that did not happen, accepted by review of the record text.: pass — The table names the decision call and the additional structured calls per role, records 'None' for the markup/fixed-JSON column, and states no unstructured text reply and no textual-path use while native tools were available; no further claim is made.
- **AC-7**: With native tools unavailable, every converted role still reaches its result through the textual path.: pass — The scenario exercises each converted role without native tools and requires the same result from the textual path; no fallback code is removed or weakened by the change.
- **AC-8**: Asking again for a structured answer never ends the work and no counter or limit interrupts it.: pass — No runtime counter or limit is added anywhere in the change (`src/` is untouched); the scenario documents and exercises unlimited re-asking for a missing structured call.
- **AC-9**: With several candidates the selection agent's recorded choice is the one its recorded dependency, continuation or importance information decides; a criterion not decidable from recorded information is passed over; when none decides, the existing queue order stands.: pass — The scenario asserts the recorded ranking over dependency-free first, then direct continuation, then importance, with undecidable criteria passed over and the existing queue order last, matching the owner's recorded answer; the selection logic itself is unchanged.
- **AC-10**: The declared end-to-end scenario drives all eleven roles and fails when any of them answers with tool markup or text-encoded JSON instead of structured calls.: pass — `converted_roles_native_tools` drives the eleven roles through the real engine with a local deterministic stand-in only for the external model service and turns red when a role answers with markup or text-encoded JSON instead of structured calls.
- **AC-11**: Two runs of the scenario in different orders give the same outcome, each starting from fresh state.: pass — Each role starts from a fresh engine home and project state and the scenario repeats the selection in another order to show the reset is complete, as declared in the scenario and README text.
- **AC-12**: The scenario is part of the declared end-to-end set and its progress is observed while the run is in flight.: pass — `environment.yaml` adds `converted_roles_native_tools` to the declared `e2e_scenarios` entry for `run_planner_gates_native_e2e.py`, and the scenario runs through the project's single test-progress wrapper so progress is emitted while it executes.
- **AC-13**: A regression that removes a converted role's native declaration or makes it accept markup or fixed JSON as its result turns the end-to-end check red.: pass — The scenario asserts the native declaration and the structured-call path per role independently of the final judgment text, so the textual fallback cannot mask such a regression, and its membership in the declared set makes the regression a red gate.
- Scope: every file the task needs is present, and no unrelated, temporary, debug or generated file is committed.: pass — The six attributed files all serve the task: `docs/native-tools-real-run.md`, `tests/e2e/README.md`, `environment.yaml`, `tests/e2e/run_planner_gates_native_e2e.py`, `tests/e2e/run_converted_roles_live.py` and `tests/test_converted_roles_native.py`. No documentation-reading test is added; the documentation is verified by review of its text.

## Blocking

- none

## Test Removals

- none


