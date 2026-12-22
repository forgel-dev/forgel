# Agent Run: Move the audit and review verdict gate onto native tool calling

- Task: `20261221232049_move-the-audit-and-review-verdict-gate-o`
- Status: `done`
- Repository: `main`
- Steps: 152
- Finished: 2026-12-22T10:04:43+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Text-only model services are judged through the gate's JSON text reply as defined by the role prompt, matching the audit gate's fallback path.
- Existing scripted review tests were updated to include the text gate reply because the review gate now performs its text call instead of returning a deterministic decision.
- No new hard limit or retry counter was introduced; absent or malformed replies keep asking for a usable decision.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 152
- Estimated input tokens (all calls): 31241206
- Provider input/output tokens: 39085618 / 160330
- Provider cache hit/miss tokens: 38457984 / 627634
- Estimated prompt at the end: 198448 tokens
- State: not needed

## Specification (`docs/program/specs/20261221232049_move-the-audit-and-review-verdict-gate-o.md`)

# Task Spec: Move the audit and review verdict gate onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the audit and review verdict gate onto native tool calling |
| Project | — |
| Task | `20261221232049_move-the-audit-and-review-verdict-gate-o` |
| Plan | `20261221230511_product-agent-planner-requirements-write` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-21T23:20:49+00:00 |
| Source | Plan `20261221230511_product-agent-planner-requirements-write` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The gate that judges a returned audit or task review verdict against the recorded evidence obtains the model's decision as free-form text and must interpret markup or guess structured text from it. A reply that carries no usable decision can therefore be misread, letting an unsupported verdict proceed or routing its findings on unsupported grounds, and the gate's behaviour depends on how the model service formats its answer instead of on a stage-bounded decision. The gate needs the same native declaration and structured execution path used by other model-using roles, while keeping the existing text-based fallback for services that lack native tool support.

**Outcome:** The audit and review verdict gate declares its stage-allowed decisions through the model service's native tool-calling capability and executes the structured selection as its decision. It judges a returned verdict against the recorded evidence, confirms a correct verdict and lets it proceed by the recorded policy, returns an incorrect verdict with concrete errors, filters the verdict's findings to those the evidence supports, and records its decision, the evidence relied on and the retained and rejected findings. A service without native tool support reaches the same decisions and outcomes through the existing text-based path. No fixed limit or repeat counter that interrupts the development loop is added, the existing native paths of the coding agent, controller and chat agent stay unchanged, and the gate's own tests cover both paths and fail on divergence.

## Product Intent

A binding owner decision requires native tool calling for the remaining model-using roles, including the gate that judges a returned audit or review verdict against recorded evidence: that role declares the actions allowed at its stage through the service's native capability, executes structured calls instead of markup or guessed structured text, keeps the text path as a fallback for services without tool support, has tests of its own, and introduces no hard limit or retry counter that interrupts the development loop. The owner's answer to the recorded question on which gates are meant confirms that the gate judging a returned audit or review verdict against the recorded evidence is the gate that judges deviations and filters findings; question-and-answer handling stays the shared owner-question mechanism.

## User Experience

Verdict checking becomes reliable. A correct audit or review verdict proceeds as the recorded policy prescribes; a verdict contradicted by the recorded evidence is sent back to the role that produced it with concrete errors, without silently deciding publication, finding routing or task and release outcome; findings the evidence does not support do not become blocking; and the owner sees the same result whether the model service supports native tool calling or only the text path. No development step is cut off by an arbitrary limit or repeat counter introduced by this change.

## Roadmap

—

## Goals

- Move the audit and review verdict gate onto the model service's native tool-calling capability with stage-allowed declarations and structured execution.
- Judge returned audit and review verdicts against recorded evidence, return incorrect verdicts with concrete errors, and filter findings to those the evidence supports.
- Preserve the text-based fallback for services without native tool support and reach the same decisions and outcomes on both paths.
- Record the gate's decision, the evidence relied on and its finding judgements for later stages.
- Add no hard limit or repeat counter that interrupts the development loop, and keep the existing native paths of the coding agent, controller and chat agent unchanged.
- Cover the gate's native path, fallback path, judgement and filtering behaviour with the role's own tests.

## Non-Goals

- Moving the coding agent, controller or chat agent onto another native path; their existing native paths stay as they are.
- The other remaining model-using roles named by the binding owner decision, apart from this gate.
- The shared owner-question mechanism and the planner gates that filter review findings and judge specification deviations, beyond the owner's ruling that the audit and review verdict gate is the gate that judges deviations and filters findings.
- Changing the recorded release, review or publication policy; the gate only judges the returned verdict and routes it as that policy prescribes.
- Introducing a new hard limit or retry counter that interrupts the development loop.
- Changing any product surface other than the engine's verdict checking.
- A project-wide real-run regression sweep across all remaining model-using roles; this task covers the gate with its own tests as planned.
- Automated checks that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native tool calling covers every remaining model-using role, including the gate that judges a returned audit or review verdict against the recorded evidence: it declares its stage-allowed actions through the service's native capability, executes structured calls, keeps the text path as a fallback, has tests of its own, and introduces no hard limit or retry counter that interrupts the development loop. | Project user-decision log, recorded owner decision on native tool calling for the remaining model-using roles |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | Project user-decision log, recorded owner decision on native tools for all agents |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Project user-decision log, recorded owner decision on documentation tests |
| — | The gate that judges a returned audit or review verdict against the recorded evidence is the gate that judges deviations and filters findings; question-and-answer handling stays the shared owner-question mechanism. | Owner answer to the recorded question on which gates are meant, cited in the plan notes |

## Functional Requirements

- **FR-1**: The gate that judges a returned audit or task review verdict declares its stage-allowed decisions to a model service through the service's native tool-calling capability. The declared decisions are exactly: confirm the returned verdict as correct, retaining findings the recorded evidence supports and rejecting findings it does not support; or return the returned verdict as incorrect with concrete errors. No decision outside judging the returned verdict is offered.
- **FR-2**: When the model service supports native tool calling, the gate executes the model's structured selection as its decision, using the selected decision together with the finding-level judgements and the concrete errors supplied with it. It does not derive that decision by reading unstructured text, markup or embedded structured text in the reply.
- **FR-3**: A reply from a tool-capable service that carries only text, markup or embedded structured text and no usable structured selection is never treated as a decision: the gate neither confirms nor returns the verdict on that reply, and it obtains a usable decision through the declared native path.
- **FR-4**: The gate's native declaration and structured execution apply to both returned audit verdicts and returned task review verdicts, presenting only the decisions and recorded evidence appropriate to each verdict kind.
- **FR-5**: The gate judges a returned audit or review verdict only against the recorded evidence available for that verdict, and confirms a verdict consistent with that evidence so work proceeds as the recorded policy prescribes: a correct passing verdict proceeds, and a correct failing verdict routes its supported findings.
- **FR-6**: When the recorded evidence contradicts the returned verdict, the gate returns that verdict to the role that produced it with concrete errors naming the contradiction. No publication, no finding routing, no task state change and no release outcome change follows from an incorrect verdict.
- **FR-7**: The findings carried by a returned verdict are filtered against the recorded evidence: a finding the evidence supports is retained and reported, a finding the evidence does not support is not enforced as blocking, and the gate records the reason and the evidence relied on for each retained and rejected finding.
- **FR-8**: The gate records its decision, the evidence relied on and the retained and rejected findings so later stages and the owner can see why a verdict was confirmed or returned; the original returned verdict stays distinguishable and unmodified.
- **FR-9**: When the model service does not support native tool calling, the gate reaches the same stage-allowed decisions through the existing text-based path, with the same judgement against recorded evidence, the same finding filtering and the same outcome as the native path.
- **FR-10**: The gate never fails solely because the model service lacks native tool support, and it introduces no fixed limit or repeat counter that interrupts the development loop while a decision is obtained. An absent or malformed reply is never treated as a confirmation of the returned verdict.
- **FR-11**: The gate's native path, its fallback path and its judging and filtering behaviour are covered by the role's own tests, which fail when the two paths diverge or when a decision outside the stage-allowed set is offered.
- **FR-12**: The existing native paths of the coding agent, controller and chat agent remain unchanged and in force.

## User Stories

- As the owner, I want the audit and review verdict gate to judge a returned verdict against recorded evidence through native tool calling, so an unsupported or contradicted verdict cannot silently decide publication or return work.
- As the runtime, I want the gate's decisions to be structured and bounded to its stage, so the gate cannot invent actions outside verdict checking and cannot depend on how the model formats its reply.
- As the owner, I want the same gate behaviour when the model service has no tool support, and no development step cut off by an arbitrary limit.

## Acceptance Criteria

- **AC-1**: With a tool-capable model service, the decisions offered by the gate are exactly the stage-allowed confirm-or-return set for a returned audit verdict and for a returned task review verdict, shown by the role's own tests.
- **AC-2**: A structured selection that confirms a verdict is executed as confirmation with its finding-level judgements, a structured selection that returns it is executed as a return with the concrete errors supplied, and the evidence shows that unstructured text alone cannot produce either decision on a tool-capable service.
- **AC-3**: A tool-capable reply carrying only text, markup or embedded structured text is not recorded as a decision and does not let a returned verdict proceed; the gate obtains a usable decision without interrupting the development loop.
- **AC-4**: Both returned audit verdicts and returned task review verdicts are exercised through the native path with the decisions and recorded evidence appropriate to each verdict kind.
- **AC-5**: A returned verdict consistent with the recorded evidence is confirmed and work proceeds by the recorded policy: a correct passing verdict proceeds, and a correct failing verdict routes its supported findings.
- **AC-6**: A returned verdict contradicted by the recorded evidence is returned to its producer with concrete errors, and the evidence shows that no publication, no finding routing, no task state change and no release outcome change results from that verdict.
- **AC-7**: In a returned verdict carrying both supported and unsupported findings, the supported findings are retained and reported while the unsupported ones do not become blocking, and the reason and evidence relied on are recorded for each retained and rejected finding.
- **AC-8**: The gate's recorded decision, the evidence relied on and the retained and rejected findings are visible to later stages, while the original returned verdict stays unmodified and distinguishable.
- **AC-9**: With a model service lacking native tool support, the gate reaches the same decisions and yields the same judgement against recorded evidence, the same finding filtering and the same outcome as the native path, and the role's own tests fail if the paths diverge.
- **AC-10**: With a service lacking native tools the gate completes its decision without failing merely for the absence of tool support, and no fixed limit or repeat counter interrupts the development loop while a decision is obtained.
- **AC-11**: The role's own tests fail when a decision outside the stage-allowed set is offered, the repository's own test gate passes, and the existing native paths of the coding agent, controller and chat agent are still in force.
- **AC-12**: With a tool-capable service the gate uses its declared native path rather than silently falling back to the text path, and the role's own tests fail if a tool-capable service is served by the fallback.

## Work Packages

### 1. Native declaration and structured execution of the verdict gate
- The gate that judges a returned audit or task review verdict declares its stage-allowed decisions to a model service through the service's native tool-calling capability. The declared decisions are exactly: confirm the returned verdict as correct, retaining findings the recorded evidence supports and rejecting findings it does not support; or return the returned verdict as incorrect with concrete errors. No decision outside judging the returned verdict is offered.
- When the model service supports native tool calling, the gate executes the model's structured selection as its decision, using the selected decision together with the finding-level judgements and the concrete errors supplied with it. It does not derive that decision by reading unstructured text, markup or embedded structured text in the reply.
- A reply from a tool-capable service that carries only text, markup or embedded structured text and no usable structured selection is never treated as a decision: the gate neither confirms nor returns the verdict on that reply, and it obtains a usable decision through the declared native path.
- The gate's native declaration and structured execution apply to both returned audit verdicts and returned task review verdicts, presenting only the decisions and recorded evidence appropriate to each verdict kind.
- With a tool-capable model service, the decisions offered by the gate are exactly the stage-allowed confirm-or-return set for a returned audit verdict and for a returned task review verdict, shown by the role's own tests.
- A structured selection that confirms a verdict is executed as confirmation with its finding-level judgements, a structured selection that returns it is executed as a return with the concrete errors supplied, and the evidence shows that unstructured text alone cannot produce either decision on a tool-capable service.
- A tool-capable reply carrying only text, markup or embedded structured text is not recorded as a decision and does not let a returned verdict proceed; the gate obtains a usable decision without interrupting the development loop.
- Both returned audit verdicts and returned task review verdicts are exercised through the native path with the decisions and recorded evidence appropriate to each verdict kind.

### 2. Judging returned verdicts against recorded evidence and filtering findings
- The gate judges a returned audit or review verdict only against the recorded evidence available for that verdict, and confirms a verdict consistent with that evidence so work proceeds as the recorded policy prescribes: a correct passing verdict proceeds, and a correct failing verdict routes its supported findings.
- When the recorded evidence contradicts the returned verdict, the gate returns that verdict to the role that produced it with concrete errors naming the contradiction. No publication, no finding routing, no task state change and no release outcome change follows from an incorrect verdict.
- The findings carried by a returned verdict are filtered against the recorded evidence: a finding the evidence supports is retained and reported, a finding the evidence does not support is not enforced as blocking, and the gate records the reason and the evidence relied on for each retained and rejected finding.
- The gate records its decision, the evidence relied on and the retained and rejected findings so later stages and the owner can see why a verdict was confirmed or returned; the original returned verdict stays distinguishable and unmodified.
- A returned verdict consistent with the recorded evidence is confirmed and work proceeds by the recorded policy: a correct passing verdict proceeds, and a correct failing verdict routes its supported findings.
- A returned verdict contradicted by the recorded evidence is returned to its producer with concrete errors, and the evidence shows that no publication, no finding routing, no task state change and no release outcome change results from that verdict.
- In a returned verdict carrying both supported and unsupported findings, the supported findings are retained and reported while the unsupported ones do not become blocking, and the reason and evidence relied on are recorded for each retained and rejected finding.
- The gate's recorded decision, the evidence relied on and the retained and rejected findings are visible to later stages, while the original returned verdict stays unmodified and distinguishable.

### 3. Fallback path and continuity of existing native paths
- When the model service does not support native tool calling, the gate reaches the same stage-allowed decisions through the existing text-based path, with the same judgement against recorded evidence, the same finding filtering and the same outcome as the native path.
- The gate never fails solely because the model service lacks native tool support, and it introduces no fixed limit or repeat counter that interrupts the development loop while a decision is obtained. An absent or malformed reply is never treated as a confirmation of the returned verdict.
- The gate's native path, its fallback path and its judging and filtering behaviour are covered by the role's own tests, which fail when the two paths diverge or when a decision outside the stage-allowed set is offered.
- The existing native paths of the coding agent, controller and chat agent remain unchanged and in force.
- With a model service lacking native tool support, the gate reaches the same decisions and yields the same judgement against recorded evidence, the same finding filtering and the same outcome as the native path, and the role's own tests fail if the paths diverge.
- With a service lacking native tools the gate completes its decision without failing merely for the absence of tool support, and no fixed limit or repeat counter interrupts the development loop while a decision is obtained.
- The role's own tests fail when a decision outside the stage-allowed set is offered, the repository's own test gate passes, and the existing native paths of the coding agent, controller and chat agent are still in force.
- With a tool-capable service the gate uses its declared native path rather than silently falling back to the text path, and the role's own tests fail if a tool-capable service is served by the fallback.

## End-to-end Scope

—

## Scope Boundaries

- Native declaration and structured execution for the gate that judges returned audit and task review verdicts against recorded evidence.
- A stage-bounded decision set for that gate: confirm the returned verdict as correct, or return it as incorrect with concrete errors.
- Judging a returned verdict against the recorded evidence and filtering its findings by what that evidence supports.
- Recording the gate's decision, the evidence relied on and the retained and rejected findings for later stages.
- Retaining the existing text-based fallback for model services without native tool support.
- The gate's own tests covering its native path, its fallback path, its stage-allowed decisions and its finding filtering.
- Keeping the existing native paths of the coding agent, controller and chat agent unchanged.
- Moving the coding agent, controller or chat agent onto another native path; their existing native paths stay as they are.
- The other remaining model-using roles named by the binding owner decision, apart from this gate.
- The shared owner-question mechanism and the planner gates that filter review findings and judge specification deviations, beyond the owner's ruling that the audit and review verdict gate is the gate that judges deviations and filters findings.
- Changing the recorded release, review or publication policy; the gate only judges the returned verdict and routes it as that policy prescribes.
- Introducing a new hard limit or retry counter that interrupts the development loop.
- Changing any product surface other than the engine's verdict checking.
- A project-wide real-run regression sweep across all remaining model-using roles; this task covers the gate with its own tests as planned.
- Automated checks that read documentation text.

## Risks

- A model service may advertise native tool calling yet still answer with proxy text or markup. Treating such a reply as a decision would defeat the change, while refusing it may slow progress because no fixed limit or repeat counter is allowed; the gate must neither guess nor impose an interrupting counter.
- Filtering findings against recorded evidence can suppress a valid finding when the evidence supplied to the gate is incomplete; the gate needs the full recorded evidence and must record the basis for every retained or rejected finding.
- Recording the gate's decision can disturb publication or task outcomes if confirmation or return is interpreted beyond judging the verdict; correct verdicts must keep the outcomes the recorded policy already gives them.
- The shared native tool-calling foundation may represent decisions differently from this gate; integrating without alignment risks rework or inconsistent behaviour between the gate and the coding agent.
- The binding owner decision asks for a real-run check covering the remaining roles, while this task covers one gate; a real-service regression of the gate is not evidenced by a gate-specific end-to-end scenario here and relies on the planned release-level verification.
- The fallback is only for services without tool support; a tool-capable service that keeps answering without a usable structured selection may keep obtaining decisions without a fixed cap, which is an intended consequence of the no-hard-limit rule.
- Any documentation text touched by this work must stay review-only; adding an automated check that reads documentation text would contradict a recorded decision and be rejected.

## Open Questions

- None.

## Assumptions

- The recorded evidence available for judging a returned verdict includes the recorded test outcomes, review findings and task or release evidence that led to that verdict.
- The gate's stage-allowed decisions are confirmation of a returned verdict as correct or return of that verdict as incorrect with concrete errors; what follows a confirmation is decided by the recorded release and review policies.
- Filtering findings means an unsupported finding is not treated as blocking, while a supported finding stays available for routing and reporting.
- A model service that supports native tool calling is expected to answer the gate with a structured selection over its declared decisions; when it does not, the gate obtains a usable decision instead of guessing.
- The shared native tool-calling foundation and the existing native paths of the coding agent, controller and chat agent exist and stay compatible with this work.
- The gate is internal and adds no user-facing surface, so the project's declared end-to-end set is unaffected by this task.
- This task is verified by the role's own tests and by review; a real-service regression of this gate is the responsibility of the release-level verification that follows the planned sequence.
- The owner's ruling that the gate judging a returned audit or review verdict against recorded evidence is the gate that judges deviations and filters findings defines the scope of this task; the shared owner-question mechanism is unchanged.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-20 — Initial specification for moving the audit and review verdict gate onto native tool calling.
- 1.0.1 — 2026-12-20 — Split requirements and acceptance into three cohesive work packages of four criteria each and removed implementation detail from normative sections.
- 1.0.2 — 2026-12-20 — Restated the scope constraint as observable product behaviour with no repository or implementation detail.


## Summary

Completed the retry for the audit and review verdict gate on native tool calling. Removed the non-native short-circuit in `_review_verdict_gate` so a text-only client now reaches the same `verdict_gate.judge_verdict` text path as `_audit_verdict_gate`, added the text-path gate JSON instruction, and removed the unused deterministic-decision and `text_fallback` bypass hook from `verdict_gate.py`. Updated the review tests so the text path returns a real gate JSON object, added text-only review gate return/retry coverage, and strengthened native/text parity coverage with mixed supported and unsupported findings, retained/rejected reasons and evidence, and unmodified original verdict. Updated dependent review tests in `test_activity_stream.py` and `test_task_review_own_change.py` to supply the gate response on the text path. The task test command passed, along with the focused verdict-gate/task-review suites, `make lint`, and `git diff --check`.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/release_train.py`
- `src/forgel/task_review.py`
- `src/forgel/verdict_gate.py`
- `tests/test_activity_stream.py`
- `tests/test_release_train.py`
- `tests/test_task_review.py`
- `tests/test_task_review_own_change.py`
- `tests/test_verdict_gate.py`
- `tests/verdict_gate_model_stub.py`

## Commands

- `["ls", "docs/program/agent"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261221232049_move-the-audit-and-review-verdict-gate-o.transcript.jsonl"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["grep", "-rl", "verdict gate", "docs/program"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_verdict_gate", "tests.test_task_review"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_verdict_gate"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_activity_stream", "tests.test_task_review_own_change", "tests.test_runtime_model"]` → exit 0
- `["grep", "-rn", "-i", "verdict gate", "docs"]` → exit 0
- `["grep", "-rn", "AUDIT_VERDICT_GATE_DECLARATION", "tests"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_verdict_gate", "tests.test_task_review"]` → exit 0
- `["make", "lint"]` → exit 0
- `["grep", "-n", "-i", "gate", "docs/engine-behaviour.md"]` → exit 0
- `["git", "diff", "--check"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e"]` → exit 0
- `["git", "diff", "--check"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_verdict_gate", "tests.test_task_review", "tests.test_release_train"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_verdict_gate"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_task_review"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_task_review_own_change", "tests.test_activity_stream"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_verdict_gate", "tests.test_task_review", "tests.test_release_train"]` → exit 0
- `["make", "lint"]` → exit 0
- `["git", "diff", "--check"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record"]` → exit 0
- `["make", "lint"]` → exit 0
- `["git", "diff", "--check"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_verdict_gate", "tests.test_task_review"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_verdict_gate", "tests.test_task_review", "tests.test_release_train"]` → exit 0

## Final Test Output

```
running tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000109, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected", "type": "test_start"}
passed tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid
passed tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000108, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected", "type": "test_finish"}
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid", "type": "test_start"}
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid
FORGEL_TEST_EVENT {"duration": 0.000201, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid", "type": "test_start"}
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid (0.000s)
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000241, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateDeclarationTest.test_only_the_stage_allowed_confirm_or_return_decisions_are_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateDeclarationTest.test_only_the_stage_allowed_confirm_or_return_decisions_are_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_service_without_tool_support_does_not_fail", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateDeclarationTest.test_only_the_stage_allowed_confirm_or_return_decisions_are_offered
passed tests.test_verdict_gate.VerdictGateDeclarationTest.test_only_the_stage_allowed_confirm_or_return_decisions_are_offered (0.000s)
running tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_service_without_tool_support_does_not_fail
passed tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_service_without_tool_support_does_not_fail (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000246, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_service_without_tool_support_does_not_fail", "type": "test_finish"}
running tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_tool_capable_service_uses_the_native_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_tool_capable_service_uses_the_native_path", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_tool_capable_service_uses_the_native_path (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000237, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_tool_capable_service_uses_the_native_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_audit_text_fallback_matches_the_native_judgement", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_audit_text_fallback_matches_the_native_judgement
passed tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_audit_text_fallback_matches_the_native_judgement (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000438, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_audit_text_fallback_matches_the_native_judgement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_fallback_matches_the_native_judgement", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_fallback_matches_the_native_judgement
passed tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_fallback_matches_the_native_judgement (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000242, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_fallback_matches_the_native_judgement", "type": "test_finish"}
running tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_text_fallback_returns_with_the_concrete_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_text_fallback_returns_with_the_concrete_errors", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_text_fallback_returns_with_the_concrete_errors (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_text_fallback_returns_with_the_concrete_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_a_disallowed_call_is_reported_and_the_gate_continues", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_a_disallowed_call_is_reported_and_the_gate_continues
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_a_disallowed_call_is_reported_and_the_gate_continues (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000224, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_a_disallowed_call_is_reported_and_the_gate_continues", "type": "test_finish"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_a_tool_capable_text_only_reply_is_not_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_a_tool_capable_text_only_reply_is_not_a_decision", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_a_tool_capable_text_only_reply_is_not_a_decision (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000153, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_a_tool_capable_text_only_reply_is_not_a_decision", "type": "test_finish"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_an_agree_without_a_supported_finding_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_an_agree_without_a_supported_finding_is_asked_again", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_an_agree_without_a_supported_finding_is_asked_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000169, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_an_agree_without_a_supported_finding_is_asked_again", "type": "test_finish"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_embedded_action_syntax_in_text_cannot_confirm
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_embedded_action_syntax_in_text_cannot_confirm", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_embedded_action_syntax_in_text_cannot_confirm (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_embedded_action_syntax_in_text_cannot_confirm", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_confirms_with_finding_judgements", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_confirms_with_finding_judgements
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_confirms_with_finding_judgements (0.000s)
running tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_returns_with_the_concrete_errors
FORGEL_TEST_EVENT {"duration": 0.000159, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_confirms_with_finding_judgements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_returns_with_the_concrete_errors", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_returns_with_the_concrete_errors (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_returns_with_the_concrete_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_confirms_and_filters_findings", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_confirms_and_filters_findings
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_confirms_and_filters_findings (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000171, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_confirms_and_filters_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_returns_with_the_concrete_errors", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_returns_with_the_concrete_errors
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_returns_with_the_concrete_errors (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_returns_with_the_concrete_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_no_fixed_limit_stops_many_invalid_calls", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_no_fixed_limit_stops_many_invalid_calls
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_no_fixed_limit_stops_many_invalid_calls (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000484, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_no_fixed_limit_stops_many_invalid_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_the_original_verdict_is_unmodified_after_filtering", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_the_original_verdict_is_unmodified_after_filtering
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_the_original_verdict_is_unmodified_after_filtering (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000261, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_the_original_verdict_is_unmodified_after_filtering", "type": "test_finish"}
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned (0.397s)
FORGEL_TEST_EVENT {"duration": 0.39676, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.469s)
FORGEL_TEST_EVENT {"duration": 0.469148, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.366s)
FORGEL_TEST_EVENT {"duration": 0.365726, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (2.119s)
FORGEL_TEST_EVENT {"duration": 2.118523, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.507s)
FORGEL_TEST_EVENT {"duration": 0.507371, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.452s)
FORGEL_TEST_EVENT {"duration": 0.451994, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.851s)
FORGEL_TEST_EVENT {"duration": 0.851116, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.945s)
FORGEL_TEST_EVENT {"duration": 0.94456, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.640s)
FORGEL_TEST_EVENT {"duration": 0.639755, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.527s)
FORGEL_TEST_EVENT {"duration": 0.526723, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.451s)
FORGEL_TEST_EVENT {"duration": 0.450886, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.401s)
FORGEL_TEST_EVENT {"duration": 0.400712, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task (0.166s)
FORGEL_TEST_EVENT {"duration": 0.166058, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.094s)
FORGEL_TEST_EVENT {"duration": 0.093962, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict (0.210s)
FORGEL_TEST_EVENT {"duration": 0.209969, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings (0.216s)
FORGEL_TEST_EVENT {"duration": 0.216147, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict (0.209s)
FORGEL_TEST_EVENT {"duration": 0.209234, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.515s)
FORGEL_TEST_EVENT {"duration": 0.515247, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.215s)
FORGEL_TEST_EVENT {"duration": 0.214806, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.200s)
FORGEL_TEST_EVENT {"duration": 0.199691, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.234s)
FORGEL_TEST_EVENT {"duration": 0.234144, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.144s)
FORGEL_TEST_EVENT {"duration": 0.143761, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.210s)
FORGEL_TEST_EVENT {"duration": 0.209818, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.277s)
FORGEL_TEST_EVENT {"duration": 0.277214, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.260s)
FORGEL_TEST_EVENT {"duration": 0.259705, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.268s)
FORGEL_TEST_EVENT {"duration": 0.268007, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.166s)
FORGEL_TEST_EVENT {"duration": 0.165631, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.316s)
FORGEL_TEST_EVENT {"duration": 1.315677, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review (0.128s)
FORGEL_TEST_EVENT {"duration": 0.128341, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict (0.208s)
FORGEL_TEST_EVENT {"duration": 0.207795, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.222s)
FORGEL_TEST_EVENT {"duration": 0.222204, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.271s)
FORGEL_TEST_EVENT {"duration": 0.271339, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted (0.496s)
FORGEL_TEST_EVENT {"duration": 0.496207, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.287s)
FORGEL_TEST_EVENT {"duration": 1.287391, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.576s)
FORGEL_TEST_EVENT {"duration": 0.576093, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.336s)
FORGEL_TEST_EVENT {"duration": 0.336128, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record
passed tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record (0.519s)
FORGEL_TEST_EVENT {"duration": 0.518699, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.455s)
FORGEL_TEST_EVENT {"duration": 0.455293, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.092s)
FORGEL_TEST_EVENT {"duration": 0.092285, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task (0.481s)
FORGEL_TEST_EVENT {"duration": 0.480525, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.245s)
FORGEL_TEST_EVENT {"duration": 0.245407, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.199s)
FORGEL_TEST_EVENT {"duration": 0.199129, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.164s)
FORGEL_TEST_EVENT {"duration": 0.163967, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.247s)
FORGEL_TEST_EVENT {"duration": 0.246885, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.228s)
FORGEL_TEST_EVENT {"duration": 0.228271, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.242s)
FORGEL_TEST_EVENT {"duration": 0.241526, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.148s)
FORGEL_TEST_EVENT {"duration": 0.148325, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099186, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.292s)
FORGEL_TEST_EVENT {"duration": 0.292188, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.372s)
FORGEL_TEST_EVENT {"duration": 0.372245, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.144s)
FORGEL_TEST_EVENT {"duration": 0.144305, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.140s)
FORGEL_TEST_EVENT {"duration": 0.140213, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.217s)
FORGEL_TEST_EVENT {"duration": 0.217247, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository (0.725s)
FORGEL_TEST_EVENT {"duration": 0.724919, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing (0.748s)
FORGEL_TEST_EVENT {"duration": 0.747641, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task (2.616s)
FORGEL_TEST_EVENT {"duration": 2.616066, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release (1.161s)
FORGEL_TEST_EVENT {"duration": 1.160641, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate (0.755s)
FORGEL_TEST_EVENT {"duration": 0.755319, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation (0.797s)
FORGEL_TEST_EVENT {"duration": 0.796856, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active (0.729s)
FORGEL_TEST_EVENT {"duration": 0.728808, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied (0.660s)
FORGEL_TEST_EVENT {"duration": 0.660141, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits (1.203s)
FORGEL_TEST_EVENT {"duration": 1.203323, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned (0.739s)
FORGEL_TEST_EVENT {"duration": 0.738953, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned (0.795s)
FORGEL_TEST_EVENT {"duration": 0.795084, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes (1.471s)
FORGEL_TEST_EVENT {"duration": 1.471328, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication (5.803s)
FORGEL_TEST_EVENT {"duration": 5.803017, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped (0.631s)
FORGEL_TEST_EVENT {"duration": 0.631427, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work (0.618s)
FORGEL_TEST_EVENT {"duration": 0.618448, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller (0.635s)
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff
FORGEL_TEST_EVENT {"duration": 0.635266, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff (0.600s)
FORGEL_TEST_EVENT {"duration": 0.59988, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work (0.629s)
FORGEL_TEST_EVENT {"duration": 0.629488, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks (0.739s)
FORGEL_TEST_EVENT {"duration": 0.739492, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task (0.683s)
FORGEL_TEST_EVENT {"duration": 0.683401, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task (0.637s)
FORGEL_TEST_EVENT {"duration": 0.636812, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only (0.871s)
FORGEL_TEST_EVENT {"duration": 0.870688, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available (3.037s)
FORGEL_TEST_EVENT {"duration": 3.037121, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly (0.934s)
FORGEL_TEST_EVENT {"duration": 0.93441, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused (0.808s)
FORGEL_TEST_EVENT {"duration": 0.807634, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision (1.000s)
FORGEL_TEST_EVENT {"duration": 0.999515, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported
passed tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported (0.776s)
FORGEL_TEST_EVENT {"duration": 0.776251, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository
passed tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository (0.796s)
FORGEL_TEST_EVENT {"duration": 0.796107, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned (0.717s)
FORGEL_TEST_EVENT {"duration": 0.717144, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned (0.690s)
FORGEL_TEST_EVENT {"duration": 0.690094, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor (0.748s)
FORGEL_TEST_EVENT {"duration": 0.748498, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned (0.686s)
FORGEL_TEST_EVENT {"duration": 0.686418, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository (1.146s)
FORGEL_TEST_EVENT {"duration": 1.146063, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it (0.652s)
FORGEL_TEST_EVENT {"duration": 0.651796, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited (0.756s)
FORGEL_TEST_EVENT {"duration": 0.756246, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work (0.812s)
FORGEL_TEST_EVENT {"duration": 0.8116, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed (0.656s)
FORGEL_TEST_EVENT {"duration": 0.655686, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves (1.274s)
FORGEL_TEST_EVENT {"duration": 1.274063, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication (0.762s)
FORGEL_TEST_EVENT {"duration": 0.762441, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation (1.169s)
FORGEL_TEST_EVENT {"duration": 1.169404, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest (1.534s)
FORGEL_TEST_EVENT {"duration": 1.533653, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks (0.663s)
FORGEL_TEST_EVENT {"duration": 0.662508, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled (0.650s)
FORGEL_TEST_EVENT {"duration": 0.65015, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason (0.605s)
FORGEL_TEST_EVENT {"duration": 0.60503, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both
passed tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both (1.843s)
FORGEL_TEST_EVENT {"duration": 1.84279, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task (1.158s)
FORGEL_TEST_EVENT {"duration": 1.158386, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task
passed tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task (0.729s)
FORGEL_TEST_EVENT {"duration": 0.728589, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait (0.640s)
FORGEL_TEST_EVENT {"duration": 0.64039, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work (0.642s)
FORGEL_TEST_EVENT {"duration": 0.641662, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding
passed tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding (0.747s)
FORGEL_TEST_EVENT {"duration": 0.747493, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train (0.641s)
FORGEL_TEST_EVENT {"duration": 0.641373, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task (0.651s)
FORGEL_TEST_EVENT {"duration": 0.65067, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release
passed tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release (0.568s)
FORGEL_TEST_EVENT {"duration": 0.568108, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (0.869s)
FORGEL_TEST_EVENT {"duration": 0.869025, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit (0.742s)
FORGEL_TEST_EVENT {"duration": 0.742173, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused (1.213s)
FORGEL_TEST_EVENT {"duration": 1.212837, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit (0.816s)
FORGEL_TEST_EVENT {"duration": 0.815593, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding (0.695s)
FORGEL_TEST_EVENT {"duration": 0.695062, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running (0.655s)
FORGEL_TEST_EVENT {"duration": 0.654634, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round (0.688s)
FORGEL_TEST_EVENT {"duration": 0.688264, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller (0.671s)
FORGEL_TEST_EVENT {"duration": 0.670811, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused (0.592s)
FORGEL_TEST_EVENT {"duration": 0.592246, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused (0.637s)
FORGEL_TEST_EVENT {"duration": 0.637425, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context (0.643s)
FORGEL_TEST_EVENT {"duration": 0.643107, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately
passed tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately (0.707s)
FORGEL_TEST_EVENT {"duration": 0.707113, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected
passed tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected (0.659s)
FORGEL_TEST_EVENT {"duration": 0.659315, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents (0.636s)
FORGEL_TEST_EVENT {"duration": 0.635799, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks (0.591s)
FORGEL_TEST_EVENT {"duration": 0.590892, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller (0.691s)
FORGEL_TEST_EVENT {"duration": 0.691469, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused (0.579s)
FORGEL_TEST_EVENT {"duration": 0.578676, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used (1.073s)
FORGEL_TEST_EVENT {"duration": 1.073223, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried (0.604s)
FORGEL_TEST_EVENT {"duration": 0.604087, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor (0.703s)
FORGEL_TEST_EVENT {"duration": 0.702978, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request (0.695s)
FORGEL_TEST_EVENT {"duration": 0.695482, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap (0.677s)
FORGEL_TEST_EVENT {"duration": 0.676945, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity (0.790s)
FORGEL_TEST_EVENT {"duration": 0.789636, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure (0.713s)
FORGEL_TEST_EVENT {"duration": 0.712527, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog
passed tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog (0.613s)
FORGEL_TEST_EVENT {"duration": 0.613369, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks (0.604s)
FORGEL_TEST_EVENT {"duration": 0.604489, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set (0.646s)
FORGEL_TEST_EVENT {"duration": 0.645725, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event (0.581s)
FORGEL_TEST_EVENT {"duration": 0.581379, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task (20.050s)
FORGEL_TEST_EVENT {"duration": 20.050251, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings (18.738s)
FORGEL_TEST_EVENT {"duration": 18.738462, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees
passed tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees (0.692s)
FORGEL_TEST_EVENT {"duration": 0.6924, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files
passed tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files (1.175s)
FORGEL_TEST_EVENT {"duration": 1.175044, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework
passed tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework (0.641s)
FORGEL_TEST_EVENT {"duration": 0.640747, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only
passed tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only (0.722s)
FORGEL_TEST_EVENT {"duration": 0.722257, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set (0.553s)
FORGEL_TEST_EVENT {"duration": 0.552907, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller (0.588s)
FORGEL_TEST_EVENT {"duration": 0.588422, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository
passed tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository (1.766s)
FORGEL_TEST_EVENT {"duration": 1.766271, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains (0.731s)
FORGEL_TEST_EVENT {"duration": 0.73096, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing (1.219s)
FORGEL_TEST_EVENT {"duration": 1.219199, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused (0.613s)
FORGEL_TEST_EVENT {"duration": 0.61304, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing (0.755s)
FORGEL_TEST_EVENT {"duration": 0.754568, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan (0.585s)
FORGEL_TEST_EVENT {"duration": 0.585261, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release (1.691s)
FORGEL_TEST_EVENT {"duration": 1.690786, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code (2.462s)
FORGEL_TEST_EVENT {"duration": 2.462374, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings (1.042s)
FORGEL_TEST_EVENT {"duration": 1.041781, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line (0.661s)
FORGEL_TEST_EVENT {"duration": 0.661388, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck (0.741s)
FORGEL_TEST_EVENT {"duration": 0.741196, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict (0.639s)
FORGEL_TEST_EVENT {"duration": 0.639115, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits (0.618s)
FORGEL_TEST_EVENT {"duration": 0.617913, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer (0.652s)
FORGEL_TEST_EVENT {"duration": 0.652319, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings (0.735s)
FORGEL_TEST_EVENT {"duration": 0.734586, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state (0.638s)
FORGEL_TEST_EVENT {"duration": 0.637759, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default (0.562s)
FORGEL_TEST_EVENT {"duration": 0.561925, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement (0.556s)
FORGEL_TEST_EVENT {"duration": 0.556096, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action (0.685s)
FORGEL_TEST_EVENT {"duration": 0.685175, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page (0.660s)
FORGEL_TEST_EVENT {"duration": 0.660395, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap (0.639s)
FORGEL_TEST_EVENT {"duration": 0.638603, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix (0.607s)
FORGEL_TEST_EVENT {"duration": 0.607036, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors (0.738s)
FORGEL_TEST_EVENT {"duration": 0.738368, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged (0.784s)
FORGEL_TEST_EVENT {"duration": 0.783722, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs (0.745s)
FORGEL_TEST_EVENT {"duration": 0.745318, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict (0.633s)
FORGEL_TEST_EVENT {"duration": 0.633182, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release (0.660s)
FORGEL_TEST_EVENT {"duration": 0.660424, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix (1.504s)
FORGEL_TEST_EVENT {"duration": 1.504388, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context (0.640s)
FORGEL_TEST_EVENT {"duration": 0.640192, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement (0.618s)
FORGEL_TEST_EVENT {"duration": 0.617845, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases (0.667s)
FORGEL_TEST_EVENT {"duration": 0.66682, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs (0.626s)
FORGEL_TEST_EVENT {"duration": 0.62627, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions (0.582s)
FORGEL_TEST_EVENT {"duration": 0.581769, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings (0.689s)
FORGEL_TEST_EVENT {"duration": 0.68853, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls (0.752s)
FORGEL_TEST_EVENT {"duration": 0.751667, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page (0.694s)
FORGEL_TEST_EVENT {"duration": 0.693845, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text (0.718s)
FORGEL_TEST_EVENT {"duration": 0.717502, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text (0.683s)
FORGEL_TEST_EVENT {"duration": 0.682938, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision (0.746s)
FORGEL_TEST_EVENT {"duration": 0.745742, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict (0.642s)
FORGEL_TEST_EVENT {"duration": 0.642119, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings (0.702s)
FORGEL_TEST_EVENT {"duration": 0.702441, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions (0.647s)
FORGEL_TEST_EVENT {"duration": 0.647407, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls (0.678s)
FORGEL_TEST_EVENT {"duration": 0.677953, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools (0.694s)
FORGEL_TEST_EVENT {"duration": 0.694237, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (0.759s)
FORGEL_TEST_EVENT {"duration": 0.758716, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (0.694s)
FORGEL_TEST_EVENT {"duration": 0.694372, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (0.711s)
FORGEL_TEST_EVENT {"duration": 0.711476, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (0.699s)
FORGEL_TEST_EVENT {"duration": 0.69875, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete (2.801s)
FORGEL_TEST_EVENT {"duration": 2.801369, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error (0.676s)
FORGEL_TEST_EVENT {"duration": 0.676206, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error (0.644s)
FORGEL_TEST_EVENT {"duration": 0.644037, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release (1.185s)
FORGEL_TEST_EVENT {"duration": 1.184896, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it (0.703s)
FORGEL_TEST_EVENT {"duration": 0.703071, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks (0.631s)
FORGEL_TEST_EVENT {"duration": 0.63115, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs
passed tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs (0.739s)
FORGEL_TEST_EVENT {"duration": 0.738693, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit
passed tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit (0.737s)
FORGEL_TEST_EVENT {"duration": 0.736509, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions (0.750s)
FORGEL_TEST_EVENT {"duration": 0.749607, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree (21.528s)
FORGEL_TEST_EVENT {"duration": 21.528239, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state (1.406s)
FORGEL_TEST_EVENT {"duration": 1.405768, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release (0.689s)
FORGEL_TEST_EVENT {"duration": 0.689302, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_version_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_version_rules (0.562s)
FORGEL_TEST_EVENT {"duration": 0.561529, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_finish"}

----------------------------------------------------------------------
Ran 239 tests in 207.385s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 239, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: deterministic_decision|def _review_verdict_gate|judge_verdict @ src/forgel/task_review.py — Locate the review verdict gate short-circuit reported by the reviewer
- read_file: src/forgel/verdict_gate.py — Inspect shared verdict gate API used by review gate
- read_file: src/forgel/task_review.py — Read the review verdict gate implementation in full
- search_files: _review_verdict_gate|review_verdict_gate|verdict_gate @ tests/test_task_review.py — Find existing review gate tests to extend for both paths
- search_files: def _audit_verdict_gate @ src/forgel/release_train.py — Compare the audit gate's fallback path with the review gate
- read_file: tests/test_task_review.py — Read existing review verdict gate tests to adapt fallback expectations
- read_file: tests/test_task_review.py — Read test fixtures and scripted client setup
- search_files: def _review_gate_agree|def _review_gate_return|class _ReviewVerdictGateClient @ tests/test_task_review.py — Inspect review gate test client and helper builders
- read_file: src/forgel/release_train.py — Read audit verdict gate native/text flow
- search_files: _review_verdict_gate\(|deterministic_decision|verdict_gate|_review_errors\( @ src/forgel/task_review.py — Find how run_task_review uses the gate result and errors
- read_file: src/forgel/task_review.py — Read review verdict gate loop and outcome handling
- search_files: _audit_verdict_gate\( @ src/forgel/release_train.py — See what preconditions the audit gate has before judging
- search_files: review_result_errors|review_errors|_review_evidence @ tests — Check tests referencing review verdict errors or evidence
- search_files: verdict_gate\.|deterministic_decision|text_fallback @ src/forgel — Find all callers of shared verdict gate helpers
- read_file: src/forgel/release_train.py — Check the audit flow before the verdict gate runs
- read_file: tests/test_verdict_gate.py — Review gate tests for APIs and fallback expectations
- read_file: src/forgel/task_review.py — Read the full review verdict gate prompt
- read_file: tests/test_task_review.py — Inspect task fixture used by review gate tests
- search_files: class ScriptedModelClient @ src/forgel/model.py — Check how ScriptedModelClient responds to text and tool calls in tests
- read_file: tests/test_task_review.py — Check the client behavior in nearby tests and setup
- read_file: src/forgel/model.py — Read ScriptedModelClient behavior in the model layer
- search_files: run_task_review\( @ tests — Find existing tests that run the review gate on text-only clients
- search_files: process_task_result\( @ tests/test_task_review.py — Find review tests that use the scripted text-only client
- search_files: ScriptedModelClient\( @ tests/test_task_review.py — List tests using text-only scripted clients for review
- search_files: class .*Client|supports_tools|complete_with_tools @ tests/test_task_review.py — Identify review test clients' support for tools and responses
- search_files: ScriptedModelClient\(|class .*Client|supports_tools|complete_with_tools @ tests/test_activity_stream.py — Check activity stream review tests for text-only gate calls
- search_files: ScriptedModelClient\(|supports_tools|complete_with_tools|run_task_review @ tests/test_task_review_own_change.py — Check own-change review tests for text-only gate calls
- read_file: tests/test_task_review.py — Inspect existing review tests that will now need a gate reply
- read_file: src/forgel/task_review.py — Read review loop before verdict gate to understand correction flow
- search_files: _review_errors\( @ src/forgel — Check where review errors are validated before gate
- read_file: tests/test_task_review.py — Inspect remaining review tests that may reach the fallback gate
- search_files: run_task_review|PASS_REVIEW|review_status|"review": \{"status": "pass"|"review": \{"status": "fail" @ tests/test_release_train.py — Check release train tests that may reach the review gate
- read_file: tests/test_activity_stream.py — Inspect activity stream review tests needing gate responses
- read_file: tests/test_task_review_own_change.py — Inspect own-change review tests needing gate responses
- read_file: tests/test_verdict_gate.py — Read verdict gate unit tests for review and fallback expectations
- read_file: tests/test_verdict_gate.py — Read remaining verdict gate tests
- read_file: tests/test_task_review_own_change.py — Read own-change test constants and imports
- read_file: tests/test_activity_stream.py — Read activity stream constants and client handlers
- read_file: tests/test_activity_stream.py — Inspect activity stream tests that run the review gate
- search_files: run_task_review\( @ tests — Ensure every test invoking the review gate is updated
- search_files: process_task_result\(|rerun_review\(|run_once\( @ tests — Find indirect review runs in other test modules
- read_file: tests/test_release_train.py — Inspect release train run_once tests for review gate responses
- read_file: tests/test_release_train.py — Inspect second release train run_once test
- read_file: tests/test_pending_messages.py — Check pending message test using process_task_result
- search_files: deterministic_decision|text_fallback @ . — Find all references before removing the deterministic shortcut
- search_files: verdict gate|Verdict gate|fallback|text-only @ docs/engine-behaviour.md — Check documentation describing verdict gate fallback behavior
- search_files: gate|verdict @ docs/engine-behaviour.md — See documentation of gate behavior and fallback
- search_files: review verdict|review's verdict|task review.*gate|review result is judged|returned review @ docs — Check whether docs describe review verdict gate fallback
- read_file: docs/engine-behaviour.md — Read documentation of verdict gates to see fallback wording
- edit_file: src/forgel/task_review.py — Remove the non-native review gate short-circuit and give the text path its own instruction
- edit_file: src/forgel/verdict_gate.py — Remove the deterministic decision shortcut that bypassed judging on text-only clients
- edit_file: src/forgel/verdict_gate.py — Drop the fallback hook that let callers bypass judging the verdict
- edit_file: src/forgel/verdict_gate.py — Continue directly to the text judging path for services without native tools
- edit_file: tests/test_verdict_gate.py — Cover the review text fallback through the real JSON text path and keep path parity tests
- edit_file: tests/test_task_review.py — Add text-path gate replies used by existing review tests
- edit_file: tests/test_task_review.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review.py — Provide the review gate reply for each rework review
- edit_file: tests/test_task_review.py — Provide the review gate reply for the rerun review
- edit_file: tests/test_task_review.py — Provide the review gate reply for each rerun review
- edit_file: tests/test_task_review.py — Provide the gate reply and count the reviewer retry plus gate call
- edit_file: tests/test_task_review.py — Provide the gate reply and count the reviewer retry plus gate call
- edit_file: tests/test_task_review.py — Provide the gate reply and count the reviewer retry plus gate call
- edit_file: tests/test_task_review.py — Provide the gate reply and count the reviewer retries plus gate call
- edit_file: tests/test_task_review.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review.py — Provide the review gate reply in the daemon review flow
- edit_file: tests/test_task_review.py — Provide the review gate reply before the controller decides on the failure
- edit_file: tests/test_task_review.py — Provide the review gate reply for the justified test-removal review
- edit_file: tests/test_task_review.py — Provide the review gate reply after the batched reviewer verdict
- edit_file: tests/test_task_review.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review.py — Provide the review gate reply for the text-only path
- search_files: ScriptedModelClient\( @ tests/test_task_review.py — Find remaining text-only review clients without gate replies
- search_files: ScriptedModelClient\( @ tests/test_task_review_own_change.py — Find own-change review clients needing gate replies
- search_files: run_task_review\( @ tests/test_activity_stream.py — Find activity stream review clients needing gate replies
- read_file: tests/test_task_review.py — Check remaining test calls without gate replies
- read_file: tests/test_task_review.py — Check missing-criterion correction test gate call
- read_file: tests/test_task_review.py — Check corrected review tests gate replies and counts
- read_file: tests/test_task_review.py — Inspect legacy acceptance resume test client use
- read_file: tests/test_task_review.py — Inspect the review path parity test to redesign
- read_file: tests/test_task_review.py — Read the full parity test before rewriting it
- edit_file: tests/test_task_review.py — Provide the review gate reply and count the gate text call
- edit_file: tests/test_task_review.py — Keep a gate reply available in the legacy acceptance resume test
- edit_file: tests/test_task_review.py — Cover both native and text review gate paths with per-finding filtering and evidence
- edit_file: tests/test_task_review_own_change.py — Add a text-path gate reply for own-change review tests
- edit_file: tests/test_task_review_own_change.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review_own_change.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_task_review_own_change.py — Provide the review gate reply for the text-only path
- edit_file: tests/test_activity_stream.py — Provide the review gate reply for both parallel review runs
- edit_file: tests/test_activity_stream.py — Provide the review gate reply in the activity stream review test
- search_files: deterministic_decision|text_fallback @ . — Verify no stale references to the removed deterministic shortcut
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_verdict_gate'] — Run the verdict gate unit tests after removing the shortcut
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_task_review'] — Run task review tests including the text fallback gate path
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_task_review_own_change', 'tests.test_activity_stream'] — Run related review and activity tests affected by fallback gate calls
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_verdict_gate', 'tests.test_task_review', 'tests.test_release_train'] — Run the task's declared test command after the review gate changes
- run: ['make', 'lint'] — Check lint after editing review gate code and tests
- run: ['git', 'diff', '--check'] — Check whitespace errors in the change
- read_file: src/forgel/task_review.py — Verify the review verdict gate text and native path after the change
- edit_file: tests/test_task_review.py — Cover the text-only review gate return decision through the integration path
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict', 'tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record'] — Verify the new text-only review return test and path parity
- run: ['make', 'lint'] — Recheck lint after adding the integration test
- run: ['git', 'diff', '--check'] — Recheck whitespace after the final test edit
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_verdict_gate', 'tests.test_task_review'] — Run the focused verdict gate and task review suites after the final test addition
