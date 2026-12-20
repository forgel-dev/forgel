# Task Spec: Fix the watchdog verdict logic so a missing verdict is re-asked and only a missing answer stops the process

## Document Information

| Field | Value |
|-------|-------|
| Feature | Fix the watchdog verdict logic so a missing verdict is re-asked and only a missing answer stops the process |
| Project | — |
| Task | `20261220111927_fix-the-watchdog-verdict-logic-so-a-miss` |
| Plan | `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T11:19:27+00:00 |
| Source | Plan `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The liveness watchdog treats every judge outcome that is not a valid verdict through one attempt counter, so a model that keeps answering without a usable verdict can stop a running call or the whole process, and the command path and the model path do not apply the same rule. The owner requires a missing verdict to be asked again until a valid verdict arrives, never counted, while a genuine absence of any answer still uses the existing five-call counter, identically on both paths.

**Outcome:** A judge answer that carries no valid verdict is asked again until a valid verdict arrives, never counted and never stopping the watched call or the process, on both the command path and the model path. A judge call that receives no answer at all is counted, and the process stops only after five consecutive calls without any answer, with identical behaviour on both paths and no new limit or retry counter for missing verdicts. All other liveness behaviour stays as before and the liveness documentation states the corrected rule.

## Product Intent

Keep the development loop alive when the judging model gives a sloppy answer: ask again instead of failing, and never let a missing verdict end the work. Keep the existing safeguard against a genuinely unavailable or hanging model: after five calls that produced no answer at all, the process stops instead of waiting forever. The rule must be the same on the command path and on the model path so neither path silently diverges.

## User Experience

The owner does not see calls or tasks fail because the judging model answered without a valid verdict; the runtime simply asks again until a verdict arrives. When the model stops answering entirely — unavailable or hanging on one answer — the owner sees the process stop with the existing unavailability reason after five calls without an answer, exactly the same whether the watched work is a command or a model call.

## Roadmap

—

## Goals

- Ask the judge again whenever its answer carries no valid verdict, without counting it and without stopping the watched call or the process.
- Stop the process only after five consecutive judge calls that received no answer at all, with the existing unavailability reason.
- Make the command path and the model path behave identically for both cases.
- Preserve all other liveness behaviour and keep the liveness documentation consistent with the corrected rule.

## Non-Goals

- Any hard limit, retry counter or budget that interrupts the call or the process because of a missing or invalid verdict.
- Changing the ten-minute watchdog threshold or interval, or the judge call's own bounded lifetime.
- Changing what evidence the judge examines, how hang detection is decided, or the judge's declared actions.
- Changing general model availability handling outside the judge's verdict and answer handling.
- Automated checks of documentation text.
- The daemon API contract, SDK, Telegram bot, test wrapper and test-progress work belonging to other tasks of the release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-132: All existing tasks of the current release are kept; the watchdog fix is added as a new task rather than replacing existing work. | Owner message, latest replan request; user decision log (D-132) |
| — | D-133: When the model returns an invalid answer without a valid verdict, the runtime re-asks the model until a correct verdict is obtained. | Owner message, latest replan request item 1; user decision log (D-133) |
| — | D-134: When there is no answer from the model at all (unavailable or hanging, for example ten minutes), the existing attempt-counter logic applies: after five calls without an answer (specifically without an answer, not without a verdict) the runtime stops the process. | Owner message, latest replan request item 2; user decision log (D-134) |
| — | D-135: The watchdog behaviour is identical, fully the same, on the command path and on the model path. | Owner message, latest replan request item 3; user decision log (D-135) |

## Functional Requirements

- **FR-1**: Work package 1, re-asking on an answer without a valid verdict: when the judging model answers without a usable verdict — malformed content, a missing or unrecognised verdict, or prose or markup instead of a verdict — the runtime asks that model again for a verdict on the same watched call, and the call keeps running meanwhile.
- **FR-2**: Work package 1, re-asking on an answer without a valid verdict: such an answer is never counted as an attempt and never stops the watched call, the task or the process; asking repeats until a valid verdict is received, and no hard limit or retry counter on missing verdicts exists.
- **FR-3**: Work package 1, re-asking on an answer without a valid verdict: every valid verdict is acted on and recorded; a verdict that the call can finish lets it continue and the judge is asked again after the interval, and a verdict that the call is hung stops it with the stated reason.
- **FR-4**: Work package 2, stopping only after five calls without any answer: when a judge call receives no answer at all — the model is unavailable, the call fails, or it hangs without answering within its own bounded lifetime, for example ten minutes on one answer — the existing attempt counter applies, so it counts as one call without an answer and the process stops only after five consecutive calls that received no answer at all.
- **FR-5**: Work package 2, stopping only after five calls without any answer: stopping on that ground reports the existing unavailability reason as a normal failure rather than a hung call; fewer than five consecutive calls without an answer leave the call running, and a valid verdict received before the fifth clears the count.
- **FR-6**: Work package 3, same behaviour on the command path and the model path: the command path and the model path behave identically, so on either path an answer without a valid verdict is asked again without being counted and without stopping anything, and a stop happens only after five consecutive judge calls that received no answer at all.
- **FR-7**: Work package 3, same behaviour on the command path and the model path: no extra budget, bound or counter on the model path stops or interrupts a long-running model call because of a missing or invalid verdict.
- **FR-8**: Work package 4, other liveness behaviour and its documentation: all other liveness behaviour is unchanged — a call that finishes before the threshold is never judged, an alive verdict keeps it running and it is judged again after the interval, a hung verdict stops it with the judge's reason and diagnostics, the judge's own call stays bounded by one interval, a judge call that ends without an answer is not a verdict, verdicts are recorded, and the runtime keeps its long-call safeguards.
- **FR-9**: Work package 4, other liveness behaviour and its documentation: the liveness documentation states the corrected rule consistently — an answer without a valid verdict is asked again and never counted, the process stops only after five calls that received no answer at all, and both paths behave identically.

## User Stories

- As the owner I want a judge answer that carries no valid verdict to be asked again rather than failing work, so a sloppy model answer never breaks the development loop.
- As the owner I want a genuinely unresponsive model to stop the process after five calls without any answer, so a hung or unavailable model does not block the work forever.
- As the owner I want the same rule on the command path and the model path, so behaviour does not depend on which kind of work is being watched.

## Acceptance Criteria

- **AC-1**: Work package 1: with a judge that repeatedly returns answers carrying no valid verdict — in many forms and far more than five times — the watched call and the process never stop, the judge is asked again on every such answer, and no attempt is counted for it; a valid verdict arriving afterwards is honoured, letting the call continue or stopping it with the stated reason.
- **AC-2**: Work package 2: with a judge that never answers, the watched call keeps running until five consecutive calls receive no answer and is then stopped with the existing unavailability reason, not as a hung call; fewer than five leave it running, and a valid verdict received before the fifth restarts the count.
- **AC-3**: Work package 3: the same sequence of judge outcomes — answers without a valid verdict, calls without any answer, and mixtures — produces identical outcomes on the command path and the model path: the same calls continue, the same calls stop, and for the same reasons; on the model path repeated answers without a valid verdict well past five never stop the call or the process, while five consecutive unanswered calls do.
- **AC-4**: Work package 4: the remaining liveness behaviour is unchanged — fast calls are never judged, alive keeps a call running and it is judged again after the interval, hung stops it with the judge's reason and diagnostics, verdicts are recorded, and long-call safeguards hold — and the liveness documentation, judged by reading it, states the corrected rule with no contradicting statement.

## Work Packages

### 1. All requirements
- Work package 1, re-asking on an answer without a valid verdict: when the judging model answers without a usable verdict — malformed content, a missing or unrecognised verdict, or prose or markup instead of a verdict — the runtime asks that model again for a verdict on the same watched call, and the call keeps running meanwhile.
- Work package 1, re-asking on an answer without a valid verdict: such an answer is never counted as an attempt and never stops the watched call, the task or the process; asking repeats until a valid verdict is received, and no hard limit or retry counter on missing verdicts exists.
- Work package 1, re-asking on an answer without a valid verdict: every valid verdict is acted on and recorded; a verdict that the call can finish lets it continue and the judge is asked again after the interval, and a verdict that the call is hung stops it with the stated reason.
- Work package 2, stopping only after five calls without any answer: when a judge call receives no answer at all — the model is unavailable, the call fails, or it hangs without answering within its own bounded lifetime, for example ten minutes on one answer — the existing attempt counter applies, so it counts as one call without an answer and the process stops only after five consecutive calls that received no answer at all.
- Work package 2, stopping only after five calls without any answer: stopping on that ground reports the existing unavailability reason as a normal failure rather than a hung call; fewer than five consecutive calls without an answer leave the call running, and a valid verdict received before the fifth clears the count.
- Work package 3, same behaviour on the command path and the model path: the command path and the model path behave identically, so on either path an answer without a valid verdict is asked again without being counted and without stopping anything, and a stop happens only after five consecutive judge calls that received no answer at all.
- Work package 3, same behaviour on the command path and the model path: no extra budget, bound or counter on the model path stops or interrupts a long-running model call because of a missing or invalid verdict.
- Work package 4, other liveness behaviour and its documentation: all other liveness behaviour is unchanged — a call that finishes before the threshold is never judged, an alive verdict keeps it running and it is judged again after the interval, a hung verdict stops it with the judge's reason and diagnostics, the judge's own call stays bounded by one interval, a judge call that ends without an answer is not a verdict, verdicts are recorded, and the runtime keeps its long-call safeguards.
- Work package 4, other liveness behaviour and its documentation: the liveness documentation states the corrected rule consistently — an answer without a valid verdict is asked again and never counted, the process stops only after five calls that received no answer at all, and both paths behave identically.
- Work package 1: with a judge that repeatedly returns answers carrying no valid verdict — in many forms and far more than five times — the watched call and the process never stop, the judge is asked again on every such answer, and no attempt is counted for it; a valid verdict arriving afterwards is honoured, letting the call continue or stopping it with the stated reason.
- Work package 2: with a judge that never answers, the watched call keeps running until five consecutive calls receive no answer and is then stopped with the existing unavailability reason, not as a hung call; fewer than five leave it running, and a valid verdict received before the fifth restarts the count.
- Work package 3: the same sequence of judge outcomes — answers without a valid verdict, calls without any answer, and mixtures — produces identical outcomes on the command path and the model path: the same calls continue, the same calls stop, and for the same reasons; on the model path repeated answers without a valid verdict well past five never stop the call or the process, while five consecutive unanswered calls do.
- Work package 4: the remaining liveness behaviour is unchanged — fast calls are never judged, alive keeps a call running and it is judged again after the interval, hung stops it with the judge's reason and diagnostics, verdicts are recorded, and long-call safeguards hold — and the liveness documentation, judged by reading it, states the corrected rule with no contradicting statement.

## End-to-end Scope

—

## Scope Boundaries

- Tell apart, in the watchdog, a judge answer that carries no valid verdict from a judge call that received no answer at all.
- Ask the judge again whenever its answer carries no valid verdict, without counting it as an attempt and without stopping the watched call or the process.
- Apply the existing attempt counter only to calls that received no answer at all, stopping the process after five consecutive such calls.
- Make the command path and the model path behave identically for both cases.
- Keep the rest of the liveness judgement behaviour unchanged.
- State the corrected rule consistently in the liveness documentation, judged by reading it.
- Any hard limit, retry counter or budget that interrupts the call or the process because of a missing or invalid verdict.
- Changing the ten-minute watchdog threshold or interval, or the judge call's own bounded lifetime.
- Changing what evidence the judge examines, how hang detection is decided, or the judge's declared actions.
- Changing general model availability handling outside the judge's verdict and answer handling.
- Automated checks of documentation text.
- The daemon API contract, SDK, Telegram bot, test wrapper and test-progress work belonging to other tasks of the release.

## Risks

- With no counter on missing verdicts, a model that keeps answering without a valid verdict makes the runtime ask again indefinitely; this is the owner's decision, and only a genuine absence of an answer ends the process.
- Correctness depends on the runtime clearly telling an answer without a valid verdict apart from no answer at all; misclassification would either stop work on a sloppy answer or wait forever on an unavailable model.
- The model path already carries a time budget tied to the absence of any verdict; replacing that with the five-call rule must not leave a second, divergent stopping condition in place.
- The existing liveness documentation describes a different rule for the model path, so failing to update it would leave documentation that contradicts the delivered behaviour.
- Proof for this task rests on checks that use a substitute judge rather than a live model, because the declared end-to-end scenarios do not exercise judge verdict handling.
- Existing expectations that a silent judge does not stop a short call could break if counting is per check instead of consecutive across calls without an answer.

## Open Questions

- None.

## Assumptions

- The command path is the liveness judgement of long-running commands and the model path is the liveness judgement of long-running non-streamed model calls; both exist today.
- An answer without a valid verdict includes malformed or unreadable content, a missing verdict, an unrecognised verdict value, prose or markup returned instead of a verdict, and an empty answer that the model still returned.
- No answer at all includes model unavailability, a failed judge call, and a judge call that does not answer before its own bounded lifetime ends, for example ten minutes on one answer.
- The existing attempt counter counts consecutive checks; under the owner's refinement it counts only consecutive calls that received no answer at all, and a valid verdict before the fifth clears it.
- The owner's refinement replaces the earlier reading in which any check without a verdict counted toward the five; the refined rule is what both paths must now deliver.
- The judge call's own bounded lifetime stays one interval, ten minutes by default, and a judge call that overruns it is a call without an answer.
- The meaning of a valid verdict is unchanged: alive means the call can finish by itself, hung means it cannot and the runtime stops it.
- The default watchdog threshold and interval stay ten minutes unless configured otherwise.

## Related Documents

- docs/liveness.md
- FORGEL.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification for the watchdog verdict logic task: ask again on an answer without a valid verdict, stop only after five calls without any answer, identical on the command and model paths.
- 1.1.0 — grouped requirements and acceptance into four work packages of one acceptance criterion each; removed implementation detail and check references from the document.
