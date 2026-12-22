# Task Review: Move the quality check and completeness decision onto native tool calling

- Task: `20261222184152_move-the-quality-check-and-completeness-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T20:17:50+00:00

## Summary

The task's own change wires the quality-check verdict gate and the completeness-decision gate into the declared end-to-end set: `tests/e2e/run_planner_gates_native_e2e.py` gains the two named scenarios (`quality_check_verdict`, `completeness_decision`) that drive the real gate code and the real model client over HTTP against the deterministic model stand-in (which alone is stubbed, as it is the genuinely external model service), assert that only stage-allowed actions are declared natively, that prose action syntax or a fixed JSON block is refused while native calls are available, that a disallowed call (`write_file`) receives a failed result and is never carried out, and that the native and text-only paths yield the same verdict; `environment.yaml` declares the two new scenarios and describes them, `tests/e2e/README.md` is updated to match, and `tests/test_e2e.py` extends declared-scenario coverage. The repository state exercised carries the native conversions of both gates, and QA recorded a pass on the local suite and the declared end-to-end command, so the acceptance criteria hold for the repository as it stands. No other role, no client, no documentation-reading test and no retry limit or counter is added. Only cosmetic residue remains (the driver's module docstring still mentions only the planner gates), which is not blocking.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_planner_gates_native_e2e.py`
- `tests/test_e2e.py`

## Requirements

- **AC-1**: With native tools available through the deterministic model stand-in, the quality check reaches its verdict from the structured calls it declared for its stage, and the same evidence yields the verdict the gate records today.: pass — `run_quality_check_verdict` drives the real gate with the real client against the native-capable stand-in, asserts the declared stage set, execution of the returned `agree` call, calls=3 and the retained finding, i.e. the verdict the gate records today.
- **AC-2**: With a model or service that cannot use native tools, the quality check reaches the same verdict through the text path; with a native-capable model that answers without a structured call, no judgement is accepted and the model is asked again under the existing continuation rules, with no hard limit or retry counter introduced.: pass — The scenario's `TextOnlyModelClient` (supports_tools False) exercises the fallback text path; a native reply carrying action syntax/fixed JSON produces no accepted judgement and triggers the existing re-ask; no counter or bound appears in the change.
- **AC-3**: While native tools are available, the quality check's verdict comes only from the structured calls of its declared set: tool markup or a fixed JSON block produced as prose is not accepted as its verdict, and an action outside its stage's declared set is refused and never carried out.: pass — The first reply is a prose probe carrying `action` syntax and fixed JSON which the gate must not accept; a following `write_file` call gets a 'call failed' result naming it, and the gate continues only to its declared `agree` call.
- **AC-4**: For the same evidence the quality check reports one and the same verdict on the native path and on the text path.: pass — The scenario compares the decision shape across the native and the text-only client over identical evidence and fails the run on divergence.
- **AC-5**: With native tools available through the deterministic model stand-in, the completeness decision reaches its decision from the structured calls it declared for its stage, and the same evidence yields the decision the gate records today.: pass — `run_completeness_decision` drives the real completeness gate through the same stand-in, asserting the declared stage set, the executed structured call and the decision the gate records today.
- **AC-6**: With a model or service that cannot use native tools, the completeness decision reaches the same decision through the text path; with a native-capable model that answers without a structured call, no decision is accepted and the model is asked again under the existing continuation rules, with no hard limit or retry counter introduced.: pass — The completeness scenario mirrors the quality-check one: text-only client for the fallback, refusal of a native prose/JSON answer with the existing re-ask, and no new limit or counter in the diff.
- **AC-7**: While native tools are available, the completeness decision comes only from the structured calls of its declared set: tool markup or a fixed JSON block produced as prose is not accepted as its decision, and an action outside its stage's declared set is refused and never carried out.: pass — The scenario sends a disallowed `write_file` call, asserts a refused failed result, and proceeds only on the declared completeness action; the prose/JSON probe is not accepted.
- **AC-8**: For the same evidence the completeness decision reports one and the same decision on the native path and on the text path.: pass — The completeness scenario asserts the same decision for the same evidence across the native and text-only clients and fails on divergence.
- **AC-9**: Neither gate introduces a limit or a counter of repeated attempts that interrupts the development cycle, and an answer that yields no usable judgement is asked again exactly as before.: pass — The diff adds no retry bound or back-off; the scenarios expect the existing re-ask after an unusable answer and fail if the gate proceeds to a final decision without it or asks past its final call.
- **AC-10**: The coding agent, the controller and the chat agent keep their existing native tool-calling behaviour, and the repository's checks that describe it still pass without being weakened.: pass — No product source of those roles is touched by the attributed change, no existing test is removed or weakened, and the QA pass on the local suite and declared end-to-end command covers the checks describing their behaviour.
- **AC-11**: The outcomes each gate can produce and their downstream effects are unchanged from today.: pass — The scenarios assert the gates' recorded outcomes (decision, retained findings, error lists) are the ones recorded today; no downstream routing code is modified in the change.
- **AC-12**: The repository's own checks for both gates pass against the deterministic model stand-in that offers native tools and against the text-only fallback, and the declared quality-check and completeness-decision end-to-end scenarios pass against that stand-in.: pass — The QA verdict is pass on the local suite and on the declared end-to-end command, which now includes both new scenarios; each exercises the native stand-in and the text-only fallback.
- **AC-13**: The declared end-to-end scenarios for these gates pass on the real product stack through the deterministic model stand-in, and the same scenarios fail when a gate answers with tool markup or a fixed JSON block while native tools are available.: pass — The scenarios run the real gate code and the real model client against the local HTTP stand-in for the external model service only, and inject prose/JSON answers that must not be accepted, so a regression to markup turns the run red; the declared command exited 0.
- **AC-14**: The added end-to-end scenarios have deterministic, verifiable outcomes and reset state between scenarios or groups so that execution order cannot change any result, at a cost proportionate to the goal.: pass — Each scenario builds a fresh engine home, project and stand-in service, asserts explicit deterministic outcomes rather than skips, and the declared selection is re-run in another order to prove the reset is complete and cheap.
- FR-1..FR-12: both gates declare only their stage actions through native tool calling, take the judgement from structured calls, keep the text path as fallback only without native support, and leave the coding agent, controller and chat agent and the gate outcomes unchanged with no new retry limit: pass — The repository state exercised by the added scenarios carries these conversions; the change itself adds no product code, no counter and touches no other role.
- Documentation is text, verified by review, and no automated check reads a documentation file: pass — `tests/e2e/README.md` and the `environment.yaml` comments describe the two new scenarios accurately; no test reads documentation text.
- Non-goals and scope boundaries (no other role converted, no client change, no native-tool foundation redesign, no temporary, debug or generated files committed): pass — The attributed diff contains only the end-to-end driver, the scenario list and comments in `environment.yaml`, the e2e README and the e2e test module; no temporary or generated artifact.

## Blocking

- none

## Test Removals

- none


