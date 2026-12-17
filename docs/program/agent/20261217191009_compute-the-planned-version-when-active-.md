# Agent Run: Compute the planned version when active work on the release begins

- Task: `20261217191009_compute-the-planned-version-when-active-`
- Status: `done`
- Repository: `main`
- Steps: 51
- Finished: 2026-12-17T19:44:59+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 51
- Estimated input tokens (all calls): 4594147
- Provider input/output tokens: 5608356 / 40310
- Provider cache hit/miss tokens: 5498112 / 110244
- Estimated prompt at the end: 120356 tokens
- State: not needed

## Specification (`docs/program/specs/20261217191009_compute-the-planned-version-when-active-.md`)

# Task Spec: Compute the planned version when active work on the release begins

## Document Information

| Field | Value |
|-------|-------|
| Feature | Compute the planned version when active work on the release begins |
| Project | — |
| Task | `20261217191009_compute-the-planned-version-when-active-` |
| Plan | `20261217190100_give-every-model-using-agent-native-tool` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T19:10:09+00:00 |
| Source | Plan `20261217190100_give-every-model-using-agent-native-tool` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A release's version is worked out while the release is being planned, and that planning-time value can be stale by the moment the release actually starts active work, because other versions may have been published in between. The version a release works towards must therefore not be frozen at planning time.

**Outcome:** When active work on a release begins, the version the release targets is determined from the actual latest version at that moment. A value recorded during planning is not authoritative and never determines the release version while the actual latest version can be determined at the start of active work. The version fixed at the start of active work is the one the release reports and records for the remainder of that release, unchanged by pausing and resuming, and a release that never begins active work publishes no version.

## Product Intent

The owner's release-process requirement: the version a release carries is calculated at the start of active work on that release, from the actual latest version at that moment, not at planning time, because the planning record may be stale by then. This is one of three added engine behaviours of the current release; the next-release selection stage and roadmap-item activation are separate tasks of the same release, and every existing task of the current release stays unchanged.

## User Experience

The owner plans a release, possibly waits while other releases finish, and then the release starts active work. The version it will carry reflects whatever was actually the latest version at that moment, not what was true when it was planned. Nothing else in the owner's experience changes: no extra question, no manual step, no additional planning or confirmation round, and the reported version of the release stays stable while the release runs.

## Roadmap

—

## Goals

- A release's target version is determined when active work on that release begins, from the actual latest version at that moment.
- A planning-time version value never determines the release version once active work has begun.
- The release reports and records one fixed version for the rest of that release, unaffected by pause and resume.
- A release that never begins active work publishes no version.
- No hard limit or retry counter is introduced, no automated check reading documentation text is added, and the current release's existing tasks stay intact.

## Non-Goals

- Changing which part of the product assigns or publishes versions, or changing the version format.
- Changing the standing rule that a published version is immutable and that a change after a release is a new version.
- Changing the rule that internal pre-release versions are replaced by the final version only after a release passes its audit.
- Adding or changing the next-release selection stage, roadmap-item activation, or the version-timing rules of any stage other than the start of active work on a release.
- Introducing a hard limit, retry counter or attempt cap that interrupts the development loop.
- Reworking, replacing or removing any existing task of the current release.
- Adding an automated check that reads documentation text; correctness of documentation is judged by review.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-091 (also recorded as D-098 and D-101): the version a release carries is calculated when active work on the release begins, from the actual latest version at that moment, not at planning time. | Owner message stating that the version is counted at the start of work on the release, not at planning time |
| — | D-088: keep all existing tasks of the current release unchanged and add the new next-release selection, roadmap-item activation and version-timing requirements alongside them. | Owner message beginning with the request to replan the current release and keep the existing tasks as they are |
| — | D-085 and D-087: no hard limits or retry counters that interrupt the development loop may be introduced. | Owner message stating that no hard limits or repeat counters interrupting the development loop are to be introduced |
| — | D-092: the owner decisions D-120 through D-127 recorded in the project instructions are binding. | Owner message recording that those decisions are binding |

## Functional Requirements

- **FR-1**: R-1: At the moment active work on a release begins, the system determines the version that release targets from the actual latest version at that moment.
- **FR-2**: R-2: A version value recorded while the release was being planned is not authoritative once active work begins, and it never determines the release version while an actual latest version can be determined at the start of active work.
- **FR-3**: R-3: When the actual latest version changed between the planning of a release and the start of its active work, the version the release targets reflects the actual latest version at the start of active work.
- **FR-4**: R-4: Determining the version at the start of active work requires no owner action and adds no extra planning, approval or confirmation step before the release's active work continues.
- **FR-5**: R-5: After the version has been fixed at the start of active work, everything the release reports and records as its version for the remainder of that release is that fixed value.
- **FR-6**: R-6: Pausing and resuming the same release does not recompute or change the version already fixed at the start of its active work.
- **FR-7**: R-7: A release that never begins active work publishes no version, and its planning-time value is not presented as a released or final version.
- **FR-8**: R-8: The change is confined to the part of the product that owns release-lifecycle behaviour; no other part of the product needs to change for it.
- **FR-9**: R-9: No hard limit, retry counter or attempt cap is introduced that interrupts the development loop; work continues until a result is reached or an already accepted stopping cause applies.
- **FR-10**: R-10: Existing recorded product decisions and the standing release rules remain in force, including that versions are assigned by the running process, that no role promises or rewrites a version, and that a published version is immutable.
- **FR-11**: R-11: The current release's existing tasks remain present and unchanged by this work.

## User Stories

- As the owner I want a release's version to be calculated when work on it actually starts, so that a release planned earlier does not carry a stale version.
- As the owner I want the version fixed at the start of active work to stay the release's version, so that what I am told about the release does not change while the work is running.

## Acceptance Criteria

- **AC-1**: A-1: Beginning active work on a planned release, when no newer version was published since planning, yields a version derived from the actual latest version at that moment and the release proceeds with it.
- **AC-2**: A-2: Beginning active work on a planned release, after a newer version was published since planning, yields a version derived from that newer actual latest version; the planning-time value is not what the release uses.
- **AC-3**: A-3: When the planning record already holds a version value, that value no longer appears as the release's version after active work begins; the release's reported and recorded version is the value determined at the start of active work.
- **AC-4**: A-4: Beginning active work needs no owner action and no additional planning or confirmation step; the release moves directly into its active work with the determined version.
- **AC-5**: A-5: After the version is fixed, what the release reports and records as its version stays that fixed value for the remainder of the release.
- **AC-6**: A-6: Pausing and resuming the same release leaves the version fixed at the start of its active work unchanged.
- **AC-7**: A-7: A release that never begins active work shows no published version, and its planning-time value is not presented as a released or final version.
- **AC-8**: A-8: Review confirms that no hard limit, retry counter or attempt cap interrupting the development loop was added, that the current release's existing tasks remain present and unchanged, and that the work stayed within the part of the product that owns release-lifecycle behaviour.

## Work Packages

### 1. Version determined at the start of active work
- R-1: At the moment active work on a release begins, the system determines the version that release targets from the actual latest version at that moment.
- R-2: A version value recorded while the release was being planned is not authoritative once active work begins, and it never determines the release version while an actual latest version can be determined at the start of active work.
- R-3: When the actual latest version changed between the planning of a release and the start of its active work, the version the release targets reflects the actual latest version at the start of active work.
- R-4: Determining the version at the start of active work requires no owner action and adds no extra planning, approval or confirmation step before the release's active work continues.
- A-1: Beginning active work on a planned release, when no newer version was published since planning, yields a version derived from the actual latest version at that moment and the release proceeds with it.
- A-2: Beginning active work on a planned release, after a newer version was published since planning, yields a version derived from that newer actual latest version; the planning-time value is not what the release uses.
- A-3: When the planning record already holds a version value, that value no longer appears as the release's version after active work begins; the release's reported and recorded version is the value determined at the start of active work.
- A-4: Beginning active work needs no owner action and no additional planning or confirmation step; the release moves directly into its active work with the determined version.

### 2. One stable version for the remainder of the release
- R-5: After the version has been fixed at the start of active work, everything the release reports and records as its version for the remainder of that release is that fixed value.
- R-6: Pausing and resuming the same release does not recompute or change the version already fixed at the start of its active work.
- R-7: A release that never begins active work publishes no version, and its planning-time value is not presented as a released or final version.
- A-5: After the version is fixed, what the release reports and records as its version stays that fixed value for the remainder of the release.
- A-6: Pausing and resuming the same release leaves the version fixed at the start of its active work unchanged.
- A-7: A release that never begins active work shows no published version, and its planning-time value is not presented as a released or final version.

### 3. Boundaries of the change
- R-8: The change is confined to the part of the product that owns release-lifecycle behaviour; no other part of the product needs to change for it.
- R-9: No hard limit, retry counter or attempt cap is introduced that interrupts the development loop; work continues until a result is reached or an already accepted stopping cause applies.
- R-10: Existing recorded product decisions and the standing release rules remain in force, including that versions are assigned by the running process, that no role promises or rewrites a version, and that a published version is immutable.
- R-11: The current release's existing tasks remain present and unchanged by this work.
- A-8: Review confirms that no hard limit, retry counter or attempt cap interrupting the development loop was added, that the current release's existing tasks remain present and unchanged, and that the work stayed within the part of the product that owns release-lifecycle behaviour.

## End-to-end Scope

—

## Scope Boundaries

- Determining the version a release targets at the moment active work on that release begins, from the actual latest version at that moment.
- Treating a version value recorded at planning time as non-authoritative once active work begins.
- Keeping the release's reported and recorded version equal to the value fixed at the start of active work for the remainder of that release, including across pause and resume.
- Leaving a release that never begins active work without any published version.
- Showing the new behaviour to be true for the affected release-lifecycle situation, including the case where the latest version changed between planning and the start of active work.
- Changing which part of the product assigns or publishes versions, or changing the version format.
- Changing the standing rule that a published version is immutable and that a change after a release is a new version.
- Changing the rule that internal pre-release versions are replaced by the final version only after a release passes its audit.
- Adding or changing the next-release selection stage, roadmap-item activation, or the version-timing rules of any stage other than the start of active work on a release.
- Introducing a hard limit, retry counter or attempt cap that interrupts the development loop.
- Reworking, replacing or removing any existing task of the current release.
- Adding an automated check that reads documentation text; correctness of documentation is judged by review.

## Risks

- The version fixed at the start of active work could still be recomputed later in the same release, so the version reported at the start would differ from the one published at the end.
- If the actual latest version cannot be read when active work starts, the release could silently fall back to the planning-time value and defeat the requirement.
- Version-related information written during planning may still be read elsewhere and keep leaking the stale value into what the release reports.
- The behaviour sits on the same release-lifecycle path that the declared real interactive scenarios exercise; a regression there would surface only in the separate real-run verification task of this release.
- An existing expectation may assert the older planning-time behaviour; it has to be adjusted to the new behaviour rather than removed, so the change cannot be done by dropping coverage.
- The release's other added behaviours (next-release selection and roadmap-item activation) are separate tasks; a change here must not pre-empt or conflict with them.

## Open Questions

- None.

## Assumptions

- The actual latest version can be determined at the start of active work from the product's own released state, without a model call and without owner involvement.
- Planning and the start of active work are distinct moments for a release: the version is determined at the second, not the first.
- The version fixed at the start of active work holds for the remainder of that release, including after a pause and a resume; only a new release, or an explicit replan that produces a new release, is a new determination point.
- A release that never begins active work (still planned, never selected, or cancelled before its active work starts) is not on the path that fixes a version.
- Where the product has not yet published any version at all, the determination uses the project's stated initial version baseline rather than leaving the version undefined.
- Verification of all three added behaviours of this release in a real interactive run is a separate task of the same release; this task is proven by the behaviour the product shows for the affected release-lifecycle situation together with review.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/state.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification for the version-timing task of the current release
- 1.1.0 — regrouped requirements and acceptance into three cohesive work packages, removed implementation detail from the normative sections, and kept the recorded decisions binding
- 1.2.0 — every work package now carries a title, and the judging descriptions name observable outcomes instead of internal mechanics


## Summary

Implemented release version timing at the start of active work:
- Planning no longer computes a planned version; the release record carries no version until active work begins.
- Added release-lifecycle helper `fix_release_versions` that derives each repository's version from the latest actually published version at that moment, records it as the fixed release version, and is invoked when a planned release is activated and when a release stopped before active work is resumed.
- Finalization keeps the version fixed at the start of active work and no longer lets a planning-time value determine it; resume of an already-started release keeps the fixed version.
- Pre-release alpha assignment and version context prefer the fixed release version over any earlier planning value.
- Added unit tests for version determination at activation, newer versions published after planning, planning-value replacement, stable reporting through completion, pause/resume stability, and releases that never begin active work.

Tests: `python3 -m unittest tests.test_release_version_timing` and related release-lifecycle modules (`test_release_train`, `test_next_release_selection`, `test_prerelease`, `test_activity_stream`, `test_runtime_model`, `test_progress`, `test_work_state`) pass.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/prerelease.py`
- `src/forgel/release_train.py`
- `src/forgel/selection.py`
- `tests/test_release_version_timing.py`

## Commands

- `["find", "docs/program/releases", "-maxdepth", "2", "-name", "release.json"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_version_timing", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_version_timing", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "tests.test_next_release_selection", "tests.test_prerelease", "tests.test_activity_stream", "tests.test_runtime_model", "tests.test_progress", "tests.test_work_state"]` → exit 0
- `["grep", "-n", "^lint:", "Makefile"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_version_timing", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_version_timing"]` → exit 0

## Final Test Output

```
......
----------------------------------------------------------------------
Ran 6 tests in 3.577s

OK

```

## Actions

- search_files: planned_version @ . — Locate where planned version is recorded and used
- search_files: def .*start.*release|def .*begin|active work @ . — Find release activation path
- read_file: src/forgel/release_train.py — Inspect release train version planning logic
- read_file: src/forgel/prerelease.py — Inspect prerelease version handling
- search_files: "running"|status.*=.*"active"|status.*=.*"in_progress"|start_release|begin_release|activate_release @ src/forgel/release_train.py — Find where a release transitions into active work
- search_files: def next_version|def discover_base|def create_release|def ensure_release|release_train\. @ src/forgel — Find version computation helpers and callers
- read_file: src/forgel/release_train.py — Read release start, status changes, and version helpers
- read_file: src/forgel/release_train.py — Read release advance/start path
- search_files: "planned" @ src/forgel — Find where planned releases are picked up and made active
- search_files: planned_version|_version_after|discover_base|base_version @ src/forgel — Find all version-related calculations
- read_file: src/forgel/release_train.py — Read version resolution and release start logic
- read_file: src/forgel/selection.py — Inspect selection stage and release activation
- search_files: run_selection|_activate_release|active_release\(|status.*planned.*running|release\["status"\] = "running" @ src/forgel — Trace all release activation paths
- read_file: src/forgel/release_train.py — Inspect run/advance release loop status transitions
- read_file: src/forgel/release_train.py — Read start of release train driver loop
- read_file: src/forgel/release_train.py — Read the other running transition
- read_file: src/forgel/daemon.py — Read daemon release selection hook
- read_file: src/forgel/agent.py — Inspect how agent reports release version
- read_file: src/forgel/runtime_model.py — Inspect runtime model release version reporting
- read_file: src/forgel/release_train.py — Inspect release recording functions and version reporting
- search_files: planned_version|_version_after|plan_release|discover_planned|next_version @ tests — Find existing tests covering version planning
- search_files: _activate_release|status.*planned|"planned" @ tests — Find tests covering release activation
- read_file: tests/test_release_train.py — Read release version planning tests
- read_file: tests/test_next_release_selection.py — Read selection activation test setup
- read_file: tests/test_release_train.py — Read release finalization and plan version tests
- read_file: tests/test_release_train.py — Read additional release version tests
- search_files: planned @ tests/test_release_train.py — Check existing assertions on planned version
- search_files: planned_version|planned  @ tests — Check all planned_version test expectations
- read_file: tests/test_prerelease.py — Inspect prerelease tests using planned_version
- search_files: _select_next_release|process_releases|eligible_pending_task @ src/forgel/daemon.py — Inspect daemon cycle order for activation and work
- read_file: src/forgel/runtime_ops.py — Inspect release replan/cancel operations and status writes
- read_file: src/forgel/daemon.py — Read daemon cycle ordering of release processing and selection
- read_file: tests/test_next_release_selection.py — Read selection activation assertions to preserve behavior
- search_files: release.*pause|pause.*release|def pause|status.*=.*"paused" @ src/forgel — Find release pause/resume paths
- search_files: planned_version|release.*version|version.*release @ tests/test_release_train.py — Locate assertions on release versions in release train tests
- read_file: tests/test_release_train.py — Read the published-version-never-moves test
- read_file: tests/test_release_train.py — Read test setup/repo versions
- search_files: plan\.md|render_plan|discover_planned|Unreleased @ tests/test_release_train.py — Find tests around release plan rendering and unreleased versions
- read_file: tests/test_release_train.py — Read planned release status tests
- run: ['bash', '-lc', 'ls docs/program/releases | tail -5'] — Inspect current release records for version fields
- bash: grep -rl "planned_version" docs/program/releases | tail -5 — See existing release records with planned_version
- search_files: "planned_version" @ docs/program/releases — Inspect current release records for planned_version
- search_files: "version": "0\.10\.0 @ docs/program/releases — Check current release version records
- list_files — Inspect control layout
- search_files: prerelease\.assign|assign\(.*release|version_context @ src — Find prerelease assign and version context callers
- search_files: prerelease\.assign|version_context @ tests — Find prerelease assign tests
- read_file: src/forgel/runtime_ops.py — Read replan release status handling
- read_file: src/forgel/prerelease.py — Read finalize_versions version use
- search_files: plan_release\( @ src/forgel — Find planner call to plan_release
- read_file: src/forgel/release_train.py — Read release loading and sync helpers
- read_file: src/forgel/planner.py — Read planner release creation call
- read_file: src/forgel/release_train.py — Inspect other release status transitions in process_releases
- read_file: src/forgel/release_train.py — Read end of process_releases loop for planned releases
- search_files: "release_class" @ docs/program — Locate current release records
- run: ['find', 'docs/program/releases', '-maxdepth', '2', '-name', 'release.json'] — Locate current release records
- read_file: docs/program/releases/20261215193040356661_give-every-model-using-agent-native-tool-calling/release.json — Inspect current release record fields
- read_file: tests/test_release_train.py — Read test module helpers and constants
- read_file: tests/test_next_release_selection.py — Read daemon selection test for setup patterns
- edit_file: src/forgel/release_train.py — Add release-lifecycle helper that fixes versions at start of active work
- edit_file: src/forgel/release_train.py — Do not freeze a version at planning time
- edit_file: src/forgel/release_train.py — Keep recorded version aligned when the start-time value was not yet fixed
- edit_file: src/forgel/release_train.py — Fix a version on resume only when active work had not begun yet
- search_files: fix_release_versions @ src/forgel/release_train.py — Verify helper placement and resume call
- read_file: src/forgel/release_train.py — Verify resume version fixing condition
- edit_file: src/forgel/selection.py — Import release version fixing into release activation
- edit_file: src/forgel/selection.py — Fix release version when selected release becomes active
- edit_file: src/forgel/prerelease.py — Prefer the fixed release version over any planning-time value
- edit_file: src/forgel/prerelease.py — Prefer the fixed release version over any planning-time value in prompt context
- edit_file: src/forgel/agent.py — Do not present a planning-time value as the release version
- edit_file: src/forgel/runtime_model.py — Do not present a planning-time value as the release version
- search_files: planned_version @ src/forgel — Check remaining planned_version uses
- read_file: src/forgel/prerelease.py — Read assign final version lookup
- edit_file: src/forgel/prerelease.py — Prefer the fixed release version in alpha assignment
- read_file: src/forgel/release_train.py — Verify helper implementation
- search_files: def load\( @ src/forgel/product.py — Check product.load behavior without a product file
- read_file: src/forgel/product.py — Read product load implementation
- read_file: src/forgel/product.py — Read product load fallback
- search_files: def commit_control @ src/forgel/tasks.py — Check control commit behavior in tests
- read_file: src/forgel/tasks.py — Read commit_control implementation
- search_files: ^def process_model|^def render|^def main_chat @ src/forgel/runtime_model.py — Find runtime model public rendering entry
- read_file: src/forgel/runtime_model.py — Read runtime model rendering function signature
- read_file: src/forgel/runtime_model.py — Read process_model signature
- write_file: tests/test_release_version_timing.py — Add unit tests for release version timing at start of active work
- edit_file: tests/test_release_version_timing.py — Remove unused import
- run: ['python3', '-m', 'unittest', 'tests.test_release_version_timing', '-v'] — Run new release version timing tests
- edit_file: tests/test_release_version_timing.py — Import helper to render release repos
- edit_file: tests/test_release_version_timing.py — Render the release plan with its own tasks
- edit_file: tests/test_release_version_timing.py — Render the release plan with its own tasks
- edit_file: tests/test_release_version_timing.py — Render the release plan with its own tasks
- run: ['python3', '-m', 'unittest', 'tests.test_release_version_timing', '-v'] — Re-run release version timing tests
- run: ['python3', '-m', 'unittest', 'tests.test_release_train', 'tests.test_next_release_selection', 'tests.test_prerelease', 'tests.test_activity_stream', 'tests.test_runtime_model', 'tests.test_progress', 'tests.test_work_state'] — Check related release-lifecycle test modules for regressions
- run: ['grep', '-n', '^lint:', 'Makefile'] — Find repository lint command
- read_file: Makefile — Read lint command target
- edit_file: src/forgel/agent.py — Keep reporting surfaces outside the release-lifecycle change
- edit_file: src/forgel/runtime_model.py — Keep reporting surfaces outside the release-lifecycle change
- edit_file: tests/test_release_version_timing.py — Verify a never-started release is not presented as released or final
- run: ['python3', '-m', 'unittest', 'tests.test_release_version_timing', '-v'] — Re-run new tests after narrowing scope
