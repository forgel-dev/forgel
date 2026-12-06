# Agent Run: Release audit: The engine's task-store, watchdog, release-train, task-review, controller and mo

- Task: `20261206133321_release-audit-the-engine-s-task-store-wa`
- Status: `done`
- Repository: `main`
- Steps: 288
- Finished: 2026-12-06T19:59:22+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The audit finding about unattributed engine changes is remedied by making that engine work part of this reviewed task: its behaviour is stated with acceptance, exercised by the project's own verification, and the differences found were closed in favour of the statement.
- An unusable answer from the local driver is asked again a bounded number of times (three attempts) before the engine gives up, matching the completed-call path of the paid endpoint.
- The console activity line is drawn only when a terminal is attached; with a captured stream nothing is drawn and the dialog lines are unchanged.
- The release's separate client work, installation/version compatibility and the process description given to agents stay outside this task.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 288
- Estimated input tokens (all calls): 33947415
- Provider input/output tokens: 46111677 / 152285
- Provider cache hit/miss tokens: 45793792 / 317885
- Estimated prompt at the end: 189802 tokens
- State: not needed

## Specification (`docs/program/specs/20261206133321_release-audit-the-engine-s-task-store-wa.md`)

# Task Spec: Release audit: The engine's task-store, watchdog, release-train, task-review, controller and mo

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The engine's task-store, watchdog, release-train, task-review, controller and mo |
| Project | — |
| Task | `20261206133321_release-audit-the-engine-s-task-store-wa` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-06T16:23:55+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release's engine change set carries observable behaviour in task state and requeueing, unattended operation, release advance, completion and control handoff, and model communication that no attributed, reviewed task produced: the reviewed engine work of this release is limited to the verification additions of two tasks. Without one agreed statement of that behaviour and proof that the project exercises it, engine behaviour reaches publication on the strength of incidental observation, nobody has agreed what it should do, and the release audit cannot attribute it to a requirement.

**Outcome:** The engine behaviour of this change set is stated once as observable behaviour with its acceptance, every stated behaviour is exercised by the project's own verification so that a regression turns it red, every difference found between the delivered engine and the statement is closed in favour of the statement, nothing is removed or weakened, and the release audit can attribute the engine work to an agreed statement and a reviewed task instead of to verification additions alone.

## Product Intent

Forgel develops itself through its own process: a behaviour change is stated, delivered, independently reviewed and accepted before it ships. Engine behaviour that reaches a release without that coverage is a defect of the change set, not a detail of the implementation.

## User Experience

The owner and the release audit read one statement of how the engine behaves in a run, while it works unattended, while a release advances, during independent review and control handoff, and while it talks to the model, each part with the acceptance by which its delivery is judged, together with the project's own verification that exercises it. A released behaviour can be traced to an agreed statement, and a regression turns the project's verification red instead of passing unnoticed.

## Roadmap

—

## Goals

- State once, with acceptance, the engine behaviour this change set delivers in a run, in unattended operation, in release advance, in completion and control handoff, and in model communication.
- Make the project's own verification exercise each stated behaviour so that a regression turns it red.
- Close every difference between the delivered engine and the stated behaviour in favour of the stated behaviour.
- Keep every existing verification intact.
- Give the release audit an attributable, reviewed engine change covering these behaviours instead of verification additions alone.

## Non-Goals

- The separate client's own screen, keyboard handling, marked-up rendering, installer and release.
- The release's installation and version-compatibility work.
- The separate change to the process description the engine gives its agents.
- Introducing a new process step, gate, approval, stage or stage owner.
- Changing how tasks, releases or model calls are recorded, ordered or counted beyond closing a difference with the stated behaviour.
- Redesigning what a person sees in an interactive session.
- Removing, skipping or weakening any existing verification.
- Replacing the verification additions already reviewed in this release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Tests that read documentation text are forbidden by the project's process rules; correctness of documentation is judged by reading it. | docs/program/decisions.md D-023 |
| — | A specification states behaviour, never an implementation file list; the developer and the reviewer judge the change as a whole. | FORGEL.md and AGENTS.md project rules, D-104 |
| — | Documentation is text and is verified by review; no test, guard or automated check may read a documentation file. | FORGEL.md and AGENTS.md project rules, D-106 |

## Functional Requirements

- **FR-1**: R1: the record of a task names exactly one current state at a time — waiting, running, paused, in review, held back, accepted, failed or cancelled — where accepted, failed and cancelled are the only final states and a pause is a non-final hold, and the states a task passed through stay readable afterwards.
- **FR-2**: R2: interrupting a running task stops it, takes it out of the project's working task list, marks its own requirements as interrupted at the top, makes those requirements refused on every later work path, and keeps the work it already produced for the audit of the change set.
- **FR-3**: R3: a task can be retried or restarted from its own requirements in any state, running, in review and finished included; a retry continues from where the run stopped, a restart rewrites the requirements and starts over, and the resulting state is visible.
- **FR-4**: R4: a project works on one task at a time and its other tasks wait in the same queue; a finished or interrupted task never delays the next waiting task of its project.
- **FR-5**: R5: with nobody present the engine advances a project's queue one step at a time until it is empty and then waits, and a project with nothing left to do is not picked up again until new work arrives for it.
- **FR-6**: R6: a failed task is retried on its own schedule in which every later attempt waits longer than the one before, and the time of the next attempt is readable from the record of that task.
- **FR-7**: R7: a paused task is never started by the queue and never lets its project advance past it; only an explicit retry, rework or restart lifts the pause, and a release that still holds a paused task is handed to the agent that controls the run and stays unaudited until the task is resumed or the release is stopped.
- **FR-8**: R8: work the engine cannot place is never dropped silently but held back awaiting a decision, and the project's state says so together with the reason.
- **FR-9**: R9: a release advances only after every task in it is accepted and its change set has been audited; publication is refused for a change set whose audit verdict is missing, unfinished or made for another change set.
- **FR-10**: R10: an already published version is refused for a later change before that version's record and change history are touched, and the published version and the reported release outcome are checked against each other.
- **FR-11**: R11: an audit finding that is critical or major sends the change set back to work through the channel that owns it, while a failed audit with no blocking finding publishes with its findings kept in the audit report.
- **FR-12**: R12: completion requires, in order, the task's own checks passing, an independent review finding the change acceptable, and then acceptance; automatic acceptance completes a task with nobody present, a task parked for a person stays in review until that decision is recorded, and a failing check or a failing review never completes the task.
- **FR-13**: R13: a run that cannot obtain a usable model answer after asking again ends as an infrastructure interruption handed to the agent that controls the run, is never blamed on the change under work, leaves the recorded state saying where the run stopped so that recovery is decided from it, and the control decision and its resulting state are visible.
- **FR-14**: R14: one answer is requested per request and the engine works from that answer as text without requiring the model to call tools, while the deployment chooses where the model is reached and with which credentials.
- **FR-15**: R15: an unavailable or unusable answer is asked for again before the engine gives up, and an answer that cannot be read ends the request with its cause and the next step instead of continuing without an outcome, leaving an open session able to answer the next message.
- **FR-16**: R16: the cost of a run is recorded with that run: the number of model calls and the number of tokens reported for the answers it used, including the share served from a cache.
- **FR-17**: R17: every behaviour stated here except the statement of these behaviours itself is exercised by the project's own verification, so that a regression in any of them turns that verification red instead of passing unnoticed, and the verification passes with that coverage in place.
- **FR-18**: R18: no existing verification is removed, skipped or weakened by this work.
- **FR-19**: R19: the agreed behaviour of these areas is described, with its acceptance, in the project's behaviour documentation as behaviour and outcome rather than implementation.

## User Stories

- As the owner, I want every engine behaviour a release ships to be stated with its acceptance and exercised by the project's own verification, so that I can trust a released engine instead of discovering its behaviour by using it.
- As the release audit, I want the engine behaviour of this change set attributed to an agreed statement and a reviewed task, so that I can audit it against requirements instead of against verification additions.

## Acceptance Criteria

- **AC-1**: AC1: a task's record carries one current state at a time, accepted, failed and cancelled are its only final states, a pause is a non-final hold, and the states it passed through stay readable; judged by the repository test gate.
- **AC-2**: AC2: interrupting a running task leaves it stopped, out of the working task list, its own requirements marked and refused on every later work path, with the work it already produced still available for the audit of the change set; judged by the repository test gate.
- **AC-3**: AC3: retry and restart from a task's own requirements succeed in every state, running, in review and finished included, with a visible resulting state, and a finished or interrupted task does not delay the next waiting task of its project; judged by the repository test gate.
- **AC-4**: AC4: a project's queue is worked one task at a time and a finished or interrupted task leaves the next waiting task free to proceed immediately; judged by the repository test gate.
- **AC-5**: AC5: left alone, the engine works a project's queue to empty and then stops picking that project up until new work arrives for it; judged by the repository test gate.
- **AC-6**: AC6: a failed task's later attempts are spaced by strictly increasing waits and the time of the next attempt is readable from its record; judged by the repository test gate.
- **AC-7**: AC7: a paused task is never started and keeps its release unaudited until it is resumed or the release is stopped, and work the engine cannot place is held back with a stated reason in the project's state; judged by the repository test gate.
- **AC-8**: AC8: publication is refused for a change set whose audit verdict is missing, unfinished or made for another change set; judged by the repository test gate.
- **AC-9**: AC9: an already published version is refused for a later change without its record or change history being touched, and the published version agrees with the reported release outcome; judged by the repository test gate.
- **AC-10**: AC10: a critical or major finding sends the change set back to work, and a failed audit with no blocking finding publishes with its findings kept in the audit report; judged by the repository test gate.
- **AC-11**: AC11: completion follows the task's own checks, then an independent acceptable review, then acceptance; automatic acceptance completes a task with nobody present, a task parked for a person stays in review until the decision is recorded, and a failing check or review never completes the task; judged by the repository test gate.
- **AC-12**: AC12: a run without a usable model answer after asking again ends as an infrastructure interruption handed to the agent that controls the run, is not blamed on the change, leaves the record saying where the run stopped, and the control decision and its resulting state are visible; judged by the repository test gate.
- **AC-13**: AC13: one answer is requested per request and worked from as text without requiring tool calls, and an unavailable or unusable answer is asked for again before the engine gives up; judged by the repository test gate.
- **AC-14**: AC14: an answer that cannot be read ends the request with its cause and the next step, and the open session stays open and answers the next message; judged by the repository test gate.
- **AC-15**: AC15: the cost recorded with a run carries the number of model calls and the number of tokens reported for the answers it used, including the share served from a cache; judged by the repository test gate.
- **AC-16**: AC16: every behaviour stated here except the statement of these behaviours itself is exercised by the project's own verification and that verification passes, so a regression in any stated behaviour turns it red; judged by the repository test gate.
- **AC-17**: AC17: no existing verification was removed, skipped or weakened by this work, and no verification reads a documentation file; judged by review.
- **AC-18**: AC18: the stated behaviours of these areas, each with its acceptance, are described as behaviour and outcome in the project's behaviour documentation; judged by review.

## Work Packages

### 1. Task state, interruption and requeueing
- R1: the record of a task names exactly one current state at a time — waiting, running, paused, in review, held back, accepted, failed or cancelled — where accepted, failed and cancelled are the only final states and a pause is a non-final hold, and the states a task passed through stay readable afterwards.
- R2: interrupting a running task stops it, takes it out of the project's working task list, marks its own requirements as interrupted at the top, makes those requirements refused on every later work path, and keeps the work it already produced for the audit of the change set.
- R3: a task can be retried or restarted from its own requirements in any state, running, in review and finished included; a retry continues from where the run stopped, a restart rewrites the requirements and starts over, and the resulting state is visible.
- R4: a project works on one task at a time and its other tasks wait in the same queue; a finished or interrupted task never delays the next waiting task of its project.
- AC1: a task's record carries one current state at a time, accepted, failed and cancelled are its only final states, a pause is a non-final hold, and the states it passed through stay readable; judged by the repository test gate.
- AC2: interrupting a running task leaves it stopped, out of the working task list, its own requirements marked and refused on every later work path, with the work it already produced still available for the audit of the change set; judged by the repository test gate.
- AC3: retry and restart from a task's own requirements succeed in every state, running, in review and finished included, with a visible resulting state, and a finished or interrupted task does not delay the next waiting task of its project; judged by the repository test gate.
- AC4: a project's queue is worked one task at a time and a finished or interrupted task leaves the next waiting task free to proceed immediately; judged by the repository test gate.

### 2. Unattended operation of a project's queue
- R5: with nobody present the engine advances a project's queue one step at a time until it is empty and then waits, and a project with nothing left to do is not picked up again until new work arrives for it.
- R6: a failed task is retried on its own schedule in which every later attempt waits longer than the one before, and the time of the next attempt is readable from the record of that task.
- R7: a paused task is never started by the queue and never lets its project advance past it; only an explicit retry, rework or restart lifts the pause, and a release that still holds a paused task is handed to the agent that controls the run and stays unaudited until the task is resumed or the release is stopped.
- R8: work the engine cannot place is never dropped silently but held back awaiting a decision, and the project's state says so together with the reason.
- AC5: left alone, the engine works a project's queue to empty and then stops picking that project up until new work arrives for it; judged by the repository test gate.
- AC6: a failed task's later attempts are spaced by strictly increasing waits and the time of the next attempt is readable from its record; judged by the repository test gate.
- AC7: a paused task is never started and keeps its release unaudited until it is resumed or the release is stopped, and work the engine cannot place is held back with a stated reason in the project's state; judged by the repository test gate.

### 3. How a release advances
- R9: a release advances only after every task in it is accepted and its change set has been audited; publication is refused for a change set whose audit verdict is missing, unfinished or made for another change set.
- R10: an already published version is refused for a later change before that version's record and change history are touched, and the published version and the reported release outcome are checked against each other.
- R11: an audit finding that is critical or major sends the change set back to work through the channel that owns it, while a failed audit with no blocking finding publishes with its findings kept in the audit report.
- AC8: publication is refused for a change set whose audit verdict is missing, unfinished or made for another change set; judged by the repository test gate.
- AC9: an already published version is refused for a later change without its record or change history being touched, and the published version agrees with the reported release outcome; judged by the repository test gate.
- AC10: a critical or major finding sends the change set back to work, and a failed audit with no blocking finding publishes with its findings kept in the audit report; judged by the repository test gate.

### 4. Completion order, acceptance and control handoff
- R12: completion requires, in order, the task's own checks passing, an independent review finding the change acceptable, and then acceptance; automatic acceptance completes a task with nobody present, a task parked for a person stays in review until that decision is recorded, and a failing check or a failing review never completes the task.
- R13: a run that cannot obtain a usable model answer after asking again ends as an infrastructure interruption handed to the agent that controls the run, is never blamed on the change under work, leaves the recorded state saying where the run stopped so that recovery is decided from it, and the control decision and its resulting state are visible.
- AC11: completion follows the task's own checks, then an independent acceptable review, then acceptance; automatic acceptance completes a task with nobody present, a task parked for a person stays in review until the decision is recorded, and a failing check or review never completes the task; judged by the repository test gate.
- AC12: a run without a usable model answer after asking again ends as an infrastructure interruption handed to the agent that controls the run, is not blamed on the change, leaves the record saying where the run stopped, and the control decision and its resulting state are visible; judged by the repository test gate.

### 5. How the engine talks to the model
- R14: one answer is requested per request and the engine works from that answer as text without requiring the model to call tools, while the deployment chooses where the model is reached and with which credentials.
- R15: an unavailable or unusable answer is asked for again before the engine gives up, and an answer that cannot be read ends the request with its cause and the next step instead of continuing without an outcome, leaving an open session able to answer the next message.
- R16: the cost of a run is recorded with that run: the number of model calls and the number of tokens reported for the answers it used, including the share served from a cache.
- AC13: one answer is requested per request and worked from as text without requiring tool calls, and an unavailable or unusable answer is asked for again before the engine gives up; judged by the repository test gate.
- AC14: an answer that cannot be read ends the request with its cause and the next step, and the open session stays open and answers the next message; judged by the repository test gate.
- AC15: the cost recorded with a run carries the number of model calls and the number of tokens reported for the answers it used, including the share served from a cache; judged by the repository test gate.

### 6. Attribution, coverage and the agreed statement
- R17: every behaviour stated here except the statement of these behaviours itself is exercised by the project's own verification, so that a regression in any of them turns that verification red instead of passing unnoticed, and the verification passes with that coverage in place.
- R18: no existing verification is removed, skipped or weakened by this work.
- R19: the agreed behaviour of these areas is described, with its acceptance, in the project's behaviour documentation as behaviour and outcome rather than implementation.
- AC16: every behaviour stated here except the statement of these behaviours itself is exercised by the project's own verification and that verification passes, so a regression in any stated behaviour turns it red; judged by the repository test gate.
- AC17: no existing verification was removed, skipped or weakened by this work, and no verification reads a documentation file; judged by review.
- AC18: the stated behaviours of these areas, each with its acceptance, are described as behaviour and outcome in the project's behaviour documentation; judged by review.

## End-to-end Scope

—

## Scope Boundaries

- The current state of a task and the states it passes through, its interruption, and its retry or restart from its own requirements.
- Unattended operation: working a project's queue to empty, waiting when nothing is left, the spacing of retries, the pause hold, and work held back awaiting a decision.
- Release advance: acceptance before an audit, refusal of a change set whose audit verdict is missing, unfinished or made for another change set, refusal of an already published version, and how an audit finding is handled.
- Completion and control handoff: independent review and acceptance as the order of completion, automatic acceptance, a task parked for a person, and an infrastructure interruption handed to the agent that controls the run.
- Model communication: one requested answer worked from as text, asking again for an unavailable or unusable answer, the cause and next step left by an answer that cannot be read, and the cost recorded with a run.
- The agreed statement of these behaviours with its acceptance, the project's own verification that exercises them, and closing every difference found in favour of the statement.
- The separate client's own screen, keyboard handling, marked-up rendering, installer and release.
- The release's installation and version-compatibility work.
- The separate change to the process description the engine gives its agents.
- Introducing a new process step, gate, approval, stage or stage owner.
- Changing how tasks, releases or model calls are recorded, ordered or counted beyond closing a difference with the stated behaviour.
- Redesigning what a person sees in an interactive session.
- Removing, skipping or weakening any existing verification.
- Replacing the verification additions already reviewed in this release.

## Risks

- Coverage can be written against today's implementation rather than the stated behaviour, turning it into a record of what happens now instead of a guarantee.
- Making coverage pass by weakening a stated behaviour — dropping a final state, a recorded field or a retry wait — would satisfy the verification while breaking the product.
- Stating behaviour so abstractly that nothing observable can disagree with it leaves the release audit with the same gap it reported.
- Describing a stage, owner or gate that does not exist would contradict the process description the engine gives its agents.
- Coverage work that touches what a person sees in a session can be mistaken for a change to the separate client and pulled out of this repository.
- A difference closed in favour of the statement may itself require a behaviour change, and a partial change leaves two contradictory behaviours in place at once.
- The release audit may still report the change set as unattributed if the statement and the coverage do not name the same behaviours one for one.

## Open Questions

- None.

## Assumptions

- The audit's recorded delivery is the starting point: the behaviours already exist, and this task states them, gives them coverage in the project's own verification, and closes any difference found rather than starting the behaviour over.
- Proof of engine behaviour comes from the project's own verification; the release audit separately runs the full program-level end-to-end verification, so this task adds no program-level verification of its own.
- The project's behaviour documentation may already describe these areas; text that already states them correctly satisfies the requirement and only missing or contradicting text is rewritten.
- Where the stated wording and the audit's own wording differ, both are read as the same product fact: waiting is the engine's pending state, held back is its blocked state, resume continues a recorded run, and restart rewrites the requirements first.
- Closing a difference may change engine behaviour, because the stated behaviour, not the current implementation, decides the outcome.
- The model may be reached through a local driver that supplies the answer, so behaviour about asking again, unusable answers and recorded cost is judged the same whether the answers come from a paid service or a local driver.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- FORGEL.md
- AGENTS.md
- docs/program/decisions.md

## Revision History

- 1.2.0 — every work package now carries a title; documentation correctness is judged by reading only and coverage is scoped to behaviour other than the documentation statement.
- 1.1.0 — regrouped every requirement and acceptance criterion into six cohesive work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.0.0 — initial specification of the release-audit gap for the engine behaviour change set.


## Summary

Closed the release audit's attribution finding: the engine product and test changes of the release change set (console, controller, model, watchdog, task-review, locale messages and their checks) are now delivered by this reviewed task, stated in the behaviour documentation with their acceptance, exercised by the project's own verification, and every difference found between the delivered engine and the statement was closed in favour of the statement.

What changed
- Statement and audit (R19/AC18): `docs/engine-behaviour.md` now states, with acceptance, that an unavailable or unusable answer is asked for again whatever serves it (paid endpoint or local driver), and states the judgement of a call that stops making progress (the call's own transfer counters beside the processes that carry it; a connection waiting without moving bytes is not progress; a frozen call is stopped; the judge's own request is not evidence). The console section states that the activity line is redrawn where it stands and never appended to the dialog. `docs/liveness.md` now states the delivered transfer evidence and the connection-wait rule. `docs/engine-behaviour-audit.md` records each newly closed difference and its evidence, and names every engine area of the change set as stated, verified and judged here. `CHANGELOG.md` records the same behaviour.
- Console (console.py, locales/en.json, locales/ru.json): the running-work activity was appended as a new dialog line on every change and never removed, contradicting the stated one-line activity. It is now drawn in place on one line of its own, erased before the next dialog line and when the work is over; the activity message is a status line rather than a dialog sentence, in both languages.
- Model (model.py): an empty or unreadable answer served by the local file-bridge driver, and an empty streamed answer, failed at once. Both are now asked for again before the engine gives up, the same way a completed call already was.
- Task review (task_review.py): a reviewer that produced no verdict was recorded as an external, non-retryable defect of the change. It is now an infrastructure interruption that can be asked for again, with the record saying where the run stopped (R13).
- Watchdog (watchdog.py): on a platform reporting connection bytes per process, a connection line without an owner inherited the previous connection's process, so an idle process could look like it was moving data. Such bytes are now credited to no process.
- Controller (controller.py): the re-review chosen under its short name at a release stage was mapped to a fix; both spellings now reach the review stage.

Coverage added (no existing verification removed, skipped or weakened)
- tests/test_console.py: the activity is one line drawn in place, not repeated when unchanged, and cleared at the end; it never adds a dialog line.
- tests/test_model.py: an empty then unreadable then usable answer from a local driver is asked again; an empty streamed answer is asked again; a driver that never answers usably is asked again before the engine gives up.
- tests/test_task_review.py: the reviewer-without-verdict record is an infrastructure, retryable interruption with the review state and summary.
- tests/test_watchdog.py: a tracked call whose bytes stop moving is judged frozen and stopped; a socket with no owning process is not credited to another process.
- tests/test_release_train.py: a release holding a paused task is handed to the controlling agent and stays unaudited with its reason recorded.
- tests/test_daemon.py: a paused task starts nothing, keeps its project's next waiting task waiting, and the project's state says it is paused.
- tests/test_controller.py: both spellings of a release re-review map to the review stage.

Testing: the repository gate `python3 -m unittest discover -s tests` passes — 1132 tests OK. The earlier part of this task (task-store state history, queue hold, retry ladder, release-publication checks and their checks) was already committed in the previous attempt; those files are listed here as part of this task's change set.

## Files Changed

- `CHANGELOG.md`
- `docs/engine-behaviour-audit.md`
- `docs/engine-behaviour.md`
- `docs/liveness.md`
- `src/forgel/console.py`
- `src/forgel/controller.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/model.py`
- `src/forgel/task_review.py`
- `src/forgel/watchdog.py`
- `tests/test_console.py`
- `tests/test_controller.py`
- `tests/test_daemon.py`
- `tests/test_model.py`
- `tests/test_release_train.py`
- `tests/test_task_review.py`
- `tests/test_watchdog.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["wc", "-l", "tests/test_tasks.py", "tests/test_state.py", "tests/test_watchdog.py", "tests/test_release_train.py", "tests/test_task_review.py", "tests/test_controller.py", "tests/test_task_qa.py", "tests/test_model.py", "tests/test_ledger.py", "tests/test_release.py", "tests/test_runtime_ops.py"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "def test_", "tests/test_tasks.py"]` → exit 0
- `["grep", "-n", "def test_", "tests/test_watchdog.py", "tests/test_controller.py", "tests/test_task_review.py"]` → exit 0
- `["grep", "-rn", "-E", "def test_.*(increas|backoff|dormant|drain|paused|blocked|hold|immutab|published_version|audit|parked|infrastructure|unreadable|empty_answer|cache|retry_time|ladder)", "tests/"]` → exit 0
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["git", "log", "--oneline", "-5", "--", "docs/engine-behaviour-audit.md"]` → exit 0
- `["wc", "-l", "src/forgel/tasks.py", "src/forgel/watchdog.py", "src/forgel/release_train.py", "src/forgel/task_review.py", "src/forgel/controller.py", "src/forgel/model.py", "src/forgel/model_output.py", "src/forgel/state.py", "src/forgel/task_qa.py", "src/forgel/requirements.py", "src/forgel/daemon.py", "src/forgel/control_flow.py", "src/forgel/costs.py"]` → exit 0
- `["grep", "-n", "def test_", "tests/test_daemon.py"]` → exit 0
- `["grep", "-rn", "engine-behaviour", "tests/", "src/"]` → exit 0
- `["grep", "-n", "def test_", "tests/test_model.py"]` → exit 0
- `["grep", "-rn", "marked_document\\|is_cancelled\\|refus", "src/forgel/requirements.py", "src/forgel/specs.py", "src/forgel/runtime_ops.py"]` → exit 1
- `["grep", "-n", "def test_", "tests/test_runtime_ops.py"]` → exit 0
- `["git", "show", "--stat", "9d280f2"]` → exit 0
- `["git", "show", "--stat", "800444e"]` → exit 0
- `["grep", "-rn", "result\\])", "tests/test_tasks.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_daemon", "tests.test_release_train", "tests.test_runtime_ops", "tests.test_telegram", "tests.test_live"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "held_back_state", "src/", "tests/"]` → exit 0
- `["git", "log", "--oneline", "-6", "--", "CHANGELOG.md"]` → exit 0
- `["git", "show", "--stat", "74e7be3"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "cancelled", "tests/test_task_review.py", "tests/test_task_qa.py", "tests/test_control_flow.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "src/forgel/tasks.py", "src/forgel/release_train.py", "src/forgel/daemon.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_daemon", "tests.test_telegram", "tests.test_costs"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "docs/", "CHANGELOG.md"]` → exit 0
- `["grep", "-rln", "CHANGELOG", "tests/"]` → exit 0
- `["grep", "-n", "CHANGELOG", "tests/test_release_train.py", "tests/test_presets.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_task_review", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["wc", "-l", "src/forgel/watchdog.py", "src/forgel/model.py", "src/forgel/console.py", "src/forgel/controller.py", "src/forgel/task_review.py", "tests/test_watchdog.py", "tests/test_model.py", "tests/test_console.py", "tests/test_controller.py", "tests/test_release_train.py", "tests/test_daemon.py", "docs/engine-behaviour.md"]` → exit 0
- `["git", "log", "--oneline", "-12"]` → exit 0
- `["git", "log", "--oneline", "-4", "--stat", "--", "src/forgel/watchdog.py", "src/forgel/model.py"]` → exit 0
- `["ls", "docs/program/releases/20261205174207213401_rework-the-forgel-code-terminal-client-s-screen-"]` → exit 0
- `["grep", "-n", "\"files_changed\"", "-r", "docs/program/tasks", "-l"]` → exit 0
- `["grep", "-n", "files_changed", "-A", "30", "docs/program/tasks/20261206133321_release-audit-the-engine-s-task-store-wa.json"]` → exit 0
- `["cat", "docs/program/releases/20261205174207213401_rework-the-forgel-code-terminal-client-s-screen-/release.json"]` → exit 0
- `["git", "show", "2222924", "--stat"]` → exit 0
- `["grep", "-n", "def test_", "tests/test_watchdog.py"]` → exit 0
- `["git", "show", "2222924", "--", "src/forgel/watchdog.py", "src/forgel/model.py"]` → exit 0
- `["git", "diff", "--stat", "ef7e18399b390e5287dd918ea6575dcc9e5e1452..HEAD"]` → exit 0
- `["git", "diff", "ef7e18399b390e5287dd918ea6575dcc9e5e1452..HEAD", "--", "src/forgel/controller.py", "src/forgel/task_review.py", "src/forgel/locales/en.json", "src/forgel/locales/ru.json"]` → exit 0
- `["git", "diff", "ef7e18399b390e5287dd918ea6575dcc9e5e1452..HEAD", "--", "docs/liveness.md", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-rn", "cache_hit_tokens\\|cache_miss_tokens\\|cache_tokens", "src", "tests"]` → exit 0
- `["git", "diff", "ef7e18399b390e5287dd918ea6575dcc9e5e1452..HEAD", "--", "src/forgel/console.py"]` → exit 0
- `["grep", "-rn", "WorkHeartbeat\\|console_work_progress\\|heartbeat\\|_running_work_line", "src", "tests"]` → exit 0
- `["grep", "-rn", "skip_qa\\|release_failed_task", "src", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "review.*error\\|status=\\\"failed\\\"", "tests/test_task_review.py"]` → exit 0
- `["grep", "-rn", "infrastructure", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-rln", "locales", "tests", "--include=*.py"]` → exit 1
- `["grep", "-n", "status\\|Status", "src/forgel/task_qa.py"]` → exit 0
- `["grep", "-rn", "model_calls", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-n", "files_changed", "-A", "25", "docs/program/tasks/20261206133321_release-audit-after-the-owner-selects-a-.json"]` → exit 0
- `["grep", "-rn", "progress\\|CallProgress\\|current_progress", "tests/test_model.py", "tests/test_watchdog.py"]` → exit 0
- `["grep", "-n", "task_pause\\|task_handover\\|task_finalize\\|\\\"review\\\"\\|'review'", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-rn", "\\\"external\\\"\\|'external'", "src/forgel", "--include=*.py"]` → exit 0
- `["git", "show", "fde6f66", "--stat"]` → exit 0
- `["git", "show", "fde6f66", "--", "src/forgel/tasks.py"]` → exit 0
- `["git", "show", "2aa8a27", "--stat"]` → exit 0
- `["git", "show", "2aa8a27", "--", "src/forgel/tasks.py", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-rn", "write_json(task_path\\|write_json(.*task", "src", "--include=*.py"]` → exit 0
- `["grep", "-rn", "state_history", "src", "tests", "--include=*.py"]` → exit 0
- `["grep", "-n", "\"pending\"\\|\"running\"\\|\"review\"\\|\"blocked\"\\|\"done\"\\|\"failed\"\\|\"cancelled\"\\|\"paused\"\\|\"awaiting", "src/forgel/locales/en.json"]` → exit 0
- `["grep", "-rn", "def test_.*empty\\|def test_.*unreadable\\|def test_.*infrastructure\\|def test_.*bridge\\|def test_.*cost\\|def test_.*retr", "tests/test_model.py", "tests/test_coding_agent.py", "tests/test_controller.py", "tests/test_costs.py"]` → exit 0
- `["grep", "-n", "def test_.*stream\\|class .*Stream", "tests/test_model.py"]` → exit 0
- `["grep", "-rn", "release_action\\|task_action", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-n", "def await_acceptance", "-A", "45", "src/forgel/task_review.py"]` → exit 0
- `["grep", "-n", "def accept_task", "-A", "60", "src/forgel/task_review.py"]` → exit 0
- `["grep", "-n", "append_event", "-A", "20", "src/forgel/controller.py"]` → exit 0
- `["grep", "-n", "next step\\|_t(lang, \\\"console\\|console_", "src/forgel/console.py"]` → exit 0
- `["grep", "-rn", "next step", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-n", "count_review\\|count_pending\\|count_blocked\\|count_paused\\|plan_paused", "src/forgel", "--include=*.py"]` → exit 1
- `["grep", "-n", "def _report_state", "-A", "40", "src/forgel/console.py"]` → exit 0
- `["grep", "-n", "too long\\|limit\\|truncat\\|maximum", "src/forgel/locales/en.json"]` → exit 0
- `["grep", "-rn", "message_too_long\\|request_too_long\\|input_too", "src/forgel", "--include=*.py"]` → exit 1
- `["grep", "-n", "console_commands", "src/forgel/locales/en.json", "src/forgel/locales/ru.json"]` → exit 0
- `["grep", "-n", "COMMANDS\\|/pause\\|/resume\\|/retry\\|/task", "src/forgel/console.py"]` → exit 0
- `["grep", "-n", "paused", "tests/test_release_train.py", "tests/test_daemon.py"]` → exit 0
- `["grep", "-rn", "eligible_pending_task\\|next_pending_task", "tests", "--include=*.py"]` → exit 0
- `["grep", "-n", "class .*Bridge\\|def test_", "tests/test_model.py"]` → exit 0
- `["grep", "-rn", "error.json\\|response.txt\\|bridge response is empty\\|bridge driver error", "tests", "--include=*.py"]` → exit 0
- `["grep", "-n", "prompts\\|request.json", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-n", "console_work_progress", "src/forgel/locales/en.json", "src/forgel/locales/ru.json"]` → exit 0
- `["grep", "-n", "^class \\|    def test_the_bridge", "tests/test_model.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_model"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_model"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review", "tests.test_console"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog"]` → exit 0
- `["grep", "-n", "release_action\\|task_action\\|^from\\|^import", "tests/test_controller.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller"]` → exit 0
- `["grep", "-n", "release.get(\\\"audit\\\"\\|release\\[\\\"audit\\\"\\]\\|audit_verdict\\|\\\"verdict\\\"", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-n", "def _release", "-A", "40", "tests/test_release_train.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon.DaemonRunOnceTest.test_a_paused_task_holds_its_project_queue"]` → exit 1
- `["grep", "-n", "^class ", "tests/test_daemon.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon.DaemonTest.test_a_paused_task_holds_its_project_queue"]` → exit 0
- `["grep", "-n", "how the engine talks to the model\\|console\\|Admitted additional change", "CHANGELOG.md"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "flake8\\|mypy\\|ruff\\|line-length", "pyproject.toml", "Makefile"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/console.py", "src/forgel/model.py", "src/forgel/task_review.py", "src/forgel/watchdog.py", "src/forgel/controller.py", "tests/test_console.py", "tests/test_model.py", "tests/test_task_review.py", "tests/test_watchdog.py", "tests/test_daemon.py", "tests/test_release_train.py", "tests/test_controller.py"]` → exit 1
- `["git", "diff", "src/forgel/console.py", "src/forgel/task_review.py", "src/forgel/watchdog.py", "src/forgel/controller.py", "src/forgel/locales"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog"]` → exit 0
- `["git", "diff", "CHANGELOG.md", "docs/liveness.md"]` → exit 0
- `["git", "diff", "tests/test_release_train.py", "tests/test_task_review.py", "tests/test_controller.py"]` → exit 0
- `["git", "diff", "src/forgel/model.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
......................................................................................error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpc3amjnpo/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpc3amjnpo/model-script.json does not exist
.....[spec] task 1/1: writing
[plan] client-0c1b104b: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
.........................................................................................................................................................................[agent] 20261206195356_inspect-and-finish: context handoff to session 2 (~8930/3072 tokens)
[agent] 20261206195406_record-the-handoff: context handoff to session 2 (~5171/3072 tokens)
[agent] 20261206195406_record-the-handoff: context handoff to session 3 (~9446/3072 tokens)
...........................................................................................................................................................................................................................................................................................................................................................................................................................[spec] task 1/1: writing
[plan] proposals-b73989ef: 1 task(s) recorded and queued
.......................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 1132 tests in 356.054s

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
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-aa97575f: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/metaharness && git status --porcelain && echo '---' && git log --oneline -8 — See what the previous attempt left uncommitted and the recent history.
- bash: cd /Users/okalistratov/Documents/sites/metaharness && wc -l src/forgel/watchdog.py src/forgel/model.py src/forgel/console.py src/forgel/controller.py src/forgel/task_review.py tests/test_watchdog.py tests/test_model.py tests/test_console.py tests/test_controller.py tests/test_release_train.py tests/test_daemon.py docs/engine-behaviour.md — Size up the engine modules named in the reviewer feedback.
- run: ['git', 'status', '--porcelain'] — See what the previous attempt left uncommitted.
- run: ['wc', '-l', 'src/forgel/watchdog.py', 'src/forgel/model.py', 'src/forgel/console.py', 'src/forgel/controller.py', 'src/forgel/task_review.py', 'tests/test_watchdog.py', 'tests/test_model.py', 'tests/test_console.py', 'tests/test_controller.py', 'tests/test_release_train.py', 'tests/test_daemon.py', 'docs/engine-behaviour.md'] — Size up the engine modules named in the reviewer feedback.
- run: ['git', 'log', '--oneline', '-12'] — Check whether the previous attempt's work was already committed.
- run: ['git', 'log', '--oneline', '-4', '--stat', '--', 'src/forgel/watchdog.py', 'src/forgel/model.py'] — See which commits touched watchdog and model.
- read_file: docs/engine-behaviour.md — Read the agreed behaviour statement produced earlier.
- read_file: docs/engine-behaviour-audit.md — Read the delivery audit mapping behaviours to evidence.
- run: ['ls', 'docs/program/releases/20261205174207213401_rework-the-forgel-code-terminal-client-s-screen-'] — Inspect the release directory for the change set and task list.
- run: ['grep', '-n', '"files_changed"', '-r', 'docs/program/tasks', '-l'] — Find task records that carry files_changed.
- run: ['grep', '-n', 'files_changed', '-A', '30', 'docs/program/tasks/20261206133321_release-audit-the-engine-s-task-store-wa.json'] — See what this task's record says it changed.
- run: ['cat', 'docs/program/releases/20261205174207213401_rework-the-forgel-code-terminal-client-s-screen-/release.json'] — Inspect the release record and its task list.
- bash: echo test — Check whether bash works now for quick greps.
- search_files: ^(class|def)  @ src/forgel/watchdog.py — List watchdog's public surface.
- run: ['git', 'show', '2222924', '--stat'] — See the unattributed liveness commit's full footprint.
- run: ['grep', '-n', 'def test_', 'tests/test_watchdog.py'] — List watchdog tests to see current coverage.
- run: ['git', 'show', '2222924', '--', 'src/forgel/watchdog.py', 'src/forgel/model.py'] — Read the unattributed liveness change in full.
- run: ['git', 'diff', '--stat', 'ef7e18399b390e5287dd918ea6575dcc9e5e1452..HEAD'] — See the release change set the audit judged.
- run: ['git', 'diff', 'ef7e18399b390e5287dd918ea6575dcc9e5e1452..HEAD', '--', 'src/forgel/controller.py', 'src/forgel/task_review.py', 'src/forgel/locales/en.json', 'src/forgel/locales/ru.json'] — Read the delivered controller, task-review and locale changes.
- run: ['git', 'diff', 'ef7e18399b390e5287dd918ea6575dcc9e5e1452..HEAD', '--', 'docs/liveness.md', 'docs/engine-behaviour.md'] — See what liveness and behaviour docs already state.
- search_files: cache|cached @ src/forgel/model.py — Check cache token recording in the model client.
- search_files: cache|cached|tokens @ src/forgel/costs.py — Check how run cost records cache share.
- run: ['grep', '-rn', 'cache_hit_tokens\\|cache_miss_tokens\\|cache_tokens', 'src', 'tests'] — Find where cache token share is recorded and tested.
- run: ['git', 'diff', 'ef7e18399b390e5287dd918ea6575dcc9e5e1452..HEAD', '--', 'src/forgel/console.py'] — Read the delivered console changes to find differences with the stated console behaviour.
- run: ['grep', '-rn', 'WorkHeartbeat\\|console_work_progress\\|heartbeat\\|_running_work_line', 'src', 'tests'] — Check whether the periodic work line is exercised anywhere.
- read_file: src/forgel/watchdog.py — Read the judge prompt and options in full.
- read_file: src/forgel/watchdog.py — Read guard_call and the watched client wrapper.
- search_files: blocked|reason @ src/forgel/console.py — Check how the console states a held-back task and its reason.
- search_files: _status_name|def _t\(|plan_\\{|count_ @ src/forgel/console.py — See how locale keys are chosen for statuses and counts.
- search_files: def _status_name|def _t\( @ src/forgel/console.py — Locate status name and translation helpers.
- search_files: paused @ src/forgel — Find all places the paused status is handled and localized.
- run: ['grep', '-rn', 'skip_qa\\|release_failed_task', 'src', 'tests', '--include=*.py'] — Find callers of the new review-pipeline switch and the release stage note.
- run: ['grep', '-rn', 'review.*error\\|status=\\"failed\\"', 'tests/test_task_review.py'] — Check coverage of a reviewer that produced no verdict.
- run: ['grep', '-rn', 'infrastructure', 'src/forgel', '--include=*.py'] — Check how an infrastructure interruption is recorded and handed to the controller.
- read_file: src/forgel/model.py — Read the model request path: retry, unreadable answer, empty answer.
- run: ['grep', '-rln', 'locales', 'tests', '--include=*.py'] — Find locale tests and key-parity checks.
- read_file: src/forgel/controller.py — Read the controller's action maps to check every operation is mapped.
- read_file: src/forgel/task_review.py — Read the post-agent pipeline to judge the completion order and QA failure handling.
- run: ['grep', '-n', 'status\\|Status', 'src/forgel/task_qa.py'] — Find the QA result statuses the pipeline can receive.
- run: ['grep', '-rn', 'model_calls', 'src/forgel', '--include=*.py'] — Check that the run cost records the number of model calls.
- run: ['grep', '-n', 'files_changed', '-A', '25', 'docs/program/tasks/20261206133321_release-audit-after-the-owner-selects-a-.json'] — See how the sibling audit task attributed its change set.
- run: ['grep', '-rn', 'progress\\|CallProgress\\|current_progress', 'tests/test_model.py', 'tests/test_watchdog.py'] — Check coverage of transport transfer counters in the model client.
- read_file: tests/test_watchdog.py — Read the transfer-progress judge test.
- run: ['grep', '-n', 'task_pause\\|task_handover\\|task_finalize\\|\\"review\\"\\|\'review\'', 'src/forgel/runtime_ops.py'] — Check which controller operations the runtime executes at task and release stages.
- read_file: src/forgel/runtime_ops.py — Read how controller operations are executed.
- read_file: src/forgel/model.py — Read the streaming path to see whether it records usage and cache tokens.
- read_file: src/forgel/daemon.py — Read how a recorded failure kind routes a task to the controller.
- run: ['grep', '-rn', '\\"external\\"\\|\'external\'', 'src/forgel', '--include=*.py'] — See where the external failure kind is used and how it is treated.
- run: ['git', 'show', 'fde6f66', '--stat'] — See the previous attempt's committed change set.
- run: ['git', 'show', 'fde6f66', '--', 'src/forgel/tasks.py'] — Read the previous attempt's task-store changes.
- run: ['git', 'show', '2aa8a27', '--stat'] — See the previous attempt's result commit.
- run: ['git', 'show', '2aa8a27', '--', 'src/forgel/tasks.py', 'src/forgel/daemon.py'] — Read the previous attempt's task-store and daemon changes.
- run: ['grep', '-rn', 'write_json(task_path\\|write_json(.*task', 'src', '--include=*.py'] — Find task-record writers that bypass the state-history path.
- run: ['grep', '-rn', 'state_history', 'src', 'tests', '--include=*.py'] — See where the state history is read and covered.
- read_file: src/forgel/tasks.py — Read the valid task statuses to check locale coverage for each.
- run: ['grep', '-n', '"pending"\\|"running"\\|"review"\\|"blocked"\\|"done"\\|"failed"\\|"cancelled"\\|"paused"\\|"awaiting', 'src/forgel/locales/en.json'] — Check the locale entries for every task status.
- run: ['python3', '-c', "import json;en=json.load(open('src/forgel/locales/en.json'));ru=json.load(open('src/forgel/locales/ru.json'));print('en-ru',sorted(set(en)-set(ru)));print('ru-en',sorted(set(ru)-set(en)))"] — Check locale key parity for gaps.
- read_file: src/forgel/console.py — Read the console's status naming and report helpers.
- run: ['grep', '-rn', 'def test_.*empty\\|def test_.*unreadable\\|def test_.*infrastructure\\|def test_.*bridge\\|def test_.*cost\\|def test_.*retr', 'tests/test_model.py', 'tests/test_coding_agent.py', 'tests/test_controller.py', 'tests/test_costs.py'] — Verify the audit's claimed model-communication checks exist.
- run: ['grep', '-n', 'def test_.*stream\\|class .*Stream', 'tests/test_model.py'] — List streaming tests to see whether an empty stream is covered.
- read_file: src/forgel/release_train.py — Read how a release that waits for a paused task is handed to the controller.
- read_file: src/forgel/release_train.py — Read the paused-task hold in the release train.
- run: ['grep', '-rn', 'release_action\\|task_action', 'src/forgel', '--include=*.py'] — Find where the controller's chosen action is translated and executed.
- read_file: src/forgel/release_train.py — Read how a release-stage controller action is applied.
- read_file: src/forgel/release_train.py — Read the remaining release-stage decision handling.
- run: ['grep', '-n', 'def await_acceptance', '-A', '45', 'src/forgel/task_review.py'] — Check that a task parked for a person stays in review.
- run: ['grep', '-n', 'def accept_task', '-A', '60', 'src/forgel/task_review.py'] — Read the acceptance path for the completion order.
- run: ['grep', '-n', 'append_event', '-A', '20', 'src/forgel/controller.py'] — Check that the controller's decision and its resulting state are recorded.
- read_file: src/forgel/daemon.py — Read how the task-stage controller action is applied and its resulting state recorded.
- read_file: src/forgel/daemon.py — Read the rest of the controller action handler for finalize, pause and handover.
- read_file: src/forgel/daemon.py — Read the start of the controller-decision handler.
- read_file: tests/test_console.py — Read the running-work-line test to see the expected behaviour.
- read_file: src/forgel/console.py — Read the console spinner and output helpers before changing the work line.
- run: ['grep', '-n', 'next step\\|_t(lang, \\"console\\|console_', 'src/forgel/console.py'] — Find the console's localized messages, including failure next steps.
- run: ['grep', '-rn', 'next step', 'src/forgel', '--include=*.py'] — Find where the engine states a failure's next step to the person.
- run: ['grep', '-n', 'count_review\\|count_pending\\|count_blocked\\|count_paused\\|plan_paused', 'src/forgel', '--include=*.py'] — Check every place status counts are rendered for the paused count.
- run: ['grep', '-n', 'def _report_state', '-A', '40', 'src/forgel/console.py'] — Read how the console reports a project state, including a held-back reason.
- run: ['grep', '-n', 'too long\\|limit\\|truncat\\|maximum', 'src/forgel/locales/en.json'] — Look for a stale locale message contradicting the stated no-limit behaviour.
- run: ['grep', '-rn', 'message_too_long\\|request_too_long\\|input_too', 'src/forgel', '--include=*.py'] — Check whether any request-length limit still exists in code.
- run: ['grep', '-n', 'console_commands', 'src/forgel/locales/en.json', 'src/forgel/locales/ru.json'] — Read the console help text in both locales.
- run: ['grep', '-n', 'COMMANDS\\|/pause\\|/resume\\|/retry\\|/task', 'src/forgel/console.py'] — List the console's documented commands.
- read_file: src/forgel/console.py — Read the console command list and its help output.
- read_file: src/forgel/watchdog.py — Read how the judge's own model client is chosen.
- read_file: src/forgel/watchdog.py — Read the diagnoser to look for gaps in the evidence it gives the judge.
- run: ['grep', '-n', 'paused', 'tests/test_release_train.py', 'tests/test_daemon.py'] — Check coverage of the paused-task release hold and queue hold in the named test files.
- run: ['grep', '-rn', 'eligible_pending_task\\|next_pending_task', 'tests', '--include=*.py'] — See where the queue's paused hold is covered.
- read_file: tests/test_release_train.py — Read the paused-release test to see what it covers.
- read_file: src/forgel/model.py — Read the file bridge to see how concurrent requests are separated.
- run: ['grep', '-n', 'class .*Bridge\\|def test_', 'tests/test_model.py'] — List model tests, especially the bridge ones.
- read_file: tests/test_model.py — Read the external-driver test for the bridge.
- run: ['grep', '-rn', 'error.json\\|response.txt\\|bridge response is empty\\|bridge driver error', 'tests', '--include=*.py'] — Find tests that drive the bridge with errors or empty answers.
- read_file: tests/e2e/run_session_e2e.py — Read the session e2e driver loop to see how repeated requests are answered.
- run: ['grep', '-n', 'prompts\\|request.json', 'tests/e2e/run_session_e2e.py'] — Check whether the session e2e asserts on the number of model requests.
- read_file: src/forgel/daemon.py — Read what the runtime does when a controller decision cannot be applied.
- read_file: src/forgel/console.py — Read _drain_work to wire the activity line correctly.
- read_file: src/forgel/model.py — Read the rest of the bridge stream to plan the retry fix.
- read_file: src/forgel/model.py — Read model.py's module header, constants and error classes.
- read_file: src/forgel/model.py — Read the bridge class header.
- edit_file: src/forgel/model.py — Name the unusable answer so both transports can ask again before giving up.
- edit_file: src/forgel/model.py — An empty streamed answer must be asked again, as the stated behaviour requires.
- read_file: src/forgel/model.py — Re-read the bridge methods at their current line positions before rewriting them.
- edit_file: src/forgel/model.py — The bridge must ask again for an empty or unreadable answer before giving up.
- edit_file: src/forgel/model.py — Name the attempt bound used when an answer is asked for again.
- read_file: src/forgel/model.py — Read the bridge stream body at its new position before restructuring it.
- edit_file: src/forgel/model.py — A local driver's unusable answer must be asked for again while none of it was delivered.
- read_file: src/forgel/task_review.py — Read the review-recording block to change the interruption record.
- edit_file: src/forgel/task_review.py — A reviewer that produced no verdict must be recorded as an infrastructure interruption, not an external defect.
- edit_file: src/forgel/task_review.py — Keep the record readable and within the project's line length.
- read_file: tests/test_task_review.py — Read the existing unusable-review test before adjusting it to the new record.
- edit_file: src/forgel/controller.py — Both spellings of the re-review must map to the review stage instead of a fix.
- read_file: src/forgel/watchdog.py — Read the network attribution code to fix the Linux parsing.
- edit_file: src/forgel/watchdog.py — Bytes of a connection with no owner must not be credited to the previous process.
- read_file: src/forgel/console.py — Read the running-work line and the heartbeat at their current positions.
- edit_file: src/forgel/console.py — The activity must occupy one line of its own and be cleared when the work is over.
- edit_file: src/forgel/console.py — Every dialog line must clear the activity line first so nothing overwrites it.
- read_file: src/forgel/console.py — Read the drain loop to switch its dialog writes to the clearing writer.
- edit_file: src/forgel/console.py — The outcome report must start on its own line, clear of the activity line.
- edit_file: src/forgel/console.py — The wait notice must not be appended to the activity line.
- edit_file: src/forgel/console.py — The retry notice and the stop report must clear the activity line first.
- run: ['grep', '-n', 'console_work_progress', 'src/forgel/locales/en.json', 'src/forgel/locales/ru.json'] — Locate the activity-line message in both locales.
- edit_file: src/forgel/locales/en.json — The activity is a live status line of its own, not a dialog sentence.
- edit_file: src/forgel/locales/ru.json — Keep the Russian activity line the same live status line as the English one.
- read_files: 2 file(s) — Read the two activity-line entries before editing them.
- edit_file: src/forgel/locales/en.json — The activity is a live status line of its own, not a dialog sentence.
- edit_file: src/forgel/locales/ru.json — Keep the Russian activity line the same live status line as the English one.
- read_file: tests/test_console.py — Read the console test imports and fixture setup.
- read_file: tests/test_watchdog.py — Read the watchdog test imports and network test setup.
- edit_file: tests/test_console.py — Import the activity line into the console tests.
- edit_file: tests/test_console.py — Cover the single cleared activity line and that nothing is appended to the dialog.
- read_file: tests/test_model.py — Read the bridge streaming test to follow its pattern for new tests.
- read_file: tests/test_model.py — Read the retry tests to follow their pattern.
- run: ['grep', '-n', '^class \\|    def test_the_bridge', 'tests/test_model.py'] — Identify the test classes and where the bridge tests live.
- read_file: tests/test_model.py — Read the announced-behaviour test class setup.
- read_file: tests/test_model.py — Check the test module's imports.
- edit_file: tests/test_model.py — Place the new driver-retry tests before the external-driver test.
- read_file: tests/test_model.py — Restore the external-driver test body I accidentally trimmed.
- edit_file: tests/test_model.py — Placeholder edit (no-op check).
- edit_file: tests/test_model.py — Cover asking again for an empty or unreadable answer served by a local driver.
- read_file: tests/test_model.py — Review the newly inserted tests before tightening their driver loops.
- edit_file: tests/test_model.py — Stop the test driver when the call is done instead of waiting on a deadline.
- edit_file: tests/test_model.py — Stop the streaming test driver as soon as the answer is consumed.
- edit_file: tests/test_model.py — Stop the failing test driver once the engine gives up.
- run: ['python3', '-m', 'unittest', 'tests.test_model'] — Verify the model retry changes and their new tests.
- edit_file: tests/test_model.py — Signal an empty completed answer with the response file, not an empty text file.
- run: ['python3', '-m', 'unittest', 'tests.test_model'] — Re-run the model tests after fixing the empty-answer fixture.
- edit_file: tests/test_task_review.py — Assert the interruption record of a reviewer that produced no verdict.
- run: ['python3', '-m', 'unittest', 'tests.test_task_review', 'tests.test_console'] — Verify the review record and console activity changes.
- read_file: tests/test_watchdog.py — Read the existing network attribution test to add the Linux case beside it.
- edit_file: tests/test_watchdog.py — Cover that a process is not credited with another socket's bytes.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog'] — Verify the network attribution fix and the watchdog suite.
- read_file: tests/test_controller.py — Read the controller release-action test to extend it for the review mapping.
- run: ['grep', '-n', 'release_action\\|task_action\\|^from\\|^import', 'tests/test_controller.py'] — Check whether the controller tests already cover the action mapping.
- read_file: tests/test_controller.py — Read the operation-mapping test to extend it.
- read_file: tests/test_controller.py — Read the end of the controller test module.
- edit_file: tests/test_controller.py — Cover that a release review is a re-review and never a rework.
- run: ['python3', '-m', 'unittest', 'tests.test_controller'] — Verify the controller mapping change and its test.
- read_file: tests/test_release_train.py — Read the release-train test helpers.
- read_file: tests/test_release_train.py — Read the surrounding release-advance tests for the paused-hold addition.
- read_file: src/forgel/release_train.py — Read the fallback when no controller decision is available for a stopped release.
- read_file: src/forgel/release_train.py — Read the end of the stopped-release branch.
- run: ['grep', '-n', 'release.get(\\"audit\\"\\|release\\[\\"audit\\"\\]\\|audit_verdict\\|\\"verdict\\"', 'src/forgel/release_train.py'] — Find how a release records its audit verdict.
- run: ['grep', '-n', 'def _release', '-A', '40', 'tests/test_release_train.py'] — Read the release fixture used by the release-train tests.
- edit_file: tests/test_release_train.py — Anchor the insertion point before the state-tree test.
- read_file: tests/test_release_train.py — Check and restore the state-tree test header.
- edit_file: tests/test_release_train.py — Restore the state-tree test and add the unaudited paused-release coverage.
- edit_file: tests/test_release_train.py — Assert the recorded hold reason instead of a substring.
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — Verify the paused-release coverage and the release-train suite.
- read_file: tests/test_daemon.py — Read the daemon paused-engine test for its fixture pattern.
- read_file: tests/test_daemon.py — Check the daemon test imports for update_task and project_state.
- read_file: tests/test_daemon.py — Find the end of the paused-engine test to insert the queue-hold test.
- read_file: tests/test_daemon.py — Read the queue-draining test to avoid duplicating it.
- edit_file: tests/test_daemon.py — Cover the paused task's hold on its project's queue and its stated reason.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon.DaemonRunOnceTest.test_a_paused_task_holds_its_project_queue'] — Run the new daemon queue-hold test. (Class name may differ; see the error.)
- run: ['grep', '-n', '^class ', 'tests/test_daemon.py'] — Find the test class that holds the queue tests.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon.DaemonTest.test_a_paused_task_holds_its_project_queue'] — Run the new daemon queue-hold test.
- edit_file: docs/engine-behaviour.md — State the liveness judgement the engine delivers for a model call.
- edit_file: docs/engine-behaviour.md — Add the acceptance for the liveness judgement and the retry across transports.
- edit_file: docs/engine-behaviour.md — State that the activity line is redrawn in place and never appended to the dialog.
- edit_file: docs/engine-behaviour.md — Add the console acceptance for the single activity line.
- read_file: docs/liveness.md — Read the liveness document to state the delivered transfer evidence.
- edit_file: docs/liveness.md — State the delivered transfer evidence and the connection-wait rule in the liveness document.
- edit_file: docs/engine-behaviour-audit.md — Record the closed differences of the model-communication area.
- edit_file: docs/engine-behaviour-audit.md — Record the corrected interruption record in the area result.
- edit_file: docs/engine-behaviour-audit.md — Record the console activity-line difference as closed.
- edit_file: docs/engine-behaviour-audit.md — Update the model-communication evidence rows with the closed differences and the liveness judgement.
- edit_file: docs/engine-behaviour-audit.md — Record the closed model-communication differences in the audit.
- edit_file: docs/engine-behaviour-audit.md — Record the corrected review-interruption record in the completion evidence.
- edit_file: docs/engine-behaviour-audit.md — Record the interrupted reviewer and the release re-review mapping as closed differences.
- edit_file: docs/engine-behaviour-audit.md — Record the console activity-line difference as closed.
- read_file: CHANGELOG.md — Read the changelog's unreleased section to record the engine fixes.
- run: ['grep', '-n', 'how the engine talks to the model\\|console\\|Admitted additional change', 'CHANGELOG.md'] — Find the model-communication and console sections of the changelog.
- read_file: CHANGELOG.md — Read the model-communication changelog entries to extend them.
- edit_file: CHANGELOG.md — Record the model-communication fixes in the changelog.
- read_file: CHANGELOG.md — Read the task-run and unattended changelog entries to extend them.
- edit_file: CHANGELOG.md — Record the reviewer-interruption record in the task-run entries.
- read_file: CHANGELOG.md — Read the changelog's fixed/release-audit entries for the console.
- edit_file: CHANGELOG.md — Record the console session behaviour in the changelog.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate over the whole suite.
- read_file: docs/engine-behaviour-audit.md — Read the audit's closing section to record the attribution of the engine change set.
- edit_file: docs/engine-behaviour-audit.md — Name every engine area of the change set as stated, verified and judged here.
- read_file: docs/engine-behaviour-audit.md — Check the closing paragraph reads coherently.
- read_file: docs/engine-behaviour.md — Review the updated model-communication statement.
- run: ['grep', '-n', 'flake8\\|mypy\\|ruff\\|line-length', 'pyproject.toml', 'Makefile'] — Check whether the project declares a linter to satisfy.
- run: ['git', 'diff', '--stat'] — Review the change set size and files.
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/console.py', 'src/forgel/model.py', 'src/forgel/task_review.py', 'src/forgel/watchdog.py', 'src/forgel/controller.py', 'tests/test_console.py', 'tests/test_model.py', 'tests/test_task_review.py', 'tests/test_watchdog.py', 'tests/test_daemon.py', 'tests/test_release_train.py', 'tests/test_controller.py'] — Lint the changed modules with the project's linter.
- run: ['git', 'diff', 'src/forgel/console.py', 'src/forgel/task_review.py', 'src/forgel/watchdog.py', 'src/forgel/controller.py', 'src/forgel/locales'] — Review the product diff before finishing.
- edit_file: tests/test_watchdog.py — Exercise the stated rule that a call whose transfers stop moving is stopped.
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog'] — Verify the frozen-call test and the watchdog suite.
- run: ['git', 'diff', 'CHANGELOG.md', 'docs/liveness.md'] — Review the changelog and liveness document changes.
- edit_file: docs/engine-behaviour.md — Close the new statement in the document's no-open-questions paragraph.
- run: ['git', 'diff', 'tests/test_release_train.py', 'tests/test_task_review.py', 'tests/test_controller.py'] — Confirm the test edits are additive and nothing was broken.
- run: ['git', 'diff', 'src/forgel/model.py'] — Review the model retry diff in full.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate after the final test and doc changes.
- run: ['git', 'status', '--porcelain'] — Confirm which files this attempt changed.
