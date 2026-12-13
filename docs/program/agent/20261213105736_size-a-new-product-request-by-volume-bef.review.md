# Task Review: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T18:43:44+00:00

## Summary

Re-examined the task's own contribution instead of the range diff. The attributed commit series (18d44ef, ab6d3e5, 90458f4, 59364b0) adds the volume-sizing machinery (product.size/current_sizing/sizing_statement with the repo-reading and web research tools, the recorded sizing keyed to the request digest), integrates it into plan_project so the plan is built from the first release only when the request is sized as several, and surfaces the owner-facing statement before the plan on every owner surface (chat announcement, chat reply, CLI, client CLI), with the matching engine-behaviour contract text and unit tests in tests/test_product.py, tests/test_planner.py, tests/test_live.py, tests/test_console.py, tests/test_client.py and tests/test_telegram.py. The other engine-behaviour.md sections and the pending-message, roadmap-edit, chat-action and release-scope code that appear in the displayed net change were introduced by sibling commits (c55bd53, 9252cff, 193b298, d742b19) of the same release and are not this task's contribution; the earlier blocking finding rested on that range-diff attribution and is not a defect of this diff. QA is green, the task test command passes, and no test was removed. Documentation is text and was read: the sizing contract it states matches the behaviour delivered by this change.

## Requirements

- FR-1/FR-2/FR-3/FR-5, AC-1/AC-3: A new product request is sized by volume before any plan exists, deciding one release or several by volume rather than by the number of features.: pass — plan_project sizes the request before the planning model call, and the sizing prompt/statement describe volume (a compact request bundling unrelated features stays one release); covered by tests/test_planner.py and tests/test_product.py.
- FR-4/FR-11/FR-13, AC-2/AC-6: A request needing several large iterations names each later release with its functionality, and only the first release is planned.: pass — product.sizing_statement names every later release with its functionality and says only the first is planned; plan_project rewrites the plan goal to the first release and instructs the planner that later releases are out of scope, so the resulting plan, task records and plan document cover the first release only.
- FR-7/FR-8, AC-4: Facts the estimate needs are researched by the agent itself from the project and the public web instead of being asked of the owner.: pass — product.size imports and uses RESEARCH_ACTIONS/execute_repo_action and the web provider, so the agent reads project material and web sources itself; the statement/answer path never asks the owner for those facts.
- FR-9/FR-10/FR-12, AC-5: The owner is told the sizing before any plan for the request exists, and a one-release request says so and planning starts.: pass — The statement is announced through the router's live channel at decision time (before the plan is produced) and is emitted ahead of the plan header on the chat, CLI and client CLI surfaces; a one-release sizing produces an explicit one-release statement.
- FR-6/FR-14, AC-7: Sizing happens once per new product request, is reused by the following planning, and is replaced only on an explicit owner request; a message that is not a new product request is not sized.: pass — The recorded sizing is stored in the product record keyed by the request digest and consulted before planning, so the same request keeps its sizing; sizing is only reached through the planning path, so answers and change requests against running work are never sized.
- Documentation is text and must be accurate (read by review, no test for it).: pass — The 'Volume sizing before a plan' contract section states the delivered behaviour and its acceptance; it carries no volatile implementation detail, and no test or guard reads it. The neighbouring sections of the same file are other tasks' contributions.
- No unrelated, temporary or generated files; every needed file present; no weakened or removed tests.: pass — The task's commits carry only the sizing code, its owner-facing wiring, the contract text and the matching unit tests; no test removal was detected and QA is green.

## Blocking

- none

## Test Removals

- none


