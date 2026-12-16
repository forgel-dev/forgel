# Task Spec: Re-invoke the auditor when a test failed despite a PASS verdict

## Document Information

| Field | Value |
|-------|-------|
| Feature | Re-invoke the auditor when a test failed despite a PASS verdict |
| Project | — |
| Task | `20261216115814_re-invoke-the-auditor-when-a-test-failed` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

During a release audit the auditor can return a passing verdict while the unit or end-to-end test runs recorded for the same audit finished with failures. That passing verdict is then accepted as the audit result, so failing test evidence never reaches the auditor's judgment and a release can proceed on evidence that contradicts the verdict.

**Outcome:** After the auditor returns its verdict the release process compares that verdict with the test outcomes recorded in the same audit. A passing verdict is never accepted while any recorded unit or end-to-end test failed; the auditor is asked again with that failing evidence, and the judgment returned by that repeat becomes the recorded audit result and appears in the audit report.

## Product Intent

A release audit must not conclude on a passing verdict that stands against failing test evidence: the auditor has to judge that evidence, its judgment has to be visible in the audit report, and the development loop must keep running without any new artificial stop rule.

## User Experience

The owner keeps running Forgel as before. A release whose audit ended with a passing verdict on top of a failing unit or end-to-end test is audited again instead of being accepted, so the defect is reported by the auditor and addressed before publication. A clean audit is unchanged: the auditor is asked once and the audit completes without added delay. The owner sees the failing evidence and the repeated judgment in the audit report.

## Roadmap

—

## Goals

- A passing release-audit verdict never stands while any unit or end-to-end test recorded for that audit failed.
- The release auditor is asked again with the failing evidence, and its judgment becomes the recorded audit result.
- The failing evidence, the repeated audit and its outcome are visible in the audit report.
- A clean audit costs the same single auditor call and delay as before, and a failing verdict is unaffected.
- No new limit or counter interrupts the development loop, while the existing loop invariants and audit rules remain in force.

## Non-Goals

- Changing the auditor's instructions, the audit result format or how findings are graded
- Adding a hard limit, retry counter or backoff that would end the repeated audit or interrupt the development loop
- Changing how unit or end-to-end tests are executed, declared, collected or chosen
- Changing the verdict handling of any role other than the release auditor
- Changing pipeline stages, stage ownership or release policy

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-074: After the auditor gives its verdict, if any unit or end-to-end test exited with a non-zero code while the verdict was PASS, the auditor must be called again and that failure pointed out. | docs/program/decisions.md — owner's message 'Новые замечания в работу', item 2 |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | docs/program/decisions.md — owner's message 'Новая задача: поддержка native tools для всех агентов по аналогии с кодером' |
| — | D-072: All items of the owner's message, including the audit repeat, are new work. | docs/program/decisions.md — owner's message 'Новые замечания в работу' |
| — | D-113: An unreleased release is always driven to completion; existing loop invariants are not replaced by new stop rules. | FORGEL.md and docs/program/decisions.md |
| — | D-125: Unit test runs belong to each repository's own gate and the release audit runs that suite once; those recorded outcomes are the record inspected against the verdict. | FORGEL.md and docs/program/decisions.md |

## Functional Requirements

- **FR-1**: A passing release-audit verdict is accepted only when every unit and end-to-end test outcome recorded in that audit is a success; a single recorded failing test outcome prevents the passing verdict from standing.
- **FR-2**: The verdict and the recorded test outcomes are judged together, and a failure of either kind counts: a failing unit test and a failing end-to-end test are equivalent evidence against a passing verdict.
- **FR-3**: When a passing verdict stands against a recorded failing test outcome, the release auditor is asked again, and the evidence supplied to it names the failing test run and carries its recorded output together with the audit context that audit already receives.
- **FR-4**: The judgment returned by the repeated auditor call becomes the recorded audit result for that audit, with its findings and their severity handled as the release policy already handles the auditor's verdict.
- **FR-5**: The repeat is decided by the contradiction itself: a further passing verdict that is again contradicted by failing evidence is followed by another auditor call, and no new limit, retry counter or backoff ends the audit early; only the stopping causes already in force apply.
- **FR-6**: The audit report records the failing test evidence, that the auditor was asked again because of it, and the outcome of that repeated audit.
- **FR-7**: A release never proceeds on a passing verdict that stands against a recorded failing test outcome unless the auditor has judged that failing evidence.
- **FR-8**: Existing audit behaviour stays in force: a passing verdict whose recorded test outcomes are all successful is accepted after a single auditor call with no added delay, a failing verdict is unaffected whether recorded tests passed or failed and causes no extra auditor call, and the auditor's instructions, the audit result format, the finding severity policy and the publication policy are unchanged.
- **FR-9**: The auditor's instructions receive no concrete failure case, incident, named service, credential or environment for this behaviour; the rule lives where the audit outcome is handled.

## User Stories

- As the owner, I want the release auditor to judge failing unit and end-to-end tests before its passing verdict counts, so that a release is not accepted on a defect I would meet later.
- As the owner, I want the failing evidence and the repeated judgment in the audit report, so that I can see why a release was held back.
- As the owner, I want a clean audit to stay as fast as before, so that the extra auditor call happens only when there is real evidence to judge.

## Acceptance Criteria

- **AC-1**: A passing verdict whose recorded unit and end-to-end test outcomes are all successful is accepted as the audit result after one auditor call.
- **AC-2**: A passing verdict while any recorded unit or end-to-end test outcome failed is not accepted as the audit result.
- **AC-3**: A contradiction is detected when one of several recorded test runs failed and the remaining ones succeeded.
- **AC-4**: A failing verdict alongside failing recorded test outcomes leaves the audit result unchanged and causes no additional auditor call.
- **AC-5**: On a detected contradiction the release auditor is asked again, and the evidence it receives names the failing test run and carries its recorded output.
- **AC-6**: The outcome of the repeated auditor call becomes the recorded audit result for that audit.
- **AC-7**: A repeated call that again returns a passing verdict contradicted by the same failing evidence is followed by another auditor call, following the stopping causes already in force and with no new limit or counter ending the audit early.
- **AC-8**: The audit report records the failing test evidence, the repeated auditor call and its outcome.
- **AC-9**: The auditor's instructions, the audit result format, the finding severity policy and the publication policy are unchanged, and the auditor's instructions contain no concrete failure case, incident, named service or environment.
- **AC-10**: A release does not proceed on a passing verdict that stands against a recorded failing test outcome unless the auditor has judged that evidence.
- **AC-11**: A consistent passing verdict adds no auditor call and no delay to the release audit.
- **AC-12**: The release audit work already delivered continues to behave as before on the paths this change does not touch.

## Work Packages

### 1. Recognising a passing verdict that contradicts recorded failing tests
- A passing release-audit verdict is accepted only when every unit and end-to-end test outcome recorded in that audit is a success; a single recorded failing test outcome prevents the passing verdict from standing.
- The verdict and the recorded test outcomes are judged together, and a failure of either kind counts: a failing unit test and a failing end-to-end test are equivalent evidence against a passing verdict.
- A passing verdict whose recorded unit and end-to-end test outcomes are all successful is accepted as the audit result after one auditor call.
- A passing verdict while any recorded unit or end-to-end test outcome failed is not accepted as the audit result.
- A contradiction is detected when one of several recorded test runs failed and the remaining ones succeeded.

### 2. Asking the auditor again with the failing evidence
- When a passing verdict stands against a recorded failing test outcome, the release auditor is asked again, and the evidence supplied to it names the failing test run and carries its recorded output together with the audit context that audit already receives.
- The judgment returned by the repeated auditor call becomes the recorded audit result for that audit, with its findings and their severity handled as the release policy already handles the auditor's verdict.
- The repeat is decided by the contradiction itself: a further passing verdict that is again contradicted by failing evidence is followed by another auditor call, and no new limit, retry counter or backoff ends the audit early; only the stopping causes already in force apply.
- On a detected contradiction the release auditor is asked again, and the evidence it receives names the failing test run and carries its recorded output.
- The outcome of the repeated auditor call becomes the recorded audit result for that audit.
- A repeated call that again returns a passing verdict contradicted by the same failing evidence is followed by another auditor call, following the stopping causes already in force and with no new limit or counter ending the audit early.

### 3. Reporting the repeated audit and holding the release
- The audit report records the failing test evidence, that the auditor was asked again because of it, and the outcome of that repeated audit.
- A release never proceeds on a passing verdict that stands against a recorded failing test outcome unless the auditor has judged that failing evidence.
- The audit report records the failing test evidence, the repeated auditor call and its outcome.
- A release does not proceed on a passing verdict that stands against a recorded failing test outcome unless the auditor has judged that evidence.

### 4. Preserving existing audit behaviour and coverage
- Existing audit behaviour stays in force: a passing verdict whose recorded test outcomes are all successful is accepted after a single auditor call with no added delay, a failing verdict is unaffected whether recorded tests passed or failed and causes no extra auditor call, and the auditor's instructions, the audit result format, the finding severity policy and the publication policy are unchanged.
- The auditor's instructions receive no concrete failure case, incident, named service, credential or environment for this behaviour; the rule lives where the audit outcome is handled.
- A failing verdict alongside failing recorded test outcomes leaves the audit result unchanged and causes no additional auditor call.
- The auditor's instructions, the audit result format, the finding severity policy and the publication policy are unchanged, and the auditor's instructions contain no concrete failure case, incident, named service or environment.
- A consistent passing verdict adds no auditor call and no delay to the release audit.
- The release audit work already delivered continues to behave as before on the paths this change does not touch.

## End-to-end Scope

—

## Scope Boundaries

- Comparing the release auditor's verdict with the test outcomes recorded in the same audit
- Asking the release auditor again when a passing verdict stands against a recorded failing unit or end-to-end test
- Handing that failing test evidence to the repeated audit and taking its judgment as the recorded audit result
- Recording the failing evidence, the repeated audit and its outcome in the audit report
- Preserving the existing audit rules, result format, finding severity policy and publication policy
- Covering the new behaviour beside the existing audit and release work
- Changing the auditor's instructions, the audit result format or how findings are graded
- Adding a hard limit, retry counter or backoff that would end the repeated audit or interrupt the development loop
- Changing how unit or end-to-end tests are executed, declared, collected or chosen
- Changing the verdict handling of any role other than the release auditor
- Changing pipeline stages, stage ownership or release policy

## Risks

- Because no new counter may end the audit, an auditor that repeatedly returns a passing verdict against the same failing test can keep the audit cycling; only the stopping causes already in force will end it.
- If the comparison looked at only one test kind, a failing end-to-end scenario beside a passing verdict would still count as a pass, which is exactly the gap being closed.
- If only a summary of the failure reached the repeated audit, the auditor could again conclude without seeing what failed; the recorded output of the failing run has to arrive in full.
- The release audit runs for every release, so any defect in this path stalls all release work and the unaffected paths must stay untouched.
- Existing audit behaviour may have come to be relied on with a single auditor call per audit; it may have to be revisited to reflect the new path, but relaxing what is already guaranteed is not acceptable.

## Open Questions

- None.

## Assumptions

- The test outcomes already recorded for the audit are the authoritative record of what ran; the contradiction check reads them rather than re-running anything.
- The repeated auditor call uses the same exchange the audit already uses to obtain a verdict; no new external capability is needed.
- The repeated judgment is treated like any other audit verdict under the existing publication policy: a failed audit with nothing blocking publishes with its findings in the audit report, while a blocking finding holds the release back.
- Whether a repeat is needed is decided from the verdict together with the recorded test outcomes, not from the auditor's own retelling of those outcomes.
- A consistent passing verdict keeps the present single-call path, so the change adds no cost to an already clean audit.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md
- docs/prompts.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification for the task 'Re-invoke the auditor when a test failed despite a PASS verdict' (repository main), derived from owner decision D-074 and the recorded request.
- 1.1.0 — grouped the requirements and acceptance criteria into four cohesive work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — each work package now carries an explicit title; acceptance and goals restated as observable outcomes with no automated-check requirement, and every index appears exactly once.
