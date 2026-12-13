# Task Review: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T17:44:41+00:00

## Summary

The attributed change adds a real volume-sizing step to the product agent path: `product.py` gains a `size` step (using the existing project-reading and web-research tools), a request digest so a stored sizing is scoped to its request, and a human-readable `sizing_statement`. `planner.plan_project` now sizes the request before any plan exists, announces the statement before the model planning call, and constrains the plan to the first release when the request is sized as several. The statement is surfaced to the owner through every entry point — console, live session, chat reply (with no duplication), and the parameterized CLI plan view — and `docs/engine-behaviour.md` documents the behavior accurately as behavior, not internals. The unrelated `task_review.py`/`test_task_review.py` work is correctly escalated and left uncommitted. No tests were removed or weakened; sizing tests and the QA/task-test gates pass. The client_view/release_view additions in `client_cli.py` are additive and plausibly interleaved live-progress work rather than a sizing defect, so they are noted but not blocking.

## Requirements

- FR-1: Every new product request is sized before any plan exists.: pass — plan_project calls the sizing step and builds the plan from it after the sizing is decided, before model planning.
- FR-2/FR-5: Sizing judges volume, decides one vs several, not by feature count; bundled compact features stay one release.: pass — The sizing and documented behavior explicitly reject feature-count splitting and state that a compact bundled request is one release.
- FR-3/FR-4: Compact request -> one release; genuinely large request -> several releases, first planned now.: pass — Sizing statement distinguishes both cases; several-release sizing names later releases and their functionality and restricts the plan.
- FR-6/FR-14: Sizing happens once per request; a stored sizing governs until the owner explicitly asks to re-size; non-new messages are not sized.: pass — A request digest scopes the recorded sizing to its request and current_sizing returns the stored sizing; the planner reuses it (validated by the stored-sizing test helper). A re-size is stated again to the owner.
- FR-7/FR-8: The agent gathers facts from the project and public web itself and does not ask the owner for them.: pass — The sizing step uses the existing project-reading and web tools; documentation states it reads project material and the public web instead of asking the owner.
- FR-9/FR-12: The owner is told the sizing before any plan exists; planning follows.: pass — Announcement happens before model planning; console/live/chat/CLI all place the statement before the plan header, with chat avoiding duplication.
- FR-11: A several-release statement names every later release and its functionality and says only the first is planned now.: pass — sizing_statement enumerates releases; planner marks later releases out of scope for the plan.
- FR-13: Following planning covers the first release only and leaves later releases untouched.: pass — plan_goal is the first release title and the intent note forbids later releases becoming tasks.
- AC-1..AC-7 acceptance outcomes are observable and covered.: pass — Task test command passed (exit 0) and QA passed; sizing/statement tests are present in the suite.
- Documentation is accurate text and carries no volatile implementation detail, and no doc-reading test was added (review-only).: pass — docs/engine-behaviour.md describes behavior and outcomes only; no test that reads documentation was added.
- No test is removed or weakened without justification.: pass — Test-removal scan reports none; new sizing tests are added.
- Non-goals: no change to client/screen/project modes/question rendering, version/tag policy, acceptance/review stages, and unrelated work is not attributed.: pass — The engine-side changes serve the sizing contract; unrelated task_review.py/test_task_review.py work is escalated and left uncommitted.

## Blocking

- none

## Test Removals

- none


