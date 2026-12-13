# Task Review: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-13T12:17:26+00:00

## Summary

The change implements a real volume-sizing step for a new product request and threads the resulting statement into the CLI, chat and client plan replies, with tests added for the product sizing helpers and the planner. Two defects block acceptance. First, the attributed diff carries an unrelated client-facing change in the engine's client command surface: the project view now returns the full task list and a merely 'planned' release is reported as the current release. Nothing in this task's specification needs that, and the task's non-goals explicitly exclude any change to the client and its screen; it looks like a fragment of a sibling live-state task committed into this one. Second, the sizing statement is only produced inside planning and is emitted together with the plan reply, so the owner learns the sizing at the same moment the plan already exists, which contradicts the requirement and acceptance criterion that the owner sees the sizing before any plan for the request exists and that planning of the one release begins after that statement.

## Requirements

- FR-1: every new product request is sized before any plan for it exists and is never planned before its sizing is decided: pass — plan_project computes the sizing (product.size) before the planning model call and raises PlanningError when the sizing fails, so no plan is produced without a sizing when the product agent is enabled.
- FR-2, FR-3, FR-5: sizing judges volume, not feature count; a compact request and a compact request bundling unrelated features are one release: pass — The sizing prompt and normalization only allow the one_release / several_releases outcome and the plan prompt receives the one_release release-sizing note; the volume judgement is a model decision carried by product.size.
- FR-4, FR-11, FR-13: a several-release request names each later release with its functionality and only the first release is planned: pass — The sizing model records each release with a title and functionality, sizing_statement lists them for the owner, and plan_project narrows plan_goal to the first release and adds a binding note that the later releases must not become tasks.
- FR-6, FR-14: sizing happens once per new product request and a stated sizing is replaced only on an explicit owner request: pass — The plan path first loads product.current_sizing for the same request digest and only re-sizes through product.size; current_sizing returns nothing for a different request, so a repeat plan of the same request reuses the recorded sizing unless the owner asks for another. The comment and the call sequence contradict each other slightly (size() is invoked whenever the product agent is enabled), but the recorded sizing guard is in place.
- FR-7, FR-8: facts the estimate needs are researched by the product agent from project material and the public web, never asked of the owner: pass — product.size uses the existing repo_tools RESEARCH_ACTIONS / execute_repo_action and web_tools provider_for capabilities; no new external interface is added and the owner is not prompted for facts.
- FR-9, FR-10, FR-11: the owner is told the sizing, one release says so and planning of it begins, a split names the later releases and says only the first is planned now: pass — sizing_statement renders both forms with the functionality of each named release and the phrase that only the first is planned now; chat, cli and client_cli place it ahead of the plan header in their output.
- FR-12, AC-5: the owner sees the sizing statement before any plan for that request exists: fail — Sizing exists only as a step inside plan_project and the statement is emitted as the first line of the very same reply that already reports the created plan id and its tasks. The owner therefore never receives the sizing while no plan for the request exists, and planning does not begin after the statement but before it.
- AC-1, AC-2, AC-3, AC-6: compact requests stay one release, split requests name later releases and the following planning leaves them untouched: pass — Covered by the planner tests around the sizing helpers and the narrowed plan goal handed to spec writing, release review and coverage.
- AC-4: an unjudgeable request is sized after the agent reads project or web material and the owner is not asked for it: pass — The sizing run has the repo and web research actions available and the sizing call is the only source of facts; a failure raises PlanningError instead of asking the owner.
- AC-7: a message that is not a new product request is not sized, and a sized request keeps its sizing until the owner asks for another: pass — Sizing is scoped to the planning of a request by its digest; a message that never reaches planning is not sized, and current_sizing returns the recorded sizing for the same request.
- Scope: the change stays inside the sizing behaviour and excludes any change to the client, its screen, its project modes, its question rendering or its typed operations: fail — src/forgel/client_cli.py is changed outside the sizing statement: project_view now emits the whole task list and release_view now treats a 'planned' release as the current release. Both alter what the client shows and are unrelated to volume sizing, matching the excluded surface and looking like a fragment of a sibling live-state task.
- Change quality: every committed file and change belongs to this task, no unrelated, temporary or debug change is attributed: fail — The client_cli.py project-view and release-view edits are not required by the specification and contradict its explicit non-goals, so the committed change set carries work that belongs to another task.
- Documentation is text, judged by review, and states behavior and stable interfaces without volatile implementation detail: pass — The added Volume sizing before a plan section in docs/engine-behaviour.md and its acceptance bullet state observable behaviour and outcomes only, with no command, file, timing or internal structure, and no test reads the document.
- Tests: no test is weakened or deleted, and the new behavior is covered by unit tests in the repository gate: pass — No test removal is reported; tests/test_product.py, tests/test_planner.py and tests/test_telegram.py are extended for the sizing behaviour and the QA command passed.

## Blocking

- The sizing statement is produced only inside plan_project and delivered in the same reply as the already created plan, so the owner never sees the sizing before a plan for the request exists and planning starts before the statement, contradicting FR-12/AC-5 (and FR-10's statement-then-planning order).
- Unrelated client-surface changes are committed in src/forgel/client_cli.py (project view emitting the whole task list, a merely 'planned' release reported as the current release); they are not needed by this task, contradict the stated non-goals, and belong to a different task.

## Test Removals

- none


