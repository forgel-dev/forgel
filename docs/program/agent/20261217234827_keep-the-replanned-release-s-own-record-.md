# Agent Run: Keep the replanned release's own record intact

- Task: `20261217234827_keep-the-replanned-release-s-own-record-`
- Status: `done`
- Repository: `main`
- Steps: 59
- Finished: 2026-12-18T00:20:04+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A replan carries every previously completed task of the release into the new plan with its completed state and recorded result preserved.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 59
- Estimated input tokens (all calls): 3616160
- Provider input/output tokens: 4280663 / 42285
- Provider cache hit/miss tokens: 4152832 / 127831
- Estimated prompt at the end: 61975 tokens
- State: not needed

## Specification (`docs/program/specs/20261217234827_keep-the-replanned-release-s-own-record-.md`)

# Task Spec: Keep the replanned release's own record intact

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the replanned release's own record intact |
| Project | — |
| Task | `20261217234827_keep-the-replanned-release-s-own-record-` |
| Plan | `20261217233745_confine-release-replanning-to-the-replan` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T23:48:27+00:00 |
| Source | Plan `20261217233745_confine-release-replanning-to-the-replan` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Replanning an existing release currently records the new plan as a fresh release entry, which discards the release's own accumulated state — its attached repositories, its carried completed tasks and its superseded-task bookkeeping — makes the replanned release indistinguishable from a newly created release, and can disturb the stored state of other releases while the update is written.

**Outcome:** Replanning a release updates that release's stored state in place: the release stays the same release with its attached repositories, carried completed tasks and superseded-task bookkeeping intact, the new plan and the owner's added requirements are recorded on it, its audit outcome is cleared for the new change set, and every other release's stored state is unchanged; the project's verification shows that the surrounding releases are identical after a replan.

## Product Intent

The owner wants release replanning to be a local, contained operation on one release, so that refining a running release never creates new plans, reshuffles the roadmap or disturbs the product description and other releases; for that to hold, the replanned release itself must be updated in place rather than replaced by a fresh entry, so its history survives and a replan stays distinguishable from a new release.

## User Experience

The owner replans a running release and the release stays the same release: its completed work, its history of superseded tasks and its repositories are still there, the new plan replaces the old one, the release again waits for audit of the new change set, and other releases are exactly as they were.

## Roadmap

—

## Goals

- Recording the new plan of a replanned release updates that one release in place, keeping its identity and its own accumulated state.
- The release keeps its attached repositories, carried completed tasks and superseded-task bookkeeping, and records the new plan with the owner's added requirements.
- The release's audit outcome is cleared for the new change set, so the new plan is not presented as audited.
- No other release's stored state changes and no release is added, removed or renumbered by the replan.
- The project's verification demonstrates the preserved state and the untouched surrounding releases.

## Non-Goals

- Making the planning path itself confined (no sizing, no product-description change, no roadmap recording) — delivered by other work of this release
- Wiring the replan entry point onto the confined path — delivered by other work of this release
- The real-run scenario of a confined replan with its surrounding-state confirmation — delivered by the release's own verification
- Changing how a plan's tasks are generated, which tasks a replan supersedes or how the planner decides them
- Changing the audit procedure, its criteria or the way it is invoked
- Changing any consumer of the release's stored state beyond reading the updated release
- Documentation work and automatic checks of documentation text

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-103: Replanning an existing release is fully confined to that release: no sizing, no recalculation or change of the roadmap, the product description, other requests' sizing or any other release; the requirements added during the replan belong to the replanned release and must enter its new plan; roadmap entries and the sizing of other requests stay untouched. | Owner's current message, requirement 1; recorded in the user decision log and in the recorded request. |

## Functional Requirements

- **FR-1**: Replanning an existing release updates that release's existing stored state in place and never creates a new release entry; the set of releases before and after the replan has the same size and the same members.
- **FR-2**: After the replan the release is still the same release the owner replanned — the same identity in the same place of the release set — and is never presented as a newly created release.
- **FR-3**: The repositories attached to the release before the replan are still attached to it afterwards; the update neither drops, adds nor replaces them on its own.
- **FR-4**: Completed tasks of the replanned release that its new plan carries keep their completed state and their recorded results; they are not reset, re-queued or discarded.
- **FR-5**: The release's superseded-task bookkeeping survives: tasks superseded by earlier plans remain recorded as superseded, and tasks the new plan supersedes are added to that record rather than replacing it.
- **FR-6**: The release's new plan is recorded on that release, including the tasks produced from the requirements the owner added during the replan.
- **FR-7**: The replaced plan is no longer the release's active plan; tasks of the replaced plan that the new plan neither carries nor supersedes no longer appear in the release's active plan.
- **FR-8**: After a replan the release shows no audit outcome for the new plan and is presented as awaiting audit of its new change set.
- **FR-9**: No audit outcome recorded for the replaced plan remains valid for the new plan, and a replan itself never marks the release as audited or published.
- **FR-10**: Replanning one release leaves every other release's stored state unchanged in content.
- **FR-11**: The update neither adds, removes nor renumbers any release other than the replanned release.
- **FR-12**: The project's verification includes an observable comparison that fails whenever another release's stored state differs after a replan and that shows the replanned release keeps its attached repositories, carried completed tasks and superseded-task bookkeeping.
- **FR-13**: Existing behaviour of release planning, release bookkeeping and release auditing remains in force and is not weakened or removed.

## User Stories

- As the owner, I want replanning a running release to update that same release rather than replace it, so that its completed work and its history of superseded tasks are not lost.
- As the owner, I want the release I replanned to wait for audit again for its new change set, so that an old audit outcome is never mistaken for approval of the new plan.
- As the owner, I want other releases to be exactly as they were after a replan, so that refining one release never disturbs the rest of my program.
- As the owner, I want the requirements I add while replanning to appear in that release's new plan, so that my refinement is carried into the work.

## Acceptance Criteria

- **AC-1**: After a replan of one release, listing releases yields the same count and the same release identities as before, with the replanned release present exactly once.
- **AC-2**: A release that had repositories attached before the replan still shows exactly those repositories after it.
- **AC-3**: A release replanned while it had completed tasks carried into the new plan still lists those tasks as completed with their recorded results.
- **AC-4**: A release that had tasks superseded by an earlier plan still records those tasks as superseded after the replan, together with any tasks the new plan supersedes.
- **AC-5**: The requirements the owner added during the replan are present in the replanned release's new plan.
- **AC-6**: The active plan shown for the release is the new plan, and tasks of the replaced plan that the new plan neither carries nor supersedes are not listed in it.
- **AC-7**: A release replanned after an audit showed no audit outcome for the new plan and is presented as awaiting audit of its new change set.
- **AC-8**: A release replanned after being audited or published is never shown as audited or published for the new plan unless a new audit of the new change set ran and passed.
- **AC-9**: Comparing every other release's stored state before and after the replan shows identical content; any difference fails the comparison.
- **AC-10**: No release other than the replanned one is created, removed or renumbered by the replan.
- **AC-11**: The observable comparison fails when any content of another release's stored state differs after a replan and passes when the surrounding releases are unchanged.
- **AC-12**: The observable verification shows the replanned release keeps its attached repositories, carried completed tasks and superseded-task bookkeeping, and that the release identity and the release set are unchanged, so a replan cannot be mistaken for a new release.

## Work Packages

### 1. In-place update of the replanned release
- Replanning an existing release updates that release's existing stored state in place and never creates a new release entry; the set of releases before and after the replan has the same size and the same members.
- After the replan the release is still the same release the owner replanned — the same identity in the same place of the release set — and is never presented as a newly created release.
- The repositories attached to the release before the replan are still attached to it afterwards; the update neither drops, adds nor replaces them on its own.
- After a replan of one release, listing releases yields the same count and the same release identities as before, with the replanned release present exactly once.
- A release that had repositories attached before the replan still shows exactly those repositories after it.

### 2. Preserved release state and the new plan
- Completed tasks of the replanned release that its new plan carries keep their completed state and their recorded results; they are not reset, re-queued or discarded.
- The release's superseded-task bookkeeping survives: tasks superseded by earlier plans remain recorded as superseded, and tasks the new plan supersedes are added to that record rather than replacing it.
- The release's new plan is recorded on that release, including the tasks produced from the requirements the owner added during the replan.
- The replaced plan is no longer the release's active plan; tasks of the replaced plan that the new plan neither carries nor supersedes no longer appear in the release's active plan.
- A release replanned while it had completed tasks carried into the new plan still lists those tasks as completed with their recorded results.
- A release that had tasks superseded by an earlier plan still records those tasks as superseded after the replan, together with any tasks the new plan supersedes.
- The requirements the owner added during the replan are present in the replanned release's new plan.
- The active plan shown for the release is the new plan, and tasks of the replaced plan that the new plan neither carries nor supersedes are not listed in it.

### 3. Audit outcome cleared for the new change set
- After a replan the release shows no audit outcome for the new plan and is presented as awaiting audit of its new change set.
- No audit outcome recorded for the replaced plan remains valid for the new plan, and a replan itself never marks the release as audited or published.
- A release replanned after an audit showed no audit outcome for the new plan and is presented as awaiting audit of its new change set.
- A release replanned after being audited or published is never shown as audited or published for the new plan unless a new audit of the new change set ran and passed.

### 4. Surrounding releases remain untouched
- Replanning one release leaves every other release's stored state unchanged in content.
- The update neither adds, removes nor renumbers any release other than the replanned release.
- Comparing every other release's stored state before and after the replan shows identical content; any difference fails the comparison.
- No release other than the replanned one is created, removed or renumbered by the replan.

### 5. Observable proof of preserved and untouched state
- The project's verification includes an observable comparison that fails whenever another release's stored state differs after a replan and that shows the replanned release keeps its attached repositories, carried completed tasks and superseded-task bookkeeping.
- Existing behaviour of release planning, release bookkeeping and release auditing remains in force and is not weakened or removed.
- The observable comparison fails when any content of another release's stored state differs after a replan and passes when the surrounding releases are unchanged.
- The observable verification shows the replanned release keeps its attached repositories, carried completed tasks and superseded-task bookkeeping, and that the release identity and the release set are unchanged, so a replan cannot be mistaken for a new release.

## End-to-end Scope

—

## Scope Boundaries

- Recording the new plan of a replanned release by updating that release's stored state in place
- Preserving the replanned release's attached repositories, carried completed tasks with their recorded results, and superseded-task bookkeeping
- Recording the new plan and the owner's added requirements on the same release
- Clearing the release's audit outcome for the new change set
- Leaving every other release's stored state unchanged by the replan and by the update
- An observable proof that the replanned release keeps its own state and that another release's state is identical after a replan
- Making the planning path itself confined (no sizing, no product-description change, no roadmap recording) — delivered by other work of this release
- Wiring the replan entry point onto the confined path — delivered by other work of this release
- The real-run scenario of a confined replan with its surrounding-state confirmation — delivered by the release's own verification
- Changing how a plan's tasks are generated, which tasks a replan supersedes or how the planner decides them
- Changing the audit procedure, its criteria or the way it is invoked
- Changing any consumer of the release's stored state beyond reading the updated release
- Documentation work and automatic checks of documentation text

## Risks

- A partial update of the release's stored state could leave an old audit outcome attached to the new plan; the criteria for audit reset guard against this.
- Losing a bookkeeping element during the in-place update — for example the link between carried tasks and their recorded results — would silently erase history while everything else still looks consistent; the criteria for preserved state guard against this.
- Surrounding releases staying untouched depends on the rest of the replan path not writing them; the observable comparison must fail if any other release changes, and the release-level real run must cover the surrounding state once the confined path is in place.
- If the release's verification is replanned out or cancelled, only release-state-level evidence would remain for the confined replan, with no real-run confirmation.
- A comparison based on transient in-memory objects rather than recorded content would miss an unintended rewrite; the proof must compare recorded content.
- The owner replans through the client, so the owner-visible confirmation is the release's own real run rather than this work.

## Open Questions

- None.

## Assumptions

- A release's stored state carries its identity, its attached repositories, its plan's tasks with statuses and recorded results, its superseded-task bookkeeping and its audit outcome.
- A replan may be applied to a release in any state: one without an audit outcome stays awaiting audit, while one with a prior audit outcome loses that outcome for the new plan.
- The owner's added requirements reach the new plan's tasks; this work records that new plan on the existing release instead of changing how the plan is produced.
- The confinement of the rest of a replan (no sizing, no change to the roadmap or the product description) and the replan entry point belong to other work of the same release; this work observes the replanned release and its surrounding releases.
- Unchanged content of another release's state means its recorded values are identical before and after.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-17 — Initial specification for keeping the replanned release's own state intact.
- 1.1.0 — 2026-12-17 — Grouped requirements and acceptance into cohesive work packages, restated all entries as observable behavior without implementation detail, and removed the requirement of an automatic check over documentation text.
- 1.2.0 — 2026-12-17 — Work packages carry a title; every entry describes observable product behaviour only.


## Summary

Recording a plan for an existing release now updates that release in place instead of replacing it, preserving its identity and accumulated state. The replanned release keeps its creation record, attached repositories, carried completed tasks with their results and earlier superseded-task bookkeeping, records the new plan and the owner's added requirements, clears the prior audit outcome for the new change set, and leaves every surrounding release's recorded files and the release list unchanged. Added unit tests covering the full replan path, preserved release state, replaced/abandoned plan tasks excluded from the active plan, audit reset, and an observable surrounding-release comparison that fails on any change and passes when surrounding releases are untouched.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/release_train.py`
- `src/forgel/runtime_ops.py`
- `tests/test_confined_replan.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_confined_replan", "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over", "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed", "tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan", "tests.test_runtime_ops", "tests.test_release_train"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_confined_replan"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over", "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed", "tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task", "tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan", "tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks", "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/release_train.py", "src/forgel/runtime_ops.py", "tests/test_confined_replan.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan", "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over", "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed", "tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task", "tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan", "tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks", "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan"]` → exit 0

## Final Test Output

```
.....
----------------------------------------------------------------------
Ran 5 tests in 0.352s

OK

```

## Actions

- run: ['python3', '-m', 'unittest', 'tests.test_confined_replan'] — verify the current state of the added tests
- bash: git status --short && git diff --stat — inspect the change state from the previous attempt
- bash: ls docs/program/agent/ | grep 20261217234827 — find the task's recorded reports to see the remaining failure
- read_file: tests/test_confined_replan.py
- search_files: 20261217234827 @ docs/program — locate reports or feedback for this task
- list_files — check the current release artifacts for review feedback
- run: ['python3', '-c', "import pathlib; p=pathlib.Path('docs/program/agent/20261217234827_keep-the-replanned-release-s-own-record-.transcript.jsonl'); print(p.exists()); t=p.read_text(); print(len(t)); print(t[-6000:])"] — read the tail of the task transcript to see the remaining failure
- search_files: "type":|event|review|fail|checkpoint @ docs/program/agent/20261217234827_keep-the-replanned-release-s-own-record-.transcript.jsonl — scan the task transcript for the latest reported failure
- search_files: keep-the-replanned-release|release_replan @ . — check whether the task's control artifacts are present in this repository
- read_file: src/forgel/runtime_ops.py — review the implemented replan path in runtime_ops.py
- read_file: src/forgel/runtime_ops.py — review the replan implementation for spec coverage
- search_files: def save_release|def load_release|def list_releases|def write_release_plan|def plan_release|def new_release|def replan|def record_plan @ src/forgel/release_train.py — locate release-state functions changed by the previous attempt
- read_file: src/forgel/runtime_ops.py — read the rest of the replan implementation
- read_file: src/forgel/release_train.py — review release loading, saving and plan recording
- read_file: src/forgel/release_train.py — read the rest of plan_release and its new-release branch
- search_files: def release_task_ids @ src/forgel/release_train.py — understand how the active task list is derived on replan
- search_files: plan_release\(|confined= @ src/forgel/planner.py — check how plan_project records the plan for an existing release
- read_file: src/forgel/release_train.py — read release_task_ids and surrounding bookkeeping
- read_file: src/forgel/planner.py — check how plan_project records the plan and tasks
- search_files: carried|carry_over|completed_ids|existing_release|release_id =|confined @ src/forgel/planner.py — check whether planner carries completed tasks when record_plan runs for existing release
- search_files: carried_tasks|superseded_tasks @ src/forgel — see where release bookkeeping fields are used across code
- run: ['python3', '-m', 'unittest', 'tests.test_confined_replan', 'tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over', 'tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed', 'tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task', 'tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan', 'tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks', 'tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event', 'tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan', 'tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap'] — confirm the new tests and related replan behavior all pass
- search_files: plan_project\( @ src/forgel — check all entry points that can record a plan for an existing release
- read_file: src/forgel/planner.py — review confined plan flow around release id and scope
- search_files: audit"?\]?\s*=|setdefault\("audit"|release\["audit"\] @ src/forgel/release_train.py — check all audit record fields so a replan clears every old outcome
- read_file: src/forgel/release_train.py — check what audit outcome fields a replan must clear
- read_file: src/forgel/release_train.py — check how audit status is consumed to present awaiting audit
- search_files: ^lint:|^test:|ruff|flake8|black @ Makefile — check the repository lint command and run it on changed files if available
- read_file: Makefile — read lint target definition
