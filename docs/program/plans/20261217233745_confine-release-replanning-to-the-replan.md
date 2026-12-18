# Plan: Confine release replanning to the replanned release

- Plan: `20261217233745_confine-release-replanning-to-the-replan`
- Project: `forgel-1d2bf685`
- Created: 2026-12-17T23:48:27+00:00
- Tasks: 4
- Release: 1 of 4 — Confine release replanning to the replanned release
- Release scope: Make `release_replan` local to one release only: no sizing run and no recalculation or change of the product description, the roadmap, other requests' sizing or any other release; requirements the owner adds during a replan belong to the replanned release and enter its new plan; roadmap entries and other sizings stay untouched, with tests proving the surrounding state is unchanged after a replan.

## Notes

Product intent:
The owner wants three things from the product. Release replanning must be a local, contained operation on one release, so that refining a running release never creates new plans, reshuffles the roadmap or disturbs the product description and other releases. Every model-using role of the studio must speak to the model through its native tool-calling capability the same way the coding agent does, so no role depends on the model guessing JSON or markup in plain text, while models and services without that capability still work. And installing the engine or the client must give a self-contained installation that carries its own dependencies, including the GitHub integration and token counting, so a fresh machine works right after install with no manual setup.

User experience:
The owner replans a running release by adding requirements to it and sees only that release's plan change: no sizing step, no roadmap edit, no change to the product description or to other releases. The owner watches the studio work and sees each role — from turning a request into work through audit, review and release — act through the model's declared actions instead of emitting markup in text, and sees a declared end-to-end check catch any role that regresses to markup or free-text JSON. The owner runs the engine and client installer on a machine whose system Python has none of the product dependencies, opens a new terminal session, and the engine, the client and the daemon all work without any manual dependency or environment step.

Roadmap:
- Confine release replanning to the single replanned release: no sizing, no roadmap, product-description or other-release change, and the owner's added requirements enter the new plan of that release.
- Give every remaining model-using role native tool calling with stage-specific actions, structured execution, JSON/text fallback, per-role tests, and a declared real-run check that fails when a role falls back to tool markup or JSON in free text.
- Make the engine and client installation self-contained: all dependencies installed into a dedicated environment by the installer, every installed executable and launcher (engine, client, daemon) switched to it, nothing relying on system Python or globally installed packages.
- Verify the new behaviour end-to-end in the declared real-run scenarios: a confined replan, roles using native calls in a real run with the regression check failing on fallback, and a fresh install working from a new terminal session.

Release sizing (binding): the request is several releases. Plan only its first release: Confine release replanning to the replanned release — Make `release_replan` local to one release only: no sizing run and no recalculation or change of the product description, the roadmap, other requests' sizing or any other release; requirements the owner adds during a replan belong to the replanned release and enter its new plan; roadmap entries and other sizings stay untouched, with tests proving the surrounding state is unchanged after a replan.. The later releases are already sized and are out of scope for this plan; they must not become tasks.

Release 1 of the sized request only: confining release replanning to the replanned release. The engine repository `main` already carries everything a replan touches: `runtime_ops._release_replan` calls `ProjectAgent.refresh_request` and `planner.plan_project`, and `plan_project` runs the product agent refresh, then `product.size` (which records sizing and rewrites the roadmap's later releases via `_record_releases`) before `plan_release` rewrites the single release record. So all work lives in `main`; the client repository `code` only forwards the user's message and is untouched. Ordering: a confined planning mode first (the planner is the place where sizing, product refresh and roadmap recording happen), then keeping the release record update in place so the replanned release's own fields survive, then wiring the `release_replan` operation onto that path so the surrounding state is provably unchanged, and finally the declared real-run scenario that fails on regression. Assumptions recorded for later specification: the owner's added requirements during a replan are the binding scope of the replanned release; completed tasks of that release stay completed and other releases' records, request documents, product description, roadmap and sizing stay byte-identical; documentation is text judged by review, so no task asks for a documentation test. The declared end-to-end suite already contains release-session scenarios, so the verification extends one of them rather than inventing a new surface, and its assertions must be deterministic with state reset between scenarios per the project's e2e rules.

## Release review findings

task 0 [completeness]: Task 0 claims behaviour that task 1 owns and delivers later. Task 0 requirement R8 ('The replanned release remains the same release with its own record preserved: updating its plan keeps the release's existing identity, state and recorded fields instead of replacing them with a new release's record') and acceptance A5 ('the release is the same release with its existing recorded fields intact'), plus the scope bullet 'Preservation of the replanned release's own record and of the tasks already completed for it', are exactly the deliverable of task 1 ('Replanning an existing release updates that release's existing stored state in place and never creates a new release entry'). Task 1 follows task 0 in the planned order, so task 0 cannot satisfy A5 when it is verified, and record preservation is claimed by two tasks.; task 2 [completeness]: Task 2 requires and claims the declared real-run scenario assertions that task 3 solely delivers. Task 2 requirement 8 ('The declared real-run release session scenario that replans a release shows the owner's added requirement in the replanned release's new plan while the surrounding state is unchanged, and fails when any of that surrounding state changes'), acceptance 7 and the scope bullet 'A declared real-run release session scenario covers a confined replan and fails when the surrounding state changes' duplicate task 3, whose whole purpose is that scenario, while task 3 states the confined replanning behaviour is delivered by the other tasks and that it itself adds verification only. Task 3 runs after task 2, and the existing `release_lifecycle` scenario that task 2 declares in its e2e list does not assert a replan yet (task 3 problem: 'none drives a replan through the real studio'), so task 2's acceptance 7 can pass while the criterion it states is not exercised at all during task 2.

## Release review

The release review found the set sufficient. Covered requirements: 11.

## Repositories

- none

## Backlog

1. `20261217234827_add-a-confined-replanning-mode-to-the-pl` Add a confined replanning mode to the planner
   - repo: main
   - spec: `docs/program/specs/20261217234827_add-a-confined-replanning-mode-to-the-pl.md`
   - summary: Planning a release that is being replanned must not start a volume sizing, must not run the product agent's description refresh, and must not recalculate or rewrite the roadmap, the product description or another request's sizing. The planner works only from the replanned release and the owner's added requirements, which become part of that release's scope. Needed because `plan_project` currently calls the product agent refresh, then sizing (which records sizing and the later releases on the roadmap) on every plan, so any replan mutated the roadmap and the product record. Delivered together with unit tests proving the product record, roadmap and sizing are unchanged by a replan plan.

2. `20261217234827_keep-the-replanned-release-s-own-record-` Keep the replanned release's own record intact
   - repo: main
   - spec: `docs/program/specs/20261217234827_keep-the-replanned-release-s-own-record-.md`
   - summary: Recording the new plan of a replanned release must update that one release in place: its existing repositories, carried completed tasks and superseded-task bookkeeping survive, its audit state resets for the new change set, and no other release's record is touched. Needed because the release record creation currently writes a fresh record, which would discard the release's own accumulated state and would make a replan indistinguishable from a new release. Delivered with unit tests proving another release's record is byte-identical after a replan.

3. `20261217234827_confine-the-release-replan-operation-to-` Confine the release replan operation to its release
   - repo: main
   - spec: `docs/program/specs/20261217234827_confine-the-release-replan-operation-to-.md`
   - summary: The runtime operation that replans a release must exercise only the confined path: no sizing run, no product-description or roadmap change, no request document rewritten, and the owner's added requirements enter the new plan of that same release. Needed because the operation currently refreshes the request record and runs the full planning path, which is what disturbed the product description, sizing and other releases. Delivered with tests that snapshot the product description, roadmap, sizing, request documents and every other release before the replan and prove them unchanged afterwards, while the replanned release's plan contains the added requirements.

4. `20261217234827_verify-confined-replanning-in-a-declared` Verify confined replanning in a declared real-run scenario
   - repo: main
   - spec: `docs/program/specs/20261217234827_verify-confined-replanning-in-a-declared.md`
   - summary: One of the declared end-to-end scenarios must drive a release replan through the real runtime and fail if the surrounding state changes: the product description, roadmap, sizing and other releases stay the same, the replanned release's new plan carries the owner's added requirements, and nothing is resized. Needed so the behaviour is proven by the real run the release audit executes, not only by unit tests. The scenario must have a deterministic, reliably verifiable outcome and reset its state between scenarios.

