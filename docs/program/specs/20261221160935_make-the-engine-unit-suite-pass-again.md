# Task Spec: Make the engine unit suite pass again

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the engine unit suite pass again |
| Project | — |
| Task | `20261221160935_make-the-engine-unit-suite-pass-again` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-21T17:27:27+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine's own unit suite does not finish green, so the release gate that relies on it cannot pass and the release cannot be trusted or completed.

**Outcome:** The engine's declared unit suite finishes successfully with every executed test passing, and no existing test has been deleted, skipped, disabled or weakened to reach that result.

## Product Intent

Unit tests are the gate that states product health for each repository and are run once for a release, so a failing suite must be corrected rather than hidden.

## User Experience

The owner and the release audit see a green unit gate for the engine; the failures were corrected in product behaviour and no manual step or relaxed test was needed.

## Roadmap

—

## Goals

- The engine's declared unit suite finishes successfully with no failing or errored test.
- The full existing test set stays present, enabled and unweakened.
- The release unit gate is green and the result is reproducible from a fresh run.

## Non-Goals

- Changing the declared end-to-end set, its scenarios or its commands.
- Delivering new daemon API capability or any other work of the release.
- Changing any part of the product outside the engine being corrected.
- Deleting, skipping, disabling or loosening tests to obtain a passing suite.
- Adding an automated check that reads documentation.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-125: Unit tests belong to the repository gate; the environment contract declares build, setup and end-to-end gates only, and the release audit runs each repository's unit suite once. | Recorded user decisions D-125 |
| — | D-123: Automated tests that read documentation are forbidden; documentation correctness is established by review of the text. | Recorded user decisions D-123 |
| — | D-085/D-087: No hard limits or retry counters that interrupt the development loop may be introduced. | Recorded user decisions D-085 and D-087 |
| — | D-122: End-to-end rules stay binding, including deterministic verifiable outcomes and full state reset; this task does not alter the declared end-to-end set. | Recorded user decisions D-122 |

## Functional Requirements

- **FR-1**: The engine's declared unit suite completes successfully and reports no failing, errored or skipped test.
- **FR-2**: Every test present in the declared unit suite before the change is still present, enabled and unweakened, and every executed test passes.
- **FR-3**: Any genuine defect exposed by the suite is corrected in product behaviour, so the passing result comes from fixed behaviour rather than from relaxed expectations.

## User Stories

- As the project owner, I want the engine's unit suite to pass without weakened tests, so that the release gate reflects real product health.

## Acceptance Criteria

- **AC-1**: The engine's declared unit suite completes successfully and reports no failing, errored or skipped test.
- **AC-2**: No existing test is deleted, skipped, disabled or loosened, and the suite runs every test it ran before, all of them passing.
- **AC-3**: The declared unit suite passes again on a fresh, unaided run of the engine, with no manual step and no outside service involved.

## Work Packages

### 1. Green engine unit gate
- The engine's declared unit suite completes successfully and reports no failing, errored or skipped test.
- Every test present in the declared unit suite before the change is still present, enabled and unweakened, and every executed test passes.
- Any genuine defect exposed by the suite is corrected in product behaviour, so the passing result comes from fixed behaviour rather than from relaxed expectations.
- The engine's declared unit suite completes successfully and reports no failing, errored or skipped test.
- No existing test is deleted, skipped, disabled or loosened, and the suite runs every test it ran before, all of them passing.
- The declared unit suite passes again on a fresh, unaided run of the engine, with no manual step and no outside service involved.

## End-to-end Scope

—

## Scope Boundaries

- Find and correct every failing or erroring case in the engine's declared unit suite.
- Make the complete unit suite finish successfully with no failing, errored or skipped test.
- Keep the whole existing test set so the passing result reflects real product health.
- Changing the declared end-to-end set, its scenarios or its commands.
- Delivering new daemon API capability or any other work of the release.
- Changing any part of the product outside the engine being corrected.
- Deleting, skipping, disabling or loosening tests to obtain a passing suite.
- Adding an automated check that reads documentation.

## Risks

- A real defect behind a failing test may be larger than expected and demand more product change than a superficial correction.
- The wish for a green suite can tempt removing, skipping or loosening tests; that is forbidden and must be rejected at review.
- A flaky test could pass once while the underlying defect stays; determinism has to be shown.
- Concurrent work on the same product can interact with this correction and has to be reconciled.
- A failing test that asserts on documentation text would collide with the rule that no existing test may be removed; such a case must be resolved without weakening coverage and without adding a check that reads documentation.

## Open Questions

- None.

## Assumptions

- The failing suite is the engine's own unit suite, and its failures come either from current product behaviour or from a test premise that can be corrected without reducing what the test asserts.
- Correcting product behaviour is permitted and expected wherever a test exposes a genuine defect.
- The suite can be run and its result observed without outside services.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-21 — Initial specification for making the engine unit suite pass again.
- 1.1.0 — 2026-12-21 — Reworded to keep functional requirements only and grouped them into one work package.
- 1.2.0 — 2026-12-21 — Work package given an explicit title.
