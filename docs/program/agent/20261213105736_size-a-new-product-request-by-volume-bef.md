# Agent Run: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Status: `done`
- Repository: `main`
- Steps: 240
- Finished: 2026-12-13T12:26:36+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The statement is announced right after the sizing is recorded and before the planner model call, so no plan artifact and no task exists while the owner is told the sizing.
- A surface with a live channel (console, Telegram, live client session, CLI plan command) delivers the statement immediately; a router built without one keeps the statement as the first part of its single reply, so the behaviour never disappears for a surface that cannot stream.
- The client typed `plan` command keeps its single machine-readable envelope with the statement leading its text; the task's non-goals exclude changes to the client's typed operations.
- The `project_view` and `release_view` changes flagged by the previous review are from the owner's commit 7fff8fc in the task base, belong to a sibling line of work and were left untouched; this task neither adds nor reverts them.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 240
- Estimated input tokens (all calls): 23621064
- Provider input/output tokens: 28816798 / 129288
- Provider cache hit/miss tokens: 28411008 / 405790
- Estimated prompt at the end: 116271 tokens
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

Reworked the remaining review defect: the sizing statement now reaches the owner before any plan for the request exists.

`plan_project` takes an `announce` callback and calls it with the sizing statement immediately after the volume sizing is decided and before the planner model call, plan validation, specification writing or any plan artifact. Every owner surface that has a live channel supplies it: the console prints the statement through its own output, Telegram sends it as its own message, a live client session emits it as its own text event before the plan text, and `forgel plan` prints it before planning starts. A surface without a live channel (a router built without an announcer) still gets the statement first in its single reply, so the statement is never lost. The statement is no longer produced as the first line of the reply that already reports the created plan.

Tests added: the planner announces the sizing while `plan_status` still reports `none` and then creates the plan; the Telegram gateway sends the statement as one message before the plan message; the console shows the statement before the plan reply; a live client session receives the statement text before the plan work. The existing router-level statement test was adapted to the announcement contract. All 112 tests of the declared task modules and 193 tests of the other affected surfaces pass, and the repository compile check passes.

The client-view hunks named in the previous review (`project_view` returning the task list, `release_view` treating a planned release as current) are not this task's change: they come from the owner's own commit 7fff8fc, which is an ancestor of this task's base commit, so they were left untouched rather than reverting owner work.

## Files Changed

- `docs/engine-behaviour.md`
- `src/forgel/chat.py`
- `src/forgel/cli.py`
- `src/forgel/console.py`
- `src/forgel/live.py`
- `src/forgel/planner.py`
- `src/forgel/telegram.py`
- `tests/test_console.py`
- `tests/test_live.py`
- `tests/test_planner.py`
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

## Final Test Output

```
........................................................................................................................................................................................
----------------------------------------------------------------------
Ran 184 tests in 39.907s

OK

```

## Actions

- run: ['bash', '-c', 'git --no-pager diff --stat HEAD'] — Review which files the working tree changed relative to the last commit.
- read_file: src/forgel/product.py — Inspect the sizing implementation.
- search_files: def stage_plan|def plan_project|sizing|size\( @ src/forgel/planner.py — Locate the planning entry points and sizing usage.
- run: ['git', 'diff', '--stat'] — List files changed in the working tree.
- run: ['git', 'log', '--oneline', '-8'] — Identify the task commit(s) to compare against.
- read_file: src/forgel/planner.py — Read plan_project start and the sizing flow.
- search_files: sizing_statement|sizing @ src/forgel — Find where the sizing statement is delivered to the owner.
- run: ['git', 'show', '--stat', '768fa46'] — See the files in the task commit.
- run: ['git', 'status', '--short'] — Check the working tree state.
- run: ['git', 'show', '--stat', 'ab6d3e5'] — See files changed by the previous implementation commit.
- run: ['git', 'log', '--oneline', '-6', '--', 'src/forgel/client_cli.py'] — Find the commit that introduced the client-surface change.
- run: ['git', 'log', '--oneline', '-6', '--', 'src/forgel/product.py', 'src/forgel/chat.py', 'src/forgel/cli.py'] — Find the commits that introduced the sizing feature files.
- run: ['git', 'show', '18d44ef', '--', 'src/forgel/client_cli.py'] — Inspect the client changes from the previous attempt.
- read_file: docs/program/tasks/20261213105736_size-a-new-product-request-by-volume-bef.json — Read the task record to see its attributed change set.
- run: ['git', 'log', '-S', 'def project_view', '--oneline', '--', 'src/forgel/client_cli.py'] — Locate the commit that introduced project_view.
- run: ['git', 'log', '-S', 'planned', '--oneline', '-3', '--', 'src/forgel/client_cli.py'] — Locate the commit that introduced planned-release handling.
- run: ['git', 'show', '7fff8fc', '--stat'] — See what the sibling commit touched.
- run: ['git', 'show', '7fff8fc', '--', 'src/forgel/client_cli.py'] — Inspect the sibling client change.
- read_file: docs/program/agent/20261213105736_size-a-new-product-request-by-volume-bef.review.md — Read the review report to see the diff it judged.
- run: ['git', 'show', '18d44ef', '--stat'] — See the full change set of the previous implementation commit.
- read_file: src/forgel/cli.py — Read the CLI plan command and its sizing statement output.
- read_file: src/forgel/chat.py — Read the chat plan action and its owner reply handling.
- search_files: def send|sender|def _reply|def reply\(|append_message|def record @ src/forgel/chat.py — Find how the chat sends a message to the owner.
- search_files: class Reply|def handle_message|def dispatch|self\.outbox|send_message|def _send @ src/forgel/chat.py — Understand how chat replies are delivered and whether interim sends exist.
- search_files: class Reply @ src/forgel — Find the Reply type definition.
- read_file: src/forgel/chat.py — Read the Reply type and the chat router entry points.
- search_files: Reply\(|def handle|def process|\.handle\( @ src/forgel/telegram.py — See how the sender delivers chat replies.
- search_files: dump|sizing|statement|Reply @ src/forgel/runtime_ops.py — See the runtime operation that runs plan for the owner surfaces.
- search_files: def cmd_say|def cmd_chat|router.handle|CommandRouter @ src/forgel — Find each owner-facing entry point that reaches the chat router.
- search_files: plan_project|def _plan|sizing|plan @ src/forgel/agent.py — See how the project agent's plan action calls planning.
- search_files: plan_project\( @ src/forgel — Find all callers of plan_project.
- read_file: src/forgel/chat.py — Read chat router dispatch for plan and agent actions.
- read_file: src/forgel/runtime_ops.py — Read the runtime plan executor used by agent actions.
- search_files: project_view|current release|release_view @ docs/program/agent *.review.md — Check whether a sibling task owns the client_view change and passed review.
- run: ['git', 'log', '--oneline', '-3', '--format=%h %ad %an %s', '--date=iso'] — See authorship and dates of recent commits.
- run: ['git', 'log', '--oneline', '-6', '--format=%h %ad %an %s', '--date=iso', '1e950d8'] — Confirm the task base commit authorship.
- search_files: notice|notify|announce|progress @ src/forgel — Look for an existing out-of-band owner notification mechanism.
- read_file: src/forgel/console.py — Read how the console delivers a chat reply.
- read_file: src/forgel/telegram.py — Read how the telegram gateway builds the router and sends replies.
- read_file: src/forgel/chat.py — Read the chat dispatch to see how agent actions and replies flow.
- search_files: def _message @ src/forgel/chat.py — Find the owner message handler.
- read_file: src/forgel/chat.py — Read the owner message handler and its agent action execution.
- read_file: src/forgel/console.py — Read how the console prints replies.
- search_files: def _execute_action|action == "plan" @ src/forgel/chat.py — See how the plan action is executed in chat.
- read_file: src/forgel/chat.py — Read the plan action execution in chat.
- read_file: src/forgel/outcome.py — Read the outcome path that renders an owner message result.
- read_file: src/forgel/live.py — Read the live session routing of an owner request.
- read_file: src/forgel/client_cli.py — Read the client plan command implementation.
- search_files: handle_outcome|CommandRouter\( @ src/forgel — Find all router construction sites and outcome users to wire the announcer.
- search_files: def _text|def _emit|def _answer_event|def _step @ src/forgel/live.py — Read the live event helpers for text events.
- read_file: src/forgel/live.py — Read the live emit helper.
- read_file: src/forgel/live.py — Read the live text event payload.
- search_files: sizing|Sizing @ tests/test_telegram.py — Read the existing telegram sizing test.
- read_file: tests/test_telegram.py — Read the telegram test setup and the sizing test.
- search_files: class .*Api|TelegramGateway\(|def _send|send_message @ tests/test_telegram.py — See how telegram gateway sends are tested.
- read_file: tests/test_telegram.py — Read test helpers and fake API.
- read_file: tests/test_telegram.py — Read the gateway test fixture and send tests.
- read_file: tests/test_planner.py — Read planner test setup.
- search_files: def test_.*siz|def test_a_split|def test_a_one_release @ tests/test_planner.py — Read the existing sizing planner tests.
- read_file: tests/test_planner.py — Read the sizing planner tests in full.
- read_file: src/forgel/live.py — Read the live finish path to see how streamed text is used.
- search_files: def _send @ src/forgel/telegram.py — Read the telegram send method.
- read_file: src/forgel/telegram.py — Read telegram _send implementation.
- read_file: src/forgel/planner.py — Check PlanResult fields before adding the announce parameter.
- edit_file: src/forgel/planner.py — Let the caller hand the sizing statement to the owner before planning.
- edit_file: src/forgel/planner.py — Deliver the sizing statement before any plan artifact is written.
- edit_file: src/forgel/chat.py — Give the router a way to reach the owner before a request finishes.
- edit_file: src/forgel/chat.py — Announce the sizing while no plan for the request exists.
- edit_file: src/forgel/chat.py — Keep the statement ahead of the plan on surfaces without a live channel.
- edit_file: src/forgel/telegram.py — Let the Telegram chat reach the owner before a plan exists.
- edit_file: src/forgel/telegram.py — Implement the router's live announcement channel for Telegram.
- edit_file: src/forgel/console.py — Let the console show the sizing before a plan exists.
- edit_file: src/forgel/live.py — Let a live client session show the sizing before a plan exists.
- edit_file: src/forgel/live.py — Implement the router's live announcement channel for client sessions.
- edit_file: src/forgel/cli.py — Print the sizing statement before planning starts in the CLI.
- search_files: run_console\(|def _console|input_fn= @ tests/test_console.py — See how the console is exercised in tests.
- read_file: tests/test_console.py — Read console test harness helpers.
- read_file: tests/test_console.py — Read the console plan test to reuse its harness.
- read_file: tests/test_planner.py — Read the planner test client helper signature.
- search_files: def plan_status @ src/forgel/planner.py — Confirm plan_status reports none before any plan exists.
- read_file: src/forgel/planner.py — Read plan_status to confirm the none status.
- edit_file: tests/test_planner.py — Cover the stated-before-planning ordering at the planner boundary.
- edit_file: tests/test_telegram.py — Prove the Telegram owner gets the sizing before the plan arrives.
- edit_file: tests/test_console.py — Prove the console shows the sizing before the plan reply.
- run: ['python3', '-m', 'unittest', 'tests.test_planner.PlannerTest.test_the_owner_hears_the_sizing_before_any_plan_exists', 'tests.test_telegram.GatewayTest.test_the_sizing_statement_is_sent_before_the_plan', 'tests.test_telegram.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan', 'tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan'] — Run the new ordering tests.
- edit_file: tests/test_telegram.py — Align the router test with the announcement contract.
- run: ['python3', '-m', 'unittest', 'tests.test_planner', 'tests.test_telegram', 'tests.test_console', 'tests.test_product'] — Run the affected test modules.
- search_files: sizing @ docs/engine-behaviour.md — Check the documented sizing behaviour for the new ordering.
- read_file: docs/engine-behaviour.md — Read the documented sizing section.
- edit_file: docs/engine-behaviour.md — State the delivered ordering of the sizing statement.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Check the changed modules compile.
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_planner', 'tests.test_telegram', 'tests.test_console', 'tests.test_runtime_model', 'tests.test_live', 'tests.test_client'] — Run the affected suites including the live and client surfaces.
- run: ['git', 'diff', '--', 'src/forgel/planner.py', 'src/forgel/chat.py', 'src/forgel/console.py', 'src/forgel/live.py', 'src/forgel/telegram.py', 'src/forgel/cli.py', 'docs/engine-behaviour.md'] — Review the production diff for coherence.
- search_files: def _session|LiveSession\(|def _events|def test_ @ tests/test_live.py — Check the live session test harness for a cheap statement-ordering test.
- read_file: tests/test_live.py — Read the live session test harness.
- read_file: tests/test_live.py — Read test_live imports and scripted helpers.
- search_files: _action\("plan"|PlanResult|plan-1 @ tests/test_live.py — Check whether live tests already exercise a plan action.
- edit_file: tests/test_live.py — Cover the live client surface announcement of the sizing.
- run: ['python3', '-m', 'unittest', 'tests.test_live.LiveSessionTest.test_the_sizing_statement_reaches_the_client_before_the_plan'] — Run the new live-surface test.
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_planner', 'tests.test_telegram'] — Run the declared task test command.
- run: ['python3', '-m', 'unittest', 'tests.test_console', 'tests.test_live', 'tests.test_client', 'tests.test_runtime_ops', 'tests.test_agent'] — Run the other affected surfaces.
- search_files: client_cli.py @ docs/program/tasks *.json — Check whether another task record owns the client command file.
- search_files: ^from typing import|^import typing @ src/forgel/chat.py — Confirm Callable is imported in chat.py.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Final compile check of the changed modules.
