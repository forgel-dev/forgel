# Task Spec: Make the engine's unit suite pass again

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the engine's unit suite pass again |
| Project | — |
| Task | `20261212092853_make-the-engine-s-unit-suite-pass-again` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-12T14:40:55+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine does not hold under its own verification: a full run of the engine's own check suite ends in failure without making clear which delivered behaviour is broken. Until that behaviour is found and corrected, everything the engine claims to deliver is unverified and the engine's verification result stays red.

**Outcome:** The behaviour that makes the engine's own check run fail has been identified and corrected at its cause, so a full run of the engine's check suite finishes with every check passing; consecutive full runs finish green as well, every check that guards the corrected behaviour is still present and still asserts what it asserted before, and the correction is stated in the report of the change.

## Product Intent

Forgel's engine must hold its own verification: the project's checks are what make delivered behaviour trustworthy, and a red run that cannot name its failing behaviour makes every downstream claim about the engine unsupported.

## User Experience

The owner sees the engine's own verification finish successfully instead of an unattributed failure, and work that depends on a trustworthy engine result — further client work and the release — is no longer held back by a red engine run.

## Roadmap

—

## Goals

- The engine's own verification is green as a whole, not partially.
- The broken behaviour is corrected at its cause rather than the check being adjusted.
- The green result repeats across consecutive runs.
- The correction is auditable: the failing behaviour and its cause are named.

## Non-Goals

- Adding new checks or new coverage for behaviour the failing run does not implicate.
- Changing, adding or removing end-to-end gates or their scenarios.
- Changing how releases are audited or published.
- Reworking unrelated engine behaviour, runtime rules, prompts or documentation beyond what the correction itself requires.
- Handling the escalated unrelated pending changes of this release.
- Any change to the interactive terminal client.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Unit tests belong to each repository's own gate; the release audit runs each repository's unit suite once. | D-125, FORGEL.md and AGENTS.md |
| — | Review is the last stage: a task whose independent review passes is done, with no separate acceptance state, owner sign-off or acceptance gate. | D-120, FORGEL.md and AGENTS.md |
| — | Tests, guards or automated checks that read documentation text are forbidden because they were written before the process rules and make the process loop; documentation correctness is judged by reading it. | D-023, user decision log |
| — | Changing the engine itself is permitted in this line of work when it is required to reach the agreed experience. | D-022 and D-026, user decision log |

## Functional Requirements

- **FR-1**: A full run of the engine's own check suite completes successfully: every check passes, with no failure, no error and nothing skipped.
- **FR-2**: The behaviour that currently makes that run fail is identified and corrected at its cause, so the checks guarding it pass on the behaviour they were written to assert.
- **FR-3**: No check is removed, disabled, skipped, made conditional or relaxed in what it asserts, and the behaviour every existing check guards is at least as strongly asserted as before.
- **FR-4**: The report of this change states which behaviour was failing, what caused it and what was corrected, so the correction can be judged against the change that carries it.
- **FR-5**: Full runs of the engine's check suite performed one after another all complete successfully, so the result does not depend on run order, on state left behind by an earlier run, or on any outside service.
- **FR-6**: A run of the engine's check suite leaves the engine's delivered content unchanged, so the next run starts from exactly the state the previous one started from.

## User Stories

- As the owner, I want the engine's own checks to finish successfully so that what the engine reports as delivered is actually verified.
- As the owner, I want the broken behaviour corrected rather than the check adjusted, so that the verification keeps its meaning.
- As the release audit, I want one full run of the engine's own checks to be green so that the release is not held by a red engine result.

## Acceptance Criteria

- **AC-1**: Judged by the engine's own verification: a full run ends with every check passing and none failing, erroring or skipped.
- **AC-2**: Judged by review: every check that failed before still exists, is still executed and still asserts the same behaviour; none was disabled, skipped, made conditional or relaxed.
- **AC-3**: Judged by review: the report names the failing behaviour and its cause, and the change corrects that behaviour rather than adjusting or replacing the check that guards it.
- **AC-4**: Judged by the engine's own verification: two consecutive full runs both end with every check passing.
- **AC-5**: Judged by review: after a full run the engine's delivered behaviour and documentation content is unchanged, nothing having been rewritten by the verification itself.

## Work Packages

### 1. A green engine verification run
- A full run of the engine's own check suite completes successfully: every check passes, with no failure, no error and nothing skipped.
- The behaviour that currently makes that run fail is identified and corrected at its cause, so the checks guarding it pass on the behaviour they were written to assert.
- No check is removed, disabled, skipped, made conditional or relaxed in what it asserts, and the behaviour every existing check guards is at least as strongly asserted as before.
- Judged by the engine's own verification: a full run ends with every check passing and none failing, erroring or skipped.
- Judged by review: every check that failed before still exists, is still executed and still asserts the same behaviour; none was disabled, skipped, made conditional or relaxed.
- Judged by review: the report names the failing behaviour and its cause, and the change corrects that behaviour rather than adjusting or replacing the check that guards it.

### 2. A repeatable and auditable green result
- The report of this change states which behaviour was failing, what caused it and what was corrected, so the correction can be judged against the change that carries it.
- Full runs of the engine's check suite performed one after another all complete successfully, so the result does not depend on run order, on state left behind by an earlier run, or on any outside service.
- A run of the engine's check suite leaves the engine's delivered content unchanged, so the next run starts from exactly the state the previous one started from.
- Judged by the engine's own verification: two consecutive full runs both end with every check passing.
- Judged by review: after a full run the engine's delivered behaviour and documentation content is unchanged, nothing having been rewritten by the verification itself.

## End-to-end Scope

—

## Scope Boundaries

- Finding which delivered engine behaviour makes a full run of the engine's own check suite fail, since today the run does not attribute the failure.
- Correcting that behaviour so the checks guarding it pass on the assertions they were written with.
- Making the whole engine check suite pass as one run.
- Making consecutive full runs of that suite pass one after another.
- Recording in the report of the change which behaviour was failing, what caused it and what was corrected.
- Adding new checks or new coverage for behaviour the failing run does not implicate.
- Changing, adding or removing end-to-end gates or their scenarios.
- Changing how releases are audited or published.
- Reworking unrelated engine behaviour, runtime rules, prompts or documentation beyond what the correction itself requires.
- Handling the escalated unrelated pending changes of this release.
- Any change to the interactive terminal client.

## Risks

- The failure may be intermittent or order-dependent, so one green run would not prove reliability; only consecutive green runs would.
- Correcting a check's premise instead of the behaviour could hide a real defect, and an independent reviewer will reject it as a weakening when the justification is missing.
- The root cause may lie in machine state outside this product, in which case the verification cannot be made green here and the outcome must be reported as unmet rather than asserted.
- Concurrent work in the same product may introduce new failures between runs, leaving the result red for reasons this change does not own.
- The check suite is large, and repeated full runs may be slow enough to strain the available time.
- Failure records left behind by earlier tooling could be mistaken for the current result and reported as evidence, making the change look complete without the behaviour having been observed.

## Open Questions

- None.

## Assumptions

- The engine's own check suite means the complete set the engine runs to verify itself, not a subset and not the checks that belong to generated projects.
- The failing behaviour sits in behaviour this engine owns; if the cause turns out to be outside it, that is reported honestly rather than passed over.
- The current failure is reproducible well enough to be identified, and is not a one-off effect of the machine it was first seen on.
- Repeated runs means at least two consecutive full runs starting from the same state.
- Correcting a check's own premise is allowed only when that premise is itself wrong, and only with the justification recorded; otherwise the behaviour is corrected.
- The end-to-end gates already exercise the same delivered behaviour, so correcting it changes neither their scenarios nor their result.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md

## Revision History

- 1.0.0 — initial specification for making the engine's unit suite pass again.
- 1.1.0 — requirements and acceptance regrouped into two cohesive work packages.
- 1.2.0 — work packages given titles and re-stated without implementation detail in requirements, acceptance, constraints, goals, user stories, risks and assumptions.
