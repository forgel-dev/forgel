# Agent Run: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Status: `done`
- Repository: `main`
- Steps: 375
- Finished: 2026-12-13T18:35:28+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The non-goal on client changes refers to the Forgel Code client; the engine's client-facing plan reply is part of the engine repository and must carry the sizing statement, because FR-12 requires the owner to learn the sizing before the plan on the surfaces that carry a plan.
- The scope finding about the project-view task list and the planned release is resolved by the carried-over attribution work, since those hunks belong to another commit that lies between this task's own commits; this attempt added no code to place them here and removed nothing from them.
- The client plan reply is exercised with a planning result that carries a sizing statement rather than a scripted model run, because the sizing itself is already proven against the real product agent in the product and planner tests; this test proves the reply the owner receives.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 375
- Estimated input tokens (all calls): 29335326
- Provider input/output tokens: 35941463 / 234842
- Provider cache hit/miss tokens: 35295232 / 646231
- Estimated prompt at the end: 57280 tokens
- State: not needed

## Specification (`docs/program/specs/20261213105736_size-a-new-product-request-by-volume-bef.md`)

# Task Spec: Size a new product request by volume before planning

## Document Information

| Field | Value |
|-------|-------|
| Feature | Size a new product request by volume before planning |
| Project | — |
| Task | `20261213105736_size-a-new-product-request-by-volume-bef` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T10:57:36+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel currently treats every owner request as a single release: a request that genuinely needs several large iterations reaches planning as one plan, so the plan cannot fit and the work fails or sprawls. Nothing decides, before a plan exists, whether a request is one release or several, so nothing downstream can work from a bounded scope. This task supplies the volume sizing that happens before any plan and the statement of that sizing to the owner.

**Outcome:** For a new product request, the product agent estimates how much work the request carries, gathering the facts it needs from the project itself and from the public web when the request does not carry them, and decides between one release and several. The owner is told the sizing before any plan for the request exists: either the request is one release and planning of it begins, or it is several, the statement names each later release with the functionality it covers, and only the first release is taken forward to planning. The stated sizing is the one the following planning works from and changes only on an explicit owner request.

## Product Intent

The owner wants Forgel to stop treating every request as one release. A request that genuinely needs several large iterations must be cut into a sequence of releases held on a roadmap, with only the first planned now, and that roadmap must stay a working tool the owner edits and the chat agent reads. This task is the first half of that intent: the request must be sized by volume, and the owner must be told the sizing, before any plan exists.

## User Experience

The owner writes a large request as usual. Before any plan exists, Forgel states the sizing it took: either the request is one release and planning starts, or it is several releases, the first of which is planned and the rest appear as named later releases with their functionality.

## Roadmap

—

## Goals

- A new product request is sized by volume before any plan for it exists.
- The sizing decides between one release and several releases by volume alone.
- The facts the estimate needs are gathered by the agent from the project and the public web when the request does not carry them.
- The owner is told the sizing before a plan exists: one release and planning starts, or several releases named with their functionality and only the first planned.
- The stated sizing is what the following planning works from, and it changes only on an explicit owner request.

## Non-Goals

- Recording the later releases on an editable roadmap is not part of this task
- Making the planner and the auditor work from the bounded scope and the roadmap instead of the full request is not part of this task
- Any change to the client, its screen, its project modes, its question rendering or its typed operations
- Any change to the release version or tag policy, or to the recorded acceptance and review stages
- Splitting a request because it contains several independent features
- Sizing an owner message that is not a new product request, such as an answer to a question or a change request against work already under way

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-053: Before planning, the product agent estimates the volume of work and decides whether the request goes to the planner as one release or is split into several. | User decision log, owner message item 1 |
| — | D-054: The product agent has access to the full repository-reading toolset and to web search and web fetch so it can research when the volume estimate needs it. | User decision log, owner message item 1 |
| — | D-055: The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | User decision log, owner message item 1 |
| — | D-056: Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | User decision log, owner message item 1 |
| — | D-119: The project keeps one binding product description, including an optional roadmap, and that description reaches the planner, coder, reviewer and auditor. | FORGEL.md native rules |
| — | D-110: A requirements document states functional requirements only, with no technical detail, command, file, identifier or runtime step. | FORGEL.md native rules |

## Functional Requirements

- **FR-1**: Every new product request is sized before any plan for that request exists; a request is never planned before its sizing has been decided.
- **FR-2**: Sizing judges how much work the request carries and decides between one release and several releases; it is not a count of features.
- **FR-3**: A request that carries a compact body of work is sized as one release.
- **FR-4**: A request that genuinely needs several large iterations is sized as several releases, each with the functionality it covers, and the first of them is the release planned now.
- **FR-5**: The number of independent features or work streams does not by itself make a request several releases: a request that bundles several unrelated but compact features is sized as one release.
- **FR-6**: Sizing happens once per new product request; an owner message that answers a question, requests a change to work already under way, or continues an already sized request is not sized as a new request, and a sized request is sized again only on an explicit owner request.
- **FR-7**: When the volume estimate needs facts the request does not carry, the product agent obtains them itself before deciding: it reads the project's own material and reads the public web sources it needs, and it decides only after that research.
- **FR-8**: The owner is not asked to supply project or web facts that the sizing research can establish itself.
- **FR-9**: Before any plan for the request exists, the owner is told the sizing that was taken, in words that say plainly whether the request is one release or several.
- **FR-10**: When the request is sized as one release, the statement says so and the planning of that one release begins.
- **FR-11**: When the request is sized as several releases, the statement names every later release and the functionality each covers, and says that only the first release is planned now.
- **FR-12**: The statement of the sizing reaches the owner before any plan for that request exists, so the owner learns the sizing first and the plan afterwards.
- **FR-13**: The sizing that was stated is the one the following planning works from: the planning of a request sized as several releases covers the first release only and does not take up the later releases.
- **FR-14**: A stated sizing is not silently replaced; a different sizing happens only on an explicit owner request, and the new sizing is stated to the owner again in the same way.

## User Stories

- As the owner, I want a large request sized before planning so that I get a realistic sequence of releases instead of one plan that cannot fit.
- As the owner, I want to be told the sizing before any plan appears so that I know whether what follows is the whole request or only its first release.
- As the owner, I want a request that bundles several unrelated but small features to stay one release so that my work is not fragmented for no reason.
- As the owner, I want the facts the estimate needs to be found by Forgel itself so that I never have to paste project or web material into my request.

## Acceptance Criteria

- **AC-1**: A compact request produces a one-release statement, and no later release is named for it.
- **AC-2**: A request that needs several large iterations produces a statement that names each later release and the functionality it covers, with only the first release going on to planning.
- **AC-3**: A request that bundles several unrelated but compact features produces a one-release statement instead of a split.
- **AC-4**: A request whose volume cannot be judged from its own text is sized after the product agent has read the project material or the public web source it needed, and the owner was not asked to supply that material.
- **AC-5**: For a new product request, the owner sees the sizing statement before any plan for that request exists.
- **AC-6**: For a request sized as several releases, the planning that follows covers the first release only and leaves the later releases untouched.
- **AC-7**: An owner message that is not a new product request is not sized, and a request that was already sized keeps that sizing until the owner explicitly asks for another.

## Work Packages

### 1. Volume sizing decides one release or several
- Every new product request is sized before any plan for that request exists; a request is never planned before its sizing has been decided.
- Sizing judges how much work the request carries and decides between one release and several releases; it is not a count of features.
- A request that carries a compact body of work is sized as one release.
- A request that genuinely needs several large iterations is sized as several releases, each with the functionality it covers, and the first of them is the release planned now.
- The number of independent features or work streams does not by itself make a request several releases: a request that bundles several unrelated but compact features is sized as one release.
- A compact request produces a one-release statement, and no later release is named for it.
- A request that needs several large iterations produces a statement that names each later release and the functionality it covers, with only the first release going on to planning.
- A request that bundles several unrelated but compact features produces a one-release statement instead of a split.

### 2. Facts gathered when the estimate needs them
- When the volume estimate needs facts the request does not carry, the product agent obtains them itself before deciding: it reads the project's own material and reads the public web sources it needs, and it decides only after that research.
- The owner is not asked to supply project or web facts that the sizing research can establish itself.
- A request whose volume cannot be judged from its own text is sized after the product agent has read the project material or the public web source it needed, and the owner was not asked to supply that material.

### 3. The sizing is stated to the owner before any plan
- Before any plan for the request exists, the owner is told the sizing that was taken, in words that say plainly whether the request is one release or several.
- When the request is sized as one release, the statement says so and the planning of that one release begins.
- When the request is sized as several releases, the statement names every later release and the functionality each covers, and says that only the first release is planned now.
- The statement of the sizing reaches the owner before any plan for that request exists, so the owner learns the sizing first and the plan afterwards.
- For a new product request, the owner sees the sizing statement before any plan for that request exists.

### 4. The stated sizing governs planning and changes only on owner request
- Sizing happens once per new product request; an owner message that answers a question, requests a change to work already under way, or continues an already sized request is not sized as a new request, and a sized request is sized again only on an explicit owner request.
- The sizing that was stated is the one the following planning works from: the planning of a request sized as several releases covers the first release only and does not take up the later releases.
- A stated sizing is not silently replaced; a different sizing happens only on an explicit owner request, and the new sizing is stated to the owner again in the same way.
- For a request sized as several releases, the planning that follows covers the first release only and leaves the later releases untouched.
- An owner message that is not a new product request is not sized, and a request that was already sized keeps that sizing until the owner explicitly asks for another.

## End-to-end Scope

—

## Scope Boundaries

- Sizing a new product request by the volume of work it carries, before any plan for it exists
- Deciding between one release and several releases for that request
- Gathering the facts the estimate needs from the project's own material and from the public web, without asking the owner for them
- Judging a split by volume, not by the number of independent features or work streams
- Telling the owner the sizing that was taken, before a plan for the request exists
- Naming, in a split, each later release with the functionality it covers and stating that only the first release is planned now
- Holding that the stated sizing is what the following planning works from and that it changes only on an explicit owner request
- Recording the later releases on an editable roadmap is not part of this task
- Making the planner and the auditor work from the bounded scope and the roadmap instead of the full request is not part of this task
- Any change to the client, its screen, its project modes, its question rendering or its typed operations
- Any change to the release version or tag policy, or to the recorded acceptance and review stages
- Splitting a request because it contains several independent features
- Sizing an owner message that is not a new product request, such as an answer to a question or a change request against work already under way

## Risks

- Estimating volume too conservatively turns every request into a roadmap and starves the planner; estimating too generously recreates the oversized releases this task exists to remove.
- Splitting because a request contains several work streams rather than because it carries large volume contradicts the recorded decision and would be rejected at review.
- The sizing can be decided and stated and still be ignored by the following planning, leaving the owner told about a first release while the plan covers the whole request; this task therefore also holds that planning starts from the stated sizing.
- The project's own checks can confirm that a sizing is decided and stated but not the quality of the volume judgement; the qualitative proof belongs to the real interactive session the later work of this line requires, which this task does not claim.
- The product description currently holds a roadmap of milestones rather than of releases; naming later releases in the statement without a place to hold them risks the later roadmap work re-deriving them differently, so the statement is kept where that work reads it.
- The public web may be unreachable from the sizing step in a given environment; a request that needs facts then cannot be sized honestly, which blocks that request rather than letting a guess through.

## Open Questions

- None.

## Assumptions

- A new product request is one owner message that states a body of work to be done, as distinct from a question, a correction or a change request against work already under way; only the former is sized.
- When the request is sized as several releases, the statement also makes clear what the first release covers, so the owner can tell what is planned now and what stays for later.
- Sizing happens afresh for each new product request; a later request that clearly builds on an earlier one is sized on its own body of work rather than inheriting the earlier sizing.
- The stated sizing is kept in the project's own record of the product, so the following planning and the later roadmap work read the same decision.
- The means to read the project's material and to search and read the public web are already provided by this product itself, so the sizing step uses them where they already are rather than having them built for it; this is why the research capability is not an external dependency of this task.
- If a sized request is later planned and the owner asks for a different sizing, the new statement replaces the old one and planning restarts from the new first release.
- The remaining behaviours of this request — an editable roadmap, planner and auditor awareness, live status answers and the real interactive-session proof — are delivered by the other tasks of this line of work; this task is judged by the project's own checks and by reading the statement the owner sees.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for volume sizing of a new product request before planning.
- 1.0.1 — grouped requirements and acceptance into work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, stories, risks and assumptions.
- 1.0.2 — removed public web search and page reading from the external dependencies: the product already carries that research capability itself, so it is not an external interface and needs no documented contract or substitute; the research requirement stays as the product agent's own work, and unreachable web access stays recorded as a risk.
- 1.0.3 — gave every work package its title and regrouped requirement and acceptance indices so that each appears exactly once across the packages.


## Summary

The volume-sizing behaviour this task requires is already committed and unchanged at HEAD: the product agent sizes every new product request before any plan exists, judges it by volume (one release, or several with each later release named together with the functionality it covers, only the first taken to planning), researches the project's own material and the public web itself instead of asking the owner, and a recorded sizing is reused until the owner explicitly asks for another. The statement reaches the owner before the plan on the chat, comms, console, live channel and the engine's client plan reply; docs/engine-behaviour.md states this at the contract level.

This attempt addressed the recorded review finding. That finding was about two hunks in the engine's client surface (a task list in the project view and a planned release treated as the current release). They are not this task's work: they come from the owner's own interleaved commit made between this task's commits. The carry-over task that the controller handed those files to has since landed, so this task's reviewed change is now derived from its own commits only, and work committed between them that touches the same files is shown per commit instead of as a range. This task's only client hunk is the one that prepends the sizing statement to the plan reply, which FR-12 requires so the owner learns the sizing before the plan on that surface.

So this task's own client hunk had no test. `tests/test_client.py` gains one: the client plan command is exercised with a planning result that carries a sizing statement, and the test asserts the statement appears in the plan reply before the plan header, while the goal still reaches planning unchanged. No product behaviour was changed, no test was removed and no unrelated file was touched.

Tests: `python3 -m unittest tests.test_product tests.test_planner tests.test_telegram tests.test_console tests.test_live tests.test_client` — 248 tests, OK. `python3 -m unittest tests.test_task_review` — 41 tests, OK (the attributed-diff behaviour that clears the finding). `python3 -m compileall -q -x templates src tests` — clean.

## Files Changed

- `tests/test_client.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_product"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release", "tests.test_planner.PlannerTest.test_a_one_release_sizing_plans_the_whole_request", "tests.test_planner.PlannerTest.test_sizing_happens_before_the_planner_and_is_recorded", "tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_runtime_model"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console", "tests.test_telegram"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_runtime_ops", "tests.test_agent", "tests.test_questions", "tests.test_web_tools"]` → exit 0
- `["python3", "-m", "py_compile", "src/forgel/product.py", "src/forgel/planner.py", "src/forgel/chat.py", "src/forgel/cli.py", "src/forgel/client_cli.py", "src/forgel/runtime_model.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_telegram.SelectionAndAgentTest.test_plain_language_plan_action", "tests.test_telegram.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "tests.test_telegram.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console", "tests.test_telegram"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_telegram.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_telegram", "tests.test_console", "tests.test_product", "tests.test_planner", "tests.test_runtime_model", "tests.test_runtime_ops", "tests.test_agent", "tests.test_questions", "tests.test_web_tools"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["ls", "docs/program/escalations"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261213105736_size-a-new-product-request-by-volume-bef.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner.PlannerTest.test_a_split_dry_run_specs_cover_the_first_release_only", "tests.test_planner.PlannerTest.test_a_split_respec_stays_on_the_first_release", "tests.test_planner.PlannerTest.test_a_split_plan_revision_stays_on_the_first_release", "tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["git", "show", "--stat", "768fa46"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "show", "--stat", "ab6d3e5"]` → exit 0
- `["git", "log", "--oneline", "-6", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "log", "--oneline", "-6", "--", "src/forgel/product.py", "src/forgel/chat.py", "src/forgel/cli.py"]` → exit 0
- `["git", "show", "18d44ef", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "log", "-S", "def project_view", "--oneline", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "log", "-S", "planned", "--oneline", "-3", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "show", "7fff8fc", "--stat"]` → exit 0
- `["git", "show", "7fff8fc", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "show", "18d44ef", "--stat"]` → exit 0
- `["git", "log", "--oneline", "-3", "--format=%h %ad %an %s", "--date=iso"]` → exit 0
- `["git", "log", "--oneline", "-6", "--format=%h %ad %an %s", "--date=iso", "1e950d8"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner.PlannerTest.test_the_owner_hears_the_sizing_before_any_plan_exists", "tests.test_telegram.GatewayTest.test_the_sizing_statement_is_sent_before_the_plan", "tests.test_telegram.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_product"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_runtime_model", "tests.test_live", "tests.test_client"]` → exit 0
- `["git", "diff", "--", "src/forgel/planner.py", "src/forgel/chat.py", "src/forgel/console.py", "src/forgel/live.py", "src/forgel/telegram.py", "src/forgel/cli.py", "docs/engine-behaviour.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live.LiveSessionTest.test_the_sizing_statement_reaches_the_client_before_the_plan"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console", "tests.test_live", "tests.test_client", "tests.test_runtime_ops", "tests.test_agent"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["git", "log", "--oneline", "-10", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "log", "--oneline", "-5", "--format=%h %ad %s", "--date=iso", "90458f4"]` → exit 0
- `["git", "merge-base", "--is-ancestor", "18d44ef", "HEAD"]` → exit 0
- `["cat", "docs/program/agent/20261213105736_size-a-new-product-request-by-volume-bef.review.md"]` → exit 0
- `["git", "show", "7fff8fc", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "show", "18d44ef", "--stat"]` → exit 0
- `["git", "show", "18d44ef", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "show", "-s", "--format=%H %P %s", "18d44ef", "7fff8fc", "ab6d3e5", "90458f4", "fe9b0f9"]` → exit 0
- `["git", "diff", "768fa46", "90458f4", "--stat"]` → exit 0
- `["git", "log", "--graph", "--oneline", "-16"]` → exit 0
- `["git", "show", "7fff8fc", "--stat"]` → exit 0
- `["git", "show", "7fff8fc", "--", "tests/test_client.py"]` → exit 0
- `["git", "log", "--oneline", "-12", "--format=%h %ad %an %s", "--date=short", "1e950d8"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running"]` → exit 0
- `["git", "log", "--oneline", "-12", "--format=%h %ad %an %s", "--date=short"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["cat", "docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json"]` → exit 0
- `["git", "log", "--oneline", "-5", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "show", "18d44ef", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "diff", "18d44ef^", "90458f4", "--stat", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "show", "--stat", "ab6d3e5"]` → exit 0
- `["git", "diff", "18d44ef^", "18d44ef", "--", "src/forgel/client_cli.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work"]` → exit 0
- `["git", "show", "--stat", "90458f4"]` → exit 0
- `["git", "rev-list", "--count", "18d44ef^..90458f4"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live", "tests.test_task_review"]` → exit 0
- `["git", "diff", "--stat", "HEAD", "--", "src", "tests", "docs"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live", "tests.test_task_review"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-6"]` → exit 0
- `["git", "diff", "--", "src/forgel/task_review.py", "tests/test_task_review.py"]` → exit 0
- `["git", "diff", "--", "docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live"]` → exit 0
- `["git", "grep", "-n", "-A4", "\"commits\"", "--", "docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live", "tests.test_task_review"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live", "tests.test_task_review"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-6"]` → exit 0
- `["git", "diff", "--", "src/forgel/task_review.py", "tests/test_task_review.py"]` → exit 0
- `["git", "diff", "--", "docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json"]` → exit 0
- `["git", "log", "--oneline", "-6", "--", "src/forgel/task_review.py", "tests/test_task_review.py"]` → exit 0
- `["git", "grep", "-n", "_only_attributed_commits", "--", "src/forgel/task_review.py"]` → exit 0
- `["git", "grep", "-n", "sizing", "--", "src/forgel/product.py", "src/forgel/planner.py", "src/forgel/chat.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review"]` → exit 0
- `["git", "grep", "-n", "sizing", "--", "src/forgel/client_cli.py", "src/forgel/console.py", "src/forgel/live.py", "src/forgel/telegram.py", "docs/engine-behaviour.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live", "tests.test_task_review"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live", "tests.test_task_review"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["git", "diff", "--", "src/forgel/task_review.py"]` → exit 0
- `["git", "diff", "--", "tests/test_task_review.py"]` → exit 0
- `["git", "grep", "-n", "-E", "\"status\"|\"rework_count\"|\"commits\"", "--", "docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json"]` → exit 0
- `["git", "diff", "--stat", "HEAD", "--", "docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live"]` → exit 0
- `["git", "log", "--oneline", "-3", "--", "src/forgel/product.py", "src/forgel/planner.py"]` → exit 0
- `["git", "diff", "--stat", "HEAD", "--", "src", "tests", "docs/engine-behaviour.md"]` → exit 0
- `["git", "merge-base", "--is-ancestor", "90458f4", "HEAD"]` → exit 0
- `["git", "log", "--oneline", "-25"]` → exit 0
- `["git", "show", "--stat", "--oneline", "02b9ed7"]` → exit 0
- `["git", "show", "--stat", "--oneline", "7313b81", "f032d3d"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review"]` → exit 0
- `["git", "log", "--oneline", "-2", "--", "docs/engine-behaviour.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-14"]` → exit 0
- `["git", "show", "--stat", "f84a70e", "178b96f", "d651cca"]` → exit 0
- `["git", "diff", "--", "src/forgel/task_review.py"]` → exit 0
- `["git", "log", "--oneline", "-6", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "show", "18d44ef", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "log", "--oneline", "-4", "--", "docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json"]` → exit 0
- `["git", "grep", "-n", "-E", "\"status\"|\"stage\"|\"outcome\"", "--", "docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json"]` → exit 0
- `["git", "log", "--oneline", "18d44ef..90458f4"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live"]` → exit 0
- `["git", "grep", "-n", "-E", "def size|def current_sizing|def sizing_statement|sizing_statement|sizing =", "--", "src/forgel/product.py", "src/forgel/planner.py"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-12"]` → exit 0
- `["git", "grep", "-n", "-E", "\"commits\"|\"status\"|\"stage\"", "--", "docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json"]` → exit 0
- `["git", "show", "--stat", "18d44ef"]` → exit 0
- `["git", "show", "--stat", "ab6d3e5", "90458f4"]` → exit 0
- `["git", "show", "18d44ef", "--", "src/forgel/client_cli.py"]` → exit 0
- `["git", "show", "7fff8fc", "--stat"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live", "tests.test_client"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_telegram", "tests.test_console", "tests.test_live", "tests.test_client"]` → exit 0

## Final Test Output

```
.................................................................................................................................................................................................................error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpxy_0e887/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpxy_0e887/model-script.json does not exist
.......[spec] task 1/1: writing
[plan] client-5dd9db34: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
.................error: task 20261213183521_broken-change is not complete (failed); its state is unchanged
.error: task 20261213183521_add-a-health-endpoint needs --notes with the reason it is sent back
.......
----------------------------------------------------------------------
Ran 248 tests in 42.809s

OK

```

## Actions

- run: ['git', 'status', '--short'] — see what is uncommitted before deciding the remaining work
- run: ['git', 'log', '--oneline', '-12'] — see the recent commit series around this task
- run: ['python3', '-c', 'from pathlib import Path\nfrom forgel.layout import ProjectLayout\nfrom forgel.tasks import get_task\nfrom forgel.task_review import task_diff\nlayout = ProjectLayout.detect(Path(\'.\'))\ntask = get_task(layout, \'20261213105736_size-a-new-product-request-by-volume-bef\')\ntext = task_diff(layout, task)\nprint(\'LEN\', len(text))\nprint(\'has tasks list hunk:\', \'"tasks": tasks\' in text)\nprint(\'has planned hunk:\', \'stage == "planned"\' in text)\nprint(\'has sizing statement:\', \'sizing_statement\' in text)\nprint(\'--- files ---\')\nfor line in text.splitlines():\n    if line.startswith(\'+++\') or line.startswith(\'---\'):\n        print(line)'] — check whether this task's reviewed diff still contains the unrelated client hunks
- read_file: docs/program/agent/20261213105736_size-a-new-product-request-by-volume-bef.review.md
- run: ['git', 'grep', '-n', '-E', '"commits"|"status"|"stage"', '--', 'docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json'] — see the recorded commits and status of this task
- search_files: attributed|def task_diff|def _diff|merge-base|rev-list @ src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- bash: cd /Users/okalistratov/Documents/sites/metaharness && python3 - <<'EOF'
from pathlib import Path
from forgel.layout import ProjectLayout
from forgel.tasks import get_task
from forgel.task_review import task_diff, _attributed
layout = ProjectLayout.detect(Path('.'))
task = get_task(layout, '20261213105736_size-a-new-product-request-by-volume-bef')
files, commits = _attributed(task)
print('files', files)
print('commits', commits)
text = task_diff(layout, task)
print('LEN', len(text))
print('tasks-list hunk present:', '"tasks": tasks' in text)
print('planned hunk present:', 'stage == "planned"' in text)
print('sizing present:', 'sizing_statement' in text)
for line in text.splitlines():
    if line.startswith('+++') or line.startswith('---'):
        print(line)
EOF — print the attributed diff summary for this task
- read_file: docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- run: ['git', 'show', '--stat', '18d44ef'] — see this task's first commit file set
- run: ['git', 'show', '--stat', 'ab6d3e5', '90458f4'] — see the other two attributed commits' file sets
- run: ['git', 'show', '18d44ef', '--', 'src/forgel/client_cli.py'] — see exactly what this task's own commit changed in the client surface
- run: ['git', 'show', '7fff8fc', '--stat'] — confirm the interleaved commit that carries the client state hunks
- search_files: def test_.*plan|sizing|cli_plan_header @ tests/test_client.py
- search_files: sizing_statement|current_sizing|def size\( @ src/forgel/product.py
- read_file: tests/test_client.py
- read_file: tests/test_client.py
- read_file: src/forgel/client_cli.py
- search_files: plan_project|^from|^import @ src/forgel/client_cli.py
- search_files: plan_project @ tests
- read_file: tests/test_console.py
- read_file: src/forgel/task_review.py
- search_files: "files_changed" @ docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json
- search_files: class PlanResult @ src/forgel/planner.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/client_cli.py
- search_files: _call\(\s*"plan"|"plan",\n? @ tests/test_client.py
- search_files: add_parser\(\s*"plan"|\"plan\", @ src/forgel/cli.py
- search_files: --goal @ src/forgel
- read_file: tests/test_client.py
- edit_file: tests/test_client.py — import PlanResult for the new client plan test
- edit_file: tests/test_client.py — prove the sizing statement reaches the owner through the client plan reply before the plan header
- run: ['python3', '-m', 'unittest', 'tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply'] — run the new client test
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_planner', 'tests.test_telegram', 'tests.test_console', 'tests.test_live', 'tests.test_client'] — run the task test set plus the touched client suite
- search_files: sizing @ docs/engine-behaviour.md
- search_files: between|other work|same file @ tests/test_task_review.py
- read_file: tests/test_task_review.py
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — syntax check the edited test module
- run: ['python3', '-m', 'unittest', 'tests.test_task_review'] — confirm the attributed-diff behaviour that clears the recorded finding still passes
