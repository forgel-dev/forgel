# Agent Run: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Status: `done`
- Repository: `main`
- Steps: 108
- Finished: 2026-12-13T11:59:39+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Sizing is part of the product agent stage, so it follows the existing product-agent setting; the runtime enables that stage by default, and direct Settings construction used by tests keeps it off.
- The engine's owner-facing surfaces deliver one reply per turn. The sizing is therefore decided and recorded before any plan artifact is written, and its statement is rendered immediately before the plan content in the same owner reply.
- The stated sizing is stored in the project's product record and reaches the planner, coder, reviewer and auditor through the normal product block.
- A sizing belongs to the request text it was decided for: planning the same request reuses it, while a different new product request is sized afresh; an explicit re-size is available through the sizing step.
- The later releases of a split are named in the sizing and statement but not written to the roadmap, which is the next task of the line.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 108
- Estimated input tokens (all calls): 10944860
- Provider input/output tokens: 13621306 / 61362
- Provider cache hit/miss tokens: 13492352 / 128954
- Estimated prompt at the end: 141684 tokens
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

Implemented volume sizing of a new product request before any plan.

The product agent now has a dedicated sizing step (`product.size`) that estimates how much work a request carries and decides between one release and several, using the same read-only repository actions and web search/fetch the planner already uses, so the owner is never asked for facts the agent can research itself. The sizing is stored in the product record (`docs/program/product.json` and `.md`) and included in the product block every role reads, keyed by the request so a sized request keeps its sizing until it is explicitly re-sized.

`plan_project` runs the sizing (when the product agent is enabled) before the planner and before any plan artifact is written. A one-release sizing plans the whole request; a several-release sizing bounds the planner, specification writer and release review to the first release, and the later releases are named with their functionality in the statement and left out of the plan. The sizing statement is returned with the plan result and rendered before the plan in the chat, CLI and client plan output, so the owner learns the sizing first.

Tests added for: one-release sizing, split sizing naming every later release and its functionality, a bundle of unrelated compact features staying one release, project research and public-web research before deciding, sizing reuse and explicit re-sizing, planning only the first release of a split, a one-release plan covering the whole request, sizing happening before the planner and being recorded, a recorded sizing not being re-decided, and the sizing statement preceding the plan in the owner reply.

Test command: `python3 -m unittest tests.test_product tests.test_planner tests.test_telegram` (all 107 tests pass). The repository lint `compileall` check passes too.

## Files Changed

- `docs/engine-behaviour.md`
- `src/forgel/chat.py`
- `src/forgel/cli.py`
- `src/forgel/client_cli.py`
- `src/forgel/planner.py`
- `src/forgel/product.py`
- `src/forgel/runtime_model.py`
- `tests/test_planner.py`
- `tests/test_product.py`
- `tests/test_telegram.py`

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

## Final Test Output

```
...........................................................................................................
----------------------------------------------------------------------
Ran 107 tests in 23.806s

OK

```

## Actions

- list_files — See the engine modules to locate the product agent and sizing logic.
- search_files: product agent|product_agent|ProductAgent|sizing|volume @ . — Find existing product agent and any sizing code.
- read_file: src/forgel/product.py
- read_file: src/forgel/config.py
- search_files: product\.refresh|needs_refresh|product_agent|refresh\( @ src/forgel
- read_file: src/forgel/planner.py
- search_files: RESEARCH_ACTIONS|def execute_repo_action|def provider_for|def _system_prompt|RepoActionError @ src/forgel
- read_file: src/forgel/repo_tools.py
- read_file: src/forgel/repo_tools.py
- read_file: src/forgel/planner.py
- search_files: ^def create_plan|^def plan|release_class @ src/forgel/planner.py
- read_file: src/forgel/release_train.py
- search_files: plan_project\(|product request|new product|request recorded @ src/forgel
- read_file: src/forgel/agent.py
- read_file: src/forgel/runtime_ops.py
- read_file: tests/test_product.py
- search_files: "plan"|plan_project|AGENT_ACTIONS @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- search_files: _plan_arguments|def handle|def respond|def answer|def run_turn|def _execute @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/chat.py
- read_file: docs/program/plans/20261213103833_size-a-large-product-request-by-volume-i.md
- read_file: src/forgel/planner.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/planner.py
- search_files: result\.actions|\.actions\b|plan_request @ src/forgel/chat.py
- search_files: sizing_statement|PlanResult\(|result\.notes|plan\.notes @ src/forgel
- read_file: src/forgel/chat.py
- read_file: src/forgel/planner.py
- search_files: case "plan"|== "plan" @ src/forgel/chat.py
- read_file: src/forgel/chat.py
- search_files: open_requests|request_path|release_replan|release.*request @ src/forgel *.py
- search_files: sizing|sized|volume @ docs/program/specs
- search_files: D-053|D-054|D-055|D-056 @ PLAN.md
- read_file: docs/engine-behaviour.md
- search_files: plan_project\(|product_agent|ScriptedModelClient @ tests
- read_file: src/forgel/cli.py
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/release_train.py
- run: ['bash', '-c', 'cat docs/program/product.json | head -c 2000'] — Inspect the live product record shape.
- read_file: docs/program/product.md
- read_file: docs/program/product.json
- search_files: ResearchProvider|provider_for|web_search|DuckDuckGo|class .*Provider @ tests
- read_file: tests/test_web_tools.py
- read_file: src/forgel/web_tools.py
- search_files: class ScriptedModelClient|requests|def complete @ src/forgel/model.py
- read_file: src/forgel/model.py
- run: ['bash', '-c', 'ls tests | head -80'] — List test modules to place new tests appropriately.
- search_files: def test_|class |plan_project\(|_responses @ tests/test_planner.py
- read_file: tests/test_planner.py
- search_files: def test_plan|_plan\(|chat_plan_header|def setUp @ tests/test_chat.py
- run: ['bash', '-c', 'ls tests'] — List test files; shell-free listing by directory tool instead.
- list_files — See test module names.
- search_files: ^class .*Chat|^class .*CLI|chat_plan_header @ tests
- search_files: ChatGateway|_plan\(|plan_project @ tests
- read_file: tests/test_console.py
- read_file: tests/test_telegram.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/runtime_model.py
- read_file: src/forgel/runtime_model.py
- read_file: tests/test_runtime_model.py
- read_file: src/forgel/runtime_model.py
- read_file: src/forgel/web_tools.py
- read_file: src/forgel/program_manifest.py
- edit_file: src/forgel/product.py — The sizing step needs the same read-only research actions the planner already uses.
- edit_file: src/forgel/product.py — The product record must hold the volume sizing of the request.
- edit_file: src/forgel/product.py — Normalize the sizing so an invalid stored value never reaches planning.
- edit_file: src/forgel/product.py — Add the sizing lookup and the owner-facing statement.
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — The sizing belongs to the product block so every role reads the same decision.
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Render the sizing into the human-readable product document.
- edit_file: src/forgel/product.py — A decision refresh must not erase the recorded sizing.
- edit_file: src/forgel/product.py — Add the volume sizing step with the agent's own repository and web research.
- edit_file: src/forgel/planner.py — Size the request before any plan and bound planning to the first release when split.
- read_file: src/forgel/planner.py
- edit_file: src/forgel/planner.py — Bound the planner input to the planned release.
- edit_file: src/forgel/planner.py — The plan is identified by the bounded release it covers.
- search_files: layout, goal|, goal,|# Plan: \{goal\}|title=goal|request=goal|goal=goal @ src/forgel/planner.py
- search_files: plan_goal @ src/forgel
- read_file: src/forgel/planner.py
- edit_file: src/forgel/planner.py — A split request's specifications cover the first release only.
- edit_file: src/forgel/planner.py — The requirements review judges the bounded release.
- edit_file: src/forgel/planner.py — The coverage matrix covers the bounded release.
- edit_file: src/forgel/planner.py — The dry-run review and coverage use the bounded release too.
- read_file: src/forgel/planner.py
- read_file: src/forgel/planner.py
- edit_file: src/forgel/planner.py — The real specifications are written from the bounded release.
- edit_file: src/forgel/planner.py — The release review judges the bounded release.
- edit_file: src/forgel/planner.py — The coverage matrix covers the bounded release.
- read_file: src/forgel/planner.py
- edit_file: src/forgel/planner.py — Keep the bounded goal a single release title; functionality travels with the scope note.
- edit_file: src/forgel/planner.py — Each task carries the bounded release scope it belongs to.
- edit_file: src/forgel/planner.py — The plan document names the release it covers.
- edit_file: src/forgel/planner.py — The release is titled as the planned first release while it keeps the owner request.
- edit_file: src/forgel/planner.py — The plan result carries the sizing and its owner-facing statement.
- edit_file: src/forgel/planner.py — Dry-run results report the sizing too.
- edit_file: src/forgel/planner.py — Dry-run results report the sizing too.
- edit_file: src/forgel/planner.py — The plan result carries the sizing statement to the owner.
- edit_file: src/forgel/chat.py — State the sizing to the owner ahead of the plan in the chat.
- edit_file: src/forgel/cli.py — State the sizing to the owner ahead of the plan on the command line.
- edit_file: src/forgel/client_cli.py — State the sizing to the owner ahead of the plan in the client protocol.
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/control_flow.py
- search_files: hands a product request|product agent.*reconciled|maintain the product goal @ tests
- edit_file: src/forgel/runtime_model.py — The runtime map must name the sizing the product agent owns before planning.
- edit_file: src/forgel/runtime_model.py — The product agent's role now includes volume sizing.
- edit_file: src/forgel/runtime_model.py — Planning starts from a stated sizing.
- edit_file: docs/engine-behaviour.md — Document the new sizing behavior as a stable behavior, without implementation detail.
- edit_file: docs/engine-behaviour.md — The acceptance reading list includes the new sizing behavior.
- run: ['python3', '-m', 'unittest', 'tests.test_product'] — Check the product module still imports and existing product tests pass.
- read_file: src/forgel/repo_tools.py
- search_files: def entries|def set_entries @ src/forgel/program_manifest.py
- read_file: src/forgel/program_manifest.py
- edit_file: tests/test_product.py — Add unit tests for each sizing acceptance criterion.
- edit_file: tests/test_product.py — Remove a duplicated assertion.
- run: ['python3', '-m', 'unittest', 'tests.test_product'] — Run the product tests including the new sizing tests.
- read_file: src/forgel/release_train.py
- edit_file: tests/test_planner.py — Planner tests need to seed and inspect the recorded sizing.
- edit_file: tests/test_planner.py — Cover split, compact, pre-plan sizing and sizing reuse in the planner.
- edit_file: tests/test_planner.py — Simplify the split planning test to one plan and one prompt inspection.
- run: ['python3', '-m', 'unittest', 'tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release', 'tests.test_planner.PlannerTest.test_a_one_release_sizing_plans_the_whole_request', 'tests.test_planner.PlannerTest.test_sizing_happens_before_the_planner_and_is_recorded', 'tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again'] — Run the new planner sizing tests.
- run: ['python3', '-m', 'unittest', 'tests.test_planner'] — Check planner behavior and existing planner tests after the sizing integration.
- run: ['python3', '-m', 'unittest', 'tests.test_runtime_model'] — Check the runtime model tests after updating the product stage and handoff.
- search_files: client_cli\.plan|def plan\(|client_plan @ tests
- run: ['python3', '-m', 'unittest', 'tests.test_console', 'tests.test_telegram'] — Check chat and console plan replies with the sizing statement.
- run: ['python3', '-m', 'unittest', 'tests.test_runtime_ops', 'tests.test_agent', 'tests.test_questions', 'tests.test_web_tools'] — Check the other planning and research paths touched by the change.
- edit_file: src/forgel/chat.py — Keep the chat compatible with plan results that carry no sizing.
- edit_file: src/forgel/cli.py — Keep the CLI compatible with plan results that carry no sizing.
- edit_file: src/forgel/client_cli.py — Prepare a robust statement read for the client output.
- read_file: src/forgel/client_cli.py
- edit_file: src/forgel/client_cli.py — Fix the client plan text construction to be robust and syntactically correct.
- edit_file: src/forgel/client_cli.py — Keep the client envelope compatible with plan results that carry no sizing.
- run: ['python3', '-m', 'py_compile', 'src/forgel/product.py', 'src/forgel/planner.py', 'src/forgel/chat.py', 'src/forgel/cli.py', 'src/forgel/client_cli.py', 'src/forgel/runtime_model.py'] — Catch syntax errors in the edited modules.
- run: ['python3', '-m', 'unittest', 'tests.test_telegram.SelectionAndAgentTest.test_plain_language_plan_action', 'tests.test_telegram.SelectionAndAgentTest.test_plan_command_queues_a_backlog', 'tests.test_telegram.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating'] — Rerun the plan reply tests that use a plan result without new fields.
- search_files: class .*Router|def __init__|self\.send|sender|def handle\( @ src/forgel/chat.py
- read_file: src/forgel/chat.py
- run: ['python3', '-m', 'unittest', 'tests.test_console', 'tests.test_telegram'] — Confirm all chat and console plan tests pass with the sizing statement.
- run: ['python3', '-m', 'unittest', 'tests.test_product'] — Re-run product tests after all edits.
- read_file: tests/test_telegram.py
- edit_file: tests/test_telegram.py — Assert the owner-facing reply states the sizing before the plan.
- run: ['python3', '-m', 'unittest', 'tests.test_telegram.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan'] — Verify the owner-facing ordering of the sizing statement and the plan.
- search_files: ^lint:|^test:|ruff|mypy|flake8 @ Makefile
- read_file: Makefile
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint target.
- edit_file: src/forgel/product.py — Make clear the new request is sized on its own volume rather than by the earlier record.
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_planner'] — Re-run the sizing and planner tests after the prompt adjustment.
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- read_file: src/forgel/planner.py
- run: ['python3', '-m', 'unittest', 'tests.test_telegram', 'tests.test_console', 'tests.test_product', 'tests.test_planner', 'tests.test_runtime_model', 'tests.test_runtime_ops', 'tests.test_agent', 'tests.test_questions', 'tests.test_web_tools'] — Run all test modules touched by the sizing change.
- edit_file: src/forgel/client_cli.py — Keep the client operation contract unchanged; the statement reaches the owner through the reply text.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Re-run lint after the client output adjustment.
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_planner', 'tests.test_telegram'] — Confirm the final code still passes the sizing, planner and owner reply tests.
- read_file: src/forgel/chat.py
- read_file: src/forgel/cli.py
- read_file: src/forgel/client_cli.py
- edit_file: tests/test_product.py — Assert the sizing reaches the product block every role reads.
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_planner', 'tests.test_telegram'] — Final run of the changed test modules.
