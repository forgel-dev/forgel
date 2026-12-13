# Task Review: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-13T18:08:46+00:00

## Summary

The volume-sizing behaviour itself is implemented coherently: the product agent sizes a new request before any plan (model-backed, reusing a recorded sizing for the same request), the sizing statement is announced to the owner through the live channel, the console and the CLI/typed plan reply before the plan header, a split request re-targets the plan to its first release only and forbids the later releases from becoming tasks, and documentation and tests were added. However, the attributed change also commits hunks in the engine's client-facing view surface (`src/forgel/client_cli.py`: a new `tasks` list in `project_view` and treating a `planned` release as the current release) that serve no requirement of this task and belong to the separate live-status/client work of this release. The developer escalated a comparable unrelated review-stage change instead of committing it, so this inclusion is inconsistent with the change-set rule, and it introduces unrequested behaviour into the diff.

## Requirements

- Every new product request is sized by volume before any plan for it exists (FR-1, FR-2, AC-5).: pass — plan_project computes the sizing (product.current_sizing plus product.size when the product agent is enabled) before the plan model call, and the statement is announced to the owner through the announce callback before the plan is produced.
- A compact request, and a request bundling unrelated compact features, is one release; only a request needing several large iterations is split (FR-3, FR-5, AC-1, AC-3).: pass — The sizing kind is one_release or several_releases, judged by volume and not by feature count; the one-release statement names no later release. Covered by the product and planner tests.
- A split statement names each later release with its functionality and only the first release is planned; the following planning works from the stated sizing (FR-4, FR-11, FR-13, AC-2, AC-6).: pass — plan_project re-targets the plan goal to the first release, adds a binding note that the later releases must not become tasks, and uses the first release for the plan id, specs and release review.
- The owner is told the sizing before any plan exists, on the owner-facing surfaces (FR-9, FR-10, FR-12, AC-5).: pass — The statement is announced by the console, the live channel and the Telegram path during planning, and prepended to the plan reply/CLI/typed plan text when no live channel carries it.
- Facts the estimate needs are researched by the product agent rather than asked of the owner (FR-7, FR-8, AC-4).: pass — product.size uses the existing repository-read and web-research tools (repo_tools RESEARCH_ACTIONS, web_tools provider_for) instead of prompting the owner.
- Sizing happens once per new product request; a sized request keeps its sizing until the owner explicitly asks for another (FR-6, FR-14, AC-7).: pass — The sizing is recorded with a digest of the request and reused for the same request; a new owner request is sized on its own body of work. Exercised by the planner/product tests.
- The change is judged as a whole and contains only what this task needs, with changes to the client excluded (scope boundaries, non-goals).: fail — src/forgel/client_cli.py adds a `tasks` list to project_view and treats a `planned` release as the current release in release_view. Neither serves volume sizing; they change the client's state/current-work surface, which the specification lists as out of scope, and they sit beside the sizing-only hunk in the same file.
- Documentation is updated as text and judged by reading, without adding tests that read documentation.: pass — docs/engine-behaviour.md gains a volume-sizing section and an acceptance bullet; no documentation-reading test was added.

## Blocking

- Unrequested client-facing changes committed in src/forgel/client_cli.py: project_view now returns a full `tasks` list and release_view reports a `planned` release as the current release. These belong to the separate live-status/client work of this release, are outside this task's requirements and its explicit non-goal on client changes, and were not escalated like the comparable unrelated change in src/forgel/task_review.py.

## Test Removals

- none


