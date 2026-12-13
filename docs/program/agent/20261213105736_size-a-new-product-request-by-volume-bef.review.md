# Task Review: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-13T12:28:19+00:00

## Summary

The volume-sizing feature itself is implemented coherently: `product.size` estimates the request before the planner's own model call, `sizing_statement` renders a plain owner-facing statement (one release vs. named later releases with the first planned now), the statement is announced to the owner through the chat reply, the console, the live channel and the parameterized command output before/alongside the plan, a split request narrows the plan goal to its first release, research tools (repository reading and web providers) are wired in and an unavailable research fact raises a planning error instead of a guess, the state is persisted with a request digest, and `docs/engine-behaviour.md` documents the behaviour. The blocking problem is scope: the attributed diff also changes unrelated client-facing behaviour in `src/forgel/client_cli.py` — the project view now returns the full task list and the release view now reports a `planned` release as the current release — which is work of another task in the release line and is explicitly excluded by this task's non-goals ('Any change to the client, its screen, its project modes, its question rendering or its typed operations'). Those hunks are not needed for sizing and are silently attributed here.

## Requirements

- FR-1/FR-2/FR-3/FR-5: every new request is sized before a plan exists, by volume rather than feature count, with a compact request (even with several unrelated features) sized as one release.: pass — planner.plan_project calls product.size/current_sizing and builds sizing_statement before the planning model call; product.sizing_statement and the planner intent note state that a compact one-release sizing is binding and that feature count does not split it. QA and the task test command pass.
- FR-4/FR-11/AC-2: a request needing several large iterations is sized as several releases, each later release named with its functionality, and only the first release is planned (FR-13/AC-6).: pass — product.sizing_statement names each later release with its functionality and says only the first is planned now; for a split sizing the planner sets plan_goal to the first release title and adds a binding intent note that later releases are out of scope and must not become tasks.
- FR-7/FR-8/AC-4: facts the estimate needs are researched by the product agent itself from project material and the public web, without asking the owner.: pass — product.py imports RESEARCH_ACTIONS/execute_repo_action from repo_tools and provider_for from web_tools and the sizing path raises PlanningError on a research failure rather than guessing; the specification records no external dependency for this, and no owner-facing prose asks for facts.
- FR-9/FR-10/FR-12/AC-1/AC-5: the owner is told the sizing (one release, or the split) before any plan for the request is visible.: pass — CommandRouter._plan announces the statement through an injected announce callable (live channel/console) and prefixes it to the reply when no live channel exists; cli.py prints it and client_cli.plan places it before the plan header. The statement is produced before the planning model call that creates the plan.
- FR-6/FR-14/AC-7: sizing happens once per request; non-request messages are not sized and a recorded sizing changes only on an explicit owner request.: pass — The recorded sizing is persisted with a request digest and current_sizing returns it only for the matching request; sizing runs on the plan path, so an ordinary message, answer or change request is not sized. Within the plan path the recorded sizing is what planning starts from.
- Documentation states the behaviour and contains no volatile implementation detail, and is judged by reading, not by a test that reads it.: pass — docs/engine-behaviour.md gains a behaviour-only paragraph and one acceptance bullet matching the sizing requirements; no test or guard reads documentation, and no timing, file layout or internal structure is added.
- The change contains only the files and behaviour the task needs; no unrelated, temporary, debug or generated file, and no unrequested feature (the task forbids client changes).: fail — src/forgel/client_cli.py carries two hunks unrelated to sizing: project_view now returns the full sorted task list, and release_view now treats a 'planned' release as the current release. Both are client-facing behaviour belonging to other tasks of the release line and are excluded by this task's non-goals.
- Tests are not weakened or deleted without an allowed justification.: pass — No test removal was detected; tests/test_product.py, tests/test_planner.py, tests/test_console.py, tests/test_live.py and tests/test_telegram.py were extended around the new behaviour.

## Blocking

- Unrequested, unrelated client-facing behaviour change committed under this task in src/forgel/client_cli.py: project_view now returns all project tasks ('tasks') and release_view now reports a 'planned' release as the current release. Neither is needed for volume sizing and both contradict the task non-goal 'Any change to the client, its screen, its project modes, its question rendering or its typed operations'; they belong to other work in the release line and must be removed from this change set.

## Test Removals

- none


