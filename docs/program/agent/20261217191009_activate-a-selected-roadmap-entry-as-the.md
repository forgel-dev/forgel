# Agent Run: Activate a selected roadmap entry as the active release

- Task: `20261217191009_activate-a-selected-roadmap-entry-as-the`
- Status: `done`
- Repository: `main`
- Steps: 69
- Finished: 2026-12-17T19:34:51+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A roadmap entry's recorded description is its recorded functionality text, with the title used only when functionality is empty.
- Planning an already-recorded roadmap entry does not re-run product refresh or volume sizing, since the entry already came from the product description.
- The roadmap entry is consumed only after the planner has recorded the release, so a planning failure leaves the entry on the roadmap.

## Test Removals

- tests/test_next_release_selection.py::NextReleaseSelectionTest.test_single_roadmap_entry_is_selected_and_handed_on_without_consuming_it: replaced -> test_single_roadmap_entry_is_activated_and_consumed
- tests/test_next_release_selection.py::NextReleaseSelectionTest.test_daemon_does_not_repeat_an_identical_handed_on_roadmap_choice: replaced -> test_daemon_activates_a_single_roadmap_entry_on_start and test_activation_happens_once_and_survives_a_restart

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 69
- Estimated input tokens (all calls): 9487052
- Provider input/output tokens: 11420896 / 59535
- Provider cache hit/miss tokens: 11239808 / 181088
- Estimated prompt at the end: 190362 tokens
- State: not needed

## Specification (`docs/program/specs/20261217191009_activate-a-selected-roadmap-entry-as-the.md`)

# Task Spec: Activate a selected roadmap entry as the active release

## Document Information

| Field | Value |
|-------|-------|
| Feature | Activate a selected roadmap entry as the active release |
| Project | — |
| Task | `20261217191009_activate-a-selected-roadmap-entry-as-the` |
| Plan | `20261217190100_give-every-model-using-agent-native-tool` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T19:10:09+00:00 |
| Source | Plan `20261217190100_give-every-model-using-agent-native-tool` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When the next-release selection stage chooses a roadmap entry for which planning has not been done, the entry would stay listed as a roadmap item and the planner would lack the recorded roadmap text as the release's request, so the same work is tracked twice or starts from a restatement by the owner instead of from what was recorded. This task makes a selected roadmap entry become the active release and hands its recorded description to the planner.

**Outcome:** A roadmap entry picked for work leaves the roadmap, becomes the active release exactly once, and its recorded description is the request the planner plans from; the remaining roadmap entries, the other candidates and the existing tasks of the current release stay unchanged, and the transition survives a restart of the running system.

## Product Intent

The release process accepts a next-release selection stage whose candidates include roadmap entries that have never been planned; when such an entry is chosen, it is activated as a release rather than left on the roadmap, and the owner does not have to restate what the entry already says. The roadmap stays a living part of the single binding product description that the owner and the chat agent keep using, not a separate subsystem.

## User Experience

The owner sees a roadmap entry that was picked for work disappear from the roadmap and appear as the active release, with its own recorded description as the work being planned; the owner does not restate the request and never sees the same item in both places at once. The remaining roadmap entries stay visible in the order they were recorded.

## Roadmap

—

## Goals

- A roadmap entry selected as the next release becomes the active release and leaves the roadmap.
- The planner plans the activated release from the roadmap entry's recorded description.
- The transition is lossless, happens once, survives a restart, and leaves all other work untouched.

## Non-Goals

- Deciding which candidate is selected; the criteria for selection belong to the selection stage itself
- Changing how a release is planned once its request has been received
- Changing the roadmap editing operations available to the owner and the chat agent
- Replacing, removing or rewriting the existing tasks of the current release
- Introducing a hard limit or a counter of repeated attempts that interrupts the development loop
- Changing how the selection agent judges dependencies, continuation, importance or queue order

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | When a release is created from a roadmap item, remove that item from the roadmap and pass its description to the planner. | D-090 / D-097, owner message beginning «Если релиз создаётся из пункта дорожной карты то а) убираем пункт из карты ... б) передаём описание пункта планировщику» |
| — | The next-release selection stage examines pending planned releases and roadmap entries not yet planned; nothing is selected when there are none, a single candidate is chosen automatically, and several candidates are chosen by the selection agent. | D-089 / D-096, owner message «Новый этап работы над релизом - выбор следующего релиза…» |
| — | Keep all existing tasks of the current release unchanged and add the new requirements alongside them. | D-088 / D-095, owner message beginning «Оставь все задачи которые уже есть - с ними всё ок ... Добавить: ...» |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085 / D-087 / D-094, owner message «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» |
| — | The product description, including the roadmap, is one binding description, and the owner decisions recorded in the project instruction file are binding. | D-119 and D-092 / D-099 |

## Functional Requirements

- **FR-1**: When the candidate selected as the next release is a roadmap entry, that entry ceases to be a roadmap item and becomes the active release.
- **FR-2**: The release created from a roadmap entry carries the entry's recorded description as the release's request, and that description is what the planner receives as the basis of the plan.
- **FR-3**: The entry is consumed exactly once: it is never present both on the roadmap and as the active release, and it is not lost in the transition.
- **FR-4**: The other roadmap entries and the other candidates for the next release remain unchanged and keep the order in which they were recorded.
- **FR-5**: Consumption of the entry and activation of the release are durable: after a restart of the running system the roadmap no longer lists the consumed entry and the active release is still present with the same description.
- **FR-6**: A release created from a roadmap entry continues through the ordinary release process from planning onward, with no difference in how its later stages treat it.
- **FR-7**: The existing tasks of the current release remain in place and unchanged; this behaviour is an addition and not a replacement.
- **FR-8**: No hard limit and no counter of repeated attempts, repeated actions or repeated re-asks is introduced by this change; work continues until a result is reached or an already accepted stopping cause applies.

## User Stories

- As the owner, I want a roadmap entry picked for work to leave the roadmap and become the active release, so that the same item is not tracked twice.
- As the owner, I want the planner to plan the activated release from the description I recorded on the roadmap, so that I do not have to restate it.
- As the owner, I want the rest of my roadmap to look exactly as it did, so that activating one entry does not disturb my plans or the work already in progress.

## Acceptance Criteria

- **AC-1**: After the selected roadmap entry is activated, the roadmap no longer lists that entry and exactly one active release exists whose request is the entry's recorded description.
- **AC-2**: The planner that receives the activated release is given the roadmap entry's recorded description as the release's request, with its substance preserved rather than replaced by the entry's title or by a later restatement by the owner.
- **AC-3**: No roadmap entry is present both on the roadmap and as the active release, and no entry is lost in the transition.
- **AC-4**: The remaining roadmap entries and the other pending candidates are unchanged and appear in the order they were recorded.
- **AC-5**: After a restart of the running system following activation, the roadmap still does not list the consumed entry and the active release is still present with the same description.
- **AC-6**: The existing tasks of the current release are still present and their recorded content is unchanged by this work.

## Work Packages

### 1. Activation of a roadmap entry as the active release
- When the candidate selected as the next release is a roadmap entry, that entry ceases to be a roadmap item and becomes the active release.
- The entry is consumed exactly once: it is never present both on the roadmap and as the active release, and it is not lost in the transition.
- After the selected roadmap entry is activated, the roadmap no longer lists that entry and exactly one active release exists whose request is the entry's recorded description.
- No roadmap entry is present both on the roadmap and as the active release, and no entry is lost in the transition.

### 2. Handover of the recorded description to planning
- The release created from a roadmap entry carries the entry's recorded description as the release's request, and that description is what the planner receives as the basis of the plan.
- A release created from a roadmap entry continues through the ordinary release process from planning onward, with no difference in how its later stages treat it.
- The planner that receives the activated release is given the roadmap entry's recorded description as the release's request, with its substance preserved rather than replaced by the entry's title or by a later restatement by the owner.

### 3. Other work and the development loop stay intact
- The other roadmap entries and the other candidates for the next release remain unchanged and keep the order in which they were recorded.
- Consumption of the entry and activation of the release are durable: after a restart of the running system the roadmap no longer lists the consumed entry and the active release is still present with the same description.
- The existing tasks of the current release remain in place and unchanged; this behaviour is an addition and not a replacement.
- No hard limit and no counter of repeated attempts, repeated actions or repeated re-asks is introduced by this change; work continues until a result is reached or an already accepted stopping cause applies.
- The remaining roadmap entries and the other pending candidates are unchanged and appear in the order they were recorded.
- After a restart of the running system following activation, the roadmap still does not list the consumed entry and the active release is still present with the same description.
- The existing tasks of the current release are still present and their recorded content is unchanged by this work.

## End-to-end Scope

—

## Scope Boundaries

- Consuming a roadmap entry when it has been selected as the next release
- Making the consumed entry the active release with its recorded description as the release's request
- Giving the planner the entry's recorded description as the release's request
- Keeping the remaining roadmap entries, the other candidates and their order unchanged
- Keeping the activated release and the consumed entry consistent after a restart of the running system
- Deciding which candidate is selected; the criteria for selection belong to the selection stage itself
- Changing how a release is planned once its request has been received
- Changing the roadmap editing operations available to the owner and the chat agent
- Replacing, removing or rewriting the existing tasks of the current release
- Introducing a hard limit or a counter of repeated attempts that interrupts the development loop
- Changing how the selection agent judges dependencies, continuation, importance or queue order

## Risks

- If the entry is removed from the roadmap before the active release is recorded, a failure between the two steps leaves the work in neither place; the transition must never leave an entry lost.
- If the roadmap is stored in more than one place, removing the entry in one place and not the other leaves the item visible on the roadmap while a release exists, or the reverse.
- The description given to the planner could be shortened to a title or summary, making the planner plan something other than what the owner recorded.
- A later update of the product description during the transition could reintroduce or drop a roadmap entry if the update and the consumption are not reconciled.
- If the existing end-to-end scenarios do not yet exercise roadmap activation, coverage rests on the repository's own checks and the release audit rather than on a named end-to-end scenario, and that gap should be recorded honestly.

## Open Questions

- None.

## Assumptions

- The next-release selection stage already exists and produces the selected candidate together with whether that candidate is a pending planned release or a roadmap entry; this task consumes that result.
- A roadmap entry carries the description recorded for it, and that description is the text the planner is to receive.
- Roadmap entries preserve their recording order, which is the queue order the selection criteria fall back to.
- The roadmap and the active release are persisted records of the running system, so consumption and activation are durable across restarts.
- An entry for which planning already exists is not re-activated by this behaviour.
- Activating an entry does not itself decide the release version; the timing of the version is a separate requirement of the same release.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification: activation of a selected roadmap entry as the active release, handover of its recorded description to the planner, lossless and durable transition, other work and existing release tasks unchanged.
- 1.1.0 — split requirements and acceptance into cohesive work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions; no test command or automated check is declared by this specification.
- 1.2.0 — gave every work package an explicit title; indices remain integers and each requirement and acceptance criterion appears in exactly one package.


## Summary

A selected roadmap entry is now consumed from the roadmap and activated as the release planned from its recorded description.

- `selection.run_selection` activates a chosen roadmap entry by planning it through the existing planner with the entry's recorded functionality as the release request (title as fallback only when no description is recorded), then removes only that entry from the roadmap and marks the release active. The release is recorded before the roadmap entry leaves, planning failure leaves the entry untouched, other roadmap entries and candidates keep their order and state, and the release carries the entry's description as its request.
- Activation persists the roadmap change, release record and selection record together; re-running the selection stage after a restart sees the active release and skips, and an interrupted transition reconciles a leftover roadmap entry on activation.
- The daemon now supplies settings and a model client when a roadmap entry may be selected, and lets an activated release continue through the ordinary task pipeline.
- Tests cover single-entry activation and consumption, multi-candidate selection of a roadmap entry, restart durability, preservation of other entries/candidates/existing tasks, and planning failure leaving the entry intact.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/daemon.py`
- `src/forgel/selection.py`
- `tests/test_next_release_selection.py`

## Commands

- `["grep", "-rln", "roadmap", "tests"]` → exit 0
- `["grep", "-rln", "handed_on", "src", "tests", "docs"]` → exit 0
- `["grep", "-rn", "roadmap", "src/forgel/agent.py", "src/forgel/chat.py", "src/forgel/runtime_ops.py", "src/forgel/agent_tools.py"]` → exit 2
- `["grep", "-rn", "release_selection\\|next-release\\|selected\\|selection", "src/forgel/runtime_model.py", "src/forgel/agent.py", "src/forgel/chat.py"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["grep", "-rn", "from .planner\\|import planner\\|plan_project", "src/forgel"]` → exit 0
- `["grep", "-rn", "status.*planned\\|planned.*status\\|release_id", "src/forgel/orchestrator.py", "src/forgel/chat.py", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "plan\\|roadmap\\|selection", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-rn", "release_selection\\|run_selection", "src", "tests"]` → exit 0
- `["grep", "-rn", "get(\\\"request\\\"\\|\\[\\\"request\\\"\\]", "src/forgel"]` → exit 0
- `["grep", "-rn", "plan_project\\|plan_action\\|def _plan\\|action == .plan.", "src/forgel/chat.py", "src/forgel/agent.py", "src/forgel/cli.py"]` → exit 0
- `["grep", "-rn", "plan_release\\|status.*planned", "src/forgel/release_train.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "-v"]` → exit 0
- `["python3", "-c", "import inspect; from forgel import planner; print(inspect.getsource(planner._dependency_call))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "-v"]` → exit 0
- `["grep", "-rn", "handed_on", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_roadmap_edits", "tests.test_release_train", "tests.test_work_state"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "-v"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection"]` → exit 0

## Final Test Output

```
....................
----------------------------------------------------------------------
Ran 20 tests in 0.918s

OK

```

## Actions

- search_files: next_release|roadmap_entry|select_next @ src — Locate next-release selection and roadmap activation code
- bash: cd /Users/okalistratov/Documents/sites/metaharness && grep -c '' docs/program/agent/20261217191009_activate-a-selected-roadmap-entry-as-the.transcript.jsonl && tail -c 4000 docs/program/agent/20261217191009_activate-a-selected-roadmap-entry-as-the.transcript.jsonl — Inspect the previous attempt transcript tail
- read_file: src/forgel/selection.py — Read selection module
- read_file: src/forgel/daemon.py — Read next-release selection and activation in daemon
- bash: wc -l docs/program/agent/20261217191009_activate-a-selected-roadmap-entry-as-the.transcript.jsonl — Check transcript length
- read_file: src/forgel/product.py — Read product description and roadmap handling
- search_files: def |request @ src/forgel/release_train.py — Find release record fields and plan start
- search_files: selection|roadmap_entry|_activate_release @ tests — Find existing selection tests
- bash: grep -rln "run_selection\|handed_on\|selection" tests/*.py | head -30; echo ---; grep -rln "plan_release\|planner" src/forgel/*.py | head -40 — Locate selection tests and planner entry points
- read_file: src/forgel/release_train.py — Read release record, plan_release and release tasks
- search_files: plan_release\(|def plan_project|planning @ src/forgel — Find planner entry point
- search_files: run_selection|handed_on|roadmap_entry @ tests — Find tests covering selection stage
- read_file: tests/test_next_release_selection.py — Read existing selection tests
- read_file: src/forgel/planner.py — Read plan_project request handling
- search_files: plan_project|PLANNER|planning_request|release_selection @ src/forgel — Find where planning is started from the daemon/control flow
- search_files: product\.load|roadmap @ src/forgel/orchestrator.py — Check orchestrator for roadmap usage
- read_file: src/forgel/runtime_ops.py — Read release plan operation in runtime_ops
- read_file: src/forgel/chat.py — Read chat plan operation
- search_files: TERMINAL_RELEASE_STATUSES|RELEASE_WORK_ACTIONS|status.*planning|"planning" @ src/forgel/release_train.py — Check release statuses and workflow
- search_files: def process_releases|def _release|status.*plan|plan_release @ src/forgel — Find release process driver and planning trigger
- read_file: src/forgel/release_train.py — Read process_releases driver
- read_file: src/forgel/work_state.py — Read release work_state classification
- read_file: src/forgel/runtime_model.py — Read process model including selection stage
- search_files: next-release|selection|roadmap @ docs/program — Check program artifacts for selection plan/decisions
- search_files: plan_project|new_release_id|release_id|roadmap @ src/forgel/daemon.py — Check daemon for planning triggers
- search_files: handed_on|roadmap_entry|selection @ docs — Find documentation about selection behavior
- list_files — List program artifacts
- search_files: def prepare_release|def select_.*release|next_release|activated @ src/forgel — Look for any existing activation hooks
- read_file: src/forgel/planner.py — Read planner end where plan_release is called
- run: ['grep', '-rln', 'roadmap', 'tests'] — Find roadmap-related tests
- run: ['grep', '-rln', 'handed_on', 'src', 'tests', 'docs'] — Find handed_on references
- run: ['grep', '-rn', 'roadmap', 'src/forgel/agent.py', 'src/forgel/chat.py', 'src/forgel/runtime_ops.py', 'src/forgel/agent_tools.py'] — Find how roadmap entries are handed to planning
- run: ['grep', '-rn', 'release_selection\\|next-release\\|selected\\|selection', 'src/forgel/runtime_model.py', 'src/forgel/agent.py', 'src/forgel/chat.py'] — Find selection integration points
- run: ["grep", "-n", "roadmap", "tests/test_planner.py", "tests/test_agent.py", "tests/test_release_train.py"] — See roadmap usage in planner/agent tests
- read_file: src/forgel/runtime_model.py — Read selection agent role boundary
- run: ["tail", "-c", "6000", "docs/program/agent/20261217191009_activate-a-selected-roadmap-entry-as-the.transcript.jsonl"] — Read tail of previous attempt transcript
- list_files — List specs of current release
- search_files: roadmap @ tests/test_planner.py — See roadmap tests in planner
- search_files: roadmap @ tests/test_agent.py — See roadmap tests in agent
- search_files: handed_on|activation|following step|planner @ docs/program/agent/20261217191009_add-the-next-release-selection-stage-whe.transcript.jsonl — See what previous task left for activation task
- search_files: 2026121719|activate|next-release-selection|planned-version @ docs/program *.json — Find plan and task records for current release
- read_file: docs/program/specs/20261217191009_activate-a-selected-roadmap-entry-as-the.md — Confirm task spec location and see sibling files
- search_files: def test_ @ tests/test_roadmap_edits.py — See roadmap edit test structure and helper patterns
- search_files: def |release @ src/forgel/agent.py — Look for release selection integration in agent
- run: ['ls', 'docs/program/specs'] — List sibling specs in current release
- run: ["ls", "docs/program"] — List program directory contents
- read_file: docs/program/specs/20261217191009_add-the-next-release-selection-stage-whe.md — Read sibling selection-stage spec for handoff design
- read_file: docs/program/specs/20261217191009_compute-the-planned-version-when-active-.md — Read sibling version-timing spec
- read_file: docs/program/specs/20261217191009_verify-selection-roadmap-activation-and-.md — Read verification spec for expected activation behavior
- run: ['grep', '-rn', 'from .planner\\|import planner\\|plan_project', 'src/forgel'] — Find all planner invocation points
- run: ['grep', '-rn', 'status.*planned\\|planned.*status\\|release_id', 'src/forgel/orchestrator.py', 'src/forgel/chat.py', 'src/forgel/agent.py'] — Find where planned releases are created/activated
- run: ['grep', '-n', 'plan\\|roadmap\\|selection', 'tests/e2e/run_release_session_e2e.py'] — See how e2e drives planning and roadmap
- run: ['grep', '-rn', 'release_selection\\|run_selection', 'src', 'tests'] — Check all selection call sites
- read_file: tests/test_planner.py — See planner test setup and plan input scaffolding
- read_file: src/forgel/planner.py — Read plan result/ID handling around parse
- run: ['grep', '-rn', 'get(\\"request\\"\\|\\[\\"request\\"\\]', 'src/forgel'] — Find code that reads a release's request
- run: ['grep', '-rn', 'plan_project\\|plan_action\\|def _plan\\|action == .plan.', 'src/forgel/chat.py', 'src/forgel/agent.py', 'src/forgel/cli.py'] — Find plan action plumbing
- read_file: src/forgel/release_train.py — Inspect release_train logic that uses release.request
- run: ['grep', '-rn', 'plan_release\\|status.*planned', 'src/forgel/release_train.py'] — Find where planned releases are created or handled
- run: ["grep", "-rn", "product_agent", "src/forgel/config.py", "src/forgel/planner.py", "tests/test_planner.py"] — Check product_agent setting defaults and test handling
- run: ["grep", "-rn", "class ScriptedModelClient\\|answers_local\\|def complete_with_tools\\|def complete", "src/forgel/model.py"] — Understand scripted model client contract
- search_files: product_agent @ src/forgel — Check product_agent setting default
- search_files: class ScriptedModelClient|def complete|answers_local @ src/forgel/model.py — Understand scripted client
- run: ["ls", "docs/program/plans"] — List plan documents
- run: ["find", "docs/program", "-maxdepth", "2", "-name", "20261217190100*"] — Find current release plan artifacts
- search_files: . @ docs/program/plans — See plan documents
- search_files: roadmap|selection|planned_version @ docs/program/plans — Find current release plan notes
- search_files: 20261217190100|20261217191009 @ docs/program — Find current release records
- search_files: def test_.*plan|plan_project @ tests/test_next_release_selection.py — Check existing selection tests for planner integration
- search_files: next-release selection|selection stage|roadmap entry @ docs — Find documented selection behavior
- search_files: roadmap_entry|handed_on|selection @ src/forgel — Confirm all selection references
- read_file: docs/engine-behaviour.md — Read behavior documentation on roadmap and releases
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', '-v'] — Run existing selection tests baseline
- search_files: def run\(|plan|create_project|request @ src/forgel/orchestrator.py — Inspect orchestrator iteration for planning behavior
- read_file: src/forgel/agent.py — Read agent plan/release action handling
- read_file: src/forgel/layout.py — Inspect layout to see how to derive settings/home
- search_files: def plan_project|def _client|answers_local @ tests/test_next_release_selection.py — Check selection test helpers for model client use
- read_file: src/forgel/planner.py — Read plan_project task spec and release review model calls
- read_file: src/forgel/config.py — Read Settings dataclass
- search_files: def new_release_id|def create_task|def commit_control|release_control_paths @ src/forgel — Find helpers for release and task control records
- read_file: src/forgel/release_train.py — Read eligible_pending_task and stopped_release logic
- read_file: src/forgel/tasks.py — Read control path and commit helpers
- search_files: def commit_paths @ src/forgel/git_ops.py — Check commit_paths behavior with unchanged files
- read_file: src/forgel/git_ops.py — Read git commit helper
- read_file: src/forgel/model.py — Read ScriptedModelClient behavior
- read_file: src/forgel/planner.py — Read planner imports and defaults
- search_files: def load_environment|environment.yaml @ src/forgel/environment.py — Check whether plan needs env file
- search_files: def create_project|environment.yaml @ src/forgel/projects.py — Check project creation artifacts
- read_file: src/forgel/environment.py — Check env contract loading behavior
- search_files: def _dependency_call|def write_task_spec|def review_release @ src/forgel — Check whether spec/dependency/review calls consume model responses
- run: ['python3', '-c', 'import inspect; from forgel import planner; print(inspect.getsource(planner._dependency_call))'] — Inspect dependency model call
- search_files: product\.context|def _context @ src/forgel/planner.py — Check whether planner prompt includes product roadmap
- read_file: src/forgel/planner.py — Read planner context builder
- read_file: src/forgel/planner.py — Read planner context builder including product block
- edit_file: src/forgel/selection.py — Add imports needed for roadmap activation and planning
- edit_file: src/forgel/selection.py — Track release requests so a consumed roadmap entry is never offered again
- edit_file: src/forgel/selection.py — Exclude a roadmap entry that already has a release with the same request
- edit_file: src/forgel/selection.py — Add lossless roadmap entry consumption and planner activation
- read_file: src/forgel/selection.py — Read current _record_selection and run_selection after edits
- read_file: src/forgel/selection.py — Read rest of run_selection
- read_file: src/forgel/git_ops.py — Check commit_paths handling of unchanged paths
- edit_file: src/forgel/selection.py — Reconcile roadmap on activation and keep entry consumption idempotent
- edit_file: src/forgel/selection.py — Commit the consumed roadmap entry with the activated release
- edit_file: src/forgel/selection.py — Accept settings so roadmap activation can plan the release
- edit_file: src/forgel/selection.py — Consume and activate a chosen roadmap entry before recording the selection
- edit_file: src/forgel/daemon.py — Give roadmap activation the project model client and settings
- edit_file: src/forgel/daemon.py — Let the work of an activated roadmap release continue through the ordinary flow
- edit_file: tests/test_next_release_selection.py — Add helpers needed to script planner responses and inspect tasks
- edit_file: tests/test_next_release_selection.py — Prepare scripted planner answers for roadmap activation tests
- edit_file: tests/test_next_release_selection.py — Give the project a manifest repository for planning
- read_file: tests/test_next_release_selection.py — Verify test imports and helpers after edits
- read_file: tests/test_next_release_selection.py — Read roadmap selection tests to update
- read_file: tests/test_next_release_selection.py — Read model-choice and daemon tests to update
- edit_file: tests/test_next_release_selection.py — Update single roadmap entry test for activation and consumption
- edit_file: tests/test_next_release_selection.py — Update multi-candidate roadmap selection test for activation
- edit_file: tests/test_next_release_selection.py — Update recorded selection test to script its activation plan
- edit_file: tests/test_next_release_selection.py — Cover daemon activation, restart durability, preservation and planning failure
- read_file: src/forgel/tasks.py — Check create_task signature defaults
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', '-v'] — Run selection tests after activation implementation
- run: ['grep', '-rn', 'handed_on', 'src', 'tests'] — Check for stale handed_on expectations
- run: ['python3', '-m', 'unittest', 'tests.test_roadmap_edits', 'tests.test_release_train', 'tests.test_work_state'] — Run related suites to catch regressions
- edit_file: tests/test_next_release_selection.py — Assert the planner receives the recorded description as the request
- search_files: ^lint|ruff|flake8|black|py_compile @ Makefile — Check repository lint tooling
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', '-v'] — Re-run selection tests after assertion refinement
- read_file: Makefile — Check lint target details
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run repository lint compile check
- read_file: src/forgel/selection.py — Review final activation implementation for correctness
