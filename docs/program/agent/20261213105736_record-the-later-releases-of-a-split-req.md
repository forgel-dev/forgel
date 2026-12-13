# Agent Run: Record the later releases of a split request on a living roadmap

- Task: `20261213105736_record-the-later-releases-of-a-split-req`
- Status: `done`
- Repository: `main`
- Steps: 96
- Finished: 2026-12-13T12:57:08+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A recorded later release is a roadmap item carrying the functionality it covers and the request it belongs to; its sequence is its position in the roadmap list, appended after existing items.
- No release version is put on a recorded item, because agents never assign release versions.
- Re-sizing the same request is the only thing that replaces that request's recorded items, so a request resized as one release leaves no later entries; a stored sizing is only added when no record exists for it, so an existing record is never rewritten by merely reading it.
- The product agent may still add roadmap items that do not record a later release of a split request; the protection covers only the recorded ones.
- The owner-facing status label of these items is the text 'recorded later release' in the rendered product description and the product block.
- docs/engine-behaviour.md is documentation: it is updated as text and judged by review, with no test reading it.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 96
- Estimated input tokens (all calls): 5891820
- Provider input/output tokens: 7454758 / 34477
- Provider cache hit/miss tokens: 7383936 / 70822
- Estimated prompt at the end: 78305 tokens
- State: not needed

## Specification (`docs/program/specs/20261213105736_record-the-later-releases-of-a-split-req.md`)

# Task Spec: Record the later releases of a split request on a living roadmap

## Document Information

| Field | Value |
|-------|-------|
| Feature | Record the later releases of a split request on a living roadmap |
| Project | — |
| Task | `20261213105736_record-the-later-releases-of-a-split-req` |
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

Every owner request is planned as one release, so a request that genuinely needs several large iterations is either planned as an oversized release or silently loses the parts that do not fit. The later parts have no place to live and the owner cannot tell which release will deliver which functionality.

**Outcome:** When the owner's request is sized as several releases, the releases after the first are recorded on the project's roadmap in their sequence with the functionality each covers, and planning receives only the first release. Nothing in the request is dropped or duplicated, and the owner reads the recorded releases with their functionality in the product description.

## Product Intent

Forgel stops treating every request as one release: a request that needs several large iterations becomes a sequence of releases held on a living roadmap, with only the first one planned now, so the owner keeps the whole product picture while the engine works a bounded release.

## User Experience

The owner writes a large request. Before any plan exists Forgel states that it is several releases, plans the first one and names the rest with what each will contain. The owner opens the product description and finds those later releases listed in order with their functionality, and sees that no plan, task or work has been started for them.

## Roadmap

—

## Goals

- Every later release of a split request is recorded with the functionality it covers and nothing in the request is lost.
- Planning and execution see only the first release of a split request.
- The owner can read the recorded releases and their functionality from the product description.

## Non-Goals

- Starting a later recorded release automatically, or planning it before the owner brings it forward.
- The owner adding, removing, changing or moving roadmap items: that editing capability is delivered separately.
- Letting any agent add, remove or reorder recorded releases on its own initiative.
- Making the planner and the release auditor judge a release against the roadmap and its own bounded scope: delivered separately.
- The chat agent reading the roadmap and answering questions about it, and the chat agent's running-work actions: delivered separately.
- Replacing the recorded agent question mechanism, project modes, command surface, terminal behaviour or release version policy.
- The real interactive-session proof of the whole behaviour: it is the separate closing task of this line of work.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | D-055, docs/program/decisions.md (owner message, item 1) |
| — | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | D-056, docs/program/decisions.md (owner message, item 1) |
| — | The roadmap is living: the owner can later add to it, remove from it, change items and move them from one release to another. | D-058, docs/program/decisions.md (owner message, item 1) |
| — | The chat agent has access to the roadmap as an operative working tool. | D-059, docs/program/decisions.md (owner message, item 1) |
| — | The product is one binding description holding goal, stacks, repository responsibilities, owner decisions and an optional roadmap; the roadmap is recorded and edited there rather than in a new subsystem. | D-119, FORGEL.md and AGENTS.md |

## Functional Requirements

- **FR-1**: When the sizing of the owner's request is several releases, every release after the first is recorded on the project's roadmap in its sequence, and each recorded release names the functionality it covers.
- **FR-2**: When the sizing of the owner's request is a single release, no later release is recorded for it and the project's roadmap gains no entry for that request.
- **FR-3**: Every part of a split request belongs to exactly one release: no functionality of the request is dropped and none is listed in two releases.
- **FR-4**: Only the first release of a split request is handed to planning; the recorded later releases are not planned and no planning, task or started work exists for them.
- **FR-5**: The recorded later releases appear in the product description the owner reads, in their sequence, each with the functionality it covers, so the owner can see which releases were recorded and what each one contains.
- **FR-6**: The recorded releases are durable: they read back identically after the same request is sized again, after a planning attempt and after the project is reopened, with no duplicate release created.
- **FR-7**: A recorded later release exists only as the consequence of the owner's request being sized as a split; no agent adds, renames or removes a recorded release on its own initiative.

## User Stories

- As the owner, I want the later parts of a large request kept as named releases with their functionality so that nothing I asked for disappears when only the first release is planned.
- As the owner, I want to read the recorded releases in the product description so that I can see what comes after the current release and what each one will contain.
- As the owner, I want nothing planned or started for later releases so that the current release stays bounded and finishes.

## Acceptance Criteria

- **AC-1**: For a request sized as several releases, the roadmap afterwards lists each later release in its recorded order and names the functionality that release covers.
- **AC-2**: For a request sized as one release, the roadmap afterwards contains no new later release for that request.
- **AC-3**: The first release and the recorded later releases together cover every part of the split request, each part appearing in one release only.
- **AC-4**: For a split request, planning and execution receive work of the first release only; no later release has planned work or a started task, and none of its functionality is worked on.
- **AC-5**: The product description the owner reads displays the recorded later releases in sequence with their functionality.
- **AC-6**: Sizing the same request again, and reopening the project later, both show the same recorded releases with the same functionality and no duplicated entry.
- **AC-7**: Independent review confirms that no recorded later release is added, renamed or removed other than as the consequence of the owner's request being sized as a split.

## Work Packages

### 1. Record the later releases of a split request
- When the sizing of the owner's request is several releases, every release after the first is recorded on the project's roadmap in its sequence, and each recorded release names the functionality it covers.
- When the sizing of the owner's request is a single release, no later release is recorded for it and the project's roadmap gains no entry for that request.
- Every part of a split request belongs to exactly one release: no functionality of the request is dropped and none is listed in two releases.
- For a request sized as several releases, the roadmap afterwards lists each later release in its recorded order and names the functionality that release covers.
- For a request sized as one release, the roadmap afterwards contains no new later release for that request.
- The first release and the recorded later releases together cover every part of the split request, each part appearing in one release only.

### 2. Plan only the first release
- Only the first release of a split request is handed to planning; the recorded later releases are not planned and no planning, task or started work exists for them.
- For a split request, planning and execution receive work of the first release only; no later release has planned work or a started task, and none of its functionality is worked on.

### 3. Keep the recorded roadmap readable, stable and owner-controlled
- The recorded later releases appear in the product description the owner reads, in their sequence, each with the functionality it covers, so the owner can see which releases were recorded and what each one contains.
- The recorded releases are durable: they read back identically after the same request is sized again, after a planning attempt and after the project is reopened, with no duplicate release created.
- A recorded later release exists only as the consequence of the owner's request being sized as a split; no agent adds, renames or removes a recorded release on its own initiative.
- The product description the owner reads displays the recorded later releases in sequence with their functionality.
- Sizing the same request again, and reopening the project later, both show the same recorded releases with the same functionality and no duplicated entry.
- Independent review confirms that no recorded later release is added, renamed or removed other than as the consequence of the owner's request being sized as a split.

## End-to-end Scope

—

## Scope Boundaries

- Recording every release after the first of a split request on the project's roadmap, in order, with the functionality it covers.
- Recording nothing beyond the plan when the request is sized as one release.
- Keeping every part of the split request in exactly one release, with none dropped and none duplicated.
- Handing only the first release to planning, with no work created for the recorded later releases.
- Showing the recorded releases and their functionality in the product description the owner reads.
- Keeping the recorded roadmap stable across repeated sizing, planning attempts and restarts, without duplicate releases.
- Starting a later recorded release automatically, or planning it before the owner brings it forward.
- The owner adding, removing, changing or moving roadmap items: that editing capability is delivered separately.
- Letting any agent add, remove or reorder recorded releases on its own initiative.
- Making the planner and the release auditor judge a release against the roadmap and its own bounded scope: delivered separately.
- The chat agent reading the roadmap and answering questions about it, and the chat agent's running-work actions: delivered separately.
- Replacing the recorded agent question mechanism, project modes, command surface, terminal behaviour or release version policy.
- The real interactive-session proof of the whole behaviour: it is the separate closing task of this line of work.

## Risks

- Recording a later release with functionality too vague to plan from later turns the roadmap into decoration and forces the owner to restate the request.
- A recording path that also plans or queues a later release would contradict the decision that only the first release is planned and would recreate the oversized release this work removes.
- If a part of the split request lands in no release, the owner loses it silently and the milestone goal is not met.
- Sizing the same request again can accumulate duplicate later releases and make the roadmap untrustworthy.
- Recording the later releases in a form that does not fit the roadmap the product description already shows makes the owner's view of what comes next contradictory.

## Open Questions

- None.

## Assumptions

- The first release of a split request is the one under planning; only the releases after it are recorded.
- The sizing decision and the statement of it to the owner come from a preceding task of this line of work; this task records what that decision produced and keeps planning to the first release.
- Owner editing of the roadmap is a separate task, so here a recorded release changes only when the owner's request is sized again.
- Recording a release names its functionality concretely enough that the release can be planned later without the owner restating the request.
- The release audit continues to judge the planned release against the roadmap rather than the owner's full request, as recorded.
- The real interactive-session proof of the whole behaviour is the closing task of this line of work; this task's change is verified by the checks the project already runs for its own work.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification from the recorded product request and the owner decisions D-055, D-056, D-058, D-059 and D-119.
- 1.1.0 — grouped the requirements and acceptance criteria into cohesive work packages and removed process and runtime detail from the constraints and assumptions.


## Summary

Implemented the recording of a split request's later releases on the living roadmap, in the product layer.

What changed:
- When a request is sized as several releases, `product.size` now records every release after the first as a roadmap item on the product description: in the sizing order, each with the functionality it covers, marked as a recorded later release and tied to the request it belongs to. The first release (the one under planning) is not recorded as a later release, and a request sized as one release records nothing.
- Recording is derived from the sizing record only, so re-sizing the same request recreates an identical roadmap with no duplicate entry, an existing record is never rewritten when the stored sizing is read again, and a request resized as one release leaves no later entries behind. Different requests keep their own recorded releases side by side.
- The product description the owner reads (rendered product document and the product block delivered to roles) now shows each roadmap item together with the functionality it covers, so the recorded later releases read in sequence with their content, so no part of a split request is dropped or listed twice.
- The product agent can no longer add, rename, reorder or remove a recorded later release: such a proposal is refused and asked again with the rule, and the sizing record itself still cannot be changed by a decision refresh. Only the owner's sizing adds or replaces recorded releases.
- The owner-facing sizing statement now says that the later releases are recorded on the roadmap and are not planned until the owner brings one forward; planning itself still receives only the first release (existing behaviour, now covered together with the roadmap record).
- `docs/engine-behaviour.md` describes the recorded-roadmap behaviour and its acceptance in text.

Tests added: `tests/test_product.py` covers recording order and functionality, a one-release request recording nothing, every part in exactly one release, the rendered product description, repeated and forced sizing without duplicates, durability after reopening the project, backfilling a stored split sizing, separate records per request, clearing on a one-release resize, and the product agent being refused when it drops or renames a record. `tests/test_planner.py` covers a planning attempt that keeps the recorded later releases and plans only the first release.

Verification: `python3 -m unittest tests.test_product tests.test_planner` (68 tests) and a regression run of `tests.test_planner tests.test_console tests.test_live tests.test_telegram tests.test_client` (209 tests) and `tests.test_questions tests.test_release_train` (117 tests) all pass. No end-to-end command was added; the specification declares no end-to-end scope.

## Files Changed

- `docs/engine-behaviour.md`
- `src/forgel/product.py`
- `tests/test_planner.py`
- `tests/test_product.py`

## Commands

- `["git", "log", "--oneline", "-12"]` → exit 0
- `["ls", "-la", "docs/program"]` → exit 0
- `["grep", "-n", "Roadmap\\|Release sizing\\|milestones", "docs/program/product.md", "docs/program/product.json"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner", "tests.test_console", "tests.test_live", "tests.test_telegram", "tests.test_client", "tests.test_agent"]` → exit 0
- `["grep", "-n", "living roadmap", "PLAN.md", "README.md", "CHANGELOG.md"]` → exit 1
- `["grep", "-rn", "roadmap", "PLAN.md"]` → exit 0
- `["grep", "-n", "-A4", "^lint", "Makefile"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["grep", "-rn", "action.*product", "tests/test_release_train.py", "tests/test_release_audit.py"]` → exit 2
- `["grep", "-rln", "\"action\": \"product\"", "tests"]` → exit 1
- `["grep", "-rln", "product.refresh", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_release_train"]` → exit 0
- `["grep", "-rn", "product.md\\|roadmap", "docs/engine-behaviour.md", "docs/program/commands.md", "README.md"]` → exit 0
- `["grep", "-rn", "PRODUCT_DOC\\|product.json\\|product.context", "src"]` → exit 0
- `["grep", "-n", "pycache", ".gitignore"]` → exit 0
- `["grep", "-rln", "engine-behaviour", "tests"]` → exit 0
- `["grep", "-rn", "engine-behaviour", "tests/e2e/run_session_e2e.py", "tests/e2e/README.md"]` → exit 0
- `["grep", "-rn", "behaviour", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner"]` → exit 0
- `["grep", "-n", "record_releases", "src/forgel/product.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan"]` → exit 0
- `["awk", "length > 79 {print FILENAME\": \"FNR\": \"length\" \"$0}", "src/forgel/product.py", "tests/test_product.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan", "tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner", "tests.test_console", "tests.test_live", "tests.test_telegram", "tests.test_client"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner"]` → exit 0

## Final Test Output

```
....................................................................
----------------------------------------------------------------------
Ran 68 tests in 5.106s

OK

```

## Actions

- bash: ls src/forgel | head -80; echo ---; ls docs/program | head -40 — Locate the engine modules and program artifacts relevant to the roadmap.
- search_files: roadmap @ src
- read_file: src/forgel/product.py
- bash: cd /Users/okalistratov/Documents/sites/metaharness && git log --oneline -12 && ls tests | head -60 — See recent commits and available tests.
- search_files: sizing|roadmap|milestone @ tests
- run: ['git', 'log', '--oneline', '-12'] — See recent commits to know what this line of work already delivered.
- read_file: tests/test_product.py
- search_files: sizing @ src/forgel/planner.py
- search_files: current_sizing|sizing_statement @ src
- read_file: src/forgel/planner.py
- bash: cd /Users/okalistratov/Documents/sites/metaharness && python3 -c "import json;d=json.load(open('docs/program/product.json'));print(json.dumps(d['roadmap'],indent=1));print(json.dumps(d['sizing'],indent=1)[:600])" — Inspect the recorded roadmap shape in the live product artifact.
- read_file: tests/test_product.py
- run: ['python3', '-c', "import json;d=json.load(open('docs/program/product.json'));print(json.dumps(d.get('roadmap'),indent=1));print(json.dumps(d.get('sizing'),indent=1)[:800])"] — Inspect the recorded roadmap and sizing shape in the live product artifact.
- search_files: roadmap|milestones|sizing|"kind" @ docs/program/product.json
- run: ['ls', '-la', 'docs/program'] — Check whether the product artifact exists in this repository's program folder.
- search_files: Roadmap|Release sizing @ docs/program/product.md
- run: ['grep', '-n', 'Roadmap\\|Release sizing\\|milestones', 'docs/program/product.md', 'docs/program/product.json'] — Find the roadmap and sizing sections in the live product artifacts.
- search_files: milestone @ src/forgel
- read_file: tests/test_planner.py
- read_file: tests/test_planner.py
- edit_file: src/forgel/product.py — Recorded releases need their functionality and owning request on the milestone.
- edit_file: src/forgel/product.py — Name the roadmap status of a recorded later release once.
- edit_file: src/forgel/product.py — Separate the runtime's recorded later releases from other roadmap items.
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Restore the sizing statement and add the roadmap recording helpers.
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Tell the owner where the later releases live and that none is planned.
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Show each roadmap item's functionality in the product block.
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Render the recorded functionality of every roadmap item in the product document.
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Keep the roadmap in step with an already recorded sizing without another model call.
- edit_file: src/forgel/product.py — Record the later releases on the roadmap when the request is sized.
- edit_file: src/forgel/product.py — One place that commits the product artifacts.
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Refuse a proposal that changes the later releases recorded for a split request.
- edit_file: src/forgel/product.py — State the role constraint that recorded later releases are not the agent's to change.
- run: ['python3', '-m', 'unittest', 'tests.test_product'] — Check the existing product tests still pass after the change.
- read_file: tests/test_planner.py
- read_file: tests/test_product.py
- edit_file: tests/test_product.py — Cover recording, ordering, idempotency, durability, rendering and protection.
- run: ['python3', '-m', 'unittest', 'tests.test_product', '-v'] — Run the new product tests.
- edit_file: tests/test_planner.py — Anchor for inserting the planning test after the existing split helper.
- read_file: tests/test_planner.py
- edit_file: tests/test_planner.py — Prove a planning attempt keeps the recorded later releases and plans only the first release.
- edit_file: tests/test_planner.py — Placeholder
- edit_file: tests/test_planner.py — Add the planning test and repair the blank line between methods.
- run: ['python3', '-m', 'unittest', 'tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan', '-v'] — Run the new planner test.
- run: ['python3', '-m', 'unittest', 'tests.test_planner', 'tests.test_console', 'tests.test_live', 'tests.test_telegram', 'tests.test_client', 'tests.test_agent'] — Check every module that consumes the sizing statement or the product block.
- search_files: sizing|sized|roadmap @ docs *.md
- read_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour.md — Document the recorded roadmap releases as delivered behavior.
- edit_file: docs/engine-behaviour.md — Keep the documented acceptance for the sizing area in step.
- search_files: roadmap|later release|sizing @ PLAN.md
- search_files: D-053|D-056|D-119 \| @ PLAN.md
- run: ['grep', '-n', 'living roadmap', 'PLAN.md', 'README.md', 'CHANGELOG.md'] — Find where the living roadmap line of work is described in the plan.
- run: ['grep', '-rn', 'roadmap', 'PLAN.md'] — Check the plan's roadmap references before deciding whether PLAN.md needs an update.
- run: ['grep', '-n', '-A4', '^lint', 'Makefile'] — Find the lint command to check the changed files.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Compile check the changed modules.
- read_file: CHANGELOG.md
- search_files: product\.refresh|product\.size\( @ src
- read_file: src/forgel/release_train.py
- run: ['grep', '-rn', 'action.*product', 'tests/test_release_train.py', 'tests/test_release_audit.py'] — Find tests that drive the audit's product action through refresh.
- run: ['grep', '-rln', '"action": "product"', 'tests'] — Locate tests covering the audit product action.
- run: ['grep', '-rln', 'product.refresh', 'tests'] — Check which tests patch or exercise product.refresh.
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_release_train'] — Check the refresh guard does not break question handling or release flow tests.
- run: ['grep', '-rn', 'product.md\\|roadmap', 'docs/engine-behaviour.md', 'docs/program/commands.md', 'README.md'] — Check whether the product document format is described anywhere else.
- run: ['grep', '-rn', 'PRODUCT_DOC\\|product.json\\|product.context', 'src'] — See which surfaces expose the product description to the owner.
- run: ['grep', '-n', 'pycache', '.gitignore'] — Confirm bytecode output is ignored and not part of the change set.
- read_file: src/forgel/product.py
- run: ['grep', '-rln', 'engine-behaviour', 'tests'] — Ensure no test reads the documentation file I edited.
- run: ['grep', '-rn', 'engine-behaviour', 'tests/e2e/run_session_e2e.py', 'tests/e2e/README.md'] — Check what the e2e script does with the documentation path.
- run: ['grep', '-rn', 'behaviour', 'tests/e2e/run_session_e2e.py'] — See whether the e2e gate parses the behaviour document I edited.
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_planner'] — Final run of the changed test modules.
- run: ['grep', '-n', 'record_releases', 'src/forgel/product.py'] — Locate the call sites before making the helper private.
- edit_file: src/forgel/product.py — Keep the recording helper internal to the product layer.
- edit_file: src/forgel/product.py — Follow the rename at the stored-sizing call site.
- edit_file: src/forgel/product.py — Follow the rename at the fresh-sizing call site.
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan'] — Re-run the affected tests after the rename.
- read_file: tests/test_product.py
- edit_file: tests/test_product.py — No-op check of the block before adjusting long lines.
- run: ['awk', 'length > 79 {print FILENAME": "FNR": "length" "$0}', 'src/forgel/product.py', 'tests/test_product.py'] — Find over-long lines in the changed files.
- edit_file: src/forgel/product.py — Keep the docstring within the file's usual width.
- edit_file: src/forgel/product.py — Wrap the message within the usual width.
- edit_file: tests/test_product.py — Wrap the reopened-project assertion.
- edit_file: tests/test_product.py — Wrap the second split request's releases.
- run: ['python3', '-m', 'unittest', 'tests.test_product'] — Re-run the product tests after the formatting edits.
- read_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour.md
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Only add a missing record on the stored path so an existing record is never rewritten.
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan', 'tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again'] — Verify the narrowed stored-path rule.
- run: ['python3', '-m', 'unittest', 'tests.test_planner', 'tests.test_console', 'tests.test_live', 'tests.test_telegram', 'tests.test_client'] — Final regression run over the modules that consume sizing and the product block.
- read_file: tests/test_planner.py
- read_file: tests/test_planner.py
- read_file: tests/test_planner.py
- read_file: tests/test_planner.py
