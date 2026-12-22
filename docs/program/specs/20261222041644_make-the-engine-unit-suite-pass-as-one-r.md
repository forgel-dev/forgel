# Task Spec: Make the engine unit suite pass as one run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the engine unit suite pass as one run |
| Project | — |
| Task | `20261222041644_make-the-engine-unit-suite-pass-as-one-r` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-22T12:43:26+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

After this release's changes are applied, the engine's complete unit test suite does not pass when it is run as a single whole-suite run. A failing unit gate makes the release untrustworthy, and a passing result obtained by weakening tests would hide real regressions.

**Outcome:** With this release's changes in place, the engine's complete unit test suite passes when run together in one whole-suite run, all existing unit test expectations remain intact, and no test is weakened, removed, skipped or deselected to produce that pass.

## Product Intent

Keep the engine's unit gate trustworthy for the work of this release: the full unit suite must be green as a whole, and that green result must demonstrate preserved behaviour rather than a reduced bar.

## User Experience

A maintainer running the engine's unit gate sees the complete suite pass in one run, with every existing test still enforcing its original expectation. A reviewer can confirm from the change that the pass came from fixing the causes of failure, not from relaxing tests.

## Roadmap

—

## Goals

- The engine's complete unit test suite passes as one whole run.
- The pass reflects preserved test coverage and expectations, with no test weakened or removed.
- The engine's unit gate is trustworthy again for this release.

## Non-Goals

- Adding, changing or removing end-to-end scenarios or the declared end-to-end verification surface.
- Weakening, skipping, deselecting, removing or relaxing any existing unit test to make the suite pass.
- Adding product features or changing behaviour unrelated to the failures of the unit suite.
- Changes outside the engine itself, including the interactive terminal client and any other part of the product.
- Introducing hard limits or repeat counters that interrupt the development loop.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-100: Every model-using agent gets native tool calling by analogy with the coding agent, and no hard limit or counter of repeated attempts may be introduced that interrupts the development loop. | Owner message, project user-decision log |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner message, project user-decision log |

## Functional Requirements

- **FR-1**: With this release's changes in place, the engine's complete unit test suite passes when the whole suite is run together as a single run.
- **FR-2**: No existing unit test is removed, skipped, deselected, weakened, or has its expected outcome relaxed in order to obtain the whole-suite pass.
- **FR-3**: The whole-suite pass is produced by the engine's normal unit gate and covers every existing and release-added unit test in that one run rather than a partial or selected subset.

## User Stories

- As a maintainer of Forgel, I want the engine's complete unit test suite to pass in one whole-suite run so that the release gate can be trusted.
- As a reviewer, I want assurance that no existing unit test expectation was weakened to obtain the pass so that a green run reflects real behaviour.

## Acceptance Criteria

- **AC-1**: The engine's unit gate passes when the complete unit test suite is run together with this release's changes present.
- **AC-2**: Review of the change confirms that no existing unit test expectation was weakened, removed, skipped, deselected or relaxed to obtain the pass.
- **AC-3**: The passing result comes from one whole-suite unit run in which no unit test is excluded or deselected.

## Work Packages

### 1. Whole-suite unit gate passes as one run
- With this release's changes in place, the engine's complete unit test suite passes when the whole suite is run together as a single run.
- The whole-suite pass is produced by the engine's normal unit gate and covers every existing and release-added unit test in that one run rather than a partial or selected subset.
- The engine's unit gate passes when the complete unit test suite is run together with this release's changes present.
- The passing result comes from one whole-suite unit run in which no unit test is excluded or deselected.

### 2. Existing test expectations stay intact
- No existing unit test is removed, skipped, deselected, weakened, or has its expected outcome relaxed in order to obtain the whole-suite pass.
- Review of the change confirms that no existing unit test expectation was weakened, removed, skipped, deselected or relaxed to obtain the pass.

## End-to-end Scope

—

## Scope Boundaries

- Restore a clean, whole-suite unit test result for the engine with this release's changes present.
- Resolve the causes of whole-suite failures in product behaviour or in shared test setup while preserving existing test expectations.
- Confirm the complete unit suite through the engine's normal unit gate and preserve all existing test coverage.
- Adding, changing or removing end-to-end scenarios or the declared end-to-end verification surface.
- Weakening, skipping, deselecting, removing or relaxing any existing unit test to make the suite pass.
- Adding product features or changing behaviour unrelated to the failures of the unit suite.
- Changes outside the engine itself, including the interactive terminal client and any other part of the product.
- Introducing hard limits or repeat counters that interrupt the development loop.

## Risks

- A superficial fix could deselect, skip or weaken tests and still report a pass; review must reject that.
- Order-dependent or shared-state failures may pass on one run and fail on another; the interaction itself must be fixed rather than the observed order.
- Adjusting product behaviour to satisfy outdated unit expectations may conflict with the behaviour this release intends to deliver.
- Fixing the unit suite may touch shared runtime behaviour that other verification levels also exercise, even though this task declares no change to the end-to-end surface.
- Suite outcomes that depend on local conditions such as time, locale or machine state can produce a misleading pass unless that dependence is removed.

## Open Questions

- None.

## Assumptions

- The complete unit test suite means every unit test of the engine, including tests added by the current release, run together under the engine's standard unit gate.
- The unit suite runs without requiring external services or network access.
- The whole-suite failures originate in this release's changes or in shared test setup and state interactions that can be corrected inside the engine.
- Not weakened means no removal, skip, deselection, reduced assertion, loosened expected value, or substitution of an existing expectation with a weaker one.

## Related Documents

- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — 2026-12-22 — Initial specification for making the engine unit suite pass as one whole run.
- 1.0.1 — 2026-12-22 — Removed implementation detail from non-goals and constraints, and grouped requirements and acceptance into work packages.
- 1.0.2 — 2026-12-22 — Added titles to the work packages.
