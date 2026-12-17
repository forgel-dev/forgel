# Task Review: Compute the planned version when active work on the release begins

- Task: `20261217191009_compute-the-planned-version-when-active-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T19:46:16+00:00

## Summary

The change fixes a release's version at the moment active work on it begins, deriving it from the latest version actually published in each repository at that moment and ignoring any version recorded during planning. Planning no longer freezes a version, activation (next-release selection start and resume of a release that had no fixed version yet) computes it once, and every later consumer (pre-release alpha assignment, version context, finalize, release rendering) reads the fixed value. The new test module covers the fresh-plan case, the case where a newer version was published between planning and start, the planned-but-never-started release, version stability under a later published tag across the whole release lifecycle, pause/resume, and the no-model/no-owner-step requirement; the change stays inside release-lifecycle modules and introduces no attempt cap or documentation-reading check.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/prerelease.py`
- `src/forgel/release_train.py`
- `src/forgel/selection.py`
- `tests/test_release_version_timing.py`

## Requirements

- FR-1: version determined from the actual latest version at the moment active work on the release begins: pass — fix_release_versions recomputes each repository's version from the repository's current latest published version at activation; test_active_work_begins_with_the_version_from_the_latest_available shows 1.2.3 -> 1.3.0 at activation.
- FR-2: a planning-time value is never authoritative once active work begins: pass — Activation overwrites both planned_version and version with the freshly derived value, ignoring any stored planning value; plan_release no longer freezes a version at planning time.
- FR-3: a newer published version between planning and start is reflected: pass — test_a_newer_published_version_replaces_the_planning_value: stale 1.3.0 in the record, tag 1.5.0 published, release starts at 1.6.0 with base 1.5.0.
- FR-4: no owner action and no extra planning/approval step: pass — The determination runs inside activation with no model call; the test drives activation with a model client that raises on any request.
- FR-5: one fixed version reported and recorded for the remainder of the release: pass — version is written at activation and is the value preferred by prerelease assignment/version_context and preserved through finalize; the lifecycle test shows a later published tag does not change it and the final tag is v1.3.0.
- FR-6: pause and resume do not recompute the fixed version: pass — resume_release only recomputes when no repository version is fixed, so a paused release that already fixed its version keeps it.
- FR-7: a release that never begins active work publishes/records no version: pass — version stays empty until activation and no tag is created; the planned-release test confirms no released/final presentation of a planning-time value.
- FR-8: change confined to the part of the product owning release-lifecycle behaviour: pass — Only release_train, the release versioning/prerelease module and the release activation path in selection are touched, plus the new test module.
- FR-9: no hard limit, retry counter or attempt cap interrupting the loop: pass — The diff adds no counter, cap or early stop; activation simply computes the version and continues.
- FR-10: existing decisions and release rules remain in force: pass — Version format, immutability of published tags, audit-before-finalize alpha replacement and runtime-owned assignment are untouched.
- FR-11: the current release's existing tasks remain present and unchanged: pass — No task records or other tasks' work are modified by this change.
- AC-1 to AC-4: start-of-active-work outcomes and no extra step: pass — Covered by the fresh-plan, newer-published-version, planning-record-overwritten and no-model assertions in tests/test_release_version_timing.py.
- AC-5 and AC-6: fixed version stable for the rest of the release, including pause and resume: pass — Lifecycle test publishes a later tag mid-release and checks the record, the prompt context, the final record and the pushed final tag all stay 1.3.0; resume path is guarded against recomputation.
- AC-7: a release that never starts shows no published version: pass — Asserted for version, tag and release rendering on a planned, never-activated release.
- AC-8 (review-only): no attempt cap, existing tasks intact, scope limited to release lifecycle: pass — Confirmed by reading the attributed diff: only release-lifecycle modules and one new unit test module; no cap, no documentation-reading test, no other tasks touched.

## Blocking

- none

## Test Removals

- none


