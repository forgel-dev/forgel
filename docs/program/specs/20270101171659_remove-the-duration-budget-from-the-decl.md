# Task Spec: Remove the duration budget from the declared end-to-end runs, the gate rules and the documentation

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the duration budget from the declared end-to-end runs, the gate rules and the documentation |
| Project | — |
| Task | `20270101171659_remove-the-duration-budget-from-the-decl` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T17:17:01+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Declared end-to-end runs and the release gate judge elapsed time: the real-terminal client end-to-end run carries a hard duration budget and a limit on the share of the run that its state reset may take, with a check that fails the run when either is exceeded; the other declared end-to-end runs carry a duration-based reset-share failure check; and the written gate description presents the run and its reset as bounded by a duration budget. A run therefore fails on how long it or its reset took instead of on real behaviour, while the owner has forbidden any duration or time budget anywhere: duration protection is already provided by the runtime's liveness supervision, and an added duration limit is redundant and harmful.

**Outcome:** No declared end-to-end run, no state reset and no release audit fails or holds work because a run or its reset exceeded a duration or share limit; the hard duration budget, the reset-share limit and the checks that failed runs on them are gone from every declared end-to-end run; the duration-budget wording is gone from the written gate description; the rule that no duration or time budget may be introduced anywhere is carried in the end-to-end rules block every role receives and in the written gate documentation, and the process's own automated checks of the delivered rules confirm that delivery; every declared scenario, every other check and the qualitative expectation that a state reset's cost stays proportionate to its goal remain intact.

## Product Intent

The product judges work on behaviour and real defects, never on elapsed time: work keeps moving while real defects are fixed instead of failing a run or a release for taking long, and every role that plans, specifies, implements, verifies, reviews or audits work knows that no duration or time budget may be introduced anywhere. Protection against a genuinely stuck run already exists, so a second duration limit adds nothing and only produces false failures.

## User Experience

A release whose real-terminal end-to-end run is long, or whose per-scenario state reset takes a noticeable part of the run, is not failed for taking long; the run reports its scenarios and their behavioural outcomes and the work carries on while real defects are worked off. Reading the written gate description, the owner sees no promise of a duration budget or of a reset-share limit, and instead sees the rule that no duration or time limit may be imposed, together with the qualitative expectation that a state reset stays proportionate to the goal it serves. The roles that plan, write requirements, implement, verify, review and audit receive the same rule, so they stop proposing or accepting duration limits in requirements, acceptance criteria, specifications, checks, gates or code.

## Roadmap

—

## Goals

- No declared end-to-end run fails, and no release audit holds work, because a run or its state reset exceeded a duration or share limit.
- The written gate description no longer names a duration budget or a reset-share limit, while the qualitative proportionality expectation remains.
- Every role that plans, writes requirements, implements, verifies, reviews, audits or controls work receives the rule that no duration or time budget may be introduced anywhere, confirmed by the process's own checks of the delivered rules.
- Every declared scenario, every delivered behaviour and every other check stays intact.

## Non-Goals

- Changing, redefining, removing or weakening any declared end-to-end scenario or any other check inside the declared runs
- Changing the runtime's liveness supervision or adding any other duration protection
- Introducing a new gate, rule or automated check beyond stating the prohibition
- Recording the owner's prohibition as its own product decision entry (delivered by a separate task; here it is carried as the owner's replan request)
- Changing the Forgel Code client or any delivered client behaviour
- Adding, requiring or accepting any automated check that reads a written documentation or rules text
- Changing spend, cost, token or complexity budgets, which are unrelated to run duration

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Every declared end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal it serves — qualitative, without a numeric threshold. | D-122 and D-142 (recorded user decision log) |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-023, D-123 and D-143 (recorded user decision log) |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085, D-087, D-100, D-102 and D-104 (recorded user decision log) |
| — | The owner's current replan request forbids introducing any duration or time budget or limit anywhere — in requirements, acceptance criteria, specifications, tests, gates or code — and asks that the hard duration budget, the reset-share limit and the checks that failed the declared runs on them be deleted together with the duration-budget wording in the gate documentation, while every scenario and every delivered behaviour stays. Cited here as the owner's replan request; its own decision entry is delivered by a separate task. | Owner replan request, items 2 and 3 (recorded paraphrase of the current message) |
| — | Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | D-019, D-020, D-051 and D-071 (recorded user decision log) |

## Functional Requirements

- **FR-1**: The declared real-terminal client end-to-end run imposes no hard duration budget and no limit on the share of the run that its state reset may take, and no check inside it fails or reports a failure because the run or its state reset took too long or took too large a share of the run.
- **FR-2**: No other declared end-to-end run fails, or reports a failure of a scenario or of the run, because the time a state reset took exceeded a share of the scenario time or of the run time.
- **FR-3**: Every declared scenario and every other check of the declared end-to-end runs stays in place unchanged — including the outcome equality of a run repeated in another order, the per-scenario progress reporting and the check that no started process remains afterwards — and any timing of a reset is shown as information only, never as a pass or failure condition.
- **FR-4**: Nothing in the process requires an end-to-end run or a state reset to fit a duration budget: no rule of a gate and no rule of the release audit fails work, a run or a release because a duration or share limit was exceeded.
- **FR-5**: The end-to-end rules block delivered to every role that plans, writes requirements, implements, verifies, reviews, audits or controls the work states that no duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, checks, gates or code — because duration protection is already provided by the runtime's existing liveness supervision and any new duration limit is redundant and harmful.
- **FR-6**: That same rules block keeps the qualitative expectation that a state reset's cost stays proportionate to the goal it serves, expressed without a numeric threshold, and keeps every end-to-end rule it already carries unchanged.
- **FR-7**: The written end-to-end rules for people and the written gate description state the prohibition on duration and time budgets and no longer describe a duration budget, a reset-share limit, or a gate outcome that depends on how long a run or its state reset took.
- **FR-8**: The process's own checks of the delivered rules confirm that the prohibition is present in the block every role receives, that the proportionality expectation and all previously carried end-to-end rules are still present there, and that the block reaches every role unchanged.

## User Stories

- As an owner, I want a declared end-to-end run to fail only on real behaviour, so that a long run or a slow state reset never blocks the work while real defects are still being fixed.
- As a planner or requirements writer, I want the rules I receive to forbid duration and time budgets outright, so that I never write one into a requirement, an acceptance criterion or a check.
- As a reviewer or auditor, I want the delivered rules and the written gate description to carry the prohibition while keeping the qualitative proportionality expectation, so that I reject a duration budget instead of measuring one.
- As a reader of the written gate description, I want to see no promise of a duration budget or of a reset-share limit, so that I know the gate judges behaviour only.

## Acceptance Criteria

- **AC-1**: Review of the declared end-to-end runs confirms that the hard duration budget and the reset-share limit are gone from the real-terminal client run, that the duration-based reset-share failure check is gone from the other declared runs, and that no remaining check or reported outcome in them depends on how long a run or a state reset took.
- **AC-2**: The repository's unit suite stays green, and no automated check, gate rule or release-audit rule anywhere fails work, a declared run or a release for exceeding a duration budget or a reset share.
- **AC-3**: The declared end-to-end runs exercising the terminal client, the daemon interface and the release session still exercise their declared scenarios, report their behavioural outcomes, report no judgement or failure about duration or reset share, and keep every previously existing scenario and every other check with nothing deleted or weakened.
- **AC-4**: Reset timing, where it appears in a run's output at all, appears only as an observation whose value never decides a pass or a failure of a scenario, of a run or of the release.
- **AC-5**: Review of the process's own checks of the delivered end-to-end rules and of the block they cover shows the prohibition reaching every role, with the proportionality expectation and all previously carried end-to-end rules intact.
- **AC-6**: Review of the written end-to-end rules and of the written gate description shows the prohibition stated, shows no duration budget or reset-share limit described anywhere in them, and shows the qualitative proportionality expectation still present.
- **AC-7**: No automated check reads a written rules or documentation text; that wording is accepted by review of its text only.

## Work Packages

### 1. Duration and share judgements removed from the declared end-to-end runs
- The declared real-terminal client end-to-end run imposes no hard duration budget and no limit on the share of the run that its state reset may take, and no check inside it fails or reports a failure because the run or its state reset took too long or took too large a share of the run.
- No other declared end-to-end run fails, or reports a failure of a scenario or of the run, because the time a state reset took exceeded a share of the scenario time or of the run time.
- Every declared scenario and every other check of the declared end-to-end runs stays in place unchanged — including the outcome equality of a run repeated in another order, the per-scenario progress reporting and the check that no started process remains afterwards — and any timing of a reset is shown as information only, never as a pass or failure condition.
- Review of the declared end-to-end runs confirms that the hard duration budget and the reset-share limit are gone from the real-terminal client run, that the duration-based reset-share failure check is gone from the other declared runs, and that no remaining check or reported outcome in them depends on how long a run or a state reset took.
- The declared end-to-end runs exercising the terminal client, the daemon interface and the release session still exercise their declared scenarios, report their behavioural outcomes, report no judgement or failure about duration or reset share, and keep every previously existing scenario and every other check with nothing deleted or weakened.
- Reset timing, where it appears in a run's output at all, appears only as an observation whose value never decides a pass or a failure of a scenario, of a run or of the release.

### 2. No process rule fails work for a duration budget
- Nothing in the process requires an end-to-end run or a state reset to fit a duration budget: no rule of a gate and no rule of the release audit fails work, a run or a release because a duration or share limit was exceeded.
- The repository's unit suite stays green, and no automated check, gate rule or release-audit rule anywhere fails work, a declared run or a release for exceeding a duration budget or a reset share.

### 3. The prohibition delivered to every role and stated in the written gate rules
- The end-to-end rules block delivered to every role that plans, writes requirements, implements, verifies, reviews, audits or controls the work states that no duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, checks, gates or code — because duration protection is already provided by the runtime's existing liveness supervision and any new duration limit is redundant and harmful.
- That same rules block keeps the qualitative expectation that a state reset's cost stays proportionate to the goal it serves, expressed without a numeric threshold, and keeps every end-to-end rule it already carries unchanged.
- The written end-to-end rules for people and the written gate description state the prohibition on duration and time budgets and no longer describe a duration budget, a reset-share limit, or a gate outcome that depends on how long a run or its state reset took.
- The process's own checks of the delivered rules confirm that the prohibition is present in the block every role receives, that the proportionality expectation and all previously carried end-to-end rules are still present there, and that the block reaches every role unchanged.
- Review of the process's own checks of the delivered end-to-end rules and of the block they cover shows the prohibition reaching every role, with the proportionality expectation and all previously carried end-to-end rules intact.
- Review of the written end-to-end rules and of the written gate description shows the prohibition stated, shows no duration budget or reset-share limit described anywhere in them, and shows the qualitative proportionality expectation still present.
- No automated check reads a written rules or documentation text; that wording is accepted by review of its text only.

## End-to-end Scope

—

## Scope Boundaries

- Removing the hard duration budget and the reset-share limit together with the check that failed the declared real-terminal client end-to-end run on them
- Removing the duration-based reset-share failure check from the other declared end-to-end runs
- Removing duration-budget wording from the written gate description
- Stating the prohibition on introducing any duration or time budget anywhere in the end-to-end rules block every role receives and in the written gate documentation, with the process's own automated checks confirming that delivery
- Preserving every declared scenario, every other check inside the declared runs, and the qualitative expectation that a state reset's cost stays proportionate to its goal
- Changing, redefining, removing or weakening any declared end-to-end scenario or any other check inside the declared runs
- Changing the runtime's liveness supervision or adding any other duration protection
- Introducing a new gate, rule or automated check beyond stating the prohibition
- Recording the owner's prohibition as its own product decision entry (delivered by a separate task; here it is carried as the owner's replan request)
- Changing the Forgel Code client or any delivered client behaviour
- Adding, requiring or accepting any automated check that reads a written documentation or rules text
- Changing spend, cost, token or complexity budgets, which are unrelated to run duration

## Risks

- The real-terminal client run may still fail on real behavioural defects owned by sibling tasks of the same release; after this change such a failure is a real finding instead of a duration judgement, yet this task's own verification run can turn red because of work outside its scope.
- A separate task records the owner's prohibition as its own product decision and delivers a decision block to the same roles; both changes touch the same delivered rules, so their wording must stay consistent and neither may narrow the other.
- Dropping the duration judgement could take neighbouring checks with it — repeated-order outcome, per-scenario progress reporting and leftover-process cleanup; each of them must be reviewed as still present.
- The proportionality expectation could be restated with a number, turning a qualitative expectation back into a duration budget.
- A later change could reintroduce a duration-based failure elsewhere in the process; the prohibition in the delivered rules, confirmed by the process's own checks of those rules, is what guards against it.
- Existing checks that referred to the removed limit must be brought into line without deleting unrelated assertions.

## Open Questions

- None.

## Assumptions

- Timing a state reset may stay measured and reported inside the declared runs as an informational observation; only its use as a pass or failure condition is removed, because the owner forbade duration budgets rather than timing observations.
- Duration protection remains solely with the runtime's existing liveness supervision, which this change does not touch.
- The written gate description meant here is the written description of the declared end-to-end gates together with the project's written end-to-end rules for people; spend, cost, token and complexity budgets are unrelated and stay untouched.
- The removed judgements in the daemon-interface run and the release-session run are aggregate run-level judgements over the scenarios a run selected, so those two runs are declared as whole units rather than narrowed to named scenarios.
- Numeric limits that merely bound a long wait or an unrelated manual harness are not duration budgets of a declared run and are left alone.

## Related Documents

- docs/program/decisions.md
- FORGEL.md
- AGENTS.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification for the task that removes the duration budget and the reset-share check from the declared end-to-end runs, the gate rules and the documentation.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages, removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions, and stated the documentation rule as review-only.
- 1.2.0 — each work package carries its title, with every requirement and acceptance index appearing exactly once.
