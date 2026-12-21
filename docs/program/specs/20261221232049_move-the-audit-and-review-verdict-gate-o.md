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
