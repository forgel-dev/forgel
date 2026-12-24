# Agent Run: Deliver every inspection observation completely or page by page to the read-only roles

- Task: `20261224142159_deliver-every-inspection-observation-com`
- Status: `done`
- Repository: `main`
- Steps: 206
- Finished: 2026-12-24T16:52:53+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The declared e2e command names `python`, which is not installed in this sandbox; the same scenario was run with `python3` through the test wrapper and passed.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 206
- Estimated input tokens (all calls): 51481935
- Provider input/output tokens: 64208452 / 161868
- Provider cache hit/miss tokens: 63250688 / 957764
- Estimated prompt at the end: 443281 tokens
- State: not needed

## Specification (`docs/program/specs/20261224142159_deliver-every-inspection-observation-com.md`)

# Task Spec: Deliver every inspection observation completely or page by page to the read-only roles

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver every inspection observation completely or page by page to the read-only roles |
| Project | — |
| Task | `20261224142159_deliver-every-inspection-observation-com` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-24T15:07:55+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A role that looks at a project read-only — planning, requirements writing, product, controlling, review, dependency and adoption inspection, chat — receives a repository listing that stops after a fixed number of entries and search results that stop after a fixed number of matches with each matching line cut to a fixed number of characters. The remainder, including the last entries and the end of a match, cannot be requested at all, so a role reasons about a partial view of the project without being able to reach the rest. Some roles also reduce the inspection observation they receive to a fixed number of characters, and the project documentation presents a bounded listing and a bounded search as normal behaviour.

**Outcome:** Every observation a role receives from inspecting a project — the repository listing, search results and file content — is delivered whole when it fits one page and otherwise page by page through the same standard pagination the product uses for its other paged material: the material a role receives carries the observation's first page and its tail page with a manifest naming its full size, its page count and how to request any page, and any page is obtainable on request without repeating the inspection. No fixed number of entries or matches and no fixed character cut leaves any part, including the end, unreachable for any role that inspects a project, whether it is carrying out the work or inspecting read-only. The project documentation describes this complete or page-by-page delivery instead of stating a fixed stop for a listing or a search.

## Product Intent

Forgel reaches its decisions from the evidence of the real project, and its stated behaviour is honest about what a role is shown. The evidence a role inspects must therefore be complete or fully page-reachable, never silently bounded, in the same way the product already treats long command output and the other paged material.

## User Experience

A role inspecting a project sees a small listing or a small search result whole. When the listing or the search result is larger than one page, the role receives its first page and its tail page together with a manifest naming the full size, the page count and how to request any page, and asking for any page returns exactly that part of the same observation without doing the inspection again; the last entry of the listing and the last character of the last match are reachable. The complete observation stays available page by page for the rest of the run. A reader of the project documentation finds there that a listing, a search and file content are delivered whole or page by page with the end obtainable, and finds no statement that a listing or a search stops after a fixed number of entries or matches as normal behaviour.

## Roadmap

—

## Goals

- Deliver every inspection observation to every role that inspects a project whole when it fits one page and otherwise page by page, with every part including the end obtainable without repeating the inspection.
- Remove the fixed entry count from the repository listing and the fixed match count and per-match character cut from the search, so no remainder is unreachable.
- Keep the complete observation available page by page for the run.
- Make the project documentation describe the complete or page-by-page delivery and drop any statement that a listing or a search stops after a fixed number of entries or matches.

## Non-Goals

- Command output of commands run in a project and the retained records of failed commands — these belong to the command-output requirement of the same release and are not re-designed here.
- Web search and web fetch results, whose count comes from an outside provider.
- Redesign of the working agent's already delivered pagination of its own step observations; it stays as it is and is only required to keep holding.
- The Forgel Code client, an SDK, a Telegram bot and a web interface — separate future releases.
- Migration of the daemon API to a network-facing HTTP REST service and parallel work on several projects in one daemon — separate later releases recorded on the roadmap.
- Any automated check, guard or assertion that reads a documentation text.
- Introducing any new fixed character or count limit that again leaves a remainder of a listing or a search unreachable.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Hard character cuts of command output are removed: the full output reaches every reading role whole or page by page with the tail reachable, tests verify the tail reaches audit, QA and context instead of fixing the cut, documentation does not describe truncation as normal, and other places where a cut hides the tail are checked and fixed too. | User decision log D-155 (owner's message adding the no-truncation requirement to the replanned release) |
| — | Tail truncation of failure contexts is removed so full text reaches prompts, and long-context tests must verify the tail reaches the prompt. | User decision log D-080 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log D-123, D-143 |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | User decision log D-142 |
| — | The engine may be changed where that is required to achieve the goal. | User decision log D-141 (earlier D-121) |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | User decision log D-085, D-087 |

## Functional Requirements

- **FR-1**: A1: Every observation a role receives from inspecting a project — the repository listing, search results and file content — is delivered whole when it fits one page and otherwise page by page through the same standard pagination the product uses for its other paged material: the material carries the observation's first page and its tail page together with a manifest naming its full size, its page count and how to request any page.
- **FR-2**: A2: Any page of a paged inspection observation is obtainable on request and returns exactly that part of the stored observation without repeating the inspection that produced it; the complete observation stays available for the run, so all pages together are the complete observation, and file content keeps every character, including the end of a line longer than a page, obtainable.
- **FR-3**: A3: The same complete or page-by-page delivery holds for every role that inspects a project, both the role carrying out the work and the roles inspecting read-only (planning, requirements writing, product, controlling, review, dependency and adoption inspection, chat), and no role receives an inspection observation reduced to a fixed number of characters whose remainder cannot be requested.
- **FR-4**: B1: A repository listing returns every entry in the inspected scope; no fixed number of entries stops the listing, and a listing larger than one page is obtainable in full page by page, including its last entries.
- **FR-5**: B2: A repository listing ends with no marker hiding entries that cannot be requested; where paths are excluded from inspection as a matter of scope (control process records, secret-like files, generated and binary directories), those paths are excluded and no other entry is dropped.
- **FR-6**: C1: A search returns every match in the inspected scope; no fixed number of matches stops the search, and a search result larger than one page is obtainable in full page by page, including its last match.
- **FR-7**: C2: Every character of each match is reachable: a matching line is not cut to a fixed number of characters, and a matching line longer than one page is delivered across pages with every character from its first to its last obtainable.
- **FR-8**: C3: Obtaining further pages of a search result does not run the search again; the stored result is served page by page and the search happens once.
- **FR-9**: D1: The project documentation describes inspection observations — repository listing, search results and file content — as delivered whole when they fit one page and otherwise page by page with every part, including the end, obtainable; no documentation passage presents a repository listing or a search that stops after a fixed number of entries or matches as normal behaviour.

## User Stories

- As the planner deciding a release, I want the whole repository listing and every search match, including their end, so that I plan against the real project and not its first page.
- As the requirements writer, I want a large listing or search result delivered page by page with any page reachable, so that no part of the repository evidence is hidden from the specification.
- As the reviewer or the release auditor inspecting read-only, I want an inspection observation larger than one page delivered as its first page, its tail page and a manifest, and any page obtainable without repeating the inspection, so that my verdict never rests on a partial view.
- As the owner reading the project documentation, I want it to describe complete or page-by-page delivery instead of presenting a bounded listing or search as normal behaviour.

## Acceptance Criteria

- **AC-1**: A-1: An inspection observation larger than one page reaches a read-only role as its first page and its tail page with a manifest naming its full size, its page count and how to request any page, and a requested page returns exactly that part of the observation, including its end, while the inspection happens once — judged by the repository's own gate.
- **AC-2**: A-2: No role that inspects a project receives an inspection observation reduced to a fixed number of characters whose remainder cannot be requested — judged by the repository's own gate.
- **AC-3**: B-1: A repository listing larger than one page is obtainable in full page by page, including its last entries, by every role that inspects a project — judged by the repository's own gate.
- **AC-4**: B-2: A repository listing larger than the previous fixed entry count contains every entry in the inspected scope and ends with no marker hiding entries that cannot be requested — judged by the repository's own gate.
- **AC-5**: C-1: A search with more matches than one page returns every match, with every character of each match reachable, page by page and without repeating the search — judged by the repository's own gate.
- **AC-6**: C-2: A match on a line longer than one page, and a search result whose last match lies beyond the previous fixed match count, are both obtainable in full across pages with no fixed character cut hiding the end — judged by the repository's own gate.
- **AC-7**: D-1: No documentation passage states that a repository listing or a search stops after a fixed number of entries or matches as normal behaviour, and the documentation describes complete or page-by-page delivery with the end obtainable — judged by review of the documentation text.

## Work Packages

### 1. Complete or page-by-page inspection observations for every inspecting role
- A1: Every observation a role receives from inspecting a project — the repository listing, search results and file content — is delivered whole when it fits one page and otherwise page by page through the same standard pagination the product uses for its other paged material: the material carries the observation's first page and its tail page together with a manifest naming its full size, its page count and how to request any page.
- A2: Any page of a paged inspection observation is obtainable on request and returns exactly that part of the stored observation without repeating the inspection that produced it; the complete observation stays available for the run, so all pages together are the complete observation, and file content keeps every character, including the end of a line longer than a page, obtainable.
- A3: The same complete or page-by-page delivery holds for every role that inspects a project, both the role carrying out the work and the roles inspecting read-only (planning, requirements writing, product, controlling, review, dependency and adoption inspection, chat), and no role receives an inspection observation reduced to a fixed number of characters whose remainder cannot be requested.
- A-1: An inspection observation larger than one page reaches a read-only role as its first page and its tail page with a manifest naming its full size, its page count and how to request any page, and a requested page returns exactly that part of the observation, including its end, while the inspection happens once — judged by the repository's own gate.
- A-2: No role that inspects a project receives an inspection observation reduced to a fixed number of characters whose remainder cannot be requested — judged by the repository's own gate.

### 2. Repository listing without a fixed entry bound
- B1: A repository listing returns every entry in the inspected scope; no fixed number of entries stops the listing, and a listing larger than one page is obtainable in full page by page, including its last entries.
- B2: A repository listing ends with no marker hiding entries that cannot be requested; where paths are excluded from inspection as a matter of scope (control process records, secret-like files, generated and binary directories), those paths are excluded and no other entry is dropped.
- B-1: A repository listing larger than one page is obtainable in full page by page, including its last entries, by every role that inspects a project — judged by the repository's own gate.
- B-2: A repository listing larger than the previous fixed entry count contains every entry in the inspected scope and ends with no marker hiding entries that cannot be requested — judged by the repository's own gate.

### 3. Search without a fixed match bound and with full match text
- C1: A search returns every match in the inspected scope; no fixed number of matches stops the search, and a search result larger than one page is obtainable in full page by page, including its last match.
- C2: Every character of each match is reachable: a matching line is not cut to a fixed number of characters, and a matching line longer than one page is delivered across pages with every character from its first to its last obtainable.
- C3: Obtaining further pages of a search result does not run the search again; the stored result is served page by page and the search happens once.
- C-1: A search with more matches than one page returns every match, with every character of each match reachable, page by page and without repeating the search — judged by the repository's own gate.
- C-2: A match on a line longer than one page, and a search result whose last match lies beyond the previous fixed match count, are both obtainable in full across pages with no fixed character cut hiding the end — judged by the repository's own gate.

### 4. Documentation states complete or page-by-page inspection delivery
- D1: The project documentation describes inspection observations — repository listing, search results and file content — as delivered whole when they fit one page and otherwise page by page with every part, including the end, obtainable; no documentation passage presents a repository listing or a search that stops after a fixed number of entries or matches as normal behaviour.
- D-1: No documentation passage states that a repository listing or a search stops after a fixed number of entries or matches as normal behaviour, and the documentation describes complete or page-by-page delivery with the end obtainable — judged by review of the documentation text.

## End-to-end Scope

—

## Scope Boundaries

- Delivery of read-only project inspection observations — the repository listing, search results and file content — to every role that inspects a project, both the role carrying out the work and the roles inspecting read-only.
- Removal of the fixed entry count that stops a repository listing and of the fixed match count and per-match character cut that stop a search result, so every part of the result including its end is obtainable.
- Page-by-page delivery of an inspection observation larger than one page to the roles that inspect read-only, with any page obtainable without repeating the inspection, and retention of the complete observation.
- Correction of the project documentation passages that describe a bounded listing or search as normal behaviour.
- Command output of commands run in a project and the retained records of failed commands — these belong to the command-output requirement of the same release and are not re-designed here.
- Web search and web fetch results, whose count comes from an outside provider.
- Redesign of the working agent's already delivered pagination of its own step observations; it stays as it is and is only required to keep holding.
- The Forgel Code client, an SDK, a Telegram bot and a web interface — separate future releases.
- Migration of the daemon API to a network-facing HTTP REST service and parallel work on several projects in one daemon — separate later releases recorded on the roadmap.
- Any automated check, guard or assertion that reads a documentation text.
- Introducing any new fixed character or count limit that again leaves a remainder of a listing or a search unreachable.

## Risks

- A role that can receive pages but has no way to ask for one still sees only the first page and the manifest; missing that for one role leaves that role's view partial.
- Some roles reduce an inspection observation to a fixed number of characters before it reaches them; fixing only the inspection itself would leave the end hidden on those paths.
- Removing the fixed bounds lets a very large listing or search result through; the material a role receives must stay bounded by paging rather than by dropping the remainder.
- A single matching line may be as large as the file it sits in; paging must carry such a line across pages with every character reachable.
- Existing assertions may treat the bounded listing or search as expected behaviour; rewriting them must not weaken the coverage of the excluded scope or of the rest of the inspection behaviour.
- Several documentation passages state the old bound; missing one leaves documentation that presents a bounded listing or search as normal behaviour, which review would reject.
- A regression in how a read-only role receives its material would be caught later than this task, in the release-wide real run over the whole declared set.

## Open Questions

- None.

## Assumptions

- A page is the product's existing paginated unit: the same size its other paged material uses, with a manifest naming full size, page count and how to request any page.
- An inspection observation is the result of a read-only look at the project — the repository listing, search results and file content — and not the output of a command run in the project.
- The complete observation stays available with the run's other stored observations, and asking for a page reads that stored text rather than repeating the inspection.
- Roles that look at the project read-only have the same way of asking for a page that the product already offers wherever paged material is delivered, and asking for a page returns an inspection observation the same way it returns other paged material.
- Scope exclusions stay as they are: control process records, secret-like files, and generated or binary directories remain outside inspection; this task is about entries and matches dropped by a fixed bound or a fixed character cut.
- The corrected documentation covers the project's statement of what a role is shown and every other passage that names a fixed bound on a listing or a search.
- A listing or a search larger than one page reaching a read-only role is proven by the repository's own gate; the release-wide real run over the whole declared set catches a regression in how a role receives its material.

## Related Documents

- docs/agent-context.md
- docs/engine-behaviour.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification for the task: complete or page-by-page delivery of repository listing, search results and file content to every role that inspects a project, removal of the fixed entry and match limits and of the per-match character cut, and correction of the documentation that presents them as normal.
- 1.1.0 — requirements and acceptance grouped into four cohesive work packages of at most four acceptance criteria each; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — each work package carries an explicit title.


## Summary

Addressed the reviewer's remaining failure: the converted-roles e2e check rejected the adoption role's declared tool set because adoption_declaration() now includes the shared read-only page action (context_page) beside choose_paths. Updated _converted_adoption in tests/e2e/run_planner_gates_native_e2e.py so the recorded expectation accepts exactly the adoption stage action with or without the shared read-only page action, while still requiring the offered tools to equal declaration_tools(declaration). The adoption role keeps its context_page paging behaviour and the check keeps its intent (only its stage action and the shared read-only page action are allowed). Verified: tests.test_converted_roles_native passes (4 tests), the declared e2e scenario converted_roles_native_tools in tests/e2e/run_planner_gates_native_e2e.py passes, and the whole repository unit suite passes (2456 tests, OK).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `docs/agent-context.md`
- `docs/engine-behaviour.md`
- `src/forgel/adopt_layout.py`
- `src/forgel/agent.py`
- `src/forgel/coding_agent.py`
- `src/forgel/context_window.py`
- `src/forgel/controller.py`
- `src/forgel/dependencies.py`
- `src/forgel/native_tools.py`
- `src/forgel/planner.py`
- `src/forgel/product.py`
- `src/forgel/repo_init.py`
- `src/forgel/repo_tools.py`
- `src/forgel/specs.py`
- `src/forgel/task_review.py`
- `tests/e2e/run_planner_gates_native_e2e.py`
- `tests/test_adoption_init_dependency_native.py`
- `tests/test_agent_native.py`
- `tests/test_inspection_observation_delivery.py`
- `tests/test_planner_native.py`
- `tests/test_product.py`
- `tests/test_specs_native.py`

## Commands

- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_context_window", "tests.test_file_content_read", "tests.test_planner_native", "tests.test_product", "tests.test_agent_native", "tests.test_adoption_init_dependency_native", "tests.test_task_review_native", "tests.test_controller_native"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner", "tests.test_specs", "tests.test_agent", "tests.test_controller", "tests.test_task_review", "tests.test_repo_init", "tests.test_adoption_init_dependency_native", "tests.test_dependencies", "tests.test_adopt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_inspection_observation_delivery"]` → exit 1
- `["python3", "-c", "from forgel import specs, repo_tools; d=specs.requirements_writer_declaration(); print(d.names); print(repo_tools.RESEARCH_ACTIONS); print([n for n in d.names if n in repo_tools.RESEARCH_ACTIONS])"]` → exit 0
- `["python3", "-c", "from forgel import specs, repo_tools; from forgel.model_output import json_objects; raw='{\"action\": \"search_files\", \"pattern\": \"needle\", \"repo_id\": \"main\"}'; objs=json_objects(raw); print(objs); d=specs.requirements_writer_declaration(); names=[n for n in d.names if n in repo_tools.RESEARCH_ACTIONS]; print(names); print([str(i.get('action','')) in set(names) for i in objs])"]` → exit 0
- `["python3", "-c", "from forgel import questions; print(questions.has_question_request({'action':'search_files','pattern':'needle','repo_id':'main'}))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_inspection_observation_delivery"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_inspection_observation_delivery", "tests.test_specs_native", "tests.test_planner_native", "tests.test_product", "tests.test_agent_native", "tests.test_controller_native", "tests.test_task_review_native", "tests.test_adoption_init_dependency_native", "tests.test_file_content_read"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_inspection_observation_delivery", "tests.test_planner_native", "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/context_window.py", "src/forgel/native_tools.py", "src/forgel/repo_tools.py", "src/forgel/planner.py", "src/forgel/specs.py", "src/forgel/product.py", "src/forgel/dependencies.py", "src/forgel/repo_init.py", "src/forgel/adopt_layout.py", "src/forgel/controller.py", "src/forgel/task_review.py", "src/forgel/agent.py", "src/forgel/coding_agent.py", "tests/test_inspection_observation_delivery.py", "tests/test_planner_native.py", "tests/test_specs_native.py", "tests/test_product.py", "tests/test_agent_native.py", "tests/test_adoption_init_dependency_native.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_coding_agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_inspection_observation_delivery", "tests.test_planner_native", "tests.test_specs_native", "tests.test_product", "tests.test_agent_native", "tests.test_adoption_init_dependency_native"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_inspection_observation_delivery", "tests.test_planner_native", "tests.test_specs_native", "tests.test_product", "tests.test_agent_native", "tests.test_adoption_init_dependency_native"]` → exit 0
- `["python3", "-c", "from forgel import adopt_layout, selection, release_train, prerelease, dependencies, repo_init, planner, product, specs, controller, agent, task_review; import inspect\nfor mod,name in [(adopt_layout,'adoption_declaration'),(selection,'selection_declaration'),(release_train,'release_train_declaration'),(prerelease,'prerelease_declaration'),(dependencies,'dependency_declaration'),(repo_init,'repo_init_declaration'),(planner,'planner_declaration'),(product,'product_declaration'),(specs,'requirements_writer_declaration'),(agent,'chat_declaration'),(task_review,'reviewer_declaration')]:\n f=getattr(mod,name,None)\n if f is None: print(mod.__name__, name, 'MISSING'); continue\n d=f() if name!='controller_declaration' else f('task_progress')\n print(mod.__name__, name, list(d.names))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_converted_roles_native"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_converted_roles_native"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python", "tests/e2e/run_planner_gates_native_e2e.py", "::", "converted_roles_native_tools"]` → exit 127
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_planner_gates_native_e2e.py", "::", "converted_roles_native_tools"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_inspection_observation_delivery", "tests.test_planner_native", "tests.test_specs_native", "tests.test_product", "tests.test_agent_native", "tests.test_adoption_init_dependency_native", "tests.test_converted_roles_native"]` → exit 0

## Final Test Output

```
running tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_adoption_layout_pages_its_repository_listing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_adoption_layout_pages_its_repository_listing", "type": "test_start"}
passed tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_adoption_layout_pages_its_repository_listing (0.147s)
FORGEL_TEST_EVENT {"duration": 0.146805, "status": "passed", "test": "tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_adoption_layout_pages_its_repository_listing", "type": "test_finish"}
running tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_repository_init_pages_its_file_listing_and_reads_any_page_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_repository_init_pages_its_file_listing_and_reads_any_page_once", "type": "test_start"}
passed tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_repository_init_pages_its_file_listing_and_reads_any_page_once (0.123s)
FORGEL_TEST_EVENT {"duration": 0.123187, "status": "passed", "test": "tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_repository_init_pages_its_file_listing_and_reads_any_page_once", "type": "test_finish"}
running tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_agent_pages_an_inspection_and_serves_any_page_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_agent_pages_an_inspection_and_serves_any_page_once", "type": "test_start"}
passed tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_agent_pages_an_inspection_and_serves_any_page_once (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036988, "status": "passed", "test": "tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_agent_pages_an_inspection_and_serves_any_page_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_text_path_pages_an_inspection", "type": "test_start"}
running tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_text_path_pages_an_inspection
passed tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_text_path_pages_an_inspection (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037351, "status": "passed", "test": "tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_text_path_pages_an_inspection", "type": "test_finish"}
running tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_pages_an_inspection_and_serves_any_page_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_pages_an_inspection_and_serves_any_page_once", "type": "test_start"}
passed tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_pages_an_inspection_and_serves_any_page_once (0.016s)
running tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_text_path_pages_an_inspection
FORGEL_TEST_EVENT {"duration": 0.015509, "status": "passed", "test": "tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_pages_an_inspection_and_serves_any_page_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_text_path_pages_an_inspection", "type": "test_start"}
passed tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_text_path_pages_an_inspection (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014141, "status": "passed", "test": "tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_text_path_pages_an_inspection", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.DependencyInspectionPagingTest.test_the_dependency_scout_pages_a_listing_and_reads_any_page_once", "type": "test_start"}
running tests.test_inspection_observation_delivery.DependencyInspectionPagingTest.test_the_dependency_scout_pages_a_listing_and_reads_any_page_once
passed tests.test_inspection_observation_delivery.DependencyInspectionPagingTest.test_the_dependency_scout_pages_a_listing_and_reads_any_page_once (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00925, "status": "passed", "test": "tests.test_inspection_observation_delivery.DependencyInspectionPagingTest.test_the_dependency_scout_pages_a_listing_and_reads_any_page_once", "type": "test_finish"}
running tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_line_longer_than_one_page_is_reachable_end_included
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_line_longer_than_one_page_is_reachable_end_included", "type": "test_start"}
passed tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_line_longer_than_one_page_is_reachable_end_included (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000346, "status": "passed", "test": "tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_line_longer_than_one_page_is_reachable_end_included", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_small_observation_is_whole_and_a_large_one_is_paged", "type": "test_start"}
running tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_small_observation_is_whole_and_a_large_one_is_paged
passed tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_small_observation_is_whole_and_a_large_one_is_paged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_small_observation_is_whole_and_a_large_one_is_paged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_receives_a_paged_listing_and_reads_any_page_once", "type": "test_start"}
running tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_receives_a_paged_listing_and_reads_any_page_once
passed tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_receives_a_paged_listing_and_reads_any_page_once (0.029s)
FORGEL_TEST_EVENT {"duration": 0.0285, "status": "passed", "test": "tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_receives_a_paged_listing_and_reads_any_page_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_text_path_pages_its_observation", "type": "test_start"}
running tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_text_path_pages_its_observation
passed tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_text_path_pages_its_observation (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029678, "status": "passed", "test": "tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_text_path_pages_its_observation", "type": "test_finish"}
running tests.test_inspection_observation_delivery.ProductInspectionPagingTest.test_the_product_agent_pages_a_listing_and_serves_any_page_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ProductInspectionPagingTest.test_the_product_agent_pages_a_listing_and_serves_any_page_once", "type": "test_start"}
passed tests.test_inspection_observation_delivery.ProductInspectionPagingTest.test_the_product_agent_pages_a_listing_and_serves_any_page_once (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015934, "status": "passed", "test": "tests.test_inspection_observation_delivery.ProductInspectionPagingTest.test_the_product_agent_pages_a_listing_and_serves_any_page_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_listing_returns_every_entry_without_a_hidden_remainder", "type": "test_start"}
running tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_listing_returns_every_entry_without_a_hidden_remainder
passed tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_listing_returns_every_entry_without_a_hidden_remainder (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065414, "status": "passed", "test": "tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_listing_returns_every_entry_without_a_hidden_remainder", "type": "test_finish"}
running tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_search_returns_every_match_and_every_character_of_a_long_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_search_returns_every_match_and_every_character_of_a_long_line", "type": "test_start"}
passed tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_search_returns_every_match_and_every_character_of_a_long_line (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002758, "status": "passed", "test": "tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_search_returns_every_match_and_every_character_of_a_long_line", "type": "test_finish"}
running tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_lists_and_pages_without_a_char_cut
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_lists_and_pages_without_a_char_cut", "type": "test_start"}
passed tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_lists_and_pages_without_a_char_cut (0.014s)
running tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_text_path_pages_its_observation
FORGEL_TEST_EVENT {"duration": 0.013764, "status": "passed", "test": "tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_lists_and_pages_without_a_char_cut", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_text_path_pages_its_observation", "type": "test_start"}
passed tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_text_path_pages_its_observation (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014621, "status": "passed", "test": "tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_text_path_pages_its_observation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ReviewInspectionPagingTest.test_the_reviewer_pages_an_inspection_and_reads_any_page_once", "type": "test_start"}
running tests.test_inspection_observation_delivery.ReviewInspectionPagingTest.test_the_reviewer_pages_an_inspection_and_reads_any_page_once
passed tests.test_inspection_observation_delivery.ReviewInspectionPagingTest.test_the_reviewer_pages_an_inspection_and_reads_any_page_once (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008877, "status": "passed", "test": "tests.test_inspection_observation_delivery.ReviewInspectionPagingTest.test_the_reviewer_pages_an_inspection_and_reads_any_page_once", "type": "test_finish"}
running tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path (0.076s)
FORGEL_TEST_EVENT {"duration": 0.075743, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome
passed tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076132, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available
passed tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039726, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available", "type": "test_finish"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055826, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text (0.049s)
FORGEL_TEST_EVENT {"duration": 0.04918, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102662, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061337, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations
passed tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009003, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions
passed tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008104, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning (0.043s)
FORGEL_TEST_EVENT {"duration": 0.042877, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected
passed tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040828, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes
passed tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060145, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively
passed tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027465, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively", "type": "test_finish"}
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions (0.009s)
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment
FORGEL_TEST_EVENT {"duration": 0.00939, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment (0.021s)
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path
FORGEL_TEST_EVENT {"duration": 0.02072, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path (0.017s)
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.016845, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013104, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text", "type": "test_start"}
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013586, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text", "type": "test_finish"}
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012546, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption", "type": "test_finish"}
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers (0.016s)
FORGEL_TEST_EVENT {"duration": 0.01555, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007865, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt
passed tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013229, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls (0.021s)
running tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations
FORGEL_TEST_EVENT {"duration": 0.020979, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations (0.008s)
running tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back
FORGEL_TEST_EVENT {"duration": 0.007847, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014523, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist
passed tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013498, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification
passed tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017168, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results
passed tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013262, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results", "type": "test_finish"}
running tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012865, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options
passed tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012352, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options", "type": "test_finish"}
running tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012411, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text
passed tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021181, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text", "type": "test_finish"}
running tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path (0.021s)
running tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.021158, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap (0.023s)
running tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision
FORGEL_TEST_EVENT {"duration": 0.02295, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012926, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects
passed tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029265, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects", "type": "test_finish"}
running tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013099, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions", "type": "test_finish"}
running tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015552, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides
passed tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides (0.061s)
running tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions
FORGEL_TEST_EVENT {"duration": 0.06133, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016477, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release", "type": "test_start"}
running tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release
passed tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012212, "status": "passed", "test": "tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list", "type": "test_start"}
running tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list
passed tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012016, "status": "passed", "test": "tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole", "type": "test_start"}
running tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole
passed tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008874, "status": "passed", "test": "tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011854, "status": "passed", "test": "tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope", "type": "test_start"}
running tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope
passed tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012632, "status": "passed", "test": "tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release", "type": "test_start"}
running tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release
passed tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012547, "status": "passed", "test": "tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009047, "status": "passed", "test": "tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013285, "status": "passed", "test": "tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases", "type": "test_start"}
running tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases
passed tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012357, "status": "passed", "test": "tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015351, "status": "passed", "test": "tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope (0.013s)
running tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release
FORGEL_TEST_EVENT {"duration": 0.012795, "status": "passed", "test": "tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012668, "status": "passed", "test": "tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap", "type": "test_start"}
running tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap
passed tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012493, "status": "passed", "test": "tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision", "type": "test_start"}
running tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision
passed tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision (0.014s)
running tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases
FORGEL_TEST_EVENT {"duration": 0.013773, "status": "passed", "test": "tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases", "type": "test_start"}
passed tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015646, "status": "passed", "test": "tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release", "type": "test_start"}
running tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release
passed tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012796, "status": "passed", "test": "tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_project_creation_seeds_the_product", "type": "test_start"}
running tests.test_product.ProductTest.test_project_creation_seeds_the_product
passed tests.test_product.ProductTest.test_project_creation_seeds_the_product (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008179, "status": "passed", "test": "tests.test_product.ProductTest.test_project_creation_seeds_the_product", "type": "test_finish"}
running tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it", "type": "test_start"}
passed tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it (0.016s)
running tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release
FORGEL_TEST_EVENT {"duration": 0.016222, "status": "passed", "test": "tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release", "type": "test_start"}
passed tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012231, "status": "passed", "test": "tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record", "type": "test_start"}
running tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record
passed tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015848, "status": "passed", "test": "tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap (0.015s)
FORGEL_TEST_EVENT {"duration": 0.01493, "status": "passed", "test": "tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision", "type": "test_start"}
running tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision
passed tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014207, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release", "type": "test_start"}
running tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release
passed tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017337, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history", "type": "test_start"}
running tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history
passed tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history (0.015s)
FORGEL_TEST_EVENT {"duration": 0.01462, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases", "type": "test_start"}
running tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases
passed tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012479, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008012, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012307, "status": "passed", "test": "tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014049, "status": "passed", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013005, "status": "passed", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path
passed tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023694, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available
passed tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021991, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported
passed tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023055, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them
passed tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them (0.024s)
running tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively
FORGEL_TEST_EVENT {"duration": 0.023612, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026318, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again
passed tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again (0.023s)
FORGEL_TEST_EVENT {"duration": 0.02276, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again (0.018s)
running tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.017846, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023894, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome
passed tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome (0.047s)
FORGEL_TEST_EVENT {"duration": 0.04746, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape (0.022s)
running tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat
FORGEL_TEST_EVENT {"duration": 0.022266, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat (0.045s)
FORGEL_TEST_EVENT {"duration": 0.044561, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped
passed tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped (0.130s)
FORGEL_TEST_EVENT {"duration": 0.130207, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model
passed tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026292, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields
passed tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022866, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues
passed tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021006, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions", "type": "test_start"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions (0.001s)
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice
FORGEL_TEST_EVENT {"duration": 0.000587, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002456, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored", "type": "test_start"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored (0.002s)
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
FORGEL_TEST_EVENT {"duration": 0.001942, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001943, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002096, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected", "type": "test_start"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002762, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001955, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008546, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action (0.012s)
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision
FORGEL_TEST_EVENT {"duration": 0.01206, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010259, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009632, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015921, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.010599, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_scout_decision_is_recorded_on_both_paths", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed (0.011s)
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_scout_decision_is_recorded_on_both_paths
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_scout_decision_is_recorded_on_both_paths (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010346, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_scout_decision_is_recorded_on_both_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support (0.010s)
running tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force
FORGEL_TEST_EVENT {"duration": 0.009797, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force (0.000s)
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions
FORGEL_TEST_EVENT {"duration": 0.000244, "status": "passed", "test": "tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions (0.001s)
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate
FORGEL_TEST_EVENT {"duration": 0.000575, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate (0.209s)
FORGEL_TEST_EVENT {"duration": 0.208781, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate", "type": "test_start"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105398, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104427, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105461, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_start"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed (0.001s)
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support
FORGEL_TEST_EVENT {"duration": 0.001121, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103821, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
running tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_a_removed_native_declaration_turns_the_check_red
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_a_removed_native_declaration_turns_the_check_red", "type": "test_start"}
passed tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_a_removed_native_declaration_turns_the_check_red (1.598s)
FORGEL_TEST_EVENT {"duration": 1.598043, "status": "passed", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_a_removed_native_declaration_turns_the_check_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_accepting_markup_or_fixed_json_while_native_is_available_is_red", "type": "test_start"}
running tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_accepting_markup_or_fixed_json_while_native_is_available_is_red
passed tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_accepting_markup_or_fixed_json_while_native_is_available_is_red (1.564s)
FORGEL_TEST_EVENT {"duration": 1.564355, "status": "passed", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_accepting_markup_or_fixed_json_while_native_is_available_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_adoption_check_is_green", "type": "test_start"}
running tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_adoption_check_is_green
passed tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_adoption_check_is_green (3.107s)
FORGEL_TEST_EVENT {"duration": 3.106914, "status": "passed", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_adoption_check_is_green", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_scenario_is_declared_in_the_e2e_set", "type": "test_start"}
running tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_scenario_is_declared_in_the_e2e_set
passed tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_scenario_is_declared_in_the_e2e_set (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040325, "status": "passed", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_scenario_is_declared_in_the_e2e_set", "type": "test_finish"}

----------------------------------------------------------------------
Ran 128 tests in 9.595s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 128, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: adoption_declaration @ tests — Find the failing recorded expectation on adoption tools
- search_files: context_page @ tests/e2e/run_planner_gates_native_e2e.py — Find the e2e expectation for native tools
- search_files: context_page|choose_paths @ src/forgel/adopt_layout.py — See how adoption declaration declares tools
- read_file: tests/test_converted_roles_native.py
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- search_files: body_tool_names|declaration_tools|stage action natively @ tests/e2e/run_planner_gates_native_e2e.py
- read_file: tests/test_adoption_init_dependency_native.py
- search_files: context_page @ tests/test_planner_native.py
- search_files: context_page|ADOPTION_DECISION|declares only its stage action @ tests/e2e/run_planner_gates_native_e2e.py
- search_files: context_page @ tests/test_converted_roles_native.py
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- search_files: context_page @ tests/test_inspection_observation_delivery.py
- search_files: body_tool_names\(native_requests|expected_names|allowed @ tests/e2e/run_planner_gates_native_e2e.py
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- run: ['python3', '-c', "from forgel import adopt_layout, selection, release_train, prerelease, dependencies, repo_init, planner, product, specs, controller, agent, task_review; import inspect\nfor mod,name in [(adopt_layout,'adoption_declaration'),(selection,'selection_declaration'),(release_train,'release_train_declaration'),(prerelease,'prerelease_declaration'),(dependencies,'dependency_declaration'),(repo_init,'repo_init_declaration'),(planner,'planner_declaration'),(product,'product_declaration'),(specs,'requirements_writer_declaration'),(agent,'chat_declaration'),(task_review,'reviewer_declaration')]:\n f=getattr(mod,name,None)\n if f is None: print(mod.__name__, name, 'MISSING'); continue\n d=f() if name!='controller_declaration' else f('task_progress')\n print(mod.__name__, name, list(d.names))"] — Check which role declarations now include context_page
- read_file: src/forgel/adopt_layout.py
- read_file: src/forgel/context_window.py
- search_files: ADOPTION_DECISION|choose_paths @ tests
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- read_file: tests/e2e/run_converted_roles_live.py
- search_files: run_converted_roles_live|converted_roles_native_tools @ environment.yaml
- search_files: EXPECTED_DECISIONS|offered @ tests/e2e/run_converted_roles_live.py
- read_file: tests/e2e/run_converted_roles_live.py
- run: ['python3', '-m', 'unittest', 'tests.test_converted_roles_native'] — Reproduce the reported failing unit test
- search_files: context_page_action|CONTEXT_PAGE|context_page @ src/forgel/native_tools.py
- search_files: declares only its stage action natively @ .
- edit_file: tests/e2e/run_planner_gates_native_e2e.py — Allow the shared read-only page action beside the adoption stage action in the recorded check
- run: ['python3', '-m', 'unittest', 'tests.test_converted_roles_native'] — Verify the conversion check is green
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python', 'tests/e2e/run_planner_gates_native_e2e.py', '::', 'converted_roles_native_tools'] — Run the declared converted-roles e2e scenario
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_planner_gates_native_e2e.py', '::', 'converted_roles_native_tools'] — Run the declared converted-facing e2e scenario with python3 since python is absent
- bash: set -o pipefail; python3 -m unittest discover -s tests 2>&1 | tail -n 30 — Run the whole repository unit suite as the reviewer requested
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Verify the whole repository unit suite is green after the check fix
