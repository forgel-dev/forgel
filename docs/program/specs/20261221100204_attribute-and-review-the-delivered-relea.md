# Task Spec: Attribute and review the delivered release-audit gate and reviewer flow

## Document Information

| Field | Value |
|-------|-------|
| Feature | Attribute and review the delivered release-audit gate and reviewer flow |
| Project | — |
| Task | `20261221100204_attribute-and-review-the-delivered-relea` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-21T10:04:10+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A release audit verdict or a task review verdict can be accepted even when it contradicts the recorded evidence — a pass while a required check failed, a fail that states nothing, a review that addresses no acceptance criterion, or a result arriving through a different way of carrying out the audit. Publication or task completion then proceeds on an unsupported result, and the auditor or reviewer is never asked again with the concrete errors. Nothing in the release record shows what the audit and the final versioning step actually did.

**Outcome:** Every release audit result, pass or fail, and every task review result is judged before anything is published or marked complete on the same recorded evidence the audit or review was performed on. A result that contradicts that evidence is never accepted: nothing is published on it and the auditor or reviewer is asked again with the concrete errors named. A correct result proceeds by the recorded release policy, including publishing a fail that carries only non-blocking findings and the replacement of internal alpha versions by the final version. The decision is the same however the audit was carried out and however the answer arrived, and the release record reports the audit, the decision and the final versioning step.

## Product Intent

Forgel publishes only audited releases and the audit is a gate the owner relies on. Every audit result, pass or fail, is checked on the same data before anything is published, so a verdict the evidence contradicts cannot become a release while a sound verdict proceeds. The stages keep separate owners: the auditor audits, the verdict gate judges the validity of the returned result against the recorded evidence, and the final versioning step sets the final version.

## User Experience

The owner never sees a release published on a verdict the evidence contradicts. When the auditor or the task reviewer returns an unsupported result, the release or task stops for one re-ask that names the concrete errors — the failed check, the unsupported finding, the uncovered acceptance criterion, the missing evidence — and no owner action is needed. When the result is sound, publication or completion proceeds exactly as the policy states. A reader of the release record can follow what the auditor returned, what the gate decided, the errors named on a re-ask and the internal alpha versions replaced by the final version.

## Roadmap

—

## Goals

- Judge every audit result, pass or fail, on the recorded evidence before anything is published.
- Never let an incorrect audit result reach publication and always ask the auditor again with the concrete errors named.
- Let a correct result proceed by the recorded policy, including the final versioning step.
- Apply the same validity check to the task review flow.
- Give the same decision however the audit is carried out and however the answer arrives.
- Report the audit step, the gate's decision and the final versioning step in the release record.
- Cover the gate, the reviewer flow and the reporting with the repository's own checks and deliver the change in a reviewed task change set.

## Non-Goals

- Re-auditing the product, adding findings of the gate's own, or replacing the auditor
- Changing which audit findings block a release or how a blocking finding is routed
- Introducing a repeat counter or hard limit that interrupts the release for answers that carry no valid verdict
- Changing how release versions are computed, applied or published
- Changing how the audit investigates the change or which scope rules it applies
- Turning the audit into a human approval gate
- Changing planning, release order, the product description or any already completed task of the current release
- Adding any automated check that reads documentation text
- Changing any declared end-to-end scenario or any client behaviour

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-074: after the auditor's verdict, if any required check exited with a failure while the verdict was pass, the runtime calls the auditor again and points out that failure. | User decision log, D-074. |
| — | D-078: the auditor may split a large change set among reviewer subagents, aggregate their findings and re-verify each concrete finding against the full change set; subagent output is evidence, never an accepted verdict. | User decision log, D-078. |
| — | D-104: the release auditor and the task reviewer declare their stage-allowed actions to the model and execute structured calls, keeping a text fallback; no hard limit or repeat counter interrupting the development loop. | User decision log, D-104. |
| — | D-085, D-087, D-094: no hard limits or retry counters that interrupt the development loop may be introduced. | User decision log, D-085, D-087, D-094. |
| — | D-133: an invalid answer without a valid verdict is re-asked until a correct verdict is obtained. | User decision log, D-133. |
| — | D-134: when there is no answer at all, the existing attempt count applies and the runtime stops after five calls without an answer. | User decision log, D-134. |
| — | D-135: the behaviour is identical on the command path and on the model path. | User decision log, D-135. |
| — | D-122: every end-to-end scenario has a deterministic verifiable outcome and state is fully reset between scenarios or related groups. | User decision log, D-122. |

## Functional Requirements

- **FR-1**: Every release audit result, whether it reports a pass or a fail, is judged before any publication step on the same recorded evidence the audit was performed on: the delivered change set, the recorded outcomes of the checks run for that audit, the acceptance evidence of the release's tasks, the recorded scope of the release and the recorded owner decisions.
- **FR-2**: A result is incorrect when its verdict contradicts that evidence: a pass while a required check failed, while the result itself records a blocking finding, or while an acceptance criterion has no evidence; a fail that states no finding or states a finding the evidence does not support; a result whose verdict is missing or contradicts its own content; a result that does not address every acceptance criterion it was asked to judge.
- **FR-3**: An incorrect result is never accepted for publication: nothing is published on its basis, and the auditor is asked again with the concrete errors named — which required check failed, which finding is unsupported or has no action, which acceptance criterion was not covered, which piece of evidence is missing.
- **FR-4**: A correct result proceeds as the recorded release policy states: a pass publishes after the internal alpha versions have been replaced by the final version; a fail carrying a critical or major finding sends that finding back to work and publishes nothing; a fail carrying only non-blocking findings publishes with its findings kept in the audit report.
- **FR-5**: Judging a result never adds findings of its own and never replaces the audit; the judgement is limited to the validity of the returned result against the recorded evidence, and the stages keep their separate owners.
- **FR-6**: An answer that carries no valid verdict is asked again and never ends the release on its own, and no repeat counter or hard limit that interrupts the release is introduced for that case.
- **FR-7**: The task review flow is judged by the same validity check: a review that does not cover every acceptance criterion it was asked to judge, that passes while a criterion failed or lacks evidence, or whose verdict contradicts the recorded outcomes of the checks run for that task, is never accepted — the task does not become complete and the reviewer is asked again with the concrete errors named.
- **FR-8**: A result produced in one pass and a result produced by delegating parts of the change set to helper reviewers are judged by the same rules and give the same decision, and a helper's output is treated as evidence for the auditor and never accepted as the verdict.
- **FR-9**: A result delivered through actions declared to the model and a result delivered as text when the service declares none are judged by the same rules and give the same decision; a decision taken from a recorded command outcome and a verdict taken from a model answer give the same decision on the same evidence.
- **FR-10**: The release record reports the audit step, the gate's decision and the final versioning step: the returned verdict and its findings, the decision taken, the concrete errors named when the auditor was asked again, and the internal alpha versions replaced by the final version.
- **FR-11**: The repository's own checks pass and cover the gate, the reviewer flow and the reporting: each kind of incorrect result is returned with the concrete errors named and never accepted, correct results proceed by the recorded policy, and the reporting of the audit and final versioning steps is covered, with no previously passing check removed, skipped or weakened.
- **FR-12**: The change is confined to the described behaviour, carries the evidence the task reviewer accepts with no blocking finding, and contains no unrelated, temporary, debug or generated material.

## User Stories

- As the release owner I want every audit result, pass or fail, judged on the same evidence before anything is published, so that a verdict the evidence contradicts never becomes a release.
- As the release owner I want an incorrect audit or review result returned to its author with the concrete errors named, so that the next answer corrects exactly what was wrong.
- As the release owner I want a sound audit result — including a fail with only non-blocking findings — to proceed by the recorded policy, so the gate does not stall a legitimate release.
- As a reader of the release record I want to see the auditor's verdict and findings, the gate's decision, the errors named on a re-ask and the versions the final step replaced, so the release can be traced.
- As a maintainer I want the gate, the reviewer flow and the reporting covered by the repository's checks and delivered in a reviewed change set, so the behaviour cannot silently regress.

## Acceptance Criteria

- **AC-1**: An audit result that contradicts the recorded evidence — a pass while a required check failed, a pass while the result records a blocking finding, a pass while an acceptance criterion has no evidence, a fail stating no finding or an unsupported finding, a result with no valid verdict — is rejected: nothing is published on it, and the auditor is asked again with the concrete errors named.
- **AC-2**: A correct audit result proceeds by the recorded policy: a pass publishes only after the internal alpha versions have been replaced by the final version; a fail with a critical or major finding goes back to work without publication; a fail with only non-blocking findings publishes with those findings kept in the audit report.
- **AC-3**: An answer that carries no valid verdict is asked again instead of ending the release, and no repeat counter or hard limit interrupts the release for that case.
- **AC-4**: A task review that does not cover every acceptance criterion, that passes while a criterion failed or lacks evidence, or whose verdict contradicts the recorded check outcomes is never accepted: the task does not become complete and the reviewer is asked again with the concrete errors named.
- **AC-5**: The decision is the same for a result produced in one pass and a result produced through helper reviewers, and for a result delivered through declared actions and one delivered as text when none are declared; a helper's output never stands as the verdict.
- **AC-6**: The release record states the returned verdict and findings, the gate's decision, the concrete errors named on a re-ask, and the internal alpha versions replaced by the final version.
- **AC-7**: The repository's own checks pass with the gate, the reviewer flow and the reporting covered, and no previously passing check is removed, skipped or weakened.
- **AC-8**: The change is confined to the described behaviour, supported by evidence the task reviewer accepts with no blocking finding, and free of unrelated, temporary or debug material.

## Work Packages

### 1. Judge every release audit result before publication
- Every release audit result, whether it reports a pass or a fail, is judged before any publication step on the same recorded evidence the audit was performed on: the delivered change set, the recorded outcomes of the checks run for that audit, the acceptance evidence of the release's tasks, the recorded scope of the release and the recorded owner decisions.
- A result is incorrect when its verdict contradicts that evidence: a pass while a required check failed, while the result itself records a blocking finding, or while an acceptance criterion has no evidence; a fail that states no finding or states a finding the evidence does not support; a result whose verdict is missing or contradicts its own content; a result that does not address every acceptance criterion it was asked to judge.
- An incorrect result is never accepted for publication: nothing is published on its basis, and the auditor is asked again with the concrete errors named — which required check failed, which finding is unsupported or has no action, which acceptance criterion was not covered, which piece of evidence is missing.
- A correct result proceeds as the recorded release policy states: a pass publishes after the internal alpha versions have been replaced by the final version; a fail carrying a critical or major finding sends that finding back to work and publishes nothing; a fail carrying only non-blocking findings publishes with its findings kept in the audit report.
- Judging a result never adds findings of its own and never replaces the audit; the judgement is limited to the validity of the returned result against the recorded evidence, and the stages keep their separate owners.
- An audit result that contradicts the recorded evidence — a pass while a required check failed, a pass while the result records a blocking finding, a pass while an acceptance criterion has no evidence, a fail stating no finding or an unsupported finding, a result with no valid verdict — is rejected: nothing is published on it, and the auditor is asked again with the concrete errors named.
- A correct audit result proceeds by the recorded policy: a pass publishes only after the internal alpha versions have been replaced by the final version; a fail with a critical or major finding goes back to work without publication; a fail with only non-blocking findings publishes with those findings kept in the audit report.

### 2. Answer without a valid verdict
- An answer that carries no valid verdict is asked again and never ends the release on its own, and no repeat counter or hard limit that interrupts the release is introduced for that case.
- An answer that carries no valid verdict is asked again instead of ending the release, and no repeat counter or hard limit interrupts the release for that case.

### 3. Task review judged by the same validity check
- The task review flow is judged by the same validity check: a review that does not cover every acceptance criterion it was asked to judge, that passes while a criterion failed or lacks evidence, or whose verdict contradicts the recorded outcomes of the checks run for that task, is never accepted — the task does not become complete and the reviewer is asked again with the concrete errors named.
- A task review that does not cover every acceptance criterion, that passes while a criterion failed or lacks evidence, or whose verdict contradicts the recorded check outcomes is never accepted: the task does not become complete and the reviewer is asked again with the concrete errors named.

### 4. Same decision however the audit is carried out and delivered
- A result produced in one pass and a result produced by delegating parts of the change set to helper reviewers are judged by the same rules and give the same decision, and a helper's output is treated as evidence for the auditor and never accepted as the verdict.
- A result delivered through actions declared to the model and a result delivered as text when the service declares none are judged by the same rules and give the same decision; a decision taken from a recorded command outcome and a verdict taken from a model answer give the same decision on the same evidence.
- The decision is the same for a result produced in one pass and a result produced through helper reviewers, and for a result delivered through declared actions and one delivered as text when none are declared; a helper's output never stands as the verdict.

### 5. Release record reporting of audit and final versioning
- The release record reports the audit step, the gate's decision and the final versioning step: the returned verdict and its findings, the decision taken, the concrete errors named when the auditor was asked again, and the internal alpha versions replaced by the final version.
- The release record states the returned verdict and findings, the gate's decision, the concrete errors named on a re-ask, and the internal alpha versions replaced by the final version.

### 6. Coverage and reviewed change
- The repository's own checks pass and cover the gate, the reviewer flow and the reporting: each kind of incorrect result is returned with the concrete errors named and never accepted, correct results proceed by the recorded policy, and the reporting of the audit and final versioning steps is covered, with no previously passing check removed, skipped or weakened.
- The change is confined to the described behaviour, carries the evidence the task reviewer accepts with no blocking finding, and contains no unrelated, temporary, debug or generated material.
- The repository's own checks pass with the gate, the reviewer flow and the reporting covered, and no previously passing check is removed, skipped or weakened.
- The change is confined to the described behaviour, supported by evidence the task reviewer accepts with no blocking finding, and free of unrelated, temporary or debug material.

## End-to-end Scope

—

## Scope Boundaries

- Judging every release audit result, pass or fail, on the recorded evidence before any publication step
- Returning an incorrect result to the auditor with the concrete errors named and never publishing on it
- Letting a correct result proceed by the recorded release policy, including the final versioning step
- Judging the task review flow by the same validity check
- Giving the same decision however the audit was carried out and however the answer arrived
- Reporting the audit step, the gate decision, the re-asks and the final versioning step in the release record
- Covering the gate, the reviewer flow and the reporting with the repository's own checks
- Delivering the change inside a reviewed task's change set
- Re-auditing the product, adding findings of the gate's own, or replacing the auditor
- Changing which audit findings block a release or how a blocking finding is routed
- Introducing a repeat counter or hard limit that interrupts the release for answers that carry no valid verdict
- Changing how release versions are computed, applied or published
- Changing how the audit investigates the change or which scope rules it applies
- Turning the audit into a human approval gate
- Changing planning, release order, the product description or any already completed task of the current release
- Adding any automated check that reads documentation text
- Changing any declared end-to-end scenario or any client behaviour

## Risks

- An auditor that keeps returning invalid results yields an unbounded series of re-asks; the owner's decisions forbid a counter for that case, so only a total absence of an answer ends the process and the gate must not turn an invalid verdict into a release failure.
- The gate could drift into a second auditor adding findings of its own; the specification limits it to judging the validity of the returned result.
- A legitimate fail carrying only non-blocking findings could be misread as an incorrect result and trigger a re-ask, contradicting the recorded release policy.
- The new gate overlaps the existing rule that re-asks when a pass accompanies a failed check and the rule that re-asks an answer without a valid verdict; if these places judge the same answer differently, identical answers would get different decisions.
- A helper reviewer's finding could be accepted as the auditor's verdict in a regression introduced while touching the audit flow.
- Because no declared end-to-end scenario covers the gate, the declared proof for this task is the repository's own checks; a regression outside those paths would surface only at the release audit's single run of the full declared end-to-end set.

## Open Questions

- None.

## Assumptions

- A verdict gate and a reviewer verdict check already exist in part; this task completes their behaviour on the same evidence, aligns them with the recorded release policy and covers them with the repository's checks.
- A result carries no valid verdict when the verdict is missing, unreadable, or contradicted by the result's own content; the gate decides this from the returned result and the recorded evidence.
- A fail carrying only non-blocking findings is a correct result and publishes with its findings in the audit report; it is not treated as an incorrect result.
- The gate compares the returned verdict with the recorded check outcomes, the recorded acceptance evidence and the findings the result states; it does not judge the product on its own.
- The auditor's and reviewer's answers reach the runtime through the existing model client, and the repository's checks exercise both the declared-action path and the text-fallback path without a live model service.
- The change touches no declared end-to-end scenario and adds none, so this task is proven by the repository's own checks while the full declared end-to-end set still runs once at the release audit.
- The release audit flow and the task review flow read the same recorded check outcomes and acceptance evidence, so one shared judgement serves both.

## Related Documents

- PLAN.md
- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — initial specification for the task that attributes and reviews the delivered release-audit gate and reviewer flow.
- 1.1.0 — split the criteria into cohesive work packages of at most four acceptance criteria, removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions, and dropped the documentation-check criterion.
- 1.2.0 — gave every work package its title.
