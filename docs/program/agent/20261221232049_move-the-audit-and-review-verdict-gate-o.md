# Agent Run: Move the audit and review verdict gate onto native tool calling

- Task: `20261221232049_move-the-audit-and-review-verdict-gate-o`
- Status: `done`
- Repository: `main`
- Steps: 112
- Finished: 2026-12-22T00:48:38+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- For the task review verdict gate, a service without native tool support uses the existing text-based path: the reviewer's returned text verdict is judged deterministically against recorded evidence, while a tool-capable service uses the native confirm/return selection.
- The recorded model-service stub is implemented verbatim in tests and adapted to the engine's model client interface in test code only; product code keeps the existing ModelClient contract.
- The gate's recorded evidence summary contains the structured facts the verdict was judged against (checks, task acceptance statuses, repositories, criteria and QA outcomes) rather than raw logs or diffs.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 112
- Estimated input tokens (all calls): 27210120
- Provider input/output tokens: 34375100 / 121374
- Provider cache hit/miss tokens: 33936640 / 438460
- Estimated prompt at the end: 442057 tokens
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

Completed the audit and review verdict gate on native tool calling.

- Added a shared verdict gate in `verdict_gate.py`: one stage-bounded declaration for audit and review verdicts (confirm or return, with per-finding judgements on confirm), native execution of structured selections, JSON/text fallback, finding-level support filtering with recorded reasons and evidence, and helpers for the original verdict remaining distinct and unmodified.
- Routed the audit verdict gate through the shared implementation, recording its decision, evidence relied on, retained and rejected findings, and using only supported findings for routing, conclusion and publication checks. The original audit findings stay unchanged.
- Added the review verdict gate for returned task review verdicts with the same native/fallback judgement, finding filtering, history and evidence record; the task result keeps the original returned verdict under `returned` and the supported blocking findings drive the task outcome and feedback. Reports now show the gate decision, evidence and finding judgements.
- Added the role's own tests using the recorded model-service stub (kept in `tests/verdict_gate_model_stub.py`), covering declarations, native confirm/return for both verdict kinds, text-only replies never treated as decisions, disallowed calls, no fixed limit, finding filtering, original-verdict preservation, native/fallback equivalence and native-path selection; added integration tests for audit routing/publication and review confirmation, return, filtering and recording; updated `docs/engine-behaviour.md` to describe the gate's behaviour.

Validation: `tests.test_verdict_gate`, `tests.test_task_review`, `tests.test_release_train`, `tests.test_activity_stream`, `tests.test_task_review_own_change`, `tests.test_runtime_model`, `tests.test_e2e` and `make lint` all passed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/release_train.py`
- `src/forgel/task_review.py`
- `src/forgel/verdict_gate.py`
- `tests/test_release_train.py`
- `tests/test_task_review.py`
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

## Final Test Output

```
running tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000154, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid", "type": "test_start"}
passed tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid
passed tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected", "type": "test_start"}
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000157, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected", "type": "test_finish"}
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected", "type": "test_finish"}
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid", "type": "test_start"}
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000215, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid", "type": "test_start"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000123, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid", "type": "test_finish"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000147, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected", "type": "test_finish"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000114, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateDeclarationTest.test_only_the_stage_allowed_confirm_or_return_decisions_are_offered", "type": "test_start"}
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected (0.000s)
running tests.test_verdict_gate.VerdictGateDeclarationTest.test_only_the_stage_allowed_confirm_or_return_decisions_are_offered
passed tests.test_verdict_gate.VerdictGateDeclarationTest.test_only_the_stage_allowed_confirm_or_return_decisions_are_offered (0.000s)
running tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_service_without_tool_support_does_not_fail
FORGEL_TEST_EVENT {"duration": 0.000237, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateDeclarationTest.test_only_the_stage_allowed_confirm_or_return_decisions_are_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_service_without_tool_support_does_not_fail", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000182, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_service_without_tool_support_does_not_fail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_tool_capable_service_uses_the_native_path", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_service_without_tool_support_does_not_fail (0.000s)
running tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_tool_capable_service_uses_the_native_path
passed tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_tool_capable_service_uses_the_native_path (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000241, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_a_tool_capable_service_uses_the_native_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_audit_text_fallback_matches_the_native_judgement", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_audit_text_fallback_matches_the_native_judgement
passed tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_audit_text_fallback_matches_the_native_judgement (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000341, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_audit_text_fallback_matches_the_native_judgement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_fallback_matches_the_native_judgement", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_fallback_matches_the_native_judgement
passed tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_fallback_matches_the_native_judgement (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000292, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateFallbackEquivalenceTest.test_review_fallback_matches_the_native_judgement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_a_disallowed_call_is_reported_and_the_gate_continues", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_a_disallowed_call_is_reported_and_the_gate_continues
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_a_disallowed_call_is_reported_and_the_gate_continues (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000206, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_a_disallowed_call_is_reported_and_the_gate_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_a_tool_capable_text_only_reply_is_not_a_decision", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_a_tool_capable_text_only_reply_is_not_a_decision
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_a_tool_capable_text_only_reply_is_not_a_decision (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000145, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_a_tool_capable_text_only_reply_is_not_a_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_an_agree_without_a_supported_finding_is_asked_again", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_an_agree_without_a_supported_finding_is_asked_again
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_an_agree_without_a_supported_finding_is_asked_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000203, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_an_agree_without_a_supported_finding_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_embedded_action_syntax_in_text_cannot_confirm", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_embedded_action_syntax_in_text_cannot_confirm
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_embedded_action_syntax_in_text_cannot_confirm (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00015, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_embedded_action_syntax_in_text_cannot_confirm", "type": "test_finish"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_confirms_with_finding_judgements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_confirms_with_finding_judgements", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_confirms_with_finding_judgements (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000136, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_confirms_with_finding_judgements", "type": "test_finish"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_returns_with_the_concrete_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_returns_with_the_concrete_errors", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_returns_with_the_concrete_errors (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_audit_gate_returns_with_the_concrete_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_confirms_and_filters_findings", "type": "test_start"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_confirms_and_filters_findings
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_confirms_and_filters_findings (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_confirms_and_filters_findings", "type": "test_finish"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_returns_with_the_concrete_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_returns_with_the_concrete_errors", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_returns_with_the_concrete_errors (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_native_review_gate_returns_with_the_concrete_errors", "type": "test_finish"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_no_fixed_limit_stops_many_invalid_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_no_fixed_limit_stops_many_invalid_calls", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_no_fixed_limit_stops_many_invalid_calls (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000444, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_no_fixed_limit_stops_many_invalid_calls", "type": "test_finish"}
running tests.test_verdict_gate.VerdictGateStubContractTest.test_the_original_verdict_is_unmodified_after_filtering
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_the_original_verdict_is_unmodified_after_filtering", "type": "test_start"}
passed tests.test_verdict_gate.VerdictGateStubContractTest.test_the_original_verdict_is_unmodified_after_filtering (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000169, "status": "passed", "test": "tests.test_verdict_gate.VerdictGateStubContractTest.test_the_original_verdict_is_unmodified_after_filtering", "type": "test_finish"}
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned (0.364s)
FORGEL_TEST_EVENT {"duration": 0.364296, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.380s)
FORGEL_TEST_EVENT {"duration": 0.380449, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.312s)
FORGEL_TEST_EVENT {"duration": 0.312253, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.335s)
FORGEL_TEST_EVENT {"duration": 0.335001, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.478s)
FORGEL_TEST_EVENT {"duration": 0.47764, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.430s)
FORGEL_TEST_EVENT {"duration": 0.43001, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.437s)
FORGEL_TEST_EVENT {"duration": 0.436771, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.678s)
FORGEL_TEST_EVENT {"duration": 0.677791, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.468s)
FORGEL_TEST_EVENT {"duration": 0.467801, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.419s)
FORGEL_TEST_EVENT {"duration": 0.419365, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.544s)
FORGEL_TEST_EVENT {"duration": 0.543875, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.405s)
FORGEL_TEST_EVENT {"duration": 0.405314, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task (0.160s)
FORGEL_TEST_EVENT {"duration": 0.159759, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.099s)
FORGEL_TEST_EVENT {"duration": 0.098713, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict (0.234s)
FORGEL_TEST_EVENT {"duration": 0.233868, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings (0.220s)
FORGEL_TEST_EVENT {"duration": 0.220274, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict (0.224s)
FORGEL_TEST_EVENT {"duration": 0.224258, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.476s)
FORGEL_TEST_EVENT {"duration": 0.476092, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.210s)
FORGEL_TEST_EVENT {"duration": 0.21021, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205266, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.243s)
FORGEL_TEST_EVENT {"duration": 0.242608, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.136s)
FORGEL_TEST_EVENT {"duration": 0.13606, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.229s)
FORGEL_TEST_EVENT {"duration": 0.22868, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.238s)
FORGEL_TEST_EVENT {"duration": 0.238061, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.233s)
FORGEL_TEST_EVENT {"duration": 0.232968, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.287s)
FORGEL_TEST_EVENT {"duration": 0.286709, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.138s)
FORGEL_TEST_EVENT {"duration": 0.138181, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.095s)
FORGEL_TEST_EVENT {"duration": 1.094584, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review (0.129s)
FORGEL_TEST_EVENT {"duration": 0.128836, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.207s)
FORGEL_TEST_EVENT {"duration": 0.206522, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.249s)
FORGEL_TEST_EVENT {"duration": 0.24911, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted (0.399s)
FORGEL_TEST_EVENT {"duration": 0.399112, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.222s)
FORGEL_TEST_EVENT {"duration": 1.222215, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.542s)
FORGEL_TEST_EVENT {"duration": 0.542004, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.402s)
FORGEL_TEST_EVENT {"duration": 0.402215, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record (0.364s)
FORGEL_TEST_EVENT {"duration": 0.363679, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.437s)
FORGEL_TEST_EVENT {"duration": 0.436526, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089809, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task (0.406s)
FORGEL_TEST_EVENT {"duration": 0.405619, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.209s)
FORGEL_TEST_EVENT {"duration": 0.208958, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.234s)
FORGEL_TEST_EVENT {"duration": 0.233533, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.173s)
FORGEL_TEST_EVENT {"duration": 0.173416, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.235s)
FORGEL_TEST_EVENT {"duration": 0.234609, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.232s)
FORGEL_TEST_EVENT {"duration": 0.232425, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.239s)
FORGEL_TEST_EVENT {"duration": 0.239024, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.182s)
FORGEL_TEST_EVENT {"duration": 0.18185, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone (0.114s)
FORGEL_TEST_EVENT {"duration": 0.113955, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.288s)
FORGEL_TEST_EVENT {"duration": 0.288425, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.379s)
FORGEL_TEST_EVENT {"duration": 0.379305, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.154s)
FORGEL_TEST_EVENT {"duration": 0.15403, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.165s)
FORGEL_TEST_EVENT {"duration": 0.164844, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.202s)
FORGEL_TEST_EVENT {"duration": 0.201807, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository (0.669s)
FORGEL_TEST_EVENT {"duration": 0.668902, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing (0.688s)
FORGEL_TEST_EVENT {"duration": 0.688429, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task (0.691s)
FORGEL_TEST_EVENT {"duration": 0.690934, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release (1.126s)
FORGEL_TEST_EVENT {"duration": 1.125983, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate (0.696s)
FORGEL_TEST_EVENT {"duration": 0.695852, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation
passed tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation (0.812s)
FORGEL_TEST_EVENT {"duration": 0.812351, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active (0.693s)
FORGEL_TEST_EVENT {"duration": 0.692883, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied (0.690s)
FORGEL_TEST_EVENT {"duration": 0.690208, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits
passed tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits (1.894s)
FORGEL_TEST_EVENT {"duration": 1.894472, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned (0.703s)
FORGEL_TEST_EVENT {"duration": 0.703337, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned (1.000s)
FORGEL_TEST_EVENT {"duration": 0.999605, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes (1.208s)
FORGEL_TEST_EVENT {"duration": 1.207579, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication (5.813s)
FORGEL_TEST_EVENT {"duration": 5.812864, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped (0.633s)
FORGEL_TEST_EVENT {"duration": 0.632885, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work (0.661s)
FORGEL_TEST_EVENT {"duration": 0.66109, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller (0.655s)
FORGEL_TEST_EVENT {"duration": 0.655308, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff (0.621s)
FORGEL_TEST_EVENT {"duration": 0.62071, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work (0.658s)
FORGEL_TEST_EVENT {"duration": 0.657692, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks
passed tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks (0.832s)
FORGEL_TEST_EVENT {"duration": 0.832332, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task (3.243s)
FORGEL_TEST_EVENT {"duration": 3.243129, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task (0.653s)
FORGEL_TEST_EVENT {"duration": 0.65281, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only (0.713s)
FORGEL_TEST_EVENT {"duration": 0.712596, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available (1.297s)
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly
FORGEL_TEST_EVENT {"duration": 1.296983, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly (0.665s)
FORGEL_TEST_EVENT {"duration": 0.664708, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused (0.668s)
FORGEL_TEST_EVENT {"duration": 0.668088, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision (0.634s)
FORGEL_TEST_EVENT {"duration": 0.63359, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported (0.688s)
FORGEL_TEST_EVENT {"duration": 0.688176, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository
passed tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository (0.631s)
FORGEL_TEST_EVENT {"duration": 0.631188, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned (0.694s)
FORGEL_TEST_EVENT {"duration": 0.693681, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned (0.807s)
FORGEL_TEST_EVENT {"duration": 0.80737, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor (0.691s)
FORGEL_TEST_EVENT {"duration": 0.690794, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned (0.688s)
FORGEL_TEST_EVENT {"duration": 0.688314, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository (1.095s)
FORGEL_TEST_EVENT {"duration": 1.095073, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it (0.629s)
FORGEL_TEST_EVENT {"duration": 0.629211, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited (0.637s)
FORGEL_TEST_EVENT {"duration": 0.636713, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work (0.671s)
FORGEL_TEST_EVENT {"duration": 0.670603, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed (0.617s)
FORGEL_TEST_EVENT {"duration": 0.61737, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves
passed tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves (1.125s)
FORGEL_TEST_EVENT {"duration": 1.12504, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication (0.709s)
FORGEL_TEST_EVENT {"duration": 0.708866, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation (1.000s)
FORGEL_TEST_EVENT {"duration": 1.000386, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest (1.343s)
FORGEL_TEST_EVENT {"duration": 1.343415, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks (0.613s)
FORGEL_TEST_EVENT {"duration": 0.612744, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled (0.694s)
FORGEL_TEST_EVENT {"duration": 0.694248, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason (0.609s)
FORGEL_TEST_EVENT {"duration": 0.609292, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both (1.603s)
FORGEL_TEST_EVENT {"duration": 1.602825, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task (0.763s)
FORGEL_TEST_EVENT {"duration": 0.762535, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task
passed tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task (0.603s)
FORGEL_TEST_EVENT {"duration": 0.602565, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait (0.636s)
FORGEL_TEST_EVENT {"duration": 0.636237, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work
passed tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work (0.616s)
running tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.615554, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding (0.641s)
FORGEL_TEST_EVENT {"duration": 0.641259, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train (0.744s)
FORGEL_TEST_EVENT {"duration": 0.743859, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task (0.600s)
FORGEL_TEST_EVENT {"duration": 0.600264, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release (0.544s)
FORGEL_TEST_EVENT {"duration": 0.543993, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (0.738s)
FORGEL_TEST_EVENT {"duration": 0.737575, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit (0.660s)
FORGEL_TEST_EVENT {"duration": 0.660099, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused
passed tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused (1.246s)
FORGEL_TEST_EVENT {"duration": 1.246041, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit (0.689s)
FORGEL_TEST_EVENT {"duration": 0.689377, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding (0.685s)
FORGEL_TEST_EVENT {"duration": 0.684512, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running (0.647s)
FORGEL_TEST_EVENT {"duration": 0.647313, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round (0.642s)
FORGEL_TEST_EVENT {"duration": 0.642275, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller (0.687s)
FORGEL_TEST_EVENT {"duration": 0.686633, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused (0.630s)
FORGEL_TEST_EVENT {"duration": 0.629802, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused (0.635s)
FORGEL_TEST_EVENT {"duration": 0.634602, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context (0.652s)
FORGEL_TEST_EVENT {"duration": 0.652194, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately (0.755s)
FORGEL_TEST_EVENT {"duration": 0.755367, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected (0.654s)
FORGEL_TEST_EVENT {"duration": 0.653864, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents (0.640s)
FORGEL_TEST_EVENT {"duration": 0.640166, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks (0.554s)
FORGEL_TEST_EVENT {"duration": 0.554127, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller (0.727s)
FORGEL_TEST_EVENT {"duration": 0.727274, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused (0.615s)
FORGEL_TEST_EVENT {"duration": 0.615211, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used (1.160s)
FORGEL_TEST_EVENT {"duration": 1.159733, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried (0.602s)
FORGEL_TEST_EVENT {"duration": 0.601798, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor (0.697s)
FORGEL_TEST_EVENT {"duration": 0.696974, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request (0.777s)
FORGEL_TEST_EVENT {"duration": 0.777391, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap (0.683s)
FORGEL_TEST_EVENT {"duration": 0.682657, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity (0.615s)
FORGEL_TEST_EVENT {"duration": 0.614686, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure (0.694s)
FORGEL_TEST_EVENT {"duration": 0.69376, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog
passed tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog (0.684s)
FORGEL_TEST_EVENT {"duration": 0.684467, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks (0.559s)
FORGEL_TEST_EVENT {"duration": 0.558541, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set (0.681s)
FORGEL_TEST_EVENT {"duration": 0.680644, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event
passed tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event (0.609s)
FORGEL_TEST_EVENT {"duration": 0.609323, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task (18.043s)
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings
FORGEL_TEST_EVENT {"duration": 18.043411, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings (22.264s)
FORGEL_TEST_EVENT {"duration": 22.264225, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees
passed tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees (0.665s)
FORGEL_TEST_EVENT {"duration": 0.665061, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files
passed tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files (1.168s)
FORGEL_TEST_EVENT {"duration": 1.167998, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework (0.725s)
running tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only
FORGEL_TEST_EVENT {"duration": 0.72549, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only (0.734s)
FORGEL_TEST_EVENT {"duration": 0.734174, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set
passed tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set (0.551s)
FORGEL_TEST_EVENT {"duration": 0.551359, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller (0.641s)
FORGEL_TEST_EVENT {"duration": 0.640547, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository (1.776s)
FORGEL_TEST_EVENT {"duration": 1.775747, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains (0.773s)
FORGEL_TEST_EVENT {"duration": 0.773109, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing (1.202s)
FORGEL_TEST_EVENT {"duration": 1.202083, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused (0.640s)
FORGEL_TEST_EVENT {"duration": 0.639745, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing (0.608s)
FORGEL_TEST_EVENT {"duration": 0.607882, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan (0.558s)
FORGEL_TEST_EVENT {"duration": 0.557962, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release (1.507s)
FORGEL_TEST_EVENT {"duration": 1.506553, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code (0.685s)
FORGEL_TEST_EVENT {"duration": 0.684543, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings (1.122s)
FORGEL_TEST_EVENT {"duration": 1.121754, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line (0.625s)
FORGEL_TEST_EVENT {"duration": 0.625347, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck (0.731s)
FORGEL_TEST_EVENT {"duration": 0.730658, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict (1.166s)
FORGEL_TEST_EVENT {"duration": 1.165541, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits (1.241s)
running tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer
FORGEL_TEST_EVENT {"duration": 1.241125, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer (0.700s)
FORGEL_TEST_EVENT {"duration": 0.700003, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings (0.702s)
FORGEL_TEST_EVENT {"duration": 0.701821, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state (0.612s)
FORGEL_TEST_EVENT {"duration": 0.611779, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default (0.560s)
FORGEL_TEST_EVENT {"duration": 0.560478, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement (0.555s)
FORGEL_TEST_EVENT {"duration": 0.554736, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action (0.641s)
FORGEL_TEST_EVENT {"duration": 0.641219, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page (0.655s)
FORGEL_TEST_EVENT {"duration": 0.655001, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap (0.645s)
FORGEL_TEST_EVENT {"duration": 0.64538, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix (0.638s)
FORGEL_TEST_EVENT {"duration": 0.637808, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors (0.652s)
FORGEL_TEST_EVENT {"duration": 0.651687, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged (0.669s)
FORGEL_TEST_EVENT {"duration": 0.669328, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs (0.702s)
FORGEL_TEST_EVENT {"duration": 0.701837, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict (0.698s)
FORGEL_TEST_EVENT {"duration": 0.698073, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release (0.919s)
FORGEL_TEST_EVENT {"duration": 0.919383, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix (0.768s)
FORGEL_TEST_EVENT {"duration": 0.76796, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context (0.692s)
FORGEL_TEST_EVENT {"duration": 0.691924, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement (0.624s)
FORGEL_TEST_EVENT {"duration": 0.624402, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases (0.722s)
FORGEL_TEST_EVENT {"duration": 0.722173, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs (0.628s)
FORGEL_TEST_EVENT {"duration": 0.62784, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions (0.555s)
FORGEL_TEST_EVENT {"duration": 0.555, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings (0.647s)
FORGEL_TEST_EVENT {"duration": 0.646981, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls (0.646s)
FORGEL_TEST_EVENT {"duration": 0.645787, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page (0.675s)
FORGEL_TEST_EVENT {"duration": 0.674927, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text (0.639s)
FORGEL_TEST_EVENT {"duration": 0.639063, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text (0.630s)
FORGEL_TEST_EVENT {"duration": 0.630176, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision (0.647s)
FORGEL_TEST_EVENT {"duration": 0.646745, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict (0.635s)
FORGEL_TEST_EVENT {"duration": 0.635242, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings (0.659s)
FORGEL_TEST_EVENT {"duration": 0.659036, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions (0.635s)
FORGEL_TEST_EVENT {"duration": 0.634948, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls (0.739s)
FORGEL_TEST_EVENT {"duration": 0.739342, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools (0.821s)
FORGEL_TEST_EVENT {"duration": 0.821384, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (3.141s)
FORGEL_TEST_EVENT {"duration": 3.140597, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (0.717s)
FORGEL_TEST_EVENT {"duration": 0.717025, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (0.705s)
FORGEL_TEST_EVENT {"duration": 0.7051, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (0.676s)
FORGEL_TEST_EVENT {"duration": 0.675659, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete (2.616s)
FORGEL_TEST_EVENT {"duration": 2.616474, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error (0.612s)
FORGEL_TEST_EVENT {"duration": 0.612196, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error (0.652s)
FORGEL_TEST_EVENT {"duration": 0.651812, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release (1.193s)
FORGEL_TEST_EVENT {"duration": 1.193206, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it (0.658s)
FORGEL_TEST_EVENT {"duration": 0.657979, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks (0.613s)
FORGEL_TEST_EVENT {"duration": 0.612842, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs (0.609s)
FORGEL_TEST_EVENT {"duration": 0.609296, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit (0.594s)
FORGEL_TEST_EVENT {"duration": 0.59383, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions (0.596s)
FORGEL_TEST_EVENT {"duration": 0.595892, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree (20.351s)
FORGEL_TEST_EVENT {"duration": 20.351487, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state
passed tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state (1.127s)
FORGEL_TEST_EVENT {"duration": 1.127272, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release (0.611s)
FORGEL_TEST_EVENT {"duration": 0.610645, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_version_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_version_rules (0.547s)
FORGEL_TEST_EVENT {"duration": 0.547403, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_finish"}

----------------------------------------------------------------------
Ran 237 tests in 200.055s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 237, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: verdict_gate|audit_verdict|review_verdict|verdict gate @ . — Find the audit and review verdict gate implementation
- list_files — List engine source files
- list_files — List engine modules
- read_file: src/forgel/verdict_gate.py — Read verdict gate implementation
- read_file: src/forgel/release_train.py — Read audit verdict gate implementation in release_train
- search_files: native|tool|complete_with_tools|supports_tools|stage_actions|verdict_gate @ src/forgel/verdict_gate.py — Check whether verdict_gate has native support
- search_files: REVIEW_VERDICT_GATE|review verdict gate|_review_verdict_gate|review_result_errors|verdict_gate @ src/forgel — Find the task review verdict gate
- search_files: REVIEW_VERDICT|AUDIT_VERDICT_GATE_DECLARATION|_gate_normalize_decision|_gate_decision_from_text @ src/forgel — Locate gate declarations and decision helpers
- search_files: verdict|complete_with_tools|native|_gate|DECLARATION|ActionDeclaration|complete\( @ src/forgel/task_review.py — Inspect review verdict handling in task_review
- read_file: src/forgel/task_review.py — Read review verdict gate region
- search_files: _review_errors|_review_correction_message|_audit_validity_errors|_audit_verdict_gate @ src/forgel — Find callers of verdict gate functions
- read_file: src/forgel/task_review.py — Read rest of review verdict loop
- bash: ls -la docs/program/agent/ | grep 20261221232049 — Find task artifacts from previous attempt
- search_files: review_result_errors|audit_result_errors|_audit_verdict_gate|verdict gate @ tests — Find verdict gate tests
- run: ['ls', 'docs/program/agent'] — Filter task artifacts by name via run isn't possible on ls; will use search
- search_files: 20261221232049 @ . — Find artifacts of this task
- run: ['wc', '-l', 'docs/program/agent/20261221232049_move-the-audit-and-review-verdict-gate-o.transcript.jsonl'] — Check prior attempt transcript size
- read_file: tests/test_verdict_gate.py — Read existing verdict gate tests
- read_file: docs/program/agent/20261221232049_move-the-audit-and-review-verdict-gate-o.transcript.jsonl — Inspect prior attempt transcript
- search_files: review_result|REVIEW_VERDICT|review verdict|verdict gate|verdict_gate @ src — Search all source for review verdict gate occurrences
- search_files: review_result_errors|_review_errors|AUDIT_VERDICT_GATE_DECLARATION|_audit_verdict_gate|ActionDeclaration @ src/forgel — List declarations and gate usage
- read_file: src/forgel/release_train.py — Read gate prompts and declarations
- read_file: src/forgel/release_train.py — Read gate decision helpers
- read_file: src/forgel/release_train.py — Read audit gate invocation flow
- read_file: tests/test_release_train.py — Read test client for native tools
- read_file: tests/test_release_train.py — Read audit verdict gate tests
- search_files: verdict gate|native tool @ CHANGELOG.md — Check whether verdict gate native work was previously released
- read_file: docs/program/agent/20261221232049_move-the-planner-gates-onto-native-tool-.md — Check sibling task's scope to see overlap
- read_file: src/forgel/native_tools.py — Read shared native tool foundation
- search_files: class .*Test|def test_.*review|_review_errors|run_task_review @ tests — Find review tests
- search_files: run_decision\(|DecisionRule\(|decision=True @ src/forgel — Find existing native decision role patterns
- search_files: run_task_review|_run_task_review|review_result_errors|review_status @ tests/test_release_train.py — Find review flow tests in release train suite
- search_files: run_task_review @ tests — Find tests exercising task review
- read_file: src/forgel/specs.py — Read release requirements gate native path pattern
- read_file: src/forgel/task_review.py — Read task_review module structure and prompts
- read_file: tests/test_task_review.py — Read task review tests
- search_files: supports_tools|complete_with_tools|native|tool_calls|submit_review|verdict_gate @ tests/test_task_review.py — Check for existing native review tests
- search_files: supports_tools|complete_with_tools|ToolCall|ModelReply @ tests/test_release_train.py — Find tool-capable test client classes used in release tests
- search_files: review verdict gate|audit and review verdict|verdict gate @ docs — Check docs and specs describing the verdict gate
- search_files: def test_.*gate|verdict_gate|VerdictGate @ tests/test_task_review.py — Check for review gate tests
- search_files: Move the audit and review verdict gate @ . — Locate the current spec file path
- run: ['ls', 'docs/program/specs'] — List plan specs to see sibling task scopes
- run: ['ls', 'docs/program'] — List program artifacts for plan context
- search_files: move-the-audit-and-review-verdict-gate|audit and review verdict gate @ docs/program — Find plan references to this task
- run: ['grep', '-rl', 'verdict gate', 'docs/program'] — Find documents referencing the verdict gate
- read_file: docs/program/state.md — Read current program state and task list
- read_file: docs/program/tasks/20261221232049_move-the-audit-and-review-verdict-gate-o.json — Read task record and status
- search_files: audit and review verdict gate @ docs/program/plans/20261221230511_product-agent-planner-requirements-write.md — Read plan entry for this task
- search_files: class ScriptedModelClient|def complete|supports_tools|class ModelReply|class ToolCall @ src/forgel/model.py — Inspect ModelClient and ScriptedModelClient behavior
- read_file: tests/test_task_review.py — Read review test fixtures and scripted responses
- read_file: src/forgel/model.py — Read ScriptedModelClient complete behaviour
- read_file: src/forgel/model.py — Read model client dataclasses and interfaces
- read_file: tests/e2e/run_planner_gates_native_e2e.py — Read audit verdict gate e2e scenario expectations
- search_files: AUDIT_VERDICT_GATE|GATE_AGREE|GATE_RETURN|_audit_verdict_gate @ . — Find imports and references to audit gate constants
- read_file: tests/e2e/run_planner_gates_native_e2e.py — Read e2e imports and helpers for gate
- read_file: src/forgel/release_train.py — Read audit result routing after gate agreement
- read_file: src/forgel/release_train.py — Read audit_release setup and flow before gate
- read_file: src/forgel/release_train.py — Read audit gate rendering
- read_file: src/forgel/release_train.py — Read audit release report rendering of gate history
- search_files: _render_audit_gate|verdict_gate @ src/forgel/release_train.py — Find all gate rendering usages
- read_file: src/forgel/release_train.py — Read publication gate agreement check
- read_file: src/forgel/release_train.py — Read release record template gate section
- search_files: review.*blocking|\["review"\]|get\("review"\)|get\('review'\) @ src/forgel — Find consumers of review blocking and review record
- search_files: result.*review|review.*status|blocking @ src/forgel/tasks.py — Check how task state reads review verdict
- read_file: src/forgel/runtime_model.py — Read available role descriptions in the process model
- search_files: ROLE|role ==|"reviewer"|audit verdict gate @ src/forgel/runtime_model.py — Check whether a review verdict gate role exists in the process model
- read_file: tests/test_runtime_model.py — Read runtime model role tests
- read_file: src/forgel/runtime_model.py — Read pipeline roles list involving verdict gate
- search_files: \["review"\]\s*,|result\["review"\] @ tests — Find tests asserting exact review record structure
- search_files: review.*==|assertEqual\(.*review @ tests — Find exact review record assertions
- read_file: tests/test_release_train.py — Read native review test in release train suite
- read_file: tests/test_activity_stream.py — Inspect activity assertions for review stage
- read_file: src/forgel/release_train.py — Read page request and text decision helpers in release_train
- search_files: def _page_request|def _gate_decision_from_text|def _gate_decision_from_object|CONTEXT_ACTION @ src/forgel/release_train.py — Locate page request and decision text helpers
- read_file: src/forgel/release_train.py — Read page request parser
- read_file: src/forgel/model_output.py — Read model output helpers for JSON/markup parsing
- read_file: tests/e2e/run_control_e2e.py — Inspect GATE_AGREE fixture used by control e2e
- search_files: GATE_AGREE|GATE_RETURN|verdict_gate|_audit_verdict_gate @ tests/test_release_train.py — List gate fixture usages
- search_files: ReviewResult\( @ src/forgel/task_review.py — Find ReviewResult constructions
- read_file: src/forgel/task_review.py — Read finish_reviewed and rerun_review flows
- read_file: pyproject.toml — Check lint and packaging configuration
- read_file: Makefile — Check lint/test targets
- search_files: verdict gate returned no usable|audit verdict gate agreed|returned the audit result @ tests — Check tests asserting gate log text
- search_files: _gate_normalize_decision|_gate_decision_from_text|_gate_decision_from_object|_native_action_call|_context_page_text @ tests — Check tests importing internal gate helpers
- search_files: _gate_normalize_decision|_gate_decision_from_text|_gate_decision_from_object @ src — Find internal helper usages
- search_files: _audit_validity_errors|_audit_acceptance_rows|_audit_evidence @ tests — Check tests calling audit validity helper
- search_files: ## Blocking|## Requirements|review.md|result.report|read_text @ tests/test_task_review.py — Check whether tests assert review report contents
- read_file: src/forgel/task_review.py — Read rerun_review and skipped review flows
- read_file: src/forgel/task_review.py — Read review record return construction
- run: ['ls', 'tests'] — List test directory to follow module conventions
- edit_file: src/forgel/verdict_gate.py — Add imports and shared gate schema/constants
- edit_file: src/forgel/verdict_gate.py — Add shared native verdict gate declaration, normalization, judging loop and finding filtering
- edit_file: src/forgel/verdict_gate.py — Fix helper name typo
- edit_file: src/forgel/verdict_gate.py — Update helper call after rename
- search_files: _native_tool_supported\( @ src/forgel — Find native tool support helper usages
- search_files: AUDIT_VERDICT_GATE_DECLARATION|AUDIT_VERDICT_GATE_PROMPT @ src/forgel/release_train.py — Locate declaration and prompt constants
- edit_file: src/forgel/release_train.py — Extend the audit verdict gate declaration and prompt with finding judgements
- search_files: def _native_tool_supported|def _gate_normalize_decision|def _gate_decision_from_object|def _gate_decision_from_text|def _native_action_call|def _context_page_text|def _audit_acceptance_rows|def _audit_validity_errors|def _audit_verdict_gate|def _audit_verdict_gate_message @ src/forgel/release_train.py — Locate gate helper definitions after edit shifts
- search_files: ^def _(native_tool_supported|gate_normalize_decision|gate_decision_from_object|gate_decision_from_text|native_action_call|context_page_text|audit_acceptance_rows|audit_validity_errors|audit_verdict_gate|audit_verdict_gate_message) @ src/forgel/release_train.py — Locate gate helper definitions after edit shifts
- read_file: src/forgel/release_train.py — Read old gate helper block for replacement
- search_files: ParsedAction @ src/forgel/release_train.py — Check if ParsedAction import becomes unused
- edit_file: src/forgel/release_train.py — Remove gate helpers now shared in verdict_gate
- read_file: src/forgel/release_train.py — Read audit evidence and verdict gate functions to rewrite
- edit_file: src/forgel/release_train.py — Route the audit verdict gate through the shared native gate implementation
- search_files: _audit_validity_errors|_audit_verdict_gate\(|blocking_now|blocking = \[|gate_entry =|verdict_gate\"\] =|effective_findings @ src/forgel/release_train.py — Locate audit_release call sites and gate storage
- read_file: src/forgel/release_train.py — Read audit_release gate invocation and routing region
- search_files: audit found no blocking|audit passed @ tests — Check tests asserting audit conclusion logs
- edit_file: src/forgel/release_train.py — Pass structured evidence and record finding judgements in the audit gate
- edit_file: src/forgel/release_train.py — Route only supported findings after gate confirmation
- edit_file: src/forgel/release_train.py — Use only supported findings for the audit conclusion and routing
- read_file: src/forgel/release_train.py — Read publication blocking check
- edit_file: src/forgel/release_train.py — Judge publication against supported findings only
- search_files: def _render_audit_gate @ src/forgel/release_train.py — Locate audit gate renderer
- edit_file: src/forgel/release_train.py — Show gate evidence and retained/rejected findings in the audit report
- search_files: Gate errors named on a re-ask @ src/forgel/release_train.py — Locate release record gate section
- read_file: src/forgel/release_train.py — Read release record gate lines
- read_file: src/forgel/release_train.py — Read release record rendering variables
- edit_file: src/forgel/release_train.py — Prepare retained/rejected finding lines for the release record
- edit_file: src/forgel/release_train.py — Record retained and rejected findings in the release record
- edit_file: src/forgel/task_review.py — Carry the review verdict gate record alongside the review result
- edit_file: src/forgel/task_review.py — Add the review verdict gate declaration, prompt, evidence and judging entry point
- read_file: src/forgel/task_review.py — Read _record_review after edits
- read_file: src/forgel/task_review.py — Read _record_review report and data write
- edit_file: src/forgel/task_review.py — Render the review verdict gate record in the review report
- edit_file: src/forgel/task_review.py — Add the verdict gate section to the review report
- edit_file: src/forgel/task_review.py — Store the gate record and original returned verdict with the review result
- edit_file: src/forgel/task_review.py — Return the gate record from _record_review
- search_files: _review_errors\(|_review_correction_message\(|if finals:|returned=|verdict_gate @ src/forgel/task_review.py — Locate review loop verdict judging section
- read_file: src/forgel/task_review.py — Read the review loop to integrate the review verdict gate
- edit_file: src/forgel/task_review.py — Track the review verdict gate record across the review loop
- edit_file: src/forgel/task_review.py — Judge each returned review verdict through the native verdict gate and route its decision
- edit_file: src/forgel/task_review.py — Apply the supported findings and record the gate decision with the review
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel'] — Compile the modified engine modules
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_verdict_gate', 'tests.test_task_review'] — Run verdict gate and task review unit tests
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text'] — Run existing audit verdict gate unit tests
- search_files: _native_action_call|_gate_normalize_decision|_gate_decision_from_text|_gate_decision_from_object @ src/forgel/release_train.py — Find remaining references to removed helpers
- edit_file: src/forgel/release_train.py — Restore the native action call helper for the other native roles
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text'] — Re-run failed audit gate native tests after restoring helper
- edit_file: src/forgel/task_review.py — Treat a transport failure in the review verdict gate as an infrastructure error
- write_file: tests/verdict_gate_model_stub.py — Add the recorded external dependency stub, separated from product code
- edit_file: tests/test_verdict_gate.py — Add test helpers, fixtures and the recorded model stub adapter
- edit_file: tests/test_verdict_gate.py — Add the verdict gate native, fallback, stage-boundary and filtering tests
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_verdict_gate'] — Run the expanded verdict gate role tests
- read_file: tests/test_task_review.py — Read task review test fixture helper _task
- read_file: tests/test_task_review.py — Read end of task review tests to place new tests
- read_file: tests/test_task_review.py — Read end of task review test file
- edit_file: tests/test_task_review.py — Import model reply types for the native review gate tests
- edit_file: tests/test_task_review.py — Add a tool-capable review gate test client and reply builders
- edit_file: tests/test_task_review.py — Add native review verdict gate integration tests for confirmation, return, filtering, recording and fallback parity
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict', 'tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict', 'tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings', 'tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned', 'tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record'] — Run new review verdict gate integration tests
- read_file: tests/test_release_train.py — Read audit fixtures in release train tests
- read_file: tests/test_release_train.py — Read _audit_with_results helper
- edit_file: tests/test_release_train.py — Add audit verdict gate finding filtering and publication integration tests
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings', 'tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication'] — Run new audit gate filtering integration tests
- edit_file: tests/test_release_train.py — Read the audit report from its recorded artifact reference
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings'] — Re-run audit gate finding routing test
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_release_train'] — Run the release train unit suite after audit gate changes
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_activity_stream', 'tests.test_task_review_own_change', 'tests.test_runtime_model'] — Run adjacent suites affected by review and activity records
- run: ['grep', '-rn', '-i', 'verdict gate', 'docs'] — Check whether user documentation describes the verdict gate
- run: ['grep', '-rn', 'AUDIT_VERDICT_GATE_DECLARATION', 'tests'] — Confirm e2e and unit declarations stay compatible
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_verdict_gate', 'tests.test_task_review'] — Re-run the verdict gate and task review suites after final edits
- run: ['make', 'lint'] — Compile all sources and tests
- run: ['grep', '-n', '-i', 'gate', 'docs/engine-behaviour.md'] — Check whether engine behaviour documentation describes the verdict gate
- run: ['git', 'diff', '--check'] — Check changed files for whitespace errors
- read_file: docs/engine-behaviour.md — Inspect documented verdict gate behaviour for consistency
- edit_file: docs/engine-behaviour.md — Document the verdict gate's native decision path, finding filtering and recorded evidence
- edit_file: docs/engine-behaviour.md — Add the finding filtering and gate record to the documented acceptance points
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_e2e'] — Run end-to-end declaration and driver unit checks
- run: ['git', 'diff', '--check'] — Check all changed files for whitespace errors
