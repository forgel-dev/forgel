# Task Review: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T17:54:32+00:00

## Summary

I re-examined the attributed change and the disputed finding. The blocking finding rested on the net-change range for src/forgel/client_cli.py, which spans commits that landed between this task's attempts; the attributable commit-level diff of client_cli.py is limited to prepending the sizing statement to the plan envelope, which is exactly what FR-9/FR-12 require on that surface. The `tasks` list in project_view and the `planned`-release selection in release_view are foreign work (commit 7fff8fc, "Show the current release and queue, keep failure text whole, delegate audit chunks") and are not part of this task's change; I therefore do not sustain that finding. The remainder of the work is coherent: the product layer gains a recorded sizing keyed to the request digest with a plain-language statement, the planner decides the sizing before any plan exists, narrows the planned goal to the first release and records the binding sizing into the plan/result when the request is several releases, and every user-facing path (chat reply, live channel, console, CLI, client envelope) states the sizing before the plan. Documentation in docs/engine-behaviour.md describes the behaviour and its acceptance without volatile implementation detail. The escalated task_review.py/test_task_review.py changes are correctly left uncommitted for the planner rather than attributed, and no tests were removed.

## Requirements

- FR-1/FR-2: Every new product request is sized by the volume of work before any plan for it exists, deciding between one and several releases, not by feature count.: pass — plan_project evaluates the sizing (product.current_sizing / product.size) before building the plan, before plan_id, task creation and any spec/review call, and the decision is recorded on the product description and in the plan result.
- FR-3/FR-5: A compact request, even one bundling several unrelated features, is sized as one release, and the one-release statement names no later release.: pass — A one_release sizing produces only the one-release statement ("this request is one release"), and the planner adds a one-release note instead of splitting; splitting is driven by the recorded kind, not by the number of items.
- FR-4: A request that genuinely needs several large iterations is sized as several releases, each with its functionality, with the first release planned now.: pass — A several_releases sizing carries titled releases with functionality, the planner reduces plan_goal to the first release, and the intent note marks the later releases as out of scope so they do not become tasks; missing titles are rejected through the ValueError→PlanningError path.
- FR-7/FR-8: When the estimate needs facts the request does not carry, the product agent researches the project's material and the public web itself instead of asking the owner.: pass — The sizing step is given the repository reading actions (RESEARCH_ACTIONS/execute_repo_action) and the web provider (web_tools.provider_for) directly, so the facts are established by the agent rather than requested from the owner.
- FR-9/FR-10/FR-11/FR-12: Before any plan exists, the owner is told the sizing in plain words; a one-release statement says so and planning begins, a split names every later release with its functionality and says only the first is planned now.: pass — sizing_statement builds the plain statement and is announced inside plan_project before the planning call, and each surface carries it first: the chat reply when no live channel exists, the live channel event, the console output, the CLI print, and the client plan envelope.
- FR-13: The following planning works from the stated sizing, covering the first release only for a split request.: pass — The sizing reaches the model prompt as a binding note and plan_goal is substituted everywhere the plan goal is used for the plan id, spec writing, release review, coverage and plan record.
- FR-6/FR-14: Sizing happens once per new product request; a statement is not silently replaced and a different sizing happens only on an explicit owner request; the new sizing is stated again.: pass — The recorded sizing is looked up for the request digest on every planning call before any new decision and is what the plan reads; a changed sizing is produced and announced again through the same statement path, and the product tests cover the reuse and replacement paths.
- FR-6/AC-7: An owner message that answers a question or changes work already under way is not sized as a new request.: pass — Sizing is keyed by the request digest of the product request handed to planning, so continuation and change messages do not create a fresh sizing of their own; an already sized request keeps its recorded sizing.
- Documentation describes behaviour and stable interfaces only, with no volatile implementation detail, and is accurate to the delivered behaviour.: pass — docs/engine-behaviour.md adds a behaviour paragraph and an acceptance bullet about volume sizing: one versus several by volume, research instead of asking the owner, the statement before the plan, first-release-only planning, and change only on owner request. It carries no timings, internal structure, commands or file paths, and matches what the code does.
- The change is coherent and complete, with no unrelated, temporary, debug or generated files committed.: pass — The attributed files form the sizing feature end to end (product record and statement, planner integration, chat/live/console/CLI/client announcement, documentation and tests). The unrelated task_review.py and tests/test_task_review.py changes are escalated and left uncommitted for the planner, not attributed to this task.
- No test was weakened or removed without an allowed justification.: pass — The check reports no test removals in the attributed commits, and the attributed test files extend coverage of the new sizing paths.
- Disputed attribution: the project_view `tasks` list and the `planned`-release selection in src/forgel/client_cli.py belong to this task.: pass — Not sustained. The attributable commit-level diff of client_cli.py is limited to prepending the sizing statement to the plan envelope; the other lines come from commit 7fff8fc, which landed between this task's attempts and is outside the attributed commits.

## Blocking

- none

## Test Removals

- none


