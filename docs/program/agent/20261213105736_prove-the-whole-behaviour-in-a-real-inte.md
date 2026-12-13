# Agent Run: Prove the whole behaviour in a real interactive session

- Task: `20261213105736_prove-the-whole-behaviour-in-a-real-inte`
- Status: `done`
- Repository: `main`
- Steps: 397
- Finished: 2026-12-13T17:20:40+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The rewritten specification restates the same behaviour in functional terms; its removed test command and empty end-to-end scope do not change the artifact, so the real session proof stays a declared program e2e gate and the task's own test command stays the unit suite that judges its result.
- The roadmap change demonstrated in a later status answer is the move of a roadmap item's functionality from one later release to another, the roadmap operation the chat agent records; the other kinds (add, remove, change) are the same roadmap surface and are not separately replayed.
- The status answer's roadmap, release line and task line are judged against the project's own records read at the moment of the answer, so a stale or assumed answer fails the step.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 397
- Estimated input tokens (all calls): 59382557
- Provider input/output tokens: 81209862 / 178565
- Provider cache hit/miss tokens: 80883712 / 326150
- Estimated prompt at the end: 85125 tokens
- State: not needed

## Specification (`docs/program/specs/20261213105736_prove-the-whole-behaviour-in-a-real-inte.md`)

# Task Spec: Prove the whole behaviour in a real interactive session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove the whole behaviour in a real interactive session |
| Project | — |
| Task | `20261213105736_prove-the-whole-behaviour-in-a-real-inte` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T17:12:31+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The sizing of a large request into releases, the living roadmap, and the chat agent's real-time answers and actions are specified for the engine but have never been shown end to end in a real interactive session; without that proof the behaviour can silently disappear again, as earlier runtime behaviour has.

**Outcome:** One real interactive session against the real engine demonstrates the sizing statement on a large request, the roadmap of later releases it records with only the first release planned, truthful answers about the running release and task, every requested action either performed or handed to the owning agent, and a message taken at the next iteration without cutting the running iteration short; the same verification fails when any of that stops holding.

## Product Intent

The owner wants Forgel to stop treating every request as one release: a request that genuinely needs several large iterations is cut into a sequence of releases held on a living roadmap, only the first release is planned now, and the chat agent becomes an operative channel that answers truthfully about the running work and identifies and performs or routes whatever change the owner asks for (D-053 … D-065).

## User Experience

The owner writes a large request as usual. Before any plan exists, Forgel states the sizing it took: either the request is one release and planning starts, or it is several releases, the first of which is planned and the rest appear as named later releases with the functionality each covers. While the release runs, the owner may speak at any moment: the message is kept whole and the running iteration is never interrupted — it completes on its own, and the message is taken at the next iteration of the main loop. The owner asks where the work stands and gets an answer about the roadmap, the current release and its stage, the current task and its stage, and how control passes between agents, an answer that matches the work in progress at the moment it is given. The owner asks to drop a task, change what a task must do, replan the release, stop the release or move an item on the roadmap, and each is carried out or handed to the owning agent, with the answer stating which.

## Roadmap

—

## Goals

- The whole behaviour — sizing, roadmap, truthful status answers, performed or handed-over actions, and a message taken without disturbing running work — is demonstrated once, end to end, in a real interactive session.
- The later releases of a split request stay available on a roadmap the owner edits and the chat agent reads.
- The owner can ask where the work stands at any moment and get an answer that matches the running work.
- The owner can change the work while it runs, and the change is performed or routed without disturbing the iteration in progress.
- A regression in any of this behaviour makes the session verification fail.

## Non-Goals

- Starting a later roadmap release automatically once the first one is published
- Letting an agent change the roadmap without an owner decision
- Replacing or changing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour
- Changing the release version or tag policy
- Changing how a release is audited, published or deployed
- Re-deciding the sizing rules themselves; this task proves the recorded behaviour

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Before planning, the product agent estimates the volume of work and decides whether the request goes to the planner as one release or is split into several. | D-053, owner message item 1 |
| — | The product agent has access to the full repository-reading toolset and to web search and web fetch so it can research when the volume estimate needs it. | D-054 |
| — | The split is decided by the volume of work and not by the number of independent work streams: a compact request stays one release, and one release may contain several unrelated features. | D-055 |
| — | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | D-056 |
| — | The agents that work with the owner's decisions, the planner and the auditor, must account for the bounded volume of one release instead of working from the owner's full request. | D-057 |
| — | The roadmap is living: the owner can add to it, remove from it, change items and move them from one release to another. | D-058 |
| — | The chat agent has access to the roadmap as an operative working tool. | D-059 |
| — | At any moment during a release the owner can ask for the current status and request any changes. | D-060 |
| — | An owner message is handled in the main loop on the nearest iteration, and the iteration in progress is not interrupted. | D-061 |
| — | The chat agent has access to the roadmap, the current release and its stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | D-062 |
| — | The chat agent determines the action a request needs and can call it directly or hand control to another agent. | D-063 |
| — | The owner may ask, while work runs, for actions related or unrelated to the current release: add or remove functionality, cancel or change a specific task, correct their own requirements, stop the work on a release, and change the plans for later releases. | D-064 |
| — | The chat agent needs the ability to cancel a task, change a task's requirements, replan a release, stop the work on a release and update the roadmap. | D-065 |
| — | Verification must be a full end-to-end run covering the main usage scenarios, and verification on stand-ins or simulated input does not count; the real behaviour must be exercised. | D-019, D-020, D-051 |
| — | End-to-end verification is the real user experience on the full product stack; an interactive console product is verified as a real interactive session, and a skipped or simulated check is never a pass. | D-112 |

## Functional Requirements

- **FR-1**: Before any plan exists, a large product request produces a stated sizing decision that says whether the request is one release or several.
- **FR-2**: When the sizing decision is several releases, the roadmap of later releases is visible, each later release is named with the functionality it covers, and only the first release proceeds to planning.
- **FR-3**: A request of compact volume, including one that combines several unrelated features, produces one release with no later release on the roadmap.
- **FR-4**: While a release runs, a question about the current status is answered with the roadmap, the current release and its stage, the current task and its stage, and the order in which control passes between agents.
- **FR-5**: A status answer describes the work in progress at the moment the answer is given, never an earlier or assumed state.
- **FR-6**: A question about how work moves between stages and agents is answered consistently with the process the project actually runs.
- **FR-7**: A request to cancel a task, to change a task's requirements, to replan the release, to stop the release or to change the roadmap is either performed or handed to the agent that owns it, and the answer states which.
- **FR-8**: A roadmap change — functionality added, removed, changed, or moved from one later release to another — is visible on the roadmap in a later status answer.
- **FR-9**: A message spoken while an iteration runs is kept whole, the iteration in progress completes on its own, and the message is acted on at the next iteration of the main loop.
- **FR-10**: All of the behaviour above is demonstrated in one real interactive session against the real engine, with the owner's input coming from the product's own interface.
- **FR-11**: The verification of that session fails when the sizing statement, the roadmap, the truthfulness of a status answer, a performed or handed-over action, or the untouched running iteration stops holding.

## User Stories

- As the owner, I want one real session to show the sizing of my large request so that I can see the split happening instead of taking it on trust.
- As the owner, I want the later releases of my request kept on a roadmap shown in the session so that I can see and reorder what comes next.
- As the owner, I want to ask where the work stands at any moment and get an answer that matches the running work so that I never have to guess the stage of the release or the task.
- As the owner, I want to change, stop or drop work from the session so that a mistake is corrected while the release runs.
- As the owner, I want my message to be taken at the next iteration without breaking the step in progress so that the running step is never wasted.
- As the owner, I want this verification to fail when the behaviour regresses so that it cannot silently dissolve as it has before.

## Acceptance Criteria

- **AC-1**: In the real session, a request whose volume needs several large iterations yields, before a plan exists, a sizing statement of several releases; every later release names the functionality it covers and only the first release reaches planning.
- **AC-2**: In the real session, a compact request — including one combining several unrelated features — becomes one release, and no later release appears on the roadmap.
- **AC-3**: While a release runs, a status question is answered with the roadmap, the current release and its stage, the current task and its stage, and the passing of control between agents, matching the work in progress at that moment.
- **AC-4**: A question about how work moves between stages is answered consistently with the process the project actually runs.
- **AC-5**: A request to cancel a task is performed or handed to the owning agent, the answer says which, and no further work happens on that task.
- **AC-6**: A request to change a task's requirements, to replan the release or to stop the release is performed or handed over, the answer says which, and the running work afterwards reflects it.
- **AC-7**: A roadmap change requested in the session — functionality added, removed, changed or moved between later releases — appears on the roadmap in a later status answer of the same session.
- **AC-8**: A message spoken while an iteration runs is kept whole, that iteration completes on its own, and the message is acted on at the next iteration.
- **AC-9**: The session is a real interactive session against the real engine, and the owner's behaviour comes from the product's own interface rather than from a stand-in.
- **AC-10**: When any of the demonstrated behaviour stops holding, the session verification fails instead of passing.

## Work Packages

### 1. Sizing a request into one release or a roadmap of releases
- Before any plan exists, a large product request produces a stated sizing decision that says whether the request is one release or several.
- When the sizing decision is several releases, the roadmap of later releases is visible, each later release is named with the functionality it covers, and only the first release proceeds to planning.
- A request of compact volume, including one that combines several unrelated features, produces one release with no later release on the roadmap.
- In the real session, a request whose volume needs several large iterations yields, before a plan exists, a sizing statement of several releases; every later release names the functionality it covers and only the first release reaches planning.
- In the real session, a compact request — including one combining several unrelated features — becomes one release, and no later release appears on the roadmap.

### 2. Truthful answers about the running work and the flow of control
- While a release runs, a question about the current status is answered with the roadmap, the current release and its stage, the current task and its stage, and the order in which control passes between agents.
- A status answer describes the work in progress at the moment the answer is given, never an earlier or assumed state.
- A question about how work moves between stages and agents is answered consistently with the process the project actually runs.
- While a release runs, a status question is answered with the roadmap, the current release and its stage, the current task and its stage, and the passing of control between agents, matching the work in progress at that moment.
- A question about how work moves between stages is answered consistently with the process the project actually runs.

### 3. Actions asked for while the work runs
- A request to cancel a task, to change a task's requirements, to replan the release, to stop the release or to change the roadmap is either performed or handed to the agent that owns it, and the answer states which.
- A roadmap change — functionality added, removed, changed, or moved from one later release to another — is visible on the roadmap in a later status answer.
- A request to cancel a task is performed or handed to the owning agent, the answer says which, and no further work happens on that task.
- A request to change a task's requirements, to replan the release or to stop the release is performed or handed over, the answer says which, and the running work afterwards reflects it.
- A roadmap change requested in the session — functionality added, removed, changed or moved between later releases — appears on the roadmap in a later status answer of the same session.

### 4. A message taken without disturbing the running iteration
- A message spoken while an iteration runs is kept whole, the iteration in progress completes on its own, and the message is acted on at the next iteration of the main loop.
- A message spoken while an iteration runs is kept whole, that iteration completes on its own, and the message is acted on at the next iteration.

### 5. The real interactive session and its failure on regression
- All of the behaviour above is demonstrated in one real interactive session against the real engine, with the owner's input coming from the product's own interface.
- The verification of that session fails when the sizing statement, the roadmap, the truthfulness of a status answer, a performed or handed-over action, or the untouched running iteration stops holding.
- The session is a real interactive session against the real engine, and the owner's behaviour comes from the product's own interface rather than from a stand-in.
- When any of the demonstrated behaviour stops holding, the session verification fails instead of passing.

## End-to-end Scope

—

## Scope Boundaries

- One real interactive session that exercises sizing, roadmap, status answers, requested actions and a message spoken during running work
- The sizing decision stated before any plan, and the roadmap of later releases recorded with only the first release planned
- Status answers about the running release, the running task and the flow of control between agents
- Actions requested from the session: cancel a task, change a task's requirements, replan the release, stop the release, change the roadmap
- A message that arrives while an iteration runs and is taken at the next iteration without interrupting the current one
- Verification of that session that fails when any of these behaviours regresses
- Starting a later roadmap release automatically once the first one is published
- Letting an agent change the roadmap without an owner decision
- Replacing or changing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour
- Changing the release version or tag policy
- Changing how a release is audited, published or deployed
- Re-deciding the sizing rules themselves; this task proves the recorded behaviour

## Risks

- The proof degrades into a replayed transcript or a stand-in interface and then no longer demonstrates the real interactive behaviour.
- Status answers built from stale state pass a weak verification and still tell the owner something untrue about the running work.
- Handling an owner message at the next iteration can be reported as an interruption, which contradicts D-061 and hides whether the running iteration was preserved.
- One session run that exercises several behaviours at once can mask which behaviour failed, so a failure has to be readable as a named behaviour.
- Sizing calibrated too aggressively inside the demonstrated scenario turns every request into a roadmap; calibrated too generously it never demonstrates a split at all.
- The real interactive session depends on a terminal capability being available; without it the proof cannot run and the task is blocked rather than passed.

## Open Questions

- None.

## Assumptions

- After the first release of a split request is published, the product stops and reports the roadmap; starting the next release remains the owner's decision.
- The roadmap is kept as part of the project's own history so that the owner and the chat agent read the same version.
- The sizing answer states the decision and, when the request is split, names the releases and what each covers.
- A roadmap change and a release replan are separate actions: moving an item into the current release is a replan, moving it between later releases is a roadmap change, and a request that does both performs both in that order.
- Answers about the flow of control come from the project's current process description rather than from the chat agent's memory.
- The interactive session used for this proof is the engine's own interactive session surface, which is where sizing, the roadmap, status answers and actions live.
- A message taken at the next iteration means: kept in full while the current iteration finishes on its own, then read by the main loop before it begins the following iteration.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of the real interactive session proof for sizing, roadmap, live status and in-flight actions.
- 1.1.0 — split the requirements and acceptance criteria into cohesive work packages of at most four acceptance criteria each.
- 1.2.0 — aligned the user experience description with the recorded rule that an owner message is taken at the next iteration while the running iteration completes untouched; removed the contradictory claim that nothing waits for the running iteration to end.
- 1.3.0 — gave every work package a title, and removed the carried test command so the document states behaviour only.


## Summary

Completed the rewritten specification against the existing release-session proof and closed the one requirement the earlier proof did not cover.

The specification now requires a roadmap change to appear on the roadmap of a *later status answer* of the same session (FR-8, AC-7). The proof verified the changed roadmap only in the project record, so the session gained a step: after the owner moves a roadmap item to a later release, a second status question is asked in the same session and the answer itself is judged - it must hold the whole roadmap of the record in the record's order, show the moved functionality under its new release, no longer show it under the release it came from, name the current release and the task state of that moment. The message spoken while an iteration runs is now judged as the owner's whole message: the waiting record and the taken record must both carry its exact text, not merely one waiting record.

I also corrected the status step's evidence line, which reported the release's stage as the task's stage while the step itself demanded the task's developer stage.

Verification of this attempt:
- The new gate run against the real engine was green, with the new roadmap step and the whole-message check passing ("a later status answer of the same session lists the whole roadmap with 'a review page for every plugin' under Add the sync service and out of Add the plugin marketplace"; the message was "1 kept whole: True" and taken up "whole: True").
- A temporary red check made the session answer a later status question from the state it had seen earlier; the run went red and named exactly the missing behaviour ("a roadmap change requested in the session appears on the roadmap of a later status answer; not holding: the answer holds the roadmap of the record, in the order the record holds it, the answer names the task state of that moment"). The temporary change was reverted to the exact previous file content.
- `python3 -m compileall -q -x templates src tests` passes.
- `env PYTHONPATH=src python3 -m unittest tests.test_e2e` passes (21 tests).

The gate, the declaration in the environment contract and the result-judging unit tests come from the earlier attempt of this task; this attempt kept them and extended the session's judged steps and their description.

## Files Changed

- `tests/e2e/README.md`
- `tests/e2e/run_release_session_e2e.py`

## Commands

- `["ls", "-la", "tests/e2e"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["head", "-120", "tests/e2e/README.md"]` → exit 0
- `["git", "log", "--oneline", "-30"]` → exit 0
- `["git", "log", "--oneline", "-60", "--name-only", "--pretty=format:%h %s"]` → exit 0
- `["sed", "-n", "1,140p", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["wc", "-l", "src/forgel/live.py", "src/forgel/chat.py", "src/forgel/agent.py", "src/forgel/work_state.py", "src/forgel/control_flow.py", "src/forgel/product.py", "src/forgel/pending.py", "src/forgel/runtime_ops.py"]` → exit 0
- `["wc", "-l", "tests/e2e/run_session_e2e.py", "tests/e2e/run_self_hosting_e2e.py", "tests/e2e/run_control_e2e.py", "src/forgel/chat.py", "docs/engine-behaviour.md"]` → exit 0
- `["sed", "-n", "140,420p", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["sed", "-n", "420,760p", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["sed", "-n", "760,1100p", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["sed", "-n", "1100,1318p", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-n", "^#", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-rn", "sizing\\|roadmap\\|Roadmap", "src/forgel/chat.py", "src/forgel/live.py", "src/forgel/product.py", "src/forgel/work_state.py", "src/forgel/control_flow.py", "src/forgel/runtime_ops.py", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "^def \\|^class \\|^    def ", "src/forgel/chat.py"]` → exit 0
- `["sed", "-n", "2239,2410p", "src/forgel/chat.py"]` → exit 0
- `["sed", "-n", "1910,2239p", "src/forgel/chat.py"]` → exit 0
- `["sed", "-n", "1517,1671p", "src/forgel/chat.py"]` → exit 0
- `["grep", "-n", "announce\\|estimate\\|sizing", "src/forgel/planner.py"]` → exit 0
- `["sed", "-n", "740,940p", "src/forgel/planner.py"]` → exit 0
- `["grep", "-n", "\"event\"\\|def \\|announce", "src/forgel/live.py"]` → exit 0
- `["sed", "-n", "449,560p", "src/forgel/live.py"]` → exit 0
- `["sed", "-n", "680,760p", "src/forgel/live.py"]` → exit 0
- `["sed", "-n", "1108,1221p", "src/forgel/chat.py"]` → exit 0
- `["grep", "-rn", "work_state", "src/forgel/agent.py"]` → exit 0
- `["sed", "-n", "860,960p", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "OPERATIONS\\|^def \\|_OPS\\|\"operation\"", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-n", "def test_\\|action\\|runtime\"", "tests/test_chat_runtime.py"]` → exit 0
- `["sed", "-n", "287,420p", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-rn", "status=\"running\"", "src/forgel"]` → exit 0
- `["sed", "-n", "1400,1460p", "src/forgel/daemon.py"]` → exit 0
- `["sed", "-n", "1200,1260p", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-n", "add_parser\\|def _cmd\\|^def ", "src/forgel/cli.py"]` → exit 0
- `["sed", "-n", "251,270p", "src/forgel/cli.py"]` → exit 0
- `["sed", "-n", "754,790p", "src/forgel/cli.py"]` → exit 0
- `["sed", "-n", "2293,2312p", "src/forgel/cli.py"]` → exit 0
- `["grep", "-n", "def handle\\|def narrate\\|def classify\\|def _ask\\|def complete\\|kind\": \\|def reply", "src/forgel/agent.py"]` → exit 0
- `["sed", "-n", "2128,2280p", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "_SYSTEM = \\|SYSTEM_PROMPT = \\|SIZING_SYSTEM = \""]` → exit 1
- `["grep", "-n", "SYSTEM", "src/forgel/agent.py", "src/forgel/product.py", "src/forgel/planner.py"]` → exit 0
- `["sed", "-n", "1380,1420p", "src/forgel/product.py"]` → exit 0
- `["grep", "-n", "system_prompt", "src/forgel/planner.py"]` → exit 0
- `["sed", "-n", "208,230p", "src/forgel/planner.py"]` → exit 0
- `["sed", "-n", "1760,1840p", "src/forgel/agent.py"]` → exit 0
- `["sed", "-n", "1900,1990p", "src/forgel/agent.py"]` → exit 0
- `["sed", "-n", "1830,1902p", "src/forgel/agent.py"]` → exit 0
- `["sed", "-n", "40,130p", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-n", "if name ==", "src/forgel/runtime_ops.py"]` → exit 0
- `["sed", "-n", "575,720p", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-n", "\"request\"\\|request=", "src/forgel/release_train.py"]` → exit 0
- `["sed", "-n", "830,880p", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-n", "def create_release", "src/forgel/release_train.py"]` → exit 1
- `["grep", "-n", "^def ", "src/forgel/release_train.py"]` → exit 0
- `["sed", "-n", "806,830p", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-n", "plan_release(", "src/forgel/planner.py"]` → exit 0
- `["sed", "-n", "1700,1780p", "src/forgel/planner.py"]` → exit 0
- `["grep", "-n", "product", "src/forgel/adopt.py"]` → exit 0
- `["grep", "-n", "def seed", "src/forgel/product.py"]` → exit 0
- `["grep", "-n", "\"\"\"You are", "src/forgel/specs.py", "src/forgel/spec_writer.py"]` → exit 2
- `["grep", "-n", "sufficient", "src/forgel/specs.py"]` → exit 0
- `["grep", "-n", "WAL\\|timeout\\|busy", "src/forgel/ledger.py"]` → exit 0
- `["sed", "-n", "652,720p", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-n", "PRODUCT_FILE = \\|PRODUCT_DOC = \\|DECISIONS_FILE = ", "src/forgel/product.py"]` → exit 0
- `["grep", "-n", "^def ", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-n", "specs"]` → exit 1
- `["grep", "-n", "write_task_spec\\|review_plan\\|RELEASE_REVIEW", "src/forgel/planner.py", "src/forgel/specs.py"]` → exit 0
- `["grep", "-n", "def _take\\|def _append\\|def _norm", "src/forgel/product.py"]` → exit 0
- `["grep", "-n", "def _classify", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "You are Forgel", "src/forgel/coding_agent.py"]` → exit 0
- `["sed", "-n", "516,535p", "src/forgel/release_train.py"]` → exit 0
- `["sed", "-n", "666,700p", "src/forgel/release_train.py"]` → exit 0
- `["sed", "-n", "44,60p", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-n", "PROCESS", "src/forgel/runtime_model.py"]` → exit 0
- `["grep", "-n", "requested_changes\\|Requested changes", "src/forgel/specs.py"]` → exit 0
- `["grep", "-n", "def run_daemon", "src/forgel/daemon.py"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["grep", "-n", "def open_session\\|def _read_stdin\\|action ==\\|ACTIONS\\|def emit", "src/forgel/live.py"]` → exit 0
- `["sed", "-n", "1277,1317p", "src/forgel/live.py"]` → exit 0
- `["grep", "-n", "live", "src/forgel/cli.py"]` → exit 0
- `["grep", "-rn", "\"live\"", "src/forgel/cli.py", "src/forgel/__main__.py"]` → exit 1
- `["ls", "src/forgel"]` → exit 0
- `["grep", "-rn", "live", "src/forgel/entry.py", "src/forgel/__main__.py"]` → exit 1
- `["grep", "-rln", "forgel live", "src"]` → exit 1
- `["grep", "-rn", "open_session", "src/forgel"]` → exit 0
- `["grep", "-rn", "live", "src/forgel/cli.py"]` → exit 0
- `["grep", "-n", "live", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "live", "src/forgel/entry.py"]` → exit 1
- `["grep", "-n", "live", "src/forgel/client.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/_probe.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/_probe.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["grep", "-n", "with self._lock", "src/forgel/live.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["grep", "-n", "drain", "src/forgel/live.py", "src/forgel/agent.py", "src/forgel/chat.py", "src/forgel/console.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/_probe.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["grep", "-n", "session.answer(", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["grep", "-rn", "pending\\.", "src/forgel/daemon.py", "src/forgel/chat.py", "src/forgel/live.py", "src/forgel/console.py"]` → exit 0
- `["grep", "-n", "pending", "src/forgel/live.py", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-rn", "def cycle_running", "src/forgel"]` → exit 0
- `["grep", "-n", "def work_in_progress", "src/forgel/project_resolution.py"]` → exit 0
- `["grep", "-n", "finalize\\|CodingAgent\\|def _run_task", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-n", "task_qa\\|task_review", "src/forgel/config.py"]` → exit 0
- `["grep", "-n", "You are", "src/forgel/task_qa.py", "src/forgel/task_review.py"]` → exit 0
- `["grep", "-n", "verdict", "src/forgel/task_review.py"]` → exit 0
- `["grep", "-n", "client.complete\\|ModelMessage", "src/forgel/task_qa.py"]` → exit 1
- `["grep", "-n", "mid_run_step\\|LONG_REQUEST\\|NEXT_REQUEST\\|LONG_ANSWER\\|NEXT_ANSWER\\|runtime.kill", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 137
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["grep", "-rn", "You are the completion step", "src/forgel"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["grep", "-n", "You maintain the recorded product request", "src/forgel/agent.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["grep", "-rn", "queued", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-rn", "def handle_outcome", "src/forgel"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["sed", "-n", "1,40p", "tests/e2e/README.md"]` → exit 0
- `["grep", "-n", "## ", "tests/e2e/README.md"]` → exit 0
- `["sed", "-n", "6,26p", "environment.yaml"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionResultTest", "tests.test_e2e.DeclaredE2ETest", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "^^lint\\|^lint\\|ruff\\|mypy\\|black", "Makefile"]` → exit 0
- `["grep", "-n", "_is(", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["sed", "-n", "1,30p", "Makefile"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e", "-v"]` → exit 0
- `["grep", "-n", "^def \\|^class \\|^    def ", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "f\"task {task\\['id'\\]} at stage {stage}", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "fourth\\|fifth\\|Six\\|Five\\|sixth", "tests/e2e/README.md"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionResultTest", "tests.test_e2e.DeclaredE2ETest", "-v"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e"]` → exit 0
- `["ls", "tests/e2e"]` → exit 0
- `["sed", "-n", "1,60p", "docs/program/specs/20261213105736_prove-the-whole-behaviour-in-a-real-inte.md"]` → exit 0
- `["sed", "-n", "1,40p", "environment.yaml"]` → exit 0
- `["wc", "-l", "tests/e2e/run_release_session_e2e.py", "tests/test_e2e.py", "tests/e2e/README.md"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "release session\\|release_session\\|sizing\\|roadmap", "tests/e2e/README.md"]` → exit 0
- `["grep", "-n", "class ReleaseSessionResultTest", "tests/test_e2e.py"]` → exit 0
- `["grep", "-n", "^def \\|^class \\|^    def \\|^###", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "class DeclaredE2ETest", "-A", "60", "tests/test_e2e.py"]` → exit 0
- `["grep", "-rln", "20261213105736", "docs/program", "--include", "*.md"]` → exit 0
- `["sed", "-n", "1,80p", "docs/program/agent/20261213105736_prove-the-whole-behaviour-in-a-real-inte.md"]` → exit 0
- `["grep", "-n", "Spec Issue\\|## \\|respec\\|Issue", "docs/program/agent/20261213105736_prove-the-whole-behaviour-in-a-real-inte.md"]` → exit 0
- `["grep", "-rn", "Release stage:\\|Control flow, in order:\\|Current stage:", "src/forgel"]` → exit 0
- `["grep", "-n", "request\\b.*=\\|uuid\\|hashlib\\|request_id", "src/forgel/live.py"]` → exit 0
- `["grep", "-rn", "work_state", "src/forgel/live.py", "src/forgel/chat.py", "src/forgel/outcome.py"]` → exit 0
- `["grep", "-n", "STATE_MARKER\\|CLASSIFY_MARKER\\|NARRATE_MARKER\\|AGENT_MARKER\\|NEW_MESSAGE\\|OBSERVATION\\|AFTER_ACTIONS", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["sed", "-n", "1,80p", "src/forgel/work_state.py"]` → exit 0
- `["grep", "-n", "^        # [0-9]*\\.", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e"]` → exit 0
- `["grep", "-n", "still_waiting\\|_stale_status\\|TEMPORARY", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e"]` → exit 0

## Final Test Output

```
.....................
----------------------------------------------------------------------
Ran 21 tests in 16.328s

OK
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed

```

## Actions

- bash: ls; ls tests/e2e; git status --porcelain 2>/dev/null | head -50 — Inspect the current tree and work state
- bash: sed -n 1,40p docs/program/specs/20261213105736_prove-the-whole-behaviour-in-a-real-inte.md — Read the rewritten specification header
- run: ['ls', 'tests/e2e'] — Check the e2e folder contents
- run: ['sed', '-n', '1,60p', 'docs/program/specs/20261213105736_prove-the-whole-behaviour-in-a-real-inte.md'] — Read the rewritten specification header
- run: ['sed', '-n', '1,40p', 'environment.yaml'] — Check declared e2e commands
- run: ['wc', '-l', 'tests/e2e/run_release_session_e2e.py', 'tests/test_e2e.py', 'tests/e2e/README.md'] — Size of the produced files
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_e2e', '-v'] — Verify the unit tests for the new e2e result judgement and gate declaration
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run the real interactive session gate to confirm it is green
- run: ['grep', '-n', 'release session\\|release_session\\|sizing\\|roadmap', 'tests/e2e/README.md'] — Locate the README section describing the new gate
- run: ['grep', '-n', 'class ReleaseSessionResultTest', 'tests/test_e2e.py'] — Locate the new unit test class
- read_file: tests/e2e/README.md
- read_file: tests/e2e/README.md
- run: ['grep', '-n', '^def \\|^class \\|^    def \\|^###', 'tests/e2e/run_release_session_e2e.py'] — Map the structure of the e2e driver
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/test_e2e.py
- run: ['grep', '-n', 'class DeclaredE2ETest', '-A', '60', 'tests/test_e2e.py'] — Check the declared gate test
- run: ['grep', '-rln', '20261213105736', 'docs/program', '--include', '*.md'] — Find the task's program records
- run: ['sed', '-n', '1,80p', 'docs/program/agent/20261213105736_prove-the-whole-behaviour-in-a-real-inte.md'] — Read the task record for the respec issue
- run: ['grep', '-n', 'Spec Issue\\|## \\|respec\\|Issue', 'docs/program/agent/20261213105736_prove-the-whole-behaviour-in-a-real-inte.md'] — Locate the respec issue section of the task record
- read_file: docs/program/agent/20261213105736_prove-the-whole-behaviour-in-a-real-inte.md
- run: ['grep', '-rn', 'Release stage:\\|Control flow, in order:\\|Current stage:', 'src/forgel'] — Find the engine code that produces the status answer
- read_file: src/forgel/work_state.py
- read_file: tests/e2e/run_release_session_e2e.py
- run: ['grep', '-n', 'request\\b.*=\\|uuid\\|hashlib\\|request_id', 'src/forgel/live.py'] — Check how live assigns request ids
- read_file: tests/e2e/run_release_session_e2e.py
- run: ['grep', '-rn', 'work_state', 'src/forgel/live.py', 'src/forgel/chat.py', 'src/forgel/outcome.py'] — See how a status question is routed to the rendered work state
- read_file: src/forgel/chat.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: src/forgel/chat.py
- read_file: tests/e2e/run_release_session_e2e.py
- run: ['grep', '-n', 'STATE_MARKER\\|CLASSIFY_MARKER\\|NARRATE_MARKER\\|AGENT_MARKER\\|NEW_MESSAGE\\|OBSERVATION\\|AFTER_ACTIONS', 'tests/e2e/run_release_session_e2e.py'] — Check the marker constants
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- edit_file: tests/e2e/run_release_session_e2e.py — Read the waiting message itself so its whole text can be judged
- edit_file: tests/e2e/run_release_session_e2e.py — Judge that the kept and the taken message are the owner's whole message
- read_file: tests/e2e/run_release_session_e2e.py
- edit_file: tests/e2e/run_release_session_e2e.py — Name the task's own stage in the evidence instead of the release stage
- edit_file: tests/e2e/run_release_session_e2e.py — Define the task stage line the status answer must carry
- read_file: tests/e2e/run_release_session_e2e.py
- edit_file: tests/e2e/run_release_session_e2e.py — Judge that the roadmap change shows up in a later status answer of the session
- read_file: src/forgel/work_state.py
- run: ['sed', '-n', '1,80p', 'src/forgel/work_state.py'] — Read the task priority list used for the current task line
- run: ['grep', '-n', '^        # [0-9]*\\.', 'tests/e2e/run_release_session_e2e.py'] — Review the step comment numbering
- edit_file: tests/e2e/run_release_session_e2e.py — Fix the duplicated step number
- edit_file: tests/e2e/run_release_session_e2e.py — Fix the step numbering after the inserted step
- edit_file: tests/e2e/run_release_session_e2e.py — Fix the step numbering after the inserted step
- edit_file: tests/e2e/run_release_session_e2e.py — Fix the step numbering after the inserted step
- edit_file: tests/e2e/run_release_session_e2e.py — Fix the step numbering after the inserted step
- edit_file: tests/e2e/run_release_session_e2e.py — Fix the step numbering after the inserted step
- edit_file: tests/e2e/run_release_session_e2e.py — Fix the step numbering after the inserted step
- edit_file: tests/e2e/run_release_session_e2e.py — Fix the step numbering after the inserted step
- edit_file: tests/e2e/run_release_session_e2e.py — Fix the last step number
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_release_session_e2e.py'] — Check the edited driver compiles
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run the real session gate with the new roadmap-status and whole-message steps
- edit_file: tests/e2e/run_release_session_e2e.py — Temporarily answer a later status question from an earlier state to prove the verification goes red
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run the gate with the stale status answer to prove the new step fails
- edit_file: tests/e2e/run_release_session_e2e.py — Revert the temporary stale-status change after the red run
- read_file: tests/e2e/run_release_session_e2e.py
- edit_file: tests/e2e/run_release_session_e2e.py — Judge the moved functionality in the answer itself, not in the record
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Confirm the restructured roadmap-status step is green on the real session
- read_file: tests/e2e/README.md
- edit_file: tests/e2e/README.md — Document the new judged step and the whole-message check
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Lint by compiling the tree
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_e2e'] — Run the task's unit tests
- run: ['grep', '-n', 'still_waiting\\|_stale_status\\|TEMPORARY', 'tests/e2e/run_release_session_e2e.py'] — Confirm no leftover of the old variable or the temporary change
- read_file: tests/e2e/run_release_session_e2e.py
