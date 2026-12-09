# Task Review: Release audit: Escalated files outside a task's change set are routed to the task whose recorde

- Task: `20261209140432_release-audit-escalated-files-outside-a-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-09T14:20:50+00:00

## Summary

The attributed change is a coherent, self-contained improvement to escalation routing. It strengthens the recorded ownership evidence so a recorded directory owns the paths beneath it (with or without a trailing slash), keeps an exact path match above a containing directory and the most recently created task above older equal claims, forbids a terminal task — including the escalating task itself — from owning a leftover path, clears a recorded hold when ownership is decided while keeping its reason in a hold history, and now persists the cleared result for an owner that is already running. Each of these behaviours is covered by task-record-level tests in tests/test_escalation_routing.py (directory ownership, exact-over-directory, recency, finished/foreign exclusion, failed owner resume with last_failure, review owner losing acceptance, running owner taking the path without restart, held owner becoming eligible), and the milestone-continuation criterion is exercised in tests/test_planner.py. Routing stays part of the escalating task's completion, an unowned path still produces exactly one new pending task, a path whose change is gone is dropped and recorded with an empty destination, and no unrelated, temporary or debug file is committed. Deterministic gates (local + environment.yaml QA, task test command) passed and no test was removed or weakened.

## Requirements

- An owner is identified from recorded evidence only: an unfinished task owns a leftover path when its recorded change set, or the work it carried over, names that path or a directory containing it.: pass — _owns reads carry_over.files and result.files_changed and now treats a recorded entry as covering everything beneath it (`item.rstrip('/') + '/'`).
- A finished or cancelled task never becomes the owner of a leftover path.: pass — _owner filters terminal statuses, and route_escalated_files additionally refuses self-ownership when the escalating task is already terminal (source_open).
- A leftover path is never given to a task of a different repository of the same project.: pass — repo_id mismatch is skipped in _owner and covered by test_a_finished_or_foreign_task_never_owns_the_path.
- When several unfinished tasks could own a path, an exact match of the recorded path wins over a directory that merely contains it, and among equally strong candidates the most recently created task wins.: pass — Selection key is (exact ownership, created_at, enumeration order); tests cover exact-over-directory and recency.
- The owner records the routed path as work it carries over together with the task that path came from, so the origin of every routed path stays visible.: pass — _add_owned_paths appends the path to carry_over.files and the source id to carry_over.from_tasks.
- The owner resumes from implementation whatever state it was in: a failed owner keeps its previous failure as history, a task under review loses its pending acceptance, a running task simply takes the path.: pass — failure moves to last_failure, acceptance is dropped for a review owner, resume_stage is set for restarting owners, and a running owner gets its result persisted without a restart; all three are tested.
- A hold recorded against the owner from an earlier state is cleared when ownership is decided, and the reason stays visible as history.: pass — _release_hold records a hold_history entry (reason, held_by, cleared) and removes blocked_by before the owner is returned to pending; eligibility is asserted through eligible_pending_task.
- The escalating task stops listing a routed path as outstanding, records where the path went, and is accepted once nothing it left behind is still outstanding.: pass — _drop_escalations removes the routed entries and appends escalation_routes with the destination; _settle_source accepts only when nothing outstanding remains dirty.
- A leftover path no unfinished task owns becomes exactly one new pending task carrying that path, whose stated work is derived from the outstanding change, and the escalating task stops waiting for it.: pass — The unowned branch still creates a single pending carry-over task with a written specification, as asserted by the existing and new tests.
- A leftover path whose change is no longer present in its repository is released without a new task and recorded as routed nowhere.: pass — Only dirty paths are routed; a released path gets an escalation_routes entry with an empty destination, and the escalating task settles.
- Routing happens as part of the escalating task's completion, before acceptance or a controlling decision, and never waits for a hold, a pause, an approval or another task finishing.: pass — Routing is invoked from the completion path and is unconditional; it is the decision that itself lifts any recorded hold.
- No recorded marker and no plan note can park routed work; a task holding routed files is eligible like any other pending task.: pass — The held-owner case is driven to pending with blocked_by removed and is asserted eligible to run; no code path consults a plan note to defer a scheduled task.
- A task that stops no longer holds the rest of its milestone, and the milestone's recorded scope is unchanged.: pass — Milestone state keeps pending work runnable after a failed/paused/blocked task (plan_status treats any pending task as runnable), task records keep their own stated work and reason, and the new test in tests/test_planner.py exercises this.
- A routed file ends up inside the completed change set of the task that owns it.: pass — The owner is resumed from implementation with the path in its carried work, so its own completion commits it; verified through the resumed owner's record and the source's escalation route.
- The change is coherent, includes every file it needs, and excludes unrelated, temporary, debug or generated files; no test is weakened or removed.: pass — Only escalation_routing.py and the two test modules are committed, the tests assert observable task records, and no test removal was detected.

## Blocking

- none

## Test Removals

- none


