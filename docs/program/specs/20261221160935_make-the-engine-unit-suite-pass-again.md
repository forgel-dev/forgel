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
| Created | 2026-12-21T18:29:36+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine repository's own unit suite is red because the announcement of daemon API end-to-end scenarios omits one scenario that the daemon API acceptance scenarios already implement and run. The release's repository gate must be green without removing, skipping, renaming or weakening any test, and without removing an implemented scenario or changing what the existing end-to-end command executes.

**Outcome:** The engine unit suite completes with every test passing. The announced named-scenario list for the daemon API end-to-end surface names exactly the scenarios that are implemented and run, including the previously omitted already-implemented scenario. No test is removed, skipped, renamed, weakened or edited; no implemented scenario or existing declared end-to-end command changes.

## Product Intent

Keep the engine repository gate trustworthy while the daemon API contract release is in flight: the announced end-to-end scenario set must reflect the scenarios actually implemented and run, without changing product behavior or reducing coverage.

## User Experience

No user-facing product behavior changes. The owner sees the release continue because the engine repository's test gate is green, while the daemon API end-to-end scenarios and their coverage remain intact.

## Roadmap

—

## Goals

- Make the engine repository's own unit suite pass completely.
- Bring the announced daemon API end-to-end scenario list into exact agreement with the scenarios already implemented and run.
- Preserve all existing tests, assertions, implemented scenarios and declared end-to-end commands.
- Keep the release moving by restoring a green repository test gate without changing product behavior.

## Non-Goals

- Adding a new daemon API capability or changing daemon API behavior, protocol versioning, event streaming, user questions and answers, or request interruption.
- Adding, removing, renaming or changing any implemented end-to-end scenario, or changing what the existing declared end-to-end commands execute.
- Changing the announced scenario list for any purpose other than naming scenarios that are already implemented and run.
- Removing the already implemented daemon API scenario from the implementation to match an older announcement.
- Removing, skipping, renaming, weakening, loosening or editing any test or assertion.
- Adding automated checks that read documentation files; documentation correctness remains established by review.
- Changing the release process, roadmap or other tasks.
- Changing the single test-progress wrapper or introducing test-environment presets.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-122: End-to-end rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a proportionate reset cost. | User decision log, D-122 |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123 |
| — | D-129: Any test at any stage runs only through one internal test-progress wrapper that emits structured real-time progress events suitable for the watchdog. | User decision log, D-129 |
| — | D-130: Test environment setup begins with an adapter for the wrapper; tests expose progress as it happens without buffered accumulation, and no presets are created. | User decision log, D-130 |
| — | D-131: A single wrapper invokes any tests at any stage, and the project's own test environment is reconfigured to an adapter for it. | User decision log, D-131 |

## Functional Requirements

- **FR-1**: The engine repository's own unit suite must complete with every test passing, with no failure or error remaining.
- **FR-2**: The announced named-scenario list for the daemon API end-to-end surface must name exactly the scenarios that the daemon API acceptance scenarios implement and run: every implemented scenario is named, and no scenario is named that is not implemented.
- **FR-3**: Bringing the announcement into agreement must include the already implemented and already run daemon API scenario that the announcement omitted; it must not add a new scenario, remove an implemented scenario, rename a scenario, or change what the existing declared end-to-end command executes.
- **FR-4**: No existing test may be removed, skipped, renamed, weakened or edited; all existing assertions must remain in force.

## User Stories

- As a maintainer, I want the engine repository's own unit suite to pass so that the release's repository test gate is green.
- As a reviewer, I want the announced daemon API end-to-end scenario names to match the scenarios actually implemented and run so that the declaration is trustworthy.
- As the owner, I want no test or implemented scenario removed, skipped or weakened so that restoring the gate does not reduce coverage.

## Acceptance Criteria

- **AC-1**: Judged by the repository test gate: the engine unit suite completes with every test passing and with no failure, error or newly skipped test.
- **AC-2**: Judged by the repository test gate: the consistency check comparing the announced scenario names with the implemented daemon API scenario set passes, and the two sets agree exactly.
- **AC-3**: Judged by review: the set of implemented daemon API scenarios and the set of scenarios the existing declared end-to-end command executes are unchanged; the omitted scenario that was already implemented and run is now named in the announcement, with no scenario added, removed or renamed.
- **AC-4**: Judged by review: no test is removed, skipped, renamed, weakened or edited, and the change is limited to bringing the announced scenario names into agreement with the scenarios already implemented and run.

## Work Packages

### 1. All requirements
- The engine repository's own unit suite must complete with every test passing, with no failure or error remaining.
- The announced named-scenario list for the daemon API end-to-end surface must name exactly the scenarios that the daemon API acceptance scenarios implement and run: every implemented scenario is named, and no scenario is named that is not implemented.
- Bringing the announcement into agreement must include the already implemented and already run daemon API scenario that the announcement omitted; it must not add a new scenario, remove an implemented scenario, rename a scenario, or change what the existing declared end-to-end command executes.
- No existing test may be removed, skipped, renamed, weakened or edited; all existing assertions must remain in force.
- Judged by the repository test gate: the engine unit suite completes with every test passing and with no failure, error or newly skipped test.
- Judged by the repository test gate: the consistency check comparing the announced scenario names with the implemented daemon API scenario set passes, and the two sets agree exactly.
- Judged by review: the set of implemented daemon API scenarios and the set of scenarios the existing declared end-to-end command executes are unchanged; the omitted scenario that was already implemented and run is now named in the announcement, with no scenario added, removed or renamed.
- Judged by review: no test is removed, skipped, renamed, weakened or edited, and the change is limited to bringing the announced scenario names into agreement with the scenarios already implemented and run.

## End-to-end Scope

—

## Scope Boundaries

- Bring the announced named-scenario list for the daemon API end-to-end surface into exact agreement with the scenarios the daemon API acceptance scenarios already implement and run.
- Name the already implemented and already run daemon API scenario that the announcement currently omits.
- Ensure the engine repository's own unit suite completes with every test passing.
- Preserve every implemented end-to-end scenario, every existing declared end-to-end command, and every existing test and assertion.
- Adding a new daemon API capability or changing daemon API behavior, protocol versioning, event streaming, user questions and answers, or request interruption.
- Adding, removing, renaming or changing any implemented end-to-end scenario, or changing what the existing declared end-to-end commands execute.
- Changing the announced scenario list for any purpose other than naming scenarios that are already implemented and run.
- Removing the already implemented daemon API scenario from the implementation to match an older announcement.
- Removing, skipping, renaming, weakening, loosening or editing any test or assertion.
- Adding automated checks that read documentation files; documentation correctness remains established by review.
- Changing the release process, roadmap or other tasks.
- Changing the single test-progress wrapper or introducing test-environment presets.

## Risks

- A completion step could treat the announcement alignment as a temporary file and revert it if the scope is misread; this specification explicitly places bringing the announced scenario names into agreement with already implemented and run scenarios in scope.
- The alignment could be incorrectly implemented by removing the implemented daemon API scenario or by editing the consistency test instead of naming the already-run scenario; both violate the requirements.
- Additional unit failures may appear after the announcement mismatch is corrected; they remain part of the same repository gate and must be fixed without weakening or deleting tests.
- The binding end-to-end rules on deterministic outcomes and full state reset continue to apply to the already implemented scenario; the announcement alignment must not be used as a reason to drop or bypass it.

## Open Questions

- None.

## Assumptions

- The failing unit check is the mismatch between the announced named-scenario list and the daemon API scenarios already implemented and run; aligning the announcement is expected to make the unit suite green.
- The omitted scenario is already implemented and already runs under the existing declared end-to-end command, so naming it in the announcement adds no new scenario and requires no command change.
- The existing unit suite is the engine repository's gate for this task; the release audit separately runs the full declared end-to-end set.
- No product code or runtime behavior change is required for the declaration alignment itself; any other unit-suite failure discovered must be resolved without weakening tests or changing the implemented scenario set.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for restoring the engine repository's unit suite gate.
- 1.1.0 — Corrected scope after the rejected specification: bringing the announced daemon API scenario names into exact agreement with scenarios already implemented and run is in scope and adds no new scenario; removing, renaming, weakening or changing tests, implemented scenarios or existing end-to-end commands remains forbidden.
