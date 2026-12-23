# Task Spec: Prove in a declared real end-to-end scenario that long command output reaches the reading roles

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove in a declared real end-to-end scenario that long command output reaches the reading roles |
| Project | — |
| Task | `20261223163325_prove-in-a-declared-real-end-to-end-scen` |
| Plan | `20261223162001_user-messages-handled-inside-the-daemon-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T16:33:25+00:00 |
| Source | Plan `20261223162001_user-messages-handled-inside-the-daemon-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Long command output is cut at a fixed character limit, so only the leading characters survive, the tail carrying the failure summary is lost, and neither the quality-check role nor the release audit can see why a run failed. The behaviour itself is corrected by the other tasks of this release; what is missing is a proof, inside a declared real end-to-end run, that the tail of a long command output actually arrives at the roles that read it, and that a regression cutting output again turns that run red.

**Outcome:** The declared end-to-end set contains a scenario that drives a real run through a task whose command fails with output far longer than any former character limit, and observes the failure summary at the tail of that output reaching both the quality-check role and the release audit role, in full or through the pages each role can request. The scenario is deterministic, starts from fully reset state so run order cannot change its result, can be selected on its own, leaves the existing declared set and its outcomes intact, and fails instead of passing or skipping when the tail does not arrive. The place that describes the declared end-to-end set names the new scenario and what it proves.

## Product Intent

Command output reaches every role that reads it completely, so the failure summary at the tail of a long run is never lost; the release proves this in a real run, not only in unit-level checks, and guards it against regression in the project's declared end-to-end set.

## User Experience

A reviewer looking at the declared end-to-end set sees one more scenario whose reported observations state, for the quality-check role and for the release audit role, the failure summary each of them actually received from the tail of a long failing command. Running that scenario alone proves the delivery on the current engine. If a later change cuts command output again, the scenario is reported as failed with the missing tail named, never as passed or skipped.

## Roadmap

—

## Goals

- Prove in a declared real end-to-end run that the tail of a long failing command output reaches the quality-check role and the release audit role.
- Make the proof deterministic, order-independent and selectable on its own.
- Guard against regression: cutting command output again makes the declared scenario fail.
- Keep the existing declared end-to-end set and its recorded outcomes intact.
- Describe the new scenario and what it proves where the declared end-to-end set is described.

## Non-Goals

- Removing character-based limits from command execution, from the roles that read command output and from failure-context building, and rewriting the checks that assert those limits; those are delivered by other tasks of this release.
- Correcting project documentation beyond describing the new end-to-end scenario and what it proves; the wider documentation correction — including the statement that cutting command output is not normal behaviour — is a separate later task of this release.
- Removing, replacing or changing the outcome of any existing declared end-to-end command or scenario.
- Any change on the client side of the project.
- Changing release audit rules, review rules, verdict gates or the planning process.
- Introducing a new character limit, cap or bounded excerpt anywhere in order to make the scenario pass.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current release is replanned with all existing requirements and tasks unchanged; only the requirement to remove hard character-based truncation of command output is added. | D-154, owner message replanning the current release |
| — | Hard character-based truncation of command output is removed: full output reaches every role that reads it (quality check, release auditor, coding agent, failure-context builders, reviewer) in full or paged with the tail reachable; a failed command's full output is preserved as an artifact; checks verify the tail reaches audit, quality check and failure context and do not lock in truncation; documentation does not describe truncation as normal behaviour. | D-155, same owner message |
| — | Every end-to-end scenario has a deterministic, verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal; a scenario that cannot be verified reliably is changed or removed with recorded justification. | D-122 / D-142, owner message introducing the binding end-to-end rules |
| — | Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | D-143 / D-023, owner messages |
| — | Verification is a real end-to-end run of the real product path; user behaviour is never replaced by a stand-in, fake screen, recorded transcript or simulated input, and stand-ins are allowed only for genuinely external calls. | D-019 / D-020 / D-071, owner messages and binding end-to-end rules |
| — | The engine may be changed where that is required to reach the agreed behaviour. | D-141 / D-121, earlier owner messages |

## Functional Requirements

- **FR-1**: The declared end-to-end set includes a scenario that drives the real product through one task in which a command run for that task fails with a non-zero exit status and produces output far longer than any character limit previously applied to command output, ending with a distinctive failure summary at its tail.
- **FR-2**: In that scenario the quality-check role and the release audit role each receive the failed command's output so that the distinctive tail failure summary is available to each of them, either delivered in full or reachable through the pages each role can request, and the scenario records what each of them actually received.
- **FR-3**: The scenario is red whenever the tail failure summary does not reach either of those two roles, and it is never reported as passed or skipped in that case.
- **FR-4**: The scenario exercises the product's own command execution, task quality checking and release audit behaviour; only the genuinely external model service is answered deterministically, and no stage under test is replaced by a stand-in, a faked result, a recorded transcript or simulated input.
- **FR-5**: The scenario has a deterministic outcome that can be verified reliably; where any part of its outcome cannot be verified reliably, its criterion is changed to one that can be, and where that is not possible the scenario is removed from the declared end-to-end set with the reason recorded instead of being dropped silently.
- **FR-6**: The scenario starts from fully reset state, so neither state left by another scenario nor the order in which the declared scenarios run can change its outcome, at a reset cost proportionate to what it proves.
- **FR-7**: The scenario is declared in the declared end-to-end set and can be selected on its own by its name, while a name the set does not declare is refused with a clear statement instead of being silently skipped.
- **FR-8**: Every previously declared end-to-end scenario keeps its declared presence and its outcome, no existing check or unit-level check is removed or weakened, and no check asserts that command output is cut.
- **FR-9**: Where the declared end-to-end set is described, the new scenario is described together with what it proves about the tail of a long failing command output reaching the quality-check and release audit roles.

## User Stories

- As the owner I want a declared real-run scenario proving that the tail of a long failing command output reaches the quality check and the release audit, so that a regression cutting command output is caught before a release is published.
- As a reviewer I want the scenario to state what each role actually received, so that the proof is evidence rather than an assumption.

## Acceptance Criteria

- **AC-1**: Running the new scenario against the current product finishes successfully, and its reported observations state the distinctive tail failure summary as received by the quality-check role and as received by the release audit role.
- **AC-2**: Review confirms that the scenario records what each role actually received, that the recorded tail text is exact and distinguishable from cut output, and that a missing tail makes the scenario fail rather than pass or be skipped.
- **AC-3**: Review confirms that the product's own command execution, task quality checking and release audit run inside the scenario, with only the external model service answered deterministically and no stage replaced by a stand-in, a transcript or simulated input.
- **AC-4**: Running the scenario on its own passes, and running the declared set with the scenarios in a different order produces the same result for this scenario.
- **AC-5**: A run that asks for a scenario name the declared set does not contain fails with a clear refusal naming the unknown scenario.
- **AC-6**: Review confirms that the scenario depends on no state produced by another scenario and that the cost of its reset is proportionate to what it proves.
- **AC-7**: Every previously declared end-to-end scenario is still declared and keeps its recorded outcome, and the project's unit-level checks pass with no check removed or weakened.
- **AC-8**: Review of the end-to-end description confirms that the new scenario and what it proves are described where the declared end-to-end set is described; no other documentation statement is judged by this criterion, because the wider documentation correction belongs to a separate later task of this release.

## Work Packages

### 1. The tail of a long failing command output reaches both reading roles in a real run
- The declared end-to-end set includes a scenario that drives the real product through one task in which a command run for that task fails with a non-zero exit status and produces output far longer than any character limit previously applied to command output, ending with a distinctive failure summary at its tail.
- In that scenario the quality-check role and the release audit role each receive the failed command's output so that the distinctive tail failure summary is available to each of them, either delivered in full or reachable through the pages each role can request, and the scenario records what each of them actually received.
- The scenario is red whenever the tail failure summary does not reach either of those two roles, and it is never reported as passed or skipped in that case.
- The scenario exercises the product's own command execution, task quality checking and release audit behaviour; only the genuinely external model service is answered deterministically, and no stage under test is replaced by a stand-in, a faked result, a recorded transcript or simulated input.
- Running the new scenario against the current product finishes successfully, and its reported observations state the distinctive tail failure summary as received by the quality-check role and as received by the release audit role.
- Review confirms that the scenario records what each role actually received, that the recorded tail text is exact and distinguishable from cut output, and that a missing tail makes the scenario fail rather than pass or be skipped.
- Review confirms that the product's own command execution, task quality checking and release audit run inside the scenario, with only the external model service answered deterministically and no stage replaced by a stand-in, a transcript or simulated input.

### 2. The proof is deterministic, order-independent and selectable on its own
- The scenario has a deterministic outcome that can be verified reliably; where any part of its outcome cannot be verified reliably, its criterion is changed to one that can be, and where that is not possible the scenario is removed from the declared end-to-end set with the reason recorded instead of being dropped silently.
- The scenario starts from fully reset state, so neither state left by another scenario nor the order in which the declared scenarios run can change its outcome, at a reset cost proportionate to what it proves.
- The scenario is declared in the declared end-to-end set and can be selected on its own by its name, while a name the set does not declare is refused with a clear statement instead of being silently skipped.
- Running the scenario on its own passes, and running the declared set with the scenarios in a different order produces the same result for this scenario.
- A run that asks for a scenario name the declared set does not contain fails with a clear refusal naming the unknown scenario.
- Review confirms that the scenario depends on no state produced by another scenario and that the cost of its reset is proportionate to what it proves.

### 3. The declared set stays intact and the end-to-end description names the proof
- Every previously declared end-to-end scenario keeps its declared presence and its outcome, no existing check or unit-level check is removed or weakened, and no check asserts that command output is cut.
- Where the declared end-to-end set is described, the new scenario is described together with what it proves about the tail of a long failing command output reaching the quality-check and release audit roles.
- Every previously declared end-to-end scenario is still declared and keeps its recorded outcome, and the project's unit-level checks pass with no check removed or weakened.
- Review of the end-to-end description confirms that the new scenario and what it proves are described where the declared end-to-end set is described; no other documentation statement is judged by this criterion, because the wider documentation correction belongs to a separate later task of this release.

## End-to-end Scope

—

## Scope Boundaries

- A new declared end-to-end scenario that drives a real run through task quality checking and the release audit with a long failing command output.
- Recording, inside that scenario's observations, what the quality-check role and the release audit role actually received from the tail of that output.
- Making the scenario order-independent through a full reset of its state, and selectable on its own from the declared end-to-end set.
- Adding the scenario to the declared end-to-end set and describing the new scenario and what it proves where that set is described.
- Removing character-based limits from command execution, from the roles that read command output and from failure-context building, and rewriting the checks that assert those limits; those are delivered by other tasks of this release.
- Correcting project documentation beyond describing the new end-to-end scenario and what it proves; the wider documentation correction — including the statement that cutting command output is not normal behaviour — is a separate later task of this release.
- Removing, replacing or changing the outcome of any existing declared end-to-end command or scenario.
- Any change on the client side of the project.
- Changing release audit rules, review rules, verdict gates or the planning process.
- Introducing a new character limit, cap or bounded excerpt anywhere in order to make the scenario pass.

## Risks

- The scenario depends on the truncation removal landing from the earlier tasks of this release; if that work is incomplete the scenario is red, which is the intended signal but blocks acceptance here.
- A scenario that only inspects stored artifacts instead of the input each role actually received would not prove delivery to the roles; acceptance requires the observation in the roles' own received input.
- A tail summary that is not unique or not deterministic could let the scenario pass while output is still cut.
- Making the whole long output part of what a role reads at once can exceed what the model can take in; the proof relies on paged access and a preserved artifact rather than a hidden cap.
- The deterministic stand-in for the external model service must tolerate a role asking for further pages, otherwise the scenario measures the stand-in rather than the product.
- Adding a scenario to an existing declared gate lengthens the full declared run; a heavy reset strategy would grow the run out of proportion and must be replaced.
- Documentation or checks elsewhere in the project may still describe cutting output as expected until the neighbouring tasks of this release land; the release audit runs the full declared set once and treats leftovers as release defects.

## Open Questions

- None.

## Assumptions

- The correction itself — command output and observations no longer cut by character limits, full or paged delivery with the tail reachable, the failed command's full output kept as an artifact, and the roles that read it updated — is delivered by the other tasks of this release; this task adds the declared real-run proof and nothing of that correction, including no documentation correction beyond describing the new scenario.
- The proof joins the existing declared end-to-end gate that already drives a release through its release audit and publication, because that is the declared entry exercising the release audit in a real run; how the scenario is structured inside that gate is left to the developer.
- The external model service is answered by the project's existing deterministic stand-in for offline runs, exactly as the other declared gates do; everything inside the product is real.
- The distinct tail failure summary is an end-of-output line chosen by the scenario and kept unique, so output that was cut cannot be mistaken for complete output.
- When a role reads a long output page by page, the pages it can request are part of the product's own delivery; the scenario follows that path and adds no cap of its own.
- The documentation change of this task is limited to the place that describes the declared end-to-end set and the new scenario; the broader documentation correction belongs to another task of the same release.

## Related Documents

- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification of the declared real end-to-end scenario proving the tail of long command output reaches the quality check and the release audit.
- 1.1.0 — split into three cohesive work packages of at most four acceptance criteria each; implementation details removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — work packages given titles as required by review.
- 1.3.0 — implementation wording removed from the constraints; the declared set is described as scenarios only.
- 1.4.0 — the documentation acceptance and its matching requirement are narrowed to declaring that the new scenario and what it proves are described where the declared end-to-end set is described; the wider documentation correction, including the statement that cutting command output is not normal behaviour, is left to the separate later documentation task.
