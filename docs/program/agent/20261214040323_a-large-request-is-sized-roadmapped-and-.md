# Agent Run: A large request is sized, roadmapped and planned inside the real session

- Task: `20261214040323_a-large-request-is-sized-roadmapped-and-`
- Status: `done`
- Repository: `main`
- Steps: 150
- Finished: 2026-12-14T04:53:37+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The auditor half of the bounded-scope requirement is judged in the session through the scope the engine's release audit reads for the release (the product record's bounded scope, the first input the audit builds its judgement from); the audit's own judgement code belongs to the already-finished sibling task of this release, so the gate does not run a full release audit inside the session.
- The new judged step belongs to the same real interactive session and the same fixture project as the other steps, so the bounded scope is observed on the session's own record rather than on a constructed one.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 150
- Estimated input tokens (all calls): 15298258
- Provider input/output tokens: 18557622 / 77004
- Provider cache hit/miss tokens: 18289024 / 268598
- Estimated prompt at the end: 117880 tokens
- State: not needed

## Specification (`docs/program/specs/20261214040323_a-large-request-is-sized-roadmapped-and-.md`)

# Task Spec: A large request is sized, roadmapped and planned inside the real session

## Document Information

| Field | Value |
|-------|-------|
| Feature | A large request is sized, roadmapped and planned inside the real session |
| Project | — |
| Task | `20261214040323_a-large-request-is-sized-roadmapped-and-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T04:48:34+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel still treats a large product request as one release and one plan. Inside the real interactive session the owner gets no statement of how large the request is, no record of the releases that would follow the first, and no visible sign that the planned work is actually running and moving. A big request therefore either becomes one oversized plan or loses the releases it will need, and once a plan exists the owner cannot see the running work advance from task to task.

**Outcome:** When the owner writes a large product request in the real interactive session, the answer states before any plan of that request exists whether it is one release or several, names every later release together with the functionality each covers, and records the later releases on the roadmap. Only the first release is planned; the plan holds the tasks of that release and no task of a later one. Those tasks run one after another in the order the release's own queue decides while the session stays open, and the work is visibly moving from one task to the next. A compact request, including one bundling several unrelated compact features, stays a single planned release with no later releases recorded.

## Product Intent

Forgel must stop treating every request as one release: a request that genuinely needs several large iterations is cut, before planning, into a sequence of releases held on a living roadmap, with only the first release planned now, and the work of that release is carried out and visibly moves while the owner's interactive session stays open.

## User Experience

The owner writes a large request as usual. Before any plan appears, Forgel answers with the sizing it took: either the request is one release and planning starts, or it is several releases, the first of which is planned and the rest appear as named later releases with the functionality they cover, readable on the roadmap while work runs. The owner sees the plan of the first release only. Then, without closing the session or restating anything, the owner watches the planned tasks being worked one after another in the release's own order, sees the release continue after a task completes and take up the next one, and sees the state advance instead of freezing at one result. A small request, or a request bundling several small unrelated features, simply becomes one planned release with nothing recorded for later.

## Roadmap

—

## Goals

- A large request is sized by volume before any plan of it exists, and the owner is told the result.
- The later releases of a split request stay on a roadmap naming the functionality each covers.
- Only the first release is planned, with its own tasks, and the planner and auditor judge it by its own bounded scope.
- The planned tasks run and the work visibly moves while the owner's session stays open.
- The whole behaviour is demonstrated in one real interactive session and fails when any part of it is missing.

## Non-Goals

- Starting a later roadmap release automatically once the first one is published
- Letting any agent add, remove, reorder or change roadmap items without an owner decision
- The chat agent answering status questions about the running work and performing the owner's change requests while work runs; those behaviours belong to the sibling tasks of this release
- Replacing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour
- Changing the release version or tag policy
- Turning a request into a roadmap because it contains several independent work streams rather than because of its volume

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Before planning, the product agent estimates the volume of work and decides whether the request goes to the planner as one release or is split into several. | D-053 — owner message, item 1 |
| — | The product agent has access to the full repository-reading toolset and to web search and web fetch so it can research when the volume estimate needs it. | D-054 — owner message, item 1 |
| — | The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | D-055 — owner message, item 1 |
| — | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | D-056 — owner message, item 1 |
| — | The agents that work with the owner's decisions, the planner and the auditor, must know the new behaviour and account for the bounded volume of one release, instead of working from the owner's full request. | D-057 — owner message, item 1 |
| — | End-to-end verification is the real user experience on the full product stack, an interactive console product is verified as a real interactive session, and a skipped end-to-end check is never a pass. | D-112 and FORGEL.md End-to-End Verification Rules |

## Functional Requirements

- **FR-1**: Before any plan of a new product request exists, the answer given to the owner states whether the request is handled as a single release or split into several releases.
- **FR-2**: The split is decided by the volume of work only: a relatively compact request stays one release even when it bundles several unrelated features, and only work that genuinely needs several large iterations is split into several releases.
- **FR-3**: When the volume estimate needs research, the sizing is made with the project's sources and public information available to be read, and the stated decision reflects what that research showed rather than the wording of the request alone.
- **FR-4**: When a request is split, every later release of it is recorded on the roadmap in order, each naming the functionality it covers, and the roadmap is readable as a working tool while the work runs.
- **FR-5**: Of a split request only the first release is planned, and the resulting plan holds the tasks of that release and no task of any later release.
- **FR-6**: The plan and the release audit of a split request judge the first release against its own scope and the roadmap, never against the owner's full request.
- **FR-7**: The planned tasks of the first release are taken one after another in the order the release's own queue decides, and none of them is chosen, skipped or cancelled by the run itself.
- **FR-8**: While the release runs, the observed state in the session advances from one task to the next, the release continues after a completed task and takes up the next planned task, and the session is not restarted to observe this.
- **FR-9**: The whole behaviour of this task is demonstrated in one real interactive session against the real engine, and a step that cannot be exercised counts as a failure naming the missing behaviour rather than as a skip.

## User Stories

- As the owner, I want a large request sized before planning so that I get a sequence of realistic releases instead of one plan that cannot fit.
- As the owner, I want the sizing decision stated to me so that I know why my request became one release or several.
- As the owner, I want the later releases of my request recorded with the functionality each covers so that I can see what comes next.
- As the owner, I want only the first release planned so that the plan in front of me has a bounded, deliverable scope.
- As the owner, I want the planned work to run while my session stays open and to see it move from task to task so that I know the release is progressing rather than stalled.
- As the owner, I want a small request, even one with several unrelated parts, to stay a single planned release so that sizing does not multiply my work.

## Acceptance Criteria

- **AC-1**: A request of compact volume reaches planning as one release and nothing is recorded for a later release.
- **AC-2**: A request that bundles several unrelated compact features reaches planning as one release and nothing is recorded for a later release.
- **AC-3**: A request whose volume needs several large iterations is answered, before any plan of it exists, with the sizing that was taken and with every resulting release named together with the functionality it covers.
- **AC-4**: For that split request the roadmap lists the later releases in order with their functionality, and the plan covers only the first release, holding its tasks and no task of a later release.
- **AC-5**: The plan and the release audit of the split request judge the first release against its own scope and the roadmap rather than against the owner's full request, as judged by review of the plan and of the audit report.
- **AC-6**: In the same session the planned tasks are taken in the order the release's own queue decides, the release continues after the second planned task and takes up the third, and no task is chosen, skipped or cancelled by the run.
- **AC-7**: The release is worked while the session stays open and the observed state advances from one task to the next without the session being restarted, so the work is visibly moving rather than reported once at the end.

## Work Packages

### 1. Sizing a request by volume before planning
- Before any plan of a new product request exists, the answer given to the owner states whether the request is handled as a single release or split into several releases.
- The split is decided by the volume of work only: a relatively compact request stays one release even when it bundles several unrelated features, and only work that genuinely needs several large iterations is split into several releases.
- When the volume estimate needs research, the sizing is made with the project's sources and public information available to be read, and the stated decision reflects what that research showed rather than the wording of the request alone.
- A request of compact volume reaches planning as one release and nothing is recorded for a later release.
- A request that bundles several unrelated compact features reaches planning as one release and nothing is recorded for a later release.
- A request whose volume needs several large iterations is answered, before any plan of it exists, with the sizing that was taken and with every resulting release named together with the functionality it covers.

### 2. Roadmap of later releases and only the first release planned
- When a request is split, every later release of it is recorded on the roadmap in order, each naming the functionality it covers, and the roadmap is readable as a working tool while the work runs.
- Of a split request only the first release is planned, and the resulting plan holds the tasks of that release and no task of any later release.
- For that split request the roadmap lists the later releases in order with their functionality, and the plan covers only the first release, holding its tasks and no task of a later release.

### 3. Bounded release scope for the planner and the auditor
- The plan and the release audit of a split request judge the first release against its own scope and the roadmap, never against the owner's full request.
- The plan and the release audit of the split request judge the first release against its own scope and the roadmap rather than against the owner's full request, as judged by review of the plan and of the audit report.

### 4. Running and visibly moving work demonstrated in the real session
- The planned tasks of the first release are taken one after another in the order the release's own queue decides, and none of them is chosen, skipped or cancelled by the run itself.
- While the release runs, the observed state in the session advances from one task to the next, the release continues after a completed task and takes up the next planned task, and the session is not restarted to observe this.
- The whole behaviour of this task is demonstrated in one real interactive session against the real engine, and a step that cannot be exercised counts as a failure naming the missing behaviour rather than as a skip.
- In the same session the planned tasks are taken in the order the release's own queue decides, the release continues after the second planned task and takes up the third, and no task is chosen, skipped or cancelled by the run.
- The release is worked while the session stays open and the observed state advances from one task to the next without the session being restarted, so the work is visibly moving rather than reported once at the end.

## End-to-end Scope

—

## Scope Boundaries

- Sizing a new product request by volume before any plan of it exists, and stating that sizing to the owner in the real interactive session
- Recording the later releases of a split request, in order, each naming the functionality it covers, on the roadmap
- Planning only the first release of a split request, with the plan holding that release's tasks
- Reading the roadmap while the release runs
- The planner and the release auditor judging a split release against its own bounded scope and the roadmap
- Running the planned tasks of the first release one after another while the session stays open, in the order the release's own queue decides
- The work visibly moving in the session as those tasks run
- Demonstrating the whole behaviour in one real interactive session against the real engine
- Starting a later roadmap release automatically once the first one is published
- Letting any agent add, remove, reorder or change roadmap items without an owner decision
- The chat agent answering status questions about the running work and performing the owner's change requests while work runs; those behaviours belong to the sibling tasks of this release
- Replacing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour
- Changing the release version or tag policy
- Turning a request into a roadmap because it contains several independent work streams rather than because of its volume

## Risks

- Estimating volume too conservatively turns every request into a roadmap and starves planning; estimating too generously recreates the oversized releases this task removes.
- Splitting a request only because it has several work streams would contradict the recorded volume-only rule.
- A roadmap that drifts from the owner's real priorities becomes decoration instead of a working tool.
- If a step of the real interactive verification is allowed to pass without being exercised, the acceptance of this task stops meaning anything.
- The same interactive verification also covers behaviour owned by sibling tasks of this release, so a failing run may name a missing behaviour outside this task; the task reports that honestly instead of narrowing the verification.
- A plan that quietly carries a later release's work would look sufficient while contradicting the bounded-release rule; the review of the plan and of the audit is what catches it.

## Open Questions

- None.

## Assumptions

- The declared real interactive session verification drives the product's own session against the real engine and the real runtime loop, so the behaviour observed there is the user's real experience.
- The sizing answer states the decision and, when the request is split, names the releases and what each covers, so the owner never has to ask what was decided.
- After the first release of a split request is published, Forgel stops and reports the roadmap; starting the next release stays the owner's decision.
- The roadmap is kept as part of the project's own history, so the owner and the agents read one version of it.
- A compact request containing several unrelated features is the normal single-release case and is not a reason to record a roadmap.
- Status answers and the owner's change requests during running work are proven by the sibling tasks of the same release and are not duplicated here.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-13 — Initial request recorded.
- 1.1.0 — 2026-12-13 — Declared the real interactive session verification for this task and tied acceptance to it instead of an undeclared run.
- 1.2.0 — 2026-12-13 — Grouped requirements and acceptance into four cohesive work packages of at most four acceptance criteria each.
- 1.3.0 — 2026-12-13 — Gave every work package an explicit title and kept the requirements, acceptance and verification unchanged.


## Summary

Implemented the rewritten specification's new part inside the real interactive session gate that carries this task's acceptance.

What this attempt changed:
- `tests/e2e/run_release_session_e2e.py`: the session now judges a separate step for the bounded-scope requirement (FR-6 / AC-5) right after the plan step. A new pure helper `scope_facts` compares (a) the bounded scope the engine's release audit reads for the session's split release — obtained from the engine's own product record (`product.release_scope`) on the live fixture project — with the first release and the roadmap's later releases in recorded order, and (b) the plan document the engine recorded for that release, whose "Release scope" section must state exactly that scope and must not be the whole recorded request. The step runs with `steps.run`, so a scope it cannot exercise is a failure that names the missing behaviour, never a skip. The module docstring lists the new judged step.
- `tests/test_e2e.py`: `ReleaseSessionScopeTest` guards the judgement (the first release holds for both the plan and the audit; a plan stating the whole request fails; an audit scope of the whole request fails; a later release cannot stand in for the first), and `ReleaseSessionUnexercisedStepTest` guards that a step which raises is recorded as a failure naming it rather than as a skip (FR-9).

Verification:
- `python3 -m unittest tests.test_e2e` — 34 tests OK (the whole changed module, including the three fixture tests from the earlier attempt).
- `env PYTHONPATH=src python3 tests/e2e/run_release_session_e2e.py` — exit 0, every judged step PASS: the sizing statement names 3 of 3 releases while 0 releases and 0 tasks exist, the roadmap holds the two later releases in order with their functionality, the plan covers only the first release with its three tasks in plan order, the new step confirms the plan and the release audit of that release work from its own bounded scope and the roadmap, the three planned tasks are worked one after another with the session open, the release continues after the second and takes up the third, and both compact requests stay one release.
- `python3 -m compileall -q -x templates src tests` (the repository's lint gate) — exit 0.

The engine behaviour for sizing, roadmap recording, planning only the first release and running its tasks in order was already present and unit-proven in this release; the fixture project-config fix that unblocked the session in the earlier attempt is already committed, so this attempt only added the bounded-scope judgement and its unit guards.

## Files Changed

- `tests/e2e/run_release_session_e2e.py`
- `tests/test_e2e.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["grep", "-rn", "roadmap", "src/forgel", "--include=*.py", "-l"]` → exit 0
- `["wc", "-l", "src/forgel/product.py", "src/forgel/complexity.py", "src/forgel/planner.py", "src/forgel/chat.py", "src/forgel/runtime_model.py", "tests/test_product.py", "tests/test_complexity.py", "tests/test_roadmap_edits.py"]` → exit 0
- `["grep", "-rn", "roadmap", "src/forgel/product.py"]` → exit 0
- `["grep", "-rn", "roadmap", "src/forgel/planner.py", "src/forgel/chat.py", "src/forgel/agent.py", "src/forgel/release_train.py", "src/forgel/work_state.py"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261214040323_a-large-request-is-sized-roadmapped-and-.transcript.jsonl"]` → exit 0
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["ls", "tests/e2e"]` → exit 0
- `["git", "log", "--oneline", "-40", "--grep=roadmap"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["wc", "-l", "tests/e2e/run_release_session_e2e.py", "tests/e2e/scripted_responder.py"]` → exit 0
- `["grep", "-n", "roadmap\\|sizing\\|size\\|split\\|later release\\|compact", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "def \\|^SCENARIO\\|^STEPS\\|scenario", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["ls", "docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li"]` → exit 0
- `["cat", "docs/program/tasks/20261214040323_a-large-request-is-sized-roadmapped-and-.json"]` → exit 0
- `["cat", "environment.yaml"]` → exit 0
- `["env", "PYTHONPATH=src", "python", "tests/e2e/run_release_session_e2e.py"]` → exit 127
- `["python3", "--version"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-rn", "PEAK_POLICY\\|peak_policy\\|peak_hours\\|peak", "src/forgel", "--include=*.py"]` → exit 0
- `["git", "show", "--stat", "5b28100"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["grep", "-rn", "New product request:\\|sizing one new product request", "src/forgel"]` → exit 0
- `["grep", "-rn", "sizing", "src/forgel/chat.py", "src/forgel/planner.py", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "def current_sizing", "-A", "40", "src/forgel/product.py"]` → exit 0
- `["grep", "-n", "product_agent", "src/forgel/config.py", "src/forgel/daemon_config.py", "src/forgel/project_config.py"]` → exit 0
- `["grep", "-rn", "def announce\\|\"event\": \"text\"\\|event.*text", "src/forgel/live.py", "src/forgel/console.py"]` → exit 0
- `["grep", "-n", "TEXT\\|text\\|outcome\\|announce", "src/forgel/live.py"]` → exit 0
- `["grep", "-rn", "forgel.toml\\|write_project_config\\|ensure_project_config\\|model_peak_policy", "src/forgel/adopt.py", "src/forgel/project_config.py", "src/forgel/repo_init.py", "src/forgel/layout.py"]` → exit 0
- `["grep", "-n", "forgel.toml\\|peak\\|PEAK", "tests/e2e/run_release_session_e2e.py", "tests/e2e/run_session_e2e.py", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["grep", "-n", "on_text\\|stream", "src/forgel/agent.py", "src/forgel/model.py"]` → exit 0
- `["grep", "-rn", "announce", "tests/test_planner.py", "tests/test_product.py", "tests/test_chat_runtime.py"]` → exit 0
- `["grep", "-n", "class \\|def test_", "tests/test_e2e.py"]` → exit 0
- `["sed", "-n", "1,40p", "tests/test_e2e.py"]` → exit 0
- `["grep", "-n", "def detect", "-A", "40", "src/forgel/layout.py"]` → exit 0
- `["grep", "-n", "-A", "20", "def control", "src/forgel/layout.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionFixtureTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionFixtureTest", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-rn", "render_project_config\\|forgel.toml", "src/forgel"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionFixtureTest", "-v"]` → exit 0
- `["git", "diff", "--", "tests/e2e/run_release_session_e2e.py", "tests/test_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionFixtureTest", "tests.test_e2e.ReleaseSessionPlanTest", "tests.test_e2e.ReleaseSessionResultTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "-A", "6", "^lint:", "Makefile"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "tests/test_e2e.py", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["git", "diff", "--stat", "--", "tests/e2e/run_release_session_e2e.py", "tests/test_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionFixtureTest"]` → exit 0
- `["git", "diff", "--", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionFixtureTest"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-6"]` → exit 0
- `["git", "show", "--stat", "c12828e"]` → exit 0
- `["git", "show", "--stat", "e887534"]` → exit 0
- `["git", "show", "e887534", "--", "docs/program/specs/20261214040323_a-large-request-is-sized-roadmapped-and-.md"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["grep", "-rln", "roadmap", "src/forgel"]` → exit 0
- `["grep", "-rln", "audit", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-rn", "roadmap", "src/forgel/planner.py", "src/forgel/work_state.py", "src/forgel/release_train.py"]` → exit 0
- `["git", "show", "d8ed598", "--stat"]` → exit 0
- `["git", "log", "--oneline", "-3", "--", "tests/e2e/run_release_session_e2e.py", "tests/test_e2e.py"]` → exit 0
- `["grep", "-n", "peak_policy\\|ReleaseSessionFixtureTest", "tests/e2e/run_release_session_e2e.py", "tests/test_e2e.py"]` → exit 0
- `["grep", "-n", "bounded\\|roadmap\\|first release\\|later release", "src/forgel/planner.py"]` → exit 0
- `["grep", "-rn", "bounded scope\\|bounded release\\|bounded_scope", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-n", "a-large-request-is-sized\\|20261214040323_a-large", "docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/audit.md"]` → exit 1
- `["grep", "-n", "Finding\\|finding\\|requirement_gap\\|peak", "docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/audit.md"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "def \\|judge(", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "sized, roadmapped\\|sizing statement\\|real interactive session", "docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/coverage.md"]` → exit 0
- `["grep", "-rn", "audit", "tests/e2e/run_release_session_e2e.py", "tests/test_e2e.py"]` → exit 0
- `["grep", "-c", "", "docs/program/agent/20261214040323_a-large-request-is-sized-roadmapped-and-.transcript.jsonl"]` → exit 0
- `["grep", "-n", "spec_issue\\|spec issue\\|respec\\|Spec issue", "docs/program/agent/20261214040323_a-large-request-is-sized-roadmapped-and-.transcript.jsonl"]` → exit 0
- `["grep", "-n", "^def \\|^    def ", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-n", "plan.md", "src/forgel/release_train.py", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-rn", "Steps\\|run_release_session_e2e", "tests/test_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionScopeTest", "tests.test_e2e.ReleaseSessionUnexercisedStepTest", "tests.test_e2e.ReleaseSessionFixtureTest", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "-v"]` → exit 0
- `["grep", "-n", "-A", "6", "^lint:", "Makefile"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "--", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["git", "diff", "--", "tests/test_e2e.py"]` → exit 0
- `["grep", "-n", "release_session\\|release session\\|run_release", "tests/e2e/README.md", "docs/engine-behaviour.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionScopeTest", "tests.test_e2e.ReleaseSessionUnexercisedStepTest", "tests.test_e2e.ReleaseSessionFixtureTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionScopeTest", "tests.test_e2e.ReleaseSessionUnexercisedStepTest", "tests.test_e2e.ReleaseSessionFixtureTest"]` → exit 0

## Final Test Output

```
........
----------------------------------------------------------------------
Ran 8 tests in 1.158s

OK

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/metaharness && git status --porcelain && echo --- && git log --oneline -8 — inspect current working state before continuing
- bash: cd /Users/okalistratov/Documents/sites/metaharness && wc -l tests/e2e/run_release_session_e2e.py tests/test_e2e.py src/forgel/product.py src/forgel/planner.py — size the relevant files
- run: ['git', 'status', '--porcelain'] — see the working tree state
- run: ['git', 'log', '--oneline', '-6'] — see recent commits
- run: ['git', 'show', '--stat', 'c12828e'] — see what the previous attempt committed
- run: ['git', 'show', '--stat', 'e887534'] — see what the spec rewrite changed
- run: ['git', 'show', 'e887534', '--', 'docs/program/specs/20261214040323_a-large-request-is-sized-roadmapped-and-.md'] — see exactly what the rewritten spec changed
- run: ['ls', 'src/forgel'] — list engine modules
- run: ['grep', '-rln', 'roadmap', 'src/forgel'] — find roadmap usage in the engine
- run: ['grep', '-rln', 'audit', 'src/forgel', '--include=*.py'] — find the release audit implementation
- run: ['grep', '-rn', 'roadmap', 'src/forgel/planner.py', 'src/forgel/work_state.py', 'src/forgel/release_train.py'] — see how the planner and release train use the roadmap
- read_file: src/forgel/release_train.py
- run: ['git', 'show', 'd8ed598', '--stat'] — see which files the previous attempt produced
- read_file: docs/program/tasks/20261214040323_declared-end-to-end-gates-are-not-stoppe.json
- run: ['git', 'log', '--oneline', '-3', '--', 'tests/e2e/run_release_session_e2e.py', 'tests/test_e2e.py'] — see when the e2e files were last committed
- run: ['grep', '-n', 'peak_policy\\|ReleaseSessionFixtureTest', 'tests/e2e/run_release_session_e2e.py', 'tests/test_e2e.py'] — check whether the previous attempt edits are present in the tree
- run: ['grep', '-n', 'bounded\\|roadmap\\|first release\\|later release', 'src/forgel/planner.py'] — see planner bounded-scope handling
- run: ['grep', '-rn', 'bounded scope\\|bounded release\\|bounded_scope', 'src/forgel', '--include=*.py'] — find all bounded-scope handling in the engine
- read_file: docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/plan.md
- run: ['grep', '-n', 'a-large-request-is-sized\\|20261214040323_a-large', 'docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/audit.md'] — find the audit finding about this task
- run: ['grep', '-n', 'Finding\\|finding\\|requirement_gap\\|peak', 'docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/audit.md'] — locate audit findings
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — run the real interactive session gate that carries this task's acceptance
- run: ['grep', '-n', 'def \\|judge(', 'tests/e2e/run_release_session_e2e.py'] — outline the session gate script
- read_file: tests/e2e/run_release_session_e2e.py
- run: ['grep', '-n', 'sized, roadmapped\\|sizing statement\\|real interactive session', 'docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/coverage.md'] — see the audit's coverage rows for this task's behaviour
- run: ['grep', '-rn', 'audit', 'tests/e2e/run_release_session_e2e.py', 'tests/test_e2e.py'] — check whether the gate exercises the release audit
- read_file: docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/audit.md
- run: ['grep', '-c', '', 'docs/program/agent/20261214040323_a-large-request-is-sized-roadmapped-and-.transcript.jsonl'] — size the transcript
- run: ['grep', '-n', 'spec_issue\\|spec issue\\|respec\\|Spec issue', 'docs/program/agent/20261214040323_a-large-request-is-sized-roadmapped-and-.transcript.jsonl'] — find the recorded spec issue
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: docs/program/releases/20261213103725905113_size-a-large-product-request-by-volume-into-a-li/release.json
- read_file: src/forgel/planner.py
- read_file: src/forgel/planner.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: src/forgel/product.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- run: ['grep', '-n', '^def \\|^    def ', 'src/forgel/release_train.py'] — list release_train's public and private functions
- read_file: src/forgel/release_train.py
- read_file: src/forgel/product.py
- run: ['grep', '-n', 'plan.md', 'src/forgel/release_train.py', 'tests/e2e/run_release_session_e2e.py'] — find where the plan document is written and read
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- run: ['grep', '-rn', 'Steps\\|run_release_session_e2e', 'tests/test_e2e.py'] — see how tests/test_e2e.py references the gate
- read_file: tests/test_e2e.py
- read_file: tests/test_e2e.py
- read_file: tests/test_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: src/forgel/release_train.py
- read_file: tests/e2e/run_release_session_e2e.py
- edit_file: tests/e2e/run_release_session_e2e.py — the gate judges the bounded scope of the split release through the engine's own product record API
- read_file: tests/e2e/run_release_session_e2e.py
- edit_file: tests/e2e/run_release_session_e2e.py — add the pure judgement the new session step uses, so it can be unit-tested
- read_file: tests/e2e/run_release_session_e2e.py
- edit_file: tests/e2e/run_release_session_e2e.py — judge the bounded-scope requirement inside the real session
- edit_file: tests/e2e/run_release_session_e2e.py — keep the gate's description of its judged steps accurate
- read_file: tests/test_e2e.py
- edit_file: tests/test_e2e.py — unit-test the new bounded-scope judgement and the never-a-skip rule
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.ReleaseSessionScopeTest', 'tests.test_e2e.ReleaseSessionUnexercisedStepTest', 'tests.test_e2e.ReleaseSessionFixtureTest', '-v'] — run the new and guarded unit tests
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — prove the new bounded-scope step inside the real interactive session
- run: ['python3', '-m', 'unittest', 'tests.test_e2e', '-v'] — run the whole changed test module
- run: ['grep', '-n', '-A', '6', '^lint:', 'Makefile'] — see the lint command before running it
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — the repository's lint gate is a byte-compile of the tree
- run: ['git', 'diff', '--stat'] — confirm only my two files changed by this attempt
- run: ['git', 'diff', '--', 'tests/e2e/run_release_session_e2e.py'] — review the gate change
- run: ['git', 'diff', '--', 'tests/test_e2e.py'] — review the unit test change
- run: ['grep', '-n', 'release_session\\|release session\\|run_release', 'tests/e2e/README.md', 'docs/engine-behaviour.md'] — check whether docs describe the session gate's steps and would now be stale
- read_file: tests/e2e/README.md
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.ReleaseSessionScopeTest', 'tests.test_e2e.ReleaseSessionUnexercisedStepTest', 'tests.test_e2e.ReleaseSessionFixtureTest'] — final run of the tests this change adds and guards
