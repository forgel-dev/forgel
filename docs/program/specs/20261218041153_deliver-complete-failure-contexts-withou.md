# Task Spec: Deliver complete failure contexts without tail truncation

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver complete failure contexts without tail truncation |
| Project | — |
| Task | `20261218041153_deliver-complete-failure-contexts-withou` |
| Plan | `20261218040405_split-oversized-audit-diffs-among-review` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T04:11:53+00:00 |
| Source | Plan `20261218040405_split-oversized-audit-diffs-among-review` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Failure contexts passed to the roles that reason about a failed piece of work are shortened at their end: the QA output, the output of a failed test run and the text of a respec issue each arrive with their tail cut off. A role therefore reasons from a partial picture and can miss the very end of a failure, which is usually where the decisive message sits.

**Outcome:** Every failure context that reaches a role carries the whole QA output, the whole output of the failed test run and the whole respec issue, with nothing removed from their ends and with no length bound shortening them while the failure context is assembled. Long texts arrive with their final characters intact, and a return of the tail shortening is reported by the studio's own verification instead of passing silently. Failure contexts of ordinary size and the roles that receive them behave as before.

## Product Intent

The owner identified tail truncation of failure contexts as a defect that hides the end of a failure. The studio's working roles must reason from the complete failure picture: full text reaches them, and a long-context proof keeps it that way. The deferred follow-up recorded as a binding decision is now handed to work as recorded.

## User Experience

When work fails and the roles that reason about the failure look at it, they see the whole QA output, the whole failed test output and the whole respec issue, including the last lines. A regression that cuts those endings is reported by the studio's verification rather than being read silently as a partial failure.

## Roadmap

—

## Goals

- No part of a QA output, a failed test output or a respec issue is cut off at its end when a failure context is assembled.
- The ending of a long failure text demonstrably arrives at the role that reads it.
- A return of the tail cut is reported by the studio's own verification rather than passing silently.
- Failure contexts of ordinary size, and the roles that receive them, behave as before.

## Non-Goals

- Changing the audit prompt rules or the audit result format
- Changing which roles receive failure contexts or when they receive them
- Changing what a role does with a failure once the complete text is present
- Changing how very large contexts are handled beyond removing the tail cuts on failure texts
- Adding new failure-context surfaces beyond the three named texts
- Changing the interactive client or any declared end-to-end scenario

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Tail truncation of failure contexts — QA output, failed test output and respec issue — must be removed so full text reaches the roles that read it, and long-context proofs must verify that the tail reaches them. | Product decision log D-080 (owner's follow-up list, item 5d) |
| — | The four items under item 5, including the removal of failure-context tail truncation, are deferred follow-ups now handed to work as recorded. | Product decision log D-081 |

## Functional Requirements

- **FR-1**: When a failure context is assembled for a role that reasons about a failure, the QA output it carries arrives complete: no characters are removed from its end.
- **FR-2**: When a failure context is assembled, the output of the failed test run arrives complete: no characters are removed from its end.
- **FR-3**: When a failure context is assembled from a respec issue, the text of that issue arrives complete: no characters are removed from its end.
- **FR-4**: No length bound applied while a failure context is assembled shortens any of the three texts, including when a single failure context carries all three at once.
- **FR-5**: A failure text long enough that its ending lies far beyond any bound that used to cut it still arrives in full to the role that reads it: the last characters of the text are present in what that role receives.
- **FR-6**: A return of tail shortening on any of the three texts before it reaches the reading role is reported by the studio's verification, not passed over silently.
- **FR-7**: Failure contexts of ordinary size deliver the same content to the reading roles as before, in the same situations, with the same surrounding context.

## User Stories

- As the owner, I want the roles that reason about a failure to read the whole QA output so that the decisive last lines are never hidden from them.
- As the owner, I want the whole output of a failed test run to reach the reading role so that a failure message at the end of a long log is visible.
- As the owner, I want the whole respec issue to reach the reading role so that a reworked task is understood from the complete correction, not a clipped one.
- As the owner, I want a long failure text to arrive with its ending visible to the reading role so that the defect cannot quietly return.

## Acceptance Criteria

- **AC-1**: A failure context built from a QA output of at least twelve thousand characters delivers every character to the role that reads it, with the final characters present and unchanged.
- **AC-2**: A failure context built from a failed test output of at least twelve thousand characters delivers every character to the role that reads it, with the final characters present and unchanged.
- **AC-3**: A failure context built from a respec issue of at least twelve thousand characters delivers every character of that issue to the role that reads it, with the final characters present and unchanged.
- **AC-4**: A failure context carrying a long QA output, a long failed test output and a long respec issue at the same time delivers all three in full, with the ending of each one present.
- **AC-5**: A long failure text whose ending carries a distinct marker arrives at the reading role with that marker present, proving the tail arrives rather than being cut.
- **AC-6**: When the ending of a QA output, a failed test output or a respec issue is removed before delivery, the studio's verification reports the defect instead of passing.
- **AC-7**: Failure contexts of ordinary size deliver content identical to what was delivered before this change, in the same situations and with the same surrounding context.
- **AC-8**: The instruction text of the roles that read failure contexts gains no concrete failure scenario, incident or named example from this change; this point is judged by review.

## Work Packages

### 1. Complete failure texts delivered to the reading roles
- When a failure context is assembled for a role that reasons about a failure, the QA output it carries arrives complete: no characters are removed from its end.
- When a failure context is assembled, the output of the failed test run arrives complete: no characters are removed from its end.
- When a failure context is assembled from a respec issue, the text of that issue arrives complete: no characters are removed from its end.
- No length bound applied while a failure context is assembled shortens any of the three texts, including when a single failure context carries all three at once.
- A failure context built from a QA output of at least twelve thousand characters delivers every character to the role that reads it, with the final characters present and unchanged.
- A failure context built from a failed test output of at least twelve thousand characters delivers every character to the role that reads it, with the final characters present and unchanged.
- A failure context built from a respec issue of at least twelve thousand characters delivers every character of that issue to the role that reads it, with the final characters present and unchanged.
- A failure context carrying a long QA output, a long failed test output and a long respec issue at the same time delivers all three in full, with the ending of each one present.

### 2. Long-context proof of the tail and unchanged ordinary behaviour
- A failure text long enough that its ending lies far beyond any bound that used to cut it still arrives in full to the role that reads it: the last characters of the text are present in what that role receives.
- A return of tail shortening on any of the three texts before it reaches the reading role is reported by the studio's verification, not passed over silently.
- Failure contexts of ordinary size deliver the same content to the reading roles as before, in the same situations, with the same surrounding context.
- A long failure text whose ending carries a distinct marker arrives at the reading role with that marker present, proving the tail arrives rather than being cut.
- When the ending of a QA output, a failed test output or a respec issue is removed before delivery, the studio's verification reports the defect instead of passing.
- Failure contexts of ordinary size deliver content identical to what was delivered before this change, in the same situations and with the same surrounding context.
- The instruction text of the roles that read failure contexts gains no concrete failure scenario, incident or named example from this change; this point is judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Failure contexts assembled for roles that reason about a failure: the QA output, the output of the failed test run and the text of a respec issue
- Removal of any length-driven cut applied at the end of those texts while a failure context is assembled
- A long-context proof that the ending of a long failure text arrives at the role that reads it, and that a return of the cut is reported
- Keeping failure contexts of ordinary size and the situations in which roles receive them unchanged
- Changing the audit prompt rules or the audit result format
- Changing which roles receive failure contexts or when they receive them
- Changing what a role does with a failure once the complete text is present
- Changing how very large contexts are handled beyond removing the tail cuts on failure texts
- Adding new failure-context surfaces beyond the three named texts
- Changing the interactive client or any declared end-to-end scenario

## Risks

- Failure contexts may be assembled in more than one situation; a missed situation would keep the tail cut while ordinary cases look correct.
- Removing the cuts makes failure contexts noticeably larger, so full delivery must still succeed when a long failure text is handed to a model with limited capacity.
- Existing expectations may encode the shortened form of a failure text; their premise must be corrected rather than weakened, since weakening verification is forbidden.
- A long-text sample that is not real failure output would make the proof hollow and would be rejected at review.

## Open Questions

- None.

## Assumptions

- The roles that receive failure contexts are the same ones that already receive the QA output, the failed test output and the respec issue; none is added or removed.
- Complete text means the content of the text is preserved exactly; any removal of characters at the end counts as a truncation.
- What arrives for the respec issue is the issue text as recorded when the rework was requested.
- The long-context proof uses real failure output, not documentation text, because automated checks that read documentation text are forbidden by the studio's recorded rules.
- Where a failure context grows very large, the existing handling of large contexts continues to apply; removing the tail cut does not introduce a new shortening of failure texts.
- The three texts keep their existing order and surrounding context inside the failure context.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification of the complete failure context task
- 1.1.0 — work packages grouped with integer indices; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions
- 1.2.0 — remaining implementation wording removed from constraints and risks
