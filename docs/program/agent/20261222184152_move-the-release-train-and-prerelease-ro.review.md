# Task Review: Move the release train and prerelease roles onto native tool calling

- Task: `20261222184152_move-the-release-train-and-prerelease-ro`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T20:38:33+00:00

## Summary

The attributed change moves the model-backed interactions of the release train's delegated reviewer and of the prerelease finalizer onto the shared native structured action facility without altering stage authority, version calculation or publication behaviour. The finalizer now declares a single stage-valid action (`propose_replacements`) with a bounded argument schema, executes the structured selection directly, returns a failed result for an unknown action name or malformed payload so no version change is applied and the model is asked again, and reaches the plain text branch only when the model service cannot use tools. The delegated reviewer no longer consumes a plain text answer while native tool calling is available: it records the reply with an explicit re-ask reminder (distinguishing tool markup from plain text) and continues, with no counter or hard limit introduced. The new test module supplies a native-capable client double that raises if the text path is used, and covers the declared actions on both paths, stage-invalid and malformed selections, the missing-selection re-ask and the non-native text fallback. The behaviour document additions describe stable, observable behaviour without volatile implementation detail, the shared facility and previously converted roles are untouched, QA reports the repository and task test commands passing, and no tests were removed and no unrelated or generated files are included.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/prerelease.py`
- `src/forgel/release_train.py`
- `tests/test_release_train_prerelease_native.py`

## Requirements

- **AC-1**: With a model that supports native structured action declaration, a release-train action is performed from the structured action selection without relying on action markup or fixed text-encoded responses; when that model returns no structured action selection, no release-train action is performed from that answer and the model is asked again under the existing continuation rules.: pass — In `release_train._complete_review_subagent` the findings action is declared natively and executed from the structured tool call; a reply with no tool call no longer returns the text — no findings are taken from it, and the subagent appends the reply plus a re-ask reminder and continues. The test double's `complete` raises for a native-capable model, proving the text/markup path is never used.
- **AC-2**: The release train declares only actions valid at its release stage, and a stage-invalid action is not executed.: pass — The delegated reviewer keeps its single findings declaration; the diff adds, removes or renames no declared action, so the stage-valid action set is unchanged and any other action is reported as a failed result rather than executed.
- **AC-3**: With a model that lacks the native facility, the same release-train action completes through the existing text-based path with the same result.: pass — Only the native no-call branch changed; the text path of the review subagent is untouched, so a model without tool calling still yields the same findings. The new tests exercise this fallback.
- **AC-4**: For identical inputs, the native path and the text-based path used by a model without the native facility produce equivalent release-train outcomes and state without new steps or authority.: pass — Both paths feed the same findings validation and continuation logic; no new release-train step, decision policy or authority is added.
- **AC-5**: With a model that supports native structured action declaration, a prerelease action is performed from the structured action selection without relying on action markup or fixed text-encoded responses; when that model returns no structured action selection, no prerelease action is performed from that answer and the model is asked again under the existing continuation rules.: pass — `_native_replacements` runs the finalizer through `run_decision` with the declared `propose_replacements` action and executes the returned selection; the JSON text branch in `finalize_versions` is entered only when `_native_supported` is false, so a native-capable model returning no selection applies no replacement and is re-asked with no counter introduced.
- **AC-6**: The prerelease role declares only actions valid at its stage, and a stage-invalid action is not executed.: pass — `PRERELEASE_DECLARATION` contains exactly one action, `propose_replacements`, with a bounded replacement schema; `from_call` rejects any other name with a failure and applies nothing.
- **AC-7**: With a model that lacks the native facility, the same prerelease action completes through the existing text-based path with the same result.: pass — The original `FINALIZER_PROMPT` call and JSON parsing remain on the non-native branch of `finalize_versions` and reach the same replacement-confirmation and application loop.
- **AC-8**: For identical inputs, the native path and the text-based path used by a model without the native facility produce equivalent prerelease outcomes and state without new steps or authority.: pass — Both branches produce the same replacement list consumed by the same validation and application loop; version calculation, tagging and publication behaviour are unchanged.
- **AC-9**: For both roles, a stage-invalid or unrecognised action selection performs no stage effect and follows existing failure handling and continuation rules.: pass — The finalizer rejects an unknown action name and an empty or malformed `replacements` list with a failure message and no replacement; the review subagent returns a failed tool result for an unknown action and continues the conversation under the existing handling.
- **AC-10**: No hard limit or retry counter interrupts the development or release cycle; a missing structured selection is asked again and an unrecognised action selection follows existing failure handling and continuation rules.: pass — The release train re-ask loop and the finalizer decision call introduce no counter or limit; the previous behaviour of ending the review on unstructured text was replaced by an unbounded re-ask.
- **AC-11**: Existing native behaviour of the coding agent, controller, chat agent and previously converted roles is unchanged.: pass — `native_tools.py` and every previously converted role are untouched by the attributed diff; the change only consumes the existing facility.
- **AC-12**: Every declared action of both roles is exercised on the native path and on the text-based path for a model without the native facility; a native-capable model is never served by relying on action markup or fixed text-encoded responses, and a native-capable model returning no structured selection is asked again.: pass — `tests/test_release_train_prerelease_native.py` exercises the native `report_findings` and `propose_replacements` calls, the missing-selection re-ask, malformed and invalid selections and the non-native text fallback, using a client double whose `complete` raises for a native-capable model; the task test command passes.
- Documentation change states observable behaviour and contains no volatile implementation detail.: pass — The added paragraphs in `docs/engine-behaviour.md` describe refusal of text/markup, re-asking without a counter, failed-result handling and the plain-text fallback in stable terms, with no internal structure, timing or local-environment detail.

## Blocking

- none

## Test Removals

- none


