# Agent Run: Make the planner and the release auditor work from the bounded release and the roadmap

- Task: `20261213105736_make-the-planner-and-the-release-auditor`
- Status: `done`
- Repository: `main`
- Steps: 111
- Finished: 2026-12-13T13:22:55+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The recorded plan of a split request states its release in the backlog header and in the release plan document; the release plan document additionally lists the roadmap's later releases in their recorded order with their functionality, while the backlog document keeps only the planned release's tasks so a later release never reads as planned work.
- A release is matched to its release of the split by its title within the recorded sizing, defaulting to the first release when the title is unknown or absent (which is how planning is handed the first release).
- The audit report states the scope the runtime supplied to the auditor rather than requiring the model to restate it, so the stated scope is deterministic.
- When the product record holds no sizing at all, the scope captured at planning time is used so the audit of an already planned split release stays bounded.
- The roadmap's later releases are read from the current product record on every run; the recorded sizing is used only when no later release is recorded on the roadmap yet.
- Documentation changes are review-only and carry no automated check.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 111
- Estimated input tokens (all calls): 12064035
- Provider input/output tokens: 14994383 / 53140
- Provider cache hit/miss tokens: 14855808 / 138575
- Estimated prompt at the end: 145970 tokens
- State: not needed

## Specification (`docs/program/specs/20261213105736_make-the-planner-and-the-release-auditor.md`)

# Task Spec: Make the planner and the release auditor work from the bounded release and the roadmap

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the planner and the release auditor work from the bounded release and the roadmap |
| Project | — |
| Task | `20261213105736_make-the-planner-and-the-release-auditor` |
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

A large request is now sized and split onto a roadmap with only the first release planned, but the planner and the release auditor still work from the owner's full multi-release request. A plan produced that way covers the whole roadmap at once, and an audit judges one release against functionality the roadmap deliberately postpones. Without this change the split has no effect: the runtime keeps producing one oversized plan and one unachievable audit per request.

**Outcome:** For a split request the planner plans only the release being planned, and the release auditor judges that release against its own bounded scope while both see the current roadmap. The plan and the audit each state the release they cover, later releases stay on the roadmap instead of being planned or reported as missing, and a request that was never split is planned and audited exactly as before.

## Product Intent

The owner wants Forgel to stop treating every request as one release. A request that genuinely needs several large iterations is cut into a sequence of releases held on a roadmap, only the first of which is planned now, and the roadmap stays a working tool the owner edits and the chat agent reads. For that to be real, every agent that works from the owner's decisions must judge a release by its own bounded scope rather than by the owner's full request.

## User Experience

The owner writes a large request and Forgel reports the split: several releases on the roadmap, the first sent to planning. The plan that comes back covers only that first release and names it. When the release is audited, the report names the release it judged, lists what of that release is missing, and does not complain that later roadmap releases were not delivered. A compact request that was never split is planned and audited exactly as before the roadmap existed.

## Roadmap

—

## Goals

- A split request's first release is planned against its own bounded scope and not against the owner's full request.
- The recorded plan of a split request contains only tasks of the release being planned and states which release it covers.
- The release audit judges one release against its own scope and the roadmap, reports that release's missing functionality and never reports later releases as missing.
- A request that was never split keeps its whole-request planning and audit behaviour unchanged.

## Non-Goals

- Deciding the split itself; the volume estimate and the split decision belong to the sizing step.
- Recording, editing or reordering roadmap items; the roadmap is written by the product description and changed only on the owner's decision.
- Starting a later roadmap release automatically once the first one is published.
- Letting any agent add, remove, change or reorder roadmap items on its own.
- Chat-agent answers or chat-agent actions over the running work.
- Replacing the agent question mechanism, the project modes, the command surface or the terminal behaviour.
- Changing the release version or tag policy.
- Changing the planner's task-decomposition rules or the audit's finding severities beyond what the bounded scope requires.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | D-056, owner message item 1 |
| — | The agents that work with the owner's decisions, the planner and the auditor, must know the new behaviour and account for the bounded volume of one release, instead of working from the owner's full request. | D-057, owner message item 1 |
| — | The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | D-055, owner message item 1 |
| — | The project keeps one product description with an optional roadmap, and that description reaches the planner, coder, reviewer and auditor; code or a requirement contradicting a decision is rejected at any gate. | D-119, recorded in FORGEL.md and AGENTS.md |
| — | The roadmap is living and changed only on the owner's decision; the chat agent has it as an operative working tool. | D-058 and D-059, owner message item 1 |

## Functional Requirements

- **FR-1**: For a split request the planner plans only the release being planned: the functionality allocated to that release together with the part of the owner's request that belongs to it, never the owner's full multi-release request as the work to be planned.
- **FR-2**: A plan recorded for a split request contains only tasks that deliver functionality of the release being planned, and no task whose only purpose is functionality the roadmap allocates to a later release.
- **FR-3**: The bounded scope a release is planned from comes from the recorded split, so planning the same recorded release twice yields the same bounded scope and neither run produces a new volume estimate, a new split or a new roadmap entry.
- **FR-4**: The plan recorded for a split request states which release it covers.
- **FR-5**: The planner and the release auditor both work from the current roadmap: the later releases in their recorded order, each with the functionality it covers.
- **FR-6**: The roadmap an agent works from is the version currently recorded for the project, so a change the owner made to the roadmap before a run is what that run sees.
- **FR-7**: The release auditor judges the change set of a split release against the bounded scope of the release being audited, not against the owner's full request.
- **FR-8**: The release auditor reports functionality of the audited release that the change set does not deliver, and never reports functionality the roadmap allocates to a later release as missing from the release.
- **FR-9**: The audit report of a split release states the release scope it judged.
- **FR-10**: When a request was sized as a single release and no roadmap holds later releases, the planner and the release auditor judge the whole recorded request exactly as before.

## User Stories

- As the owner, I want a split request's first release planned against its own scope so that the plan I get is a realistic one-release plan instead of the whole request squeezed into one plan.
- As the owner, I want the plan to tell me which release it covers so that I know where I am on the roadmap.
- As the owner, I want the release audit to judge the release I am shipping and not the later releases I deliberately postponed, so that a release is not held back for work the roadmap already assigned elsewhere.
- As the owner, I want the audit to still report what my release actually failed to deliver so that the later releases on the roadmap do not hide a gap in the current one.
- As the owner, I want the roadmap change I make to be what planning and auditing see next time so that editing the roadmap actually steers the work.

## Acceptance Criteria

- **AC-1**: For a split request, a review of the recorded plan finds tasks for the functionality of the release being planned and no task whose only purpose is a later roadmap release's functionality.
- **AC-2**: Planning the same recorded release twice produces the same bounded scope, and neither run reports a new volume estimate, a new split or a new roadmap entry.
- **AC-3**: The recorded plan of a split request states the release it covers, so a reader can tell which release the plan belongs to.
- **AC-4**: The plan and the release audit of a split project both reflect the roadmap's later releases in their recorded order together with the functionality each covers.
- **AC-5**: After the roadmap of a project is changed and a release of that project is planned again, the new plan reflects the changed roadmap rather than the earlier one.
- **AC-6**: For a change set that delivers the whole scope of the audited release, the release audit reports no missing functionality of that release and the release proceeds as a passing audit does.
- **AC-7**: For a change set that leaves part of the audited release's own functionality undelivered, the audit reports it, and for functionality the roadmap allocates to a later release the audit does not report it as missing from the release.
- **AC-8**: The audit report of a split release states the release scope it judged, so a reader can tell that the judgement covered one release and not the owner's full request.
- **AC-9**: For a request that was never split and whose record holds no later releases, planning covers the whole recorded request and the audit judges the whole recorded request, with no roadmap requirement in either.

## Work Packages

### 1. Plan one release against its bounded scope
- For a split request the planner plans only the release being planned: the functionality allocated to that release together with the part of the owner's request that belongs to it, never the owner's full multi-release request as the work to be planned.
- A plan recorded for a split request contains only tasks that deliver functionality of the release being planned, and no task whose only purpose is functionality the roadmap allocates to a later release.
- The bounded scope a release is planned from comes from the recorded split, so planning the same recorded release twice yields the same bounded scope and neither run produces a new volume estimate, a new split or a new roadmap entry.
- The plan recorded for a split request states which release it covers.
- For a split request, a review of the recorded plan finds tasks for the functionality of the release being planned and no task whose only purpose is a later roadmap release's functionality.
- Planning the same recorded release twice produces the same bounded scope, and neither run reports a new volume estimate, a new split or a new roadmap entry.
- The recorded plan of a split request states the release it covers, so a reader can tell which release the plan belongs to.

### 2. Keep the current roadmap visible to planning and auditing
- The planner and the release auditor both work from the current roadmap: the later releases in their recorded order, each with the functionality it covers.
- The roadmap an agent works from is the version currently recorded for the project, so a change the owner made to the roadmap before a run is what that run sees.
- The plan and the release audit of a split project both reflect the roadmap's later releases in their recorded order together with the functionality each covers.
- After the roadmap of a project is changed and a release of that project is planned again, the new plan reflects the changed roadmap rather than the earlier one.

### 3. Audit one release against its bounded scope and the roadmap
- The release auditor judges the change set of a split release against the bounded scope of the release being audited, not against the owner's full request.
- The release auditor reports functionality of the audited release that the change set does not deliver, and never reports functionality the roadmap allocates to a later release as missing from the release.
- The audit report of a split release states the release scope it judged.
- For a change set that delivers the whole scope of the audited release, the release audit reports no missing functionality of that release and the release proceeds as a passing audit does.
- For a change set that leaves part of the audited release's own functionality undelivered, the audit reports it, and for functionality the roadmap allocates to a later release the audit does not report it as missing from the release.
- The audit report of a split release states the release scope it judged, so a reader can tell that the judgement covered one release and not the owner's full request.

### 4. Unsplit requests keep their whole-request behaviour
- When a request was sized as a single release and no roadmap holds later releases, the planner and the release auditor judge the whole recorded request exactly as before.
- For a request that was never split and whose record holds no later releases, planning covers the whole recorded request and the audit judges the whole recorded request, with no roadmap requirement in either.

## End-to-end Scope

—

## Scope Boundaries

- Planning a split request's release against the bounded scope of that one release and the roadmap, not against the owner's full request.
- A recorded plan that delivers only the bounded scope of the release being planned and states which release it covers.
- A release audit that judges the change set against the audited release's bounded scope plus the roadmap and states the scope it judged.
- Keeping later roadmap releases out of planning and out of the audit's missing-functionality findings.
- Keeping unsplit requests planned and audited exactly as before.
- Deciding the split itself; the volume estimate and the split decision belong to the sizing step.
- Recording, editing or reordering roadmap items; the roadmap is written by the product description and changed only on the owner's decision.
- Starting a later roadmap release automatically once the first one is published.
- Letting any agent add, remove, change or reorder roadmap items on its own.
- Chat-agent answers or chat-agent actions over the running work.
- Replacing the agent question mechanism, the project modes, the command surface or the terminal behaviour.
- Changing the release version or tag policy.
- Changing the planner's task-decomposition rules or the audit's finding severities beyond what the bounded scope requires.

## Risks

- If the planner is given the bounded scope while the auditor still judges the owner's full request, or the reverse, the split takes effect on one side only and the release is still judged against work it was never meant to deliver.
- If the roadmap an agent works from is a capture taken earlier rather than the version currently recorded, the planner and the auditor work from different roadmaps and the divergence looks like a scope error in the change set.
- If a prerequisite the planned release needs for its own functionality is allocated only to a later release, the plan cannot deliver its own scope and the failure will look like a planning defect rather than a scope defect.
- An audit that treats the roadmap as an excuse can excuse genuinely missing functionality of the planned release by calling it a later release's work, and the release then passes without its own scope delivered.
- An audit that is only shown the roadmap, without being held to the audited release's own scope, can pass a release whose own functionality is missing.
- Estimating a release's scope from the request text alone, without the recorded allocation of each release, will drift from the split the sizing step already recorded.

## Open Questions

- None.

## Assumptions

- The preceding work records each split on the roadmap with the functionality of every release, identifies which release is the first, and hands only that release to planning; this task reads that record and does not create it.
- The bounded scope of the planned release is expressed in the recorded split: the functionality allocated to that release, read together with the owner's request, with the functionality allocated to later releases excluded from the work to plan.
- When the record holds no roadmap or holds a single release, no roadmap requirement applies and the existing whole-request behaviour is what an agent follows.
- Naming the release in the recorded plan and naming the scope in the audit report add to what is recorded today and replace nothing a reader already relies on.
- The roadmap an agent works from is the roadmap as recorded when that run starts, not a capture taken at the time of the split.
- A shared prerequisite that the planned release needs to deliver its own functionality belongs to the planned release's scope even when a later release needs it too.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification: planner and release auditor work from the bounded release and the roadmap.
- 1.1.0 — requirements and acceptance grouped into cohesive work packages; implementation wording removed.
- 1.2.0 — work package titles made explicit for every package.


## Summary

Made the planner and the release auditor work from the bounded release of a split request and from the current roadmap, while unsplit requests keep their whole-request behaviour.

Product layer: a new `product.release_scope` reads the bounded scope of one release from the product record as it stands at that moment — the recorded sizing names the releases of the request in order and the roadmap holds the later ones in their recorded order with the functionality each covers — and `product.scope_statement` states that scope in words. A request sized as one release, or a sizing belonging to another request, has no bounded scope.

Planner: planning now takes the release being planned from that recorded scope, so planning the same recorded release twice yields the same scope and neither run sizes, splits or re-records the request. The planner's request carries a binding bounded-release-scope block with this release and the roadmap's later releases in order; the recorded backlog states the release it covers ("Release N of M" and its scope), and the recorded release keeps the scope it was planned from, which the release plan document states together with the later releases it leaves out. The system prompt carries the matching rule.

Release auditor: the release record it receives now holds the bounded scope it judges, computed at audit time from the product record so a roadmap change made before the run is what the run sees (falling back to the scope planning recorded only when the record holds no sizing at all). The audit prompt gains a bounded-scope section: judge the change set against the audited release, report that release's own undelivered functionality, never report a later roadmap release as missing, never use a later release to excuse a gap, and fall back to the whole recorded request when no bounded scope is recorded. The audit records the scope it judged and its report states it.

Documentation: `docs/engine-behaviour.md` states the new planning and auditing behaviour in its release-sizing, release-advance and behaviour-summary sections.

Tests added cover the product scope helpers (per-release scope, later release scope, unsplit and other-request records, current-roadmap reading), planning (scope stated in the prompt and in the recorded plan, changed roadmap reflected on replanning, same recorded release planned twice keeping one scope, unsplit request as a whole) and the audit (bounded scope in the observation, current roadmap, report stating the judged scope with a passing audit, unsplit whole-request audit, and a real gap of the audited release being reported and routed). No test was removed or weakened; the pre-existing split-plan tests still assert that later releases never become planned work.

Verified with `python3 -m unittest tests.test_product tests.test_planner tests.test_release_train` (168 tests, OK), plus `tests.test_daemon tests.test_runtime_ops tests.test_console tests.test_chat_runtime tests.test_live tests.test_controller tests.test_specs tests.test_agent` and the repository lint (`python3 -m compileall`).

## Files Changed

- `docs/engine-behaviour.md`
- `src/forgel/planner.py`
- `src/forgel/product.py`
- `src/forgel/release_train.py`
- `tests/test_planner.py`
- `tests/test_product.py`
- `tests/test_release_train.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["grep", "-rn", "later release", "docs/program/specs/20261213105736_record-the-later-releases-of-a-split-req.md"]` → exit 0
- `["grep", "-rn", "-A4", "AC-", "docs/program/specs/20261213105736_record-the-later-releases-of-a-split-req.md"]` → exit 0
- `["grep", "-rn", "release_train", "src/forgel/product.py", "src/forgel/tasks.py", "src/forgel/conversation.py", "src/forgel/model.py", "src/forgel/repo_tools.py"]` → exit 1
- `["grep", "-rn", "render_plan\\|Release plan", "tests"]` → exit 0
- `["grep", "-rln", "roadmap", "docs"]` → exit 0
- `["grep", "-n", "-B6", "-A12", "roadmap", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-n", "audit", "docs/engine-behaviour.md"]` → exit 0
- `["python3", "-c", "import forgel.product, forgel.release_train; print('ok')"]` → exit 0
- `["python3", "-c", "import forgel.release_train; print('ok')"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner", "tests.test_product", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["grep", "-n", "-B4", "-A10", "SPLIT =", "tests/test_product.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner.PlannerTest.test_a_split_plan_states_the_release_it_covers", "tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap", "tests.test_planner.PlannerTest.test_an_unsplit_request_is_planned_as_a_whole", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap", "-v"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported"]` → exit 1
- `["python3", "-m", "unittest", "-v", "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged"]` → exit 0
- `["grep", "-n", "-B3", "-A12", "roadmap", "docs/engine-behaviour-audit.md"]` → exit 1
- `["python3", "-m", "unittest", "-v", "tests.test_planner.PlannerTest.test_planning_the_same_recorded_release_twice_keeps_one_scope"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner", "tests.test_product", "tests.test_daemon", "tests.test_runtime_ops", "tests.test_console"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["grep", "-n", "-A6", "^lint", "Makefile"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_chat_runtime", "tests.test_live", "tests.test_controller", "tests.test_specs", "tests.test_agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_planner", "tests.test_release_train"]` → exit 0

## Final Test Output

```
........................................................................................................................................................................
----------------------------------------------------------------------
Ran 168 tests in 267.053s

OK

```

## Actions

- search_files: roadmap @ src/forgel — Find roadmap handling in the engine.
- list_files — See engine module layout.
- search_files: release_audit|def audit|release audit @ src/forgel — Find the release auditor implementation.
- run: ['ls', 'src/forgel'] — List engine modules.
- read_file: src/forgel/planner.py — Read the planner.
- read_file: src/forgel/product.py — Read product description structures including roadmap.
- read_file: src/forgel/product.py — Read product sizing and roadmap helpers.
- read_file: src/forgel/release_train.py — Read the release audit context builder.
- search_files: AUDIT_PROMPT|def audit_release|def _audit @ src/forgel/release_train.py — Locate the audit prompt.
- read_file: src/forgel/release_train.py — Read the audit prompt and release_train header.
- read_file: src/forgel/release_train.py — Read audit_release and release records.
- search_files: def _render_audit|def plan_release|def _write_audit_coverage @ src/forgel/release_train.py — Locate audit report rendering and release creation.
- read_file: src/forgel/release_train.py — Read audit coverage and report rendering.
- read_file: src/forgel/release_train.py — Read plan_release.
- run: ['ls', 'tests'] — List test modules.
- search_files: several_releases|current_sizing|record_releases|sizing @ tests — Find existing tests around sizing and planning.
- read_file: tests/test_planner.py — Read the planner test harness for split requests.
- search_files: source of truth|Product request \(a summary|plan_goal @ tests — Check which planner prompt phrases tests depend on.
- search_files: plan_release\( @ src — Find plan_release callers.
- search_files: def test_.*audit|audit_release\(|_audit_observation @ tests/test_release_train.py — Find audit tests to extend.
- read_file: tests/test_release_train.py — Read audit-context tests.
- read_file: tests/test_release_train.py — Read audit test fixture setup.
- read_file: tests/test_release_train.py — Read the _release helper.
- read_file: src/forgel/product.py — Read product.size and roadmap recording flow.
- read_file: src/forgel/product.py — Read the end of product.size.
- search_files: def build_context @ src/forgel/agent.py — Check whether the planner context already carries the product block and roadmap.
- read_file: src/forgel/agent.py — Read build_context.
- read_file: src/forgel/agent.py — See whether product block is in build_context.
- search_files: product\.context|product_block|from \.product import @ src/forgel — Find who passes the product block to roles.
- read_file: src/forgel/runtime_model.py — Read how the product block reaches roles.
- run: ['ls', 'docs/program/specs'] — List recent specs in this release to align with the preceding tasks.
- run: ['grep', '-rn', 'later release', 'docs/program/specs/20261213105736_record-the-later-releases-of-a-split-req.md'] — Check the preceding spec's stance on where later releases appear.
- run: ['grep', '-rn', '-A4', 'AC-', 'docs/program/specs/20261213105736_record-the-later-releases-of-a-split-req.md'] — Read the preceding task's acceptance criteria.
- search_files: plan.md @ src/forgel/release_train.py — Check what the release plan artifact contains.
- read_file: src/forgel/release_train.py — Read the release plan artifact writer.
- run: ['grep', '-rn', 'release_train', 'src/forgel/product.py', 'src/forgel/tasks.py', 'src/forgel/conversation.py', 'src/forgel/model.py', 'src/forgel/repo_tools.py'] — Check import cycle risk for release_train importing product.
- run: ['grep', '-rn', 'render_plan\\|Release plan', 'tests'] — See which tests depend on the release plan rendering.
- search_files: render_plan|## Request|Release plan \{ @ tests — Confirm no test asserts the release plan text.
- search_files: plan\.md @ tests — Check tests reading release plan.md files.
- read_file: tests/test_release_train.py — Check the plan.md assertion in the publish test.
- read_file: tests/test_planner.py — Read the one-release and recorded-sizing planner tests.
- read_file: tests/test_planner.py — Understand the 'Product request:' assertion context.
- run: ['grep', '-rln', 'roadmap', 'docs'] — Find user documentation that describes the roadmap behaviour.
- run: ['grep', '-n', '-B6', '-A12', 'roadmap', 'docs/engine-behaviour.md'] — Check the documented planner/audit behaviour around the roadmap.
- run: ['grep', '-n', 'audit', 'docs/engine-behaviour.md'] — Find the documented audit behaviour.
- read_file: docs/engine-behaviour.md — Read the audit section to update it.
- read_file: tests/test_product.py — Read product test harness.
- read_file: tests/test_product.py — Read sizing tests for style.
- edit_file: src/forgel/product.py
- edit_file: src/forgel/product.py
- edit_file: src/forgel/planner.py
- edit_file: src/forgel/planner.py
- edit_file: src/forgel/planner.py
- read_file: src/forgel/planner.py — Read the plan artifact write block to insert the release scope.
- edit_file: src/forgel/planner.py
- edit_file: src/forgel/planner.py
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py
- run: ['python3', '-c', "import forgel.product, forgel.release_train; print('ok')"] — Confirm the modules import together before adding the import.
- edit_file: src/forgel/release_train.py
- run: ['python3', '-c', "import forgel.release_train; print('ok')"] — Verify the new module-level import does not create a cycle.
- edit_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py — Read the exact render_plan tail text.
- edit_file: src/forgel/release_train.py
- run: ['python3', '-c', "import itertools;lines=open('src/forgel/release_train.py').read().splitlines(True);print(repr(''.join(lines[739:756])))"] — Inspect exact characters of the render_plan block.
- bash: sed -n '741,756p' src/forgel/release_train.py | cat -A | head -30 — Show exact whitespace of the block to match it precisely.
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py — Re-read the block after the edit.
- edit_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py — Confirm the rendered plan has the scope section.
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py — Verify the prompt edits read correctly.
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py
- run: ['python3', '-m', 'unittest', 'tests.test_planner', 'tests.test_product', '-v'] — Run the affected unit tests to see the current state.
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — Check the release train tests after the audit changes.
- read_file: tests/test_product.py — Read the roadmap tests to place new tests consistently.
- read_file: tests/test_product.py — Read the split helpers in test_product.
- run: ['grep', '-n', '-B4', '-A10', 'SPLIT =', 'tests/test_product.py'] — Read the SPLIT fixture and _record_split helper.
- read_file: tests/test_product.py — Read the SPLIT fixture and split request helper.
- edit_file: tests/test_product.py
- edit_file: tests/test_product.py
- run: ['python3', '-m', 'unittest', 'tests.test_product', '-v'] — Run the new product tests.
- edit_file: tests/test_planner.py
- run: ['python3', '-m', 'unittest', 'tests.test_planner.PlannerTest.test_a_split_plan_states_the_release_it_covers', 'tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap', 'tests.test_planner.PlannerTest.test_an_unsplit_request_is_planned_as_a_whole', '-v'] — Run the new planner tests.
- edit_file: tests/test_planner.py
- run: ['python3', '-m', 'unittest', 'tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap', '-v'] — Re-run the roadmap-change planner test.
- edit_file: tests/test_release_train.py
- edit_file: tests/test_release_train.py
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged', 'tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request', 'tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported'] — Run the new audit tests.
- edit_file: src/forgel/release_train.py
- edit_file: tests/test_release_train.py
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged'] — Re-run the audit report test.
- run: ['grep', '-n', '-B3', '-A12', 'roadmap', 'docs/engine-behaviour-audit.md'] — Check whether the behaviour audit tracks each behaviour with evidence.
- read_file: docs/engine-behaviour-audit.md — Understand the behaviour audit document's shape.
- read_file: docs/engine-behaviour.md — Read the sizing paragraph to extend it.
- edit_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour.md — Verify the new audit paragraph reads correctly in context.
- edit_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour.md — Read the behaviour summary bullets to add the planning/auditing scope point.
- edit_file: docs/engine-behaviour.md
- read_file: src/forgel/planner.py — Review the planner scope block.
- edit_file: src/forgel/planner.py
- edit_file: tests/test_planner.py
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_planner.PlannerTest.test_planning_the_same_recorded_release_twice_keeps_one_scope'] — Run the repeat-planning scope test.
- run: ['python3', '-m', 'unittest', 'tests.test_planner', 'tests.test_product', 'tests.test_daemon', 'tests.test_runtime_ops', 'tests.test_console'] — Run the affected unit modules.
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — Run the full release train suite with the audit changes.
- run: ['grep', '-n', '-A6', '^lint', 'Makefile'] — Check the repository's lint command.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint (compile check).
- read_file: src/forgel/product.py — Review the new product helpers.
- read_file: src/forgel/release_train.py — Review the audit scope helper.
- search_files: render_plan\(|release\.get\("scope"\)|\"scope\" @ src/forgel — Check render_plan callers and scope usages.
- run: ['python3', '-m', 'unittest', 'tests.test_chat_runtime', 'tests.test_live', 'tests.test_controller', 'tests.test_specs', 'tests.test_agent'] — Check neighbouring modules that use planning and audit paths.
- read_file: tests/test_release_train.py — Review the new audit tests for style.
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_planner', 'tests.test_release_train'] — Final run of every affected test module together.
