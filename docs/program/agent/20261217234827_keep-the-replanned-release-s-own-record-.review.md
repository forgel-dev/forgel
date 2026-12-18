# Task Review: Keep the replanned release's own record intact

- Task: `20261217234827_keep-the-replanned-release-s-own-record-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T00:23:54+00:00

## Summary

The task's own change (commit 242620e) makes release-plan recording update an existing release record in place instead of writing a fresh entry: identity, creation time, attached repositories, prior scope and the carried/superseded bookkeeping survive, the audit block is reset so the new plan is presented as awaiting audit, and the replan bookkeeping merge is now cumulative and duplicate-free. The added tests compare the recorded on-disk content of every surrounding release before and after a replan and assert the preserved release state. Commit 98c6182 is an owner-authored external commit touching planner, product, specs and runtime-model prompt wording about sizing and decomposition; it is unrelated to this specification and is not part of this task's own contribution. No tests were removed and QA reports the repository and environment gates passing.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/release_train.py`
- `src/forgel/runtime_ops.py`
- `tests/test_confined_replan.py`
- `src/forgel/planner.py`
- `src/forgel/product.py`
- `src/forgel/runtime_model.py`
- `src/forgel/specs.py`

## Requirements

- AC-1: After a replan of one release, listing releases yields the same count and the same release identities as before, with the replanned release present exactly once.: pass — The in-place branch of plan_release reuses the existing record id instead of creating a new one, so list_releases returns the same set; the new test asserts the id list is identical before and after and that the replanned id appears exactly once.
- AC-2: A release that had repositories attached before the replan still shows exactly those repositories after it.: pass — The existing 'repos' mapping is carried over unchanged (only setdefault is applied, never rebuilt); the test asserts the stored repos mapping after the replan equals the mapping attached before it.
- AC-3: A release replanned while it had completed tasks carried into the new plan still lists those tasks as completed with their recorded results.: pass — carried_tasks is merged rather than overwritten and carried tasks are re-appended to the active task order; the test asserts the carried task is still 'done' with its recorded result summary and is moved onto the new plan_id.
- AC-4: A release that had tasks superseded by an earlier plan still records those tasks as superseded after the replan, together with any tasks the new plan supersedes.: pass — _release_replan now seeds the list from the already recorded superseded_tasks and appends the newly superseded ids with de-duplication, preserving earlier entries.
- AC-5: The requirements the owner added during the replan are present in the replanned release's new plan.: pass — The job keeps the full replanned record (the added requirement reaches request and release scope) and the test asserts the added requirement text appears both in the release request and in the release scope functionality alongside the original scope.
- AC-6: The active plan shown for the release is the new plan, and tasks of the replaced plan that the new plan neither carries nor supersedes are not listed in it.: pass — plan_id is replaced and the active task list is rebuilt from the new plan's tasks plus the carried completed tasks; the test asserts the stored plan_id differs from the old one and that the abandoned plan's task is not in the active plan.
- AC-7: A release replanned after an audit showed no audit outcome for the new plan and is presented as awaiting audit of its new change set.: pass — The audit block is reset to zero rounds with empty verdict, summary, report and task ids and status is set to planned; the test asserts the cleared fields and that the rendered plan shows the audit as not run.
- AC-8: A release replanned after being audited or published is never shown as audited or published for the new plan unless a new audit of the new change set ran and passed.: pass — A previously recorded passing audit (rounds, verdict, summary, report and findings) is fully discarded by the in-place rewrite and the release is re-marked planned, so the new plan carries no inherited audit verdict; the test asserts verdict/summary/report are empty and leftover findings are gone, and the publication path is never invoked by the replan itself.
- AC-9: Comparing every other release's stored state before and after the replan shows identical content; any difference fails the comparison.: pass — The test snapshots the recorded file content of every release directory other than the replanned one and asserts strict equality after the operation, plus equality of the parsed other release; a plain equality assertion fails on any difference.
- AC-10: No release other than the replanned one is created, removed or renumbered by the replan.: pass — Only the addressed release file is written, and the test asserts the ordered release id list is unchanged and that the surrounding release directories are byte-identical afterwards.
- AC-11: The observable comparison fails when any content of another release's stored state differs after a replan and passes when the surrounding releases are unchanged.: pass — The comparison is a direct equality assertion over recorded on-disk content keyed by release directory and relative file path, so any content change is a failure; with the confined update the surrounding releases are unchanged and the comparison passes.
- AC-12: The observable verification shows the replanned release keeps its attached repositories, carried completed tasks and superseded-task bookkeeping, and that the release identity and the release set are unchanged, so a replan cannot be mistaken for a new release.: pass — The added test asserts in one flow the unchanged release list and id, the preserved creation time and attached repositories, the still-done carried task with its result, the retained superseded-task record, and the reset audit state, so a replaced or newly created entry would fail the check.

## Blocking

- none

## Test Removals

- none


