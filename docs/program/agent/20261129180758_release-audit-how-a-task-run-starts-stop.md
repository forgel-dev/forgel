# Agent Run: Release audit: How a task run starts, stops, resumes and is retried, how the engine behaves una

- Task: `20261129180758_release-audit-how-a-task-run-starts-stop`
- Status: `done`
- Repository: `main`
- Steps: 121
- Finished: 2026-11-29T19:42:28+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The four areas are audited against the release's own account in CHANGELOG.md and the agreed behaviour in docs/engine-behaviour.md; where those leave a detail open, the engine's current behaviour stands and is recorded as such.
- The release's wording and the engine's recorded wording denote the same things: waiting is the engine's pending, accepted is a task carrying the accepted decision, held back is the engine's blocked, and resume is the retry of recorded work (the specification and run state are kept so the next attempt continues from where it stopped).
- The announced completion pipeline is audited under the runtime's documented configuration, where the task's own checks and the independent review are enabled; the switches that disable them are outside the announced behaviour.
- A failed task's retry schedule is the schedule of the retry the controlling agent decides: the ladder is applied when that decision requeues the task, while an explicit manual retry stays immediate and clears the recorded wait.
- The audit's evidence is the project's own checks, including the checks added in this change where a delivered behaviour had no coverage; no test reads a documentation file.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 121
- Estimated input tokens (all calls): 18286919
- Provider input/output tokens: 22025676 / 68106
- Provider cache hit/miss tokens: 21806848 / 218828
- Estimated prompt at the end: 219666 tokens
- State: not needed

## Specification (`docs/program/specs/20261129180758_release-audit-how-a-task-run-starts-stop.md`)

# Task Spec: Release audit: How a task run starts, stops, resumes and is retried, how the engine behaves una

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: How a task run starts, stops, resumes and is retried, how the engine behaves una |
| Project | — |
| Task | `20261129180758_release-audit-how-a-task-run-starts-stop` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-29T19:25:07+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Overview

The current release admits four user-observable behaviour changes — what a task run does, how the engine behaves while unattended, how it talks to the model, and how a release advances — and both the release's own account and its behaviour description present them as delivered. Nothing in the release, however, ever reviewed the delivery against that account: no accepted task confirmed that the behaviour a user is told about is the behaviour the engine produces, so the announcement could overstate what shipped and a divergence would pass unnoticed.

**Outcome:** Each of the four admitted areas has been reviewed against what the release announces, and the result is recorded: either the delivered behaviour is the announced behaviour, or the difference is named as a finding for that area. The release no longer claims a behaviour that nobody verified.

## Product Intent

Forgel tells its users what a release changes for them. That account must rest on delivered, reviewed behaviour, not on prose alone; otherwise users and reviewers rely on a description nothing confirms.

## User Experience

A person reading what the release changes can rely on it: a task run, unattended running, talking to the model and advancing a release behave as described, and where they do not, the gap is named per area instead of being hidden behind the description.

## Roadmap

—

## Goals

- Every area the release announces is confirmed as delivered or reported as a finding that names it.
- The release no longer claims a behaviour that was never reviewed.
- A later change that breaks an announced behaviour is caught by a review that knows what to compare against.

## Non-Goals

- The release's installation and version-compatibility work, including the engine installer, the combined installation mode and the minimum supported engine version.
- The release's separate change to the process description the engine gives its agents.
- Any behaviour of the separate interactive client, and any behaviour that belongs to a project other than the one whose release is reviewed.
- Choosing, assigning, promising or rewriting a release version, and any publication, deployment or approval action.
- New product behaviour beyond what the four admitted areas already announce.
- Removing or weakening an announced behaviour so that the account matches a weaker engine.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, user decision log |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | D-003, user decision log |
| — | The single free-text entry point is one engine command; every client-facing operation is a parameterized command, and the active project is an engine-side session. | D-007, user decision log |

## Functional Requirements

- **FR-1**: A task given to the engine for a project is observably in exactly one state at a time among waiting, running, review, held back, accepted, failed and cancelled, where accepted, failed and cancelled are the only final states, and every state a task passed through stays readable afterwards from its recorded state.
- **FR-2**: At most one task per project is worked on at a time, that project's other tasks wait their turn, and a task that has finished or been interrupted does not delay the next waiting task of its project.
- **FR-3**: A task completes only after its own checks pass, then an independent review finds its change acceptable, then acceptance follows; acceptance is automatic unless a person takes it, a task left to a person stays in review until that decision is recorded, and a task whose checks or review do not pass does not complete.
- **FR-4**: Interrupting a running task stops it, removes it from the project's working task list, marks it interrupted at the top of its own requirements, makes the engine refuse those requirements on every later work path, and keeps the work it already produced for the audit of the change set.
- **FR-5**: Resume, retry and restart can each be started from a task's requirements while the task is waiting, running, in review, held back or finished, the engine locks a task against none of them, and the person sees the resulting state.
- **FR-6**: A task that failed is retried on its own schedule in which each later attempt waits longer than the one before, and the time of the next attempt is readable.
- **FR-7**: With nobody present, the engine takes the projects that have waiting work, advances one of them a step at a time, keeps taking a project's next waiting task until that queue is empty, and then waits; a project with nothing left to do is not picked up again until new work arrives for it.
- **FR-8**: The engine can be paused and resumed; while it is paused it starts no new work, and resuming lets new work start again.
- **FR-9**: When the peak-hour policy holds paid model work, the hold carries a stated reason that names the policy, the time the cheap window closes and how to override the policy, instead of remaining silent.
- **FR-10**: Work the engine cannot place is not dropped: it is held back awaiting a decision, and the project's state says so.
- **FR-11**: The engine asks the model for one answer per call, sends the role and the conversation it wants answered, accepts a single reply, and works from that reply as text without requiring the model to call tools.
- **FR-12**: A deployment chooses where the model is reached and with which credentials, and a local run can be served by a driver outside the engine that supplies the answer, so that run spends no paid model budget while the engine still makes the request and works from the reply.
- **FR-13**: An answer that is unavailable or unusable — no connection, a refused or failed response, a response that cannot be read, an empty answer — is asked for again before the engine gives up; giving up ends the run as an infrastructure interruption handed to the controlling agent, is never recorded as a fault of the task's change, and leaves the recorded state saying where the run stopped so recovery is decided from it.
- **FR-14**: What a run cost is recorded with the run: the number of model calls and the tokens the provider reported, including the share it served from its cache.
- **FR-15**: A release advances only after every task in it is accepted; its change set is then audited as a whole and only after that audit may anything be published, so nothing is published without its audit.
- **FR-16**: The next version is computed from the project's release history and the release's change description: a change carrying only fixes advances the patch position, a change carrying new behaviour advances the minor position, a major release starts the first major line and afterwards opens a new major line, and before the first product release a compatibility-breaking change still advances the minor position.
- **FR-17**: A published version never moves: a change made after a release is a new version, never a rewrite of the published one.
- **FR-18**: A critical or major audit finding sends the change set back to work through the owner of the affected stage instead of stopping the train by itself, an audit that fails without a blocking finding still publishes with its findings kept in the audit's own account, the published version is the one the release's account of its publication names, and neither a person nor an agent chooses a version in advance or assigns, promises or rewrites one.
- **FR-19**: For each of the four admitted areas the delivered behaviour is the behaviour the release announces; where they differ, the difference is either closed in favour of the announced behaviour or reported as a finding that names its area, and no announced behaviour is removed or weakened to match what is delivered.

## User Stories

- As a person reading what a release changes for me, I want the described behaviour of a task run to be what the engine actually does, so that I can rely on the description when I plan work.
- As a person leaving the engine running unattended, I want the described progress, pausing, retries and holds to be real, so that an overnight batch behaves as promised.
- As an operator of a deployment, I want the described model communication, recovery from model failures and cost recording to hold, so that a provider problem does not silently lose work or blame my task.
- As a reviewer of a release, I want the described release gate, version computation and finding handling to be confirmed, so that the published account cannot overstate what shipped.
- As a maintainer, I want any gap between what is announced and what is delivered to be named per area, so that it can be closed deliberately instead of being discovered by users.

## Acceptance Criteria

- **AC-1**: A reader can confirm that a submitted task is observable in exactly one of waiting, running, review, held back, accepted, failed or cancelled at a time, that accepted, failed and cancelled are its only final states, and that the states it passed through remain readable afterwards.
- **AC-2**: A reader can confirm that a project works on one task at a time, its other tasks wait, and a task that has finished or been interrupted does not delay the next waiting task of that project.
- **AC-3**: A reader can confirm that completion runs the task's own checks, then an independent review finding the change acceptable, then acceptance; that automatic acceptance completes a task with nobody present; that a task left to a person stays in review until the decision is recorded; and that a task failing its checks or review does not complete.
- **AC-4**: A reader can confirm that interrupting a running task stops it, takes it out of the project's working task list, marks it interrupted at the top of its own requirements, makes those requirements refused on every later work path, and keeps the work it already produced for the audit of the change set.
- **AC-5**: A reader can confirm that resume, retry and restart are each available from a task's requirements while the task is waiting, running, in review, held back and finished, and that the resulting state is visible.
- **AC-6**: A reader can confirm that a failed task is retried on a schedule of increasing waits and that the time of its next attempt is readable.
- **AC-7**: A reader can confirm that with nobody present the engine takes the projects with waiting work, advances one step at a time, works through a project's queue until it is empty and then waits, and does not pick a project up again until new work arrives for it.
- **AC-8**: A reader can confirm that while the engine is paused no new work starts and that resuming lets new work start again.
- **AC-9**: A reader can confirm that held paid model work states the policy, the time the cheap window closes and how to override the policy, rather than remaining silent.
- **AC-10**: A reader can confirm that work the engine cannot place is held back awaiting a decision and that the project's state says so.
- **AC-11**: A reader can confirm that the engine requests one answer, sends the role and the conversation to be answered, accepts a single text reply and works from it without the model calling tools.
- **AC-12**: A reader can confirm that a deployment chooses where the model is reached and with which credentials, and that a run served by a driver outside the engine completes while spending no paid model budget.
- **AC-13**: A reader can confirm that each of no connection, a refused or failed response, an unreadable response and an empty answer is asked for again before the engine gives up, and that giving up ends the run as an infrastructure interruption handed to the controlling agent, with no fault recorded against the task's change and the recorded state still saying where the run stopped.
- **AC-14**: A reader can confirm that the record of a run carries the number of model calls made and the tokens the provider reported, including the share served from its cache.
- **AC-15**: A reader can confirm that nothing is published while any task of the release is not accepted and that nothing is published before the whole change set has been audited.
- **AC-16**: A reader can confirm that the computed position advances the patch position for a change carrying only fixes, the minor position for a change carrying new behaviour, that a major release starts the first major line and opens a new major line afterwards, and that a compatibility-breaking change made before the first product release still advances the minor position.
- **AC-17**: A reader can confirm that a published version never moves and that a change made after a release results in a new version.
- **AC-18**: A reader can confirm that a critical or major finding sends the change set back through the owner of the affected stage instead of stopping the train on its own, that a failed audit without a blocking finding still publishes with its findings kept, that the published version is the one the release's account of its publication names, and that no version is chosen in advance by a person or assigned, promised or rewritten by an agent.
- **AC-19**: A reviewer can confirm, area by area, that the delivered behaviour and the announced behaviour are the same, that every difference is closed in favour of the announcement or reported as a finding naming its area, and that no announced behaviour was removed or weakened.

## Work Packages

### 1. Task run states, queueing and completion
- A task given to the engine for a project is observably in exactly one state at a time among waiting, running, review, held back, accepted, failed and cancelled, where accepted, failed and cancelled are the only final states, and every state a task passed through stays readable afterwards from its recorded state.
- At most one task per project is worked on at a time, that project's other tasks wait their turn, and a task that has finished or been interrupted does not delay the next waiting task of its project.
- A task completes only after its own checks pass, then an independent review finds its change acceptable, then acceptance follows; acceptance is automatic unless a person takes it, a task left to a person stays in review until that decision is recorded, and a task whose checks or review do not pass does not complete.
- A reader can confirm that a submitted task is observable in exactly one of waiting, running, review, held back, accepted, failed or cancelled at a time, that accepted, failed and cancelled are its only final states, and that the states it passed through remain readable afterwards.
- A reader can confirm that a project works on one task at a time, its other tasks wait, and a task that has finished or been interrupted does not delay the next waiting task of that project.
- A reader can confirm that completion runs the task's own checks, then an independent review finding the change acceptable, then acceptance; that automatic acceptance completes a task with nobody present; that a task left to a person stays in review until the decision is recorded; and that a task failing its checks or review does not complete.

### 2. Interrupting, resuming and retrying a task run
- Interrupting a running task stops it, removes it from the project's working task list, marks it interrupted at the top of its own requirements, makes the engine refuse those requirements on every later work path, and keeps the work it already produced for the audit of the change set.
- Resume, retry and restart can each be started from a task's requirements while the task is waiting, running, in review, held back or finished, the engine locks a task against none of them, and the person sees the resulting state.
- A task that failed is retried on its own schedule in which each later attempt waits longer than the one before, and the time of the next attempt is readable.
- A reader can confirm that interrupting a running task stops it, takes it out of the project's working task list, marks it interrupted at the top of its own requirements, makes those requirements refused on every later work path, and keeps the work it already produced for the audit of the change set.
- A reader can confirm that resume, retry and restart are each available from a task's requirements while the task is waiting, running, in review, held back and finished, and that the resulting state is visible.
- A reader can confirm that a failed task is retried on a schedule of increasing waits and that the time of its next attempt is readable.

### 3. Unattended progress, pausing, holds and waiting work
- With nobody present, the engine takes the projects that have waiting work, advances one of them a step at a time, keeps taking a project's next waiting task until that queue is empty, and then waits; a project with nothing left to do is not picked up again until new work arrives for it.
- The engine can be paused and resumed; while it is paused it starts no new work, and resuming lets new work start again.
- When the peak-hour policy holds paid model work, the hold carries a stated reason that names the policy, the time the cheap window closes and how to override the policy, instead of remaining silent.
- Work the engine cannot place is not dropped: it is held back awaiting a decision, and the project's state says so.
- A reader can confirm that with nobody present the engine takes the projects with waiting work, advances one step at a time, works through a project's queue until it is empty and then waits, and does not pick a project up again until new work arrives for it.
- A reader can confirm that while the engine is paused no new work starts and that resuming lets new work start again.
- A reader can confirm that held paid model work states the policy, the time the cheap window closes and how to override the policy, rather than remaining silent.
- A reader can confirm that work the engine cannot place is held back awaiting a decision and that the project's state says so.

### 4. Model requests and where the model is reached
- The engine asks the model for one answer per call, sends the role and the conversation it wants answered, accepts a single reply, and works from that reply as text without requiring the model to call tools.
- A deployment chooses where the model is reached and with which credentials, and a local run can be served by a driver outside the engine that supplies the answer, so that run spends no paid model budget while the engine still makes the request and works from the reply.
- A reader can confirm that the engine requests one answer, sends the role and the conversation to be answered, accepts a single text reply and works from it without the model calling tools.
- A reader can confirm that a deployment chooses where the model is reached and with which credentials, and that a run served by a driver outside the engine completes while spending no paid model budget.

### 5. Model failure handling and recorded cost
- An answer that is unavailable or unusable — no connection, a refused or failed response, a response that cannot be read, an empty answer — is asked for again before the engine gives up; giving up ends the run as an infrastructure interruption handed to the controlling agent, is never recorded as a fault of the task's change, and leaves the recorded state saying where the run stopped so recovery is decided from it.
- What a run cost is recorded with the run: the number of model calls and the tokens the provider reported, including the share it served from its cache.
- A reader can confirm that each of no connection, a refused or failed response, an unreadable response and an empty answer is asked for again before the engine gives up, and that giving up ends the run as an infrastructure interruption handed to the controlling agent, with no fault recorded against the task's change and the recorded state still saying where the run stopped.
- A reader can confirm that the record of a run carries the number of model calls made and the tokens the provider reported, including the share served from its cache.

### 6. Release gate and computed version position
- A release advances only after every task in it is accepted; its change set is then audited as a whole and only after that audit may anything be published, so nothing is published without its audit.
- The next version is computed from the project's release history and the release's change description: a change carrying only fixes advances the patch position, a change carrying new behaviour advances the minor position, a major release starts the first major line and afterwards opens a new major line, and before the first product release a compatibility-breaking change still advances the minor position.
- A reader can confirm that nothing is published while any task of the release is not accepted and that nothing is published before the whole change set has been audited.
- A reader can confirm that the computed position advances the patch position for a change carrying only fixes, the minor position for a change carrying new behaviour, that a major release starts the first major line and opens a new major line afterwards, and that a compatibility-breaking change made before the first product release still advances the minor position.

### 7. Immutability of a published version and audit findings
- A published version never moves: a change made after a release is a new version, never a rewrite of the published one.
- A critical or major audit finding sends the change set back to work through the owner of the affected stage instead of stopping the train by itself, an audit that fails without a blocking finding still publishes with its findings kept in the audit's own account, the published version is the one the release's account of its publication names, and neither a person nor an agent chooses a version in advance or assigns, promises or rewrites one.
- A reader can confirm that a published version never moves and that a change made after a release results in a new version.
- A reader can confirm that a critical or major finding sends the change set back through the owner of the affected stage instead of stopping the train on its own, that a failed audit without a blocking finding still publishes with its findings kept, that the published version is the one the release's account of its publication names, and that no version is chosen in advance by a person or assigned, promised or rewritten by an agent.

### 8. Delivered behaviour matches the announced behaviour
- For each of the four admitted areas the delivered behaviour is the behaviour the release announces; where they differ, the difference is either closed in favour of the announced behaviour or reported as a finding that names its area, and no announced behaviour is removed or weakened to match what is delivered.
- A reviewer can confirm, area by area, that the delivered behaviour and the announced behaviour are the same, that every difference is closed in favour of the announcement or reported as a finding naming its area, and that no announced behaviour was removed or weakened.

## Scope Boundaries

- Task run lifecycle: submission, the states a task passes through, one task at a time per project, non-blocking completion, the order of completion, interruption, and resume, retry and restart.
- Unattended engine behaviour: progress without a person, dormancy, pausing and resuming, held paid work with a stated reason, retries with increasing waits, and work held back awaiting a decision.
- Model communication: one request and one text answer, the deployment's choice of where the model is reached and with which credentials, the locally supplied answer path, asking again before giving up, how giving up ends a run, and the recorded cost of a run.
- Release advance: nothing published unaudited, the computed version positions, immutability of a published version, and how findings affect the train.
- A review, area by area, of the delivered behaviour against what the release announces, with each difference closed or reported as a finding.
- The release's installation and version-compatibility work, including the engine installer, the combined installation mode and the minimum supported engine version.
- The release's separate change to the process description the engine gives its agents.
- Any behaviour of the separate interactive client, and any behaviour that belongs to a project other than the one whose release is reviewed.
- Choosing, assigning, promising or rewriting a release version, and any publication, deployment or approval action.
- New product behaviour beyond what the four admitted areas already announce.
- Removing or weakening an announced behaviour so that the account matches a weaker engine.

## Risks

- Some announced behaviour may not be delivered; correcting everything can exceed one change, so an unresolved difference must be reported as a finding naming its area instead of claimed as done.
- A reviewer may mistake a wording difference between the announcement and the engine's own vocabulary for a behaviour gap and spend the change on renaming rather than behaviour.
- The temptation to weaken an announced behaviour so that the account matches a weaker engine would defeat the purpose of the change.
- Scope creep into the release's installation and version-compatibility work or its process-description change, which this change explicitly excludes.
- Accepting the review on a plausibility reading rather than area by area could let one area pass unverified.
- The review of the release-advance area may slide into choosing or predicting a version, which the runtime owns and no agent may do.

## Open Questions

- None.

## Assumptions

- The four admitted areas are largely delivered already, and the missing piece is the review that confirms delivery against the announcement; where a behaviour is genuinely missing, the requirement to report it as a named finding applies.
- Where the announcement leaves a detail open, the behaviour the engine currently produces stands as the behaviour under review, and that choice is recorded.
- The vocabulary of the announcement and the engine's own recorded vocabulary denote the same things one to one, so a wording difference is not a behaviour difference.
- The four areas are judged together in this one change because the release admitted them together and nothing else covers them.
- A reviewer reading the result can tell, without running anything, which areas were confirmed and which were reported as findings.

## Related Documents

- CHANGELOG.md
- docs/engine-behaviour.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0 — initial specification for the release-audit gap: the four admitted behaviour areas are brought under an area-by-area review against the release's announcement.
- 1.1 — regrouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each and removed commands, checks, file paths, tool and provider names and other implementation detail from the behavioural sections.
- 1.2 — gave every work package an explicit title so the package list is unambiguous.
- 1.3 — removed remaining implementation wording from constraints and non-goals: artifact-language rule and cross-project exclusion are now stated as behaviour, and release history is stated in product terms.


## Summary

Delivered the release audit of the four admitted behaviour areas against what the release announces.

**Audit record.** Added `docs/engine-behaviour-audit.md`, reachable from `docs/engine-behaviour.md`. It states the scope, how the audit was made, and a result per area with the announced behaviour, whether it is delivered, and the evidence that exercises it. It reads the release's `CHANGELOG.md` account and `docs/engine-behaviour.md` against the engine's task-run, unattended-run, model and release-advance behaviour. Result: areas 1, 3 and 4 are delivered as announced; area 2 had one difference, which was closed. No announced behaviour was removed or weakened and no finding is left open.

**Closed difference (area 2, failed-task retry schedule).** The engine already had delayed-retry storage and a configured task backoff ladder, but a retried failure never recorded a next attempt, so the announced increasing-wait schedule was not delivered. A retry decision now records the next attempt from the task's configured ladder (`src/forgel/daemon.py`); each later attempt moves one rung further and the moment is readable in the task record and reported by the project state. A manual retry still starts immediately and clears the wait.

**Evidence added.** New checks pin the behaviours the audit relies on where coverage was missing: the increasing retry wait and readable retry time; pause/resume and queue draining until empty; a failed hold awaiting a decision and its project state; the one-answer text request with role and conversation and no tool requirement; the retried refused response; the external driver path with no provider credential; the run cost (calls, provider tokens, cache hit/miss); the run record carrying that cost; and a published tag never moving while a later change gets a new version.

**Verification.** `python3 -m unittest discover -s tests` — 888 tests, OK.

## Files Changed

- `docs/engine-behaviour-audit.md`
- `docs/engine-behaviour.md`
- `src/forgel/daemon.py`
- `tests/test_coding_agent.py`
- `tests/test_daemon.py`
- `tests/test_model.py`
- `tests/test_release_train.py`
- `tests/test_tasks.py`

## Commands

- `["ls", "docs/program", "docs/program/specs"]` → exit 0
- `["grep", "-n", "^## ", "CHANGELOG.md"]` → exit 0
- `["ls", "docs/program/releases", "docs/program/tasks", "docs/program/requests", "docs/program/escalations"]` → exit 0
- `["grep", "-rl", "20261129180758", "docs/program"]` → exit 0
- `["ls", "docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o"]` → exit 0
- `["ls", "src/forgel", "tests"]` → exit 0
- `["wc", "-l", "src/forgel/tasks.py", "src/forgel/controller.py", "src/forgel/daemon.py", "src/forgel/model.py", "src/forgel/release_train.py", "src/forgel/coding_agent.py", "src/forgel/runtime_model.py"]` → exit 0
- `["grep", "-n", "class \\|def test_", "tests/test_tasks.py"]` → exit 0
- `["grep", "-n", "class \\|def test_", "tests/test_controller.py"]` → exit 0
- `["grep", "-n", "def test_", "tests/test_daemon.py"]` → exit 0
- `["grep", "-n", "def test_", "tests/test_model.py", "tests/test_release_train.py"]` → exit 0
- `["grep", "-n", "def \\|STATUS\\|status", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-n", "def \\|peak\\|pause\\|blocked\\|retry\\|dormant\\|next_at", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-n", "def \\|class \\|retry\\|empty\\|cost\\|usage\\|cached", "src/forgel/model.py"]` → exit 0
- `["grep", "-rn", "cached_input\\|cache_hit_tokens\\|model_calls\\|input_tokens\\|usage", "src/forgel/coding_agent.py", "src/forgel/state.py", "src/forgel/documents.py"]` → exit 0
- `["grep", "-n", "def \\|PUBLISH\\|accepted\\|audit", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-rn", "status_history\\|history\\|previous_status\\|state_history\\|transitions", "src/forgel/tasks.py", "src/forgel/daemon.py", "src/forgel/coding_agent.py", "src/forgel/state.py", "src/forgel/ledger.py"]` → exit 0
- `["grep", "-rn", "attempt_history\\|\"state\"\\|state.md", "src/forgel/coding_agent.py"]` → exit 0
- `["grep", "-rln", "## Findings\\|finding", "docs/program/agent"]` → exit 0
- `["grep", "-rln", "engine-behaviour", "docs", "src", "tests"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261129180758_release-audit-how-a-task-run-starts-stop.transcript.jsonl"]` → exit 0
- `["grep", "-c", "step", "docs/program/agent/20261129180758_release-audit-how-a-task-run-starts-stop.transcript.jsonl"]` → exit 0
- `["grep", "-rn", "append_event(", "src/forgel"]` → exit 0
- `["grep", "-rn", "status=\\\"review\\\"\\|status=\\\"blocked\\\"\\|status=\\\"done\\\"", "src/forgel"]` → exit 0
- `["grep", "-rn", "def resume\\|resume_task\\|task_resume\\|\"resume\"", "src/forgel"]` → exit 0
- `["grep", "-rn", "cancelled", "src/forgel/specs.py"]` → exit 0
- `["grep", "-rn", "task_retry\\|task_restart\\|task_resume\\|def task_", "src/forgel/runtime_ops.py", "src/forgel/agent.py", "src/forgel/chat.py"]` → exit 0
- `["grep", "-rn", "resume", "docs/program/commands.md", "docs/program/decisions.md", "src/forgel/runtime_ops.py", "src/forgel/control.py", "src/forgel/control_flow.py"]` → exit 0
- `["grep", "-rn", "resume", "README.md", "docs", "src/forgel/agent.py", "src/forgel/prompts.py", "src/forgel/runtime_model.py"]` → exit 0
- `["grep", "-rn", "release_class", "src/forgel"]` → exit 0
- `["grep", "-rn", "mark_cancelled\\|accept_task\\|await_acceptance", "src/forgel"]` → exit 0
- `["grep", "-rn", "def task_command\\|def task(\\|def render_task\\|\"result\"\\|acceptance\\|events(", "src/forgel/client_cli.py", "src/forgel/render.py", "src/forgel/console.py"]` → exit 2
- `["grep", "-rn", "peak_defer\\|peak_override\\|peak_policy\\|peak_next_off", "src/forgel/locales"]` → exit 0
- `["grep", "-rn", "Bridge\\|bridge", "tests"]` → exit 0
- `["grep", "-n", "Bridge\\|bridge", "tests/test_model.py", "tests/test_peak.py", "tests/test_controller.py", "tests/test_daemon.py"]` → exit 1
- `["grep", "-rn", "UsageCounter\\|cache_hit_tokens\\|prompt_cache\\|cache_tokens", "tests/test_model.py", "tests/test_coding_agent.py", "tests/test_tokens.py"]` → exit 1
- `["grep", "-rnI", "UsageCounter\\|cache_hit_tokens\\|cache_tokens\\|prompt_cache_hit", "tests"]` → exit 1
- `["grep", "-n", "ModelMessage(", "src/forgel/coding_agent.py"]` → exit 0
- `["grep", "-n", "ModelMessage(", "src/forgel/controller.py", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "task_qa\\|task_review\\|task_accept", "src/forgel/config.py"]` → exit 0
- `["grep", "-rn", "retry_after", "src/forgel"]` → exit 0
- `["grep", "-rn", "next_at\\|backoff\\|retry_moment\\|retry_times\\|waiting_pending", "src/forgel/daemon.py", "src/forgel/tasks.py", "src/forgel/controller.py"]` → exit 0
- `["grep", "-rn", "retry\\|attempts\\|wait", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-n", "backoff\\|retry_after\\|retries\\|schedule\\|every attempt\\|wait longer", "src/forgel/agent.py", "src/forgel/controller.py", "src/forgel/prompts.py", "src/forgel/coding_agent.py"]` → exit 0
- `["grep", "-n", "ModelError\\|infrastructure\\|infra", "src/forgel/coding_agent.py", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-n", "def task_action\\|TASK_ACTIONS\\|retry", "src/forgel/controller.py"]` → exit 0
- `["grep", "-rn", "retry\\|backoff\\|RELEASE_RETRY\\|PUSH_RETRY", "src/forgel/config.py", "src/forgel/limits.py", "src/forgel/daemon_config.py"]` → exit 0
- `["grep", "-rn", "retry_backoff\\|TASK_RETRY_BACKOFF", "src", "tests", "docs", "README.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_model", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves"]` → exit 0
- `["grep", "-n", "ModelError\\|infrastructure\\|model call failed", "tests/test_coding_agent.py"]` → exit 1
- `["grep", "-n", "def test_", "tests/test_coding_agent.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_model", "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty"]` → exit 0
- `["grep", "-n", "def test_\\|task_accept\\|await_acceptance\\|acceptance", "tests/test_task_review.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_model", "tests.test_daemon"]` → exit 0
- `["grep", "-rn", "TASK_QA\\|TASK_REVIEW\\|task_qa\\|task_review", "README.md", "docs", "src/forgel/templates/env.local.example"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "state.md\\|unlink\\|restart", "src/forgel/runtime_ops.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
[agent] 20261129193914_inspect-and-finish: context handoff to session 2 (~8263/3072 tokens)
[agent] 20261129193921_record-the-handoff: context handoff to session 2 (~4504/3072 tokens)
[agent] 20261129193921_record-the-handoff: context handoff to session 3 (~8779/3072 tokens)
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
[github] demo-b84cca59: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request
...........................................................................error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpih1xk0lz/model-script.json does not exist
.....error: say needs text: --text "..." or a trailing argument
...................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 888 tests in 205.692s

OK

```

## Actions

- list_files — Locate the release-audit artifacts and specs to follow the established pattern
- bash: ls docs/program/agent | tail -40 — See the most recent agent artifacts for the file naming pattern
- read_file: docs/program/agent/20261123213155_release-audit-forgel-code-interactive-py.md — See the established release-audit report format
- read_file: docs/engine-behaviour.md — The announcement being audited describes engine behaviour
- bash: ls docs/program; ls docs/program/specs | head -50; ls docs/program/specs | wc -l — Inspect program directories for specs and release records
- bash: grep -n "^## \[\|^## \|^# " CHANGELOG.md | head -40 — See release history structure in CHANGELOG
- run: ['ls', 'docs/program', 'docs/program/specs'] — Inspect program directories for release records and specs
- run: ['grep', '-n', '^## ', 'CHANGELOG.md'] — See release history structure in CHANGELOG
- run: ['ls', 'docs/program/releases', 'docs/program/tasks', 'docs/program/requests', 'docs/program/escalations'] — Inspect release and task records
- run: ['grep', '-rl', '20261129180758', 'docs/program'] — Find all artifacts for this task
- read_file: docs/program/agent/20261129180758_release-audit-a-user-running-the-documen.md — See what the sibling audit delivered and how it recorded findings
- read_file: docs/program/tasks/20261129180758_release-audit-how-a-task-run-starts-stop.json — Read this task's recorded state and metadata
- run: ['ls', 'docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o'] — List the release record directory for this release
- read_file: docs/program/specs/20261129032428_release-audit-user-observable-behaviour-.md — Read the closely related earlier audit spec in this repository
- read_file: docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o/audit.md — Read the current release audit to see its structure and whether this task extends it
- read_file: docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o/release.json — See the release record and its change description
- run: ['ls', 'src/forgel', 'tests'] — Map engine modules and the test suite
- run: ['wc', '-l', 'src/forgel/tasks.py', 'src/forgel/controller.py', 'src/forgel/daemon.py', 'src/forgel/model.py', 'src/forgel/release_train.py', 'src/forgel/coding_agent.py', 'src/forgel/runtime_model.py'] — Gauge module sizes before reading
- run: ['grep', '-n', 'class \\|def test_', 'tests/test_tasks.py'] — See task lifecycle test coverage
- run: ['grep', '-n', 'class \\|def test_', 'tests/test_controller.py'] — See controller test coverage
- run: ['grep', '-n', 'def test_', 'tests/test_daemon.py'] — See daemon test coverage
- run: ['grep', '-n', 'def test_', 'tests/test_model.py', 'tests/test_release_train.py'] — See model and release train test coverage
- read_file: docs/program/agent/20261128234052_release-audit-the-release-ships-unreview.md — Read the earlier task that addressed the same process-defect finding
- read_file: src/forgel/tasks.py — Audit task state model, queue and retry behaviour
- run: ['grep', '-n', 'def \\|STATUS\\|status', 'src/forgel/tasks.py'] — Outline tasks module symbols and status handling
- read_file: src/forgel/tasks.py — Read retry, restart, scheduling and cancellation logic
- read_file: src/forgel/tasks.py — Read cancellation and commit behaviour
- run: ['grep', '-n', 'def \\|peak\\|pause\\|blocked\\|retry\\|dormant\\|next_at', 'src/forgel/daemon.py'] — Outline daemon unattended behaviour
- read_file: src/forgel/daemon.py — Read project state derivation including blocked and retry states
- read_file: src/forgel/daemon.py — Read the unattended run loop, queue advance, dormancy, pause and retry wait
- read_file: src/forgel/daemon.py — Read peak hold, model failure handling and retry scheduling in task run
- read_file: src/forgel/peak.py — Read peak-hour policy hold reason behaviour
- read_file: src/forgel/model.py — Audit model request shape, retry policy and error handling
- run: ['grep', '-n', 'def \\|class \\|retry\\|empty\\|cost\\|usage\\|cached', 'src/forgel/model.py'] — Outline model module symbols
- read_file: src/forgel/model.py — Read request retry, bridge, usage and client construction
- read_file: src/forgel/model.py — Read usage counter, scripted client and client construction
- read_file: src/forgel/costs.py — Audit recorded run cost (calls and tokens incl cache share)
- run: ['grep', '-rn', 'cached_input\\|cache_hit_tokens\\|model_calls\\|input_tokens\\|usage', 'src/forgel/coding_agent.py', 'src/forgel/state.py', 'src/forgel/documents.py'] — Find where a run's cost is written
- run: ['grep', '-n', 'def \\|PUBLISH\\|accepted\\|audit', 'src/forgel/release_train.py'] — Outline release train gate, version and audit handling
- read_file: src/forgel/release_train.py — Read version computation and base discovery
- read_file: src/forgel/release_train.py — Read release advance gating: acceptance, audit freshness, publication
- read_file: src/forgel/release_train.py — Read audit pass/blocking decision and finding routing
- read_file: src/forgel/release_train.py — Read publication: tag creation, immutability, release report version
- run: ['grep', '-rn', 'status_history\\|history\\|previous_status\\|state_history\\|transitions', 'src/forgel/tasks.py', 'src/forgel/daemon.py', 'src/forgel/coding_agent.py', 'src/forgel/state.py', 'src/forgel/ledger.py'] — Check whether a task's passed states are recorded
- run: ["grep", "-rn", "task_status\\|status.*pending\\|status.*review", "src/forgel/state.py", "src/forgel/ledger.py"] — Look for task state recording outside the task file
- read_file: docs/program/agent/20261123213155_release-audit-the-session-does-not-refre.state.md — See whether a run records its passed states
- run: ['grep', '-rn', 'attempt_history\\|"state"\\|state.md', 'src/forgel/coding_agent.py'] — Find how run state and attempts are persisted
- run: ['grep', '-rln', '## Findings\\|finding', 'docs/program/agent'] — Find reports that recorded audit findings as an artifact
- run: ['grep', '-rln', 'engine-behaviour', 'docs', 'src', 'tests'] — Find all references to the behaviour announcement
- run: ['wc', '-l', 'docs/program/agent/20261129180758_release-audit-how-a-task-run-starts-stop.transcript.jsonl'] — Check whether this task already has prior attempt turns
- run: ['grep', '-c', 'step', 'docs/program/agent/20261129180758_release-audit-how-a-task-run-starts-stop.transcript.jsonl'] — Count recorded steps in this task transcript
- read_file: docs/program/agent/20261129180758_release-audit-how-a-task-run-starts-stop.transcript.jsonl — Check for earlier attempts or a handoff in this task's transcript
- read_file: CHANGELOG.md — Read the release announcement being audited
- run: ['grep', '-rn', 'append_event(', 'src/forgel'] — Find durable events recorded for task state changes
- run: ['grep', '-rn', 'status=\\"review\\"\\|status=\\"blocked\\"\\|status=\\"done\\"', 'src/forgel'] — Find where the task status transitions are written
- read_file: src/forgel/task_review.py — Read QA/review/acceptance event recording
- read_file: src/forgel/daemon.py — Read task state event recording in the daemon
- run: ['grep', '-rn', 'def resume\\|resume_task\\|task_resume\\|"resume"', 'src/forgel'] — Find resume operation availability
- run: ["grep", "-rn", "def cancelled\\|cancelled(", "src/forgel/specs.py"] — Check how cancelled requirements are refused on work paths
- run: ['grep', '-rn', 'cancelled', 'src/forgel/specs.py'] — Check cancelled requirements refusal logic
- read_file: src/forgel/client_cli.py — Read the resume daemon command in the client
- run: ['grep', '-rn', 'task_retry\\|task_restart\\|task_resume\\|def task_', 'src/forgel/runtime_ops.py', 'src/forgel/agent.py', 'src/forgel/chat.py'] — Find task-level resume/retry/restart operations
- read_file: src/forgel/specs.py — Read the cancelled requirements document marker and refusal helper
- run: ['grep', '-rn', 'resume', 'docs/program/commands.md', 'docs/program/decisions.md', 'src/forgel/runtime_ops.py', 'src/forgel/control.py', 'src/forgel/control_flow.py'] — Understand whether resume is a task-level operation
- read_file: docs/program/commands.md — Read the documented command surface for task operations
- run: ['grep', '-rn', 'resume', 'README.md', 'docs', 'src/forgel/agent.py', 'src/forgel/prompts.py', 'src/forgel/runtime_model.py'] — Find the announced meaning of resume for tasks
- run: ['grep', '-rn', 'release_class', 'src/forgel'] — Find how the release class (patch/minor/major) is chosen
- run: ['grep', '-rn', 'mark_cancelled\\|accept_task\\|await_acceptance', 'src/forgel'] — Find cancellation marking and acceptance flow call sites
- read_file: src/forgel/runtime_ops.py — Read cancel, retry and restart runtime operations
- read_file: src/forgel/task_review.py — Read acceptance recording and final states
- read_file: src/forgel/task_review.py — Read the acceptance wait and task completion flow
- read_file: src/forgel/daemon.py — Read failure event recording for the task lifecycle trail
- read_file: src/forgel/coding_agent.py — Read coding agent run event recording
- read_file: src/forgel/coding_agent.py — Read the coding agent run event payload
- read_file: src/forgel/task_qa.py — Read QA event recording for the lifecycle trail
- read_file: docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o/plan.md — Read the release plan for this audit task's intent
- run: ['grep', '-rn', 'def task_command\\|def task(\\|def render_task\\|"result"\\|acceptance\\|events(', 'src/forgel/client_cli.py', 'src/forgel/render.py', 'src/forgel/console.py'] — Check what a person can read about a task's recorded state and history
- read_file: src/forgel/client_cli.py — Read task command output shape
- read_file: src/forgel/client_cli.py — Read status command event/history output
- run: ['grep', '-rn', 'peak_defer\\|peak_override\\|peak_policy\\|peak_next_off', 'src/forgel/locales'] — Check the stated hold message content
- read_file: src/forgel/control.py — Read pause/resume state handling
- run: ['grep', '-rn', 'Bridge\\|bridge', 'tests'] — Check test coverage for the external driver path
- run: ["grep", "-rn", "defer_message\\|should_defer\\|is_paused\\|set_paused\\|task retry at", "tests"] — Check test coverage for peak hold, pause and readable retry time
- run: ['grep', '-n', 'Bridge\\|bridge', 'tests/test_model.py', 'tests/test_peak.py', 'tests/test_controller.py', 'tests/test_daemon.py'] — Check unit coverage for bridge and peak hold
- read_file: tests/test_peak.py — Read peak tests to audit the stated hold behaviour
- run: ['grep', '-rn', 'UsageCounter\\|cache_hit_tokens\\|prompt_cache\\|cache_tokens', 'tests/test_model.py', 'tests/test_coding_agent.py', 'tests/test_tokens.py'] — Check coverage of recorded call and token cost including cache share
- run: ["grep", "-rn", "Model calls\\|provider_input_tokens\\|cache hit", "tests/test_coding_agent.py"] — Check that a run's record includes model calls and tokens
- run: ['grep', '-rnI', 'UsageCounter\\|cache_hit_tokens\\|cache_tokens\\|prompt_cache_hit', 'tests'] — Find tests for recorded token cost and cache share
- run: ["grep", "-rnI", "provider_input_tokens\\|model_calls\\|Model calls", "tests"] — Find tests asserting a run's recorded cost
- search_files: is_paused|set_paused|paused @ tests — Find pause/resume coverage
- search_files: mark_cancelled|not accepted for work|cancelled at the top @ tests — Find interruption marking and refusal coverage
- read_file: tests/test_model.py — Read existing model tests to find gaps in announced behaviour coverage
- read_file: tests/test_daemon.py — Read infrastructure failure handling test
- read_file: tests/test_daemon.py — Read daemon test setup for reuse in new tests
- read_file: tests/test_release_train.py — Read the version rule test
- read_file: tests/test_daemon.py — Read peak hold and release work tests
- search_files: task_cancel|task_retry|task_restart|cancelled at the top|CANCEL_MARKER @ tests — Find coverage of interruption and resume/retry/restart operations
- search_files: project_state|task blocked|task retry at|retry_after @ tests — Find coverage of readable blocked and retry states
- read_file: tests/test_runtime_ops.py — Read task retry/restart any-status coverage
- read_file: tests/test_runtime_ops.py — Read cancellation marking and refusal coverage
- run: ['grep', '-n', 'ModelMessage(', 'src/forgel/coding_agent.py'] — Check how the role and conversation are sent to the model
- run: ['grep', '-n', 'ModelMessage(', 'src/forgel/controller.py', 'src/forgel/agent.py'] — Check role and conversation construction in other stages
- read_file: src/forgel/daemon.py — Read how a done task moves through QA, review and acceptance
- read_file: src/forgel/coding_agent.py — Read how the agent's own result sets the task status
- run: ['grep', '-n', 'task_qa\\|task_review\\|task_accept', 'src/forgel/config.py'] — Check defaults for checks, review and acceptance
- read_file: src/forgel/daemon.py — Read the retry/backoff decision after a failure
- read_file: src/forgel/daemon.py — Read controller decision retry scheduling
- run: ['grep', '-rn', 'retry_after', 'src/forgel'] — Find where the next retry time and increasing waits are set
- read_file: src/forgel/daemon.py — Read the controller-unavailable retry scheduling
- run: ['grep', '-rn', 'next_at\\|backoff\\|retry_moment\\|retry_times\\|waiting_pending', 'src/forgel/daemon.py', 'src/forgel/tasks.py', 'src/forgel/controller.py'] — Verify whether failed-task retry scheduling with increasing waits exists
- run: ['grep', '-rn', 'retry\\|attempts\\|wait', 'src/forgel/daemon.py'] — Trace failure retry timing in the daemon
- read_file: tests/test_tasks.py — Read the delayed task retry test and what sets the retry time
- read_file: tests/test_daemon.py — Read the next retry wait test
- run: ['grep', '-n', 'backoff\\|retry_after\\|retries\\|schedule\\|every attempt\\|wait longer', 'src/forgel/agent.py', 'src/forgel/controller.py', 'src/forgel/prompts.py', 'src/forgel/coding_agent.py'] — Check whether retry scheduling is described to the agents
- run: ['grep', '-n', 'ModelError\\|infrastructure\\|infra', 'src/forgel/coding_agent.py', 'src/forgel/daemon.py'] — Trace model-failure handling into infrastructure interruption
- read_file: src/forgel/coding_agent.py — Read the model-failure interruption path and recorded stop point
- read_file: src/forgel/daemon.py — Read how infrastructure failures are treated as interruptions
- search_files: operation="retry"|operation=\"run_task\"|Decision\( @ tests/test_daemon.py — Find controller decisions exercised in tests
- search_files: operation="retry" @ tests — Find tests relying on immediate retry after a controller decision
- search_files: controlling agent stopped|controller_stopped|try again later|no model is configured for the controlling @ tests — Find tests expecting a failed task after controller unavailability
- read_file: tests/test_free_text_spec.py — Check the expected status when the controlling agent is unavailable
- read_file: tests/test_task_review.py — Check the expected status when the controlling agent is unavailable
- read_file: src/forgel/daemon.py — Read controller retry/rework actions and their scheduling
- run: ['grep', '-n', 'def task_action\\|TASK_ACTIONS\\|retry', 'src/forgel/controller.py'] — Read controller operation to action mapping
- run: ['grep', '-rn', 'retry\\|backoff\\|RELEASE_RETRY\\|PUSH_RETRY', 'src/forgel/config.py', 'src/forgel/limits.py', 'src/forgel/daemon_config.py'] — Find an existing retry/backoff setting to reuse
- read_file: src/forgel/controller.py — Read controller retry guidance to align with behaviour
- read_file: src/forgel/config.py — Read the retry backoff setting definition
- read_file: src/forgel/config.py — Read how retry backoff is configured
- run: ['grep', '-rn', 'retry_backoff\\|TASK_RETRY_BACKOFF', 'src', 'tests', 'docs', 'README.md'] — Find all uses of the task retry backoff setting
- read_file: src/forgel/console.py — See what a person can read about a task's state after the fact
- read_file: src/forgel/daemon.py — Read daemon imports before editing
- search_files: operation="task_retry"|operation="run_task" @ tests — Find controller task_retry decisions in tests
- read_file: src/forgel/controller.py — Read controller action mapping for retry
- edit_file: src/forgel/daemon.py — Give a failed task a recorded next attempt with an increasing wait
- edit_file: src/forgel/daemon.py — Add the increasing-wait helper used by the retry decision
- read_file: tests/test_daemon.py — Read the failed-task fixture to reuse it in the new retry test
- read_file: tests/test_daemon.py — Check test imports before adding the retry scheduling test
- edit_file: tests/test_daemon.py — Import the readable project state for the retry scheduling test
- edit_file: tests/test_daemon.py — Pin the increasing retry wait and the readable next attempt time
- edit_file: tests/test_model.py — Import the pieces the announced model behaviour needs
- edit_file: tests/test_model.py — Pin the one-answer request, the external driver path and the recorded run cost
- run: ['python3', '-m', 'unittest', 'tests.test_model', 'tests.test_daemon'] — Verify the new model and retry-scheduling tests pass
- read_file: tests/test_release_train.py — Read the release train test fixture to add an immutability test
- read_file: tests/test_release_train.py — Read the release fixture helper used by publication tests
- read_file: tests/test_release_train.py — Read what a passing publication asserts, to model the immutability test
- read_file: src/forgel/release_train.py — Read how a failed repository finalization is recorded
- edit_file: tests/test_release_train.py — Pin that a published tag is never moved by a later release
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves'] — Verify the immutability test
- edit_file: tests/test_release_train.py — Assert the published tag stays put and the later change gets a new version
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves'] — Verify the revised immutability test
- run: ['grep', '-n', 'ModelError\\|infrastructure\\|model call failed', 'tests/test_coding_agent.py'] — Check coverage of the model-failure interruption in a run
- run: ['grep', '-n', 'def test_', 'tests/test_coding_agent.py'] — List coding agent tests
- read_file: tests/test_coding_agent.py — Read the cost recording test
- read_file: tests/test_coding_agent.py — Read the agent event cost test
- edit_file: tests/test_model.py — Pin that a refused or failed response is asked for again
- edit_file: tests/test_coding_agent.py — Pin that the run record carries model calls, provider tokens and cache share
- run: ['python3', '-m', 'unittest', 'tests.test_model', 'tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share'] — Verify the new model and run-cost tests
- edit_file: tests/test_daemon.py — Import the pause switch for the unattended behaviour tests
- edit_file: tests/test_daemon.py — Pin pause/resume and queue-draining unattended behaviour
- run: ['python3', '-m', 'unittest', 'tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work', 'tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty'] — Verify pause/resume and queue draining tests
- run: ['grep', '-n', 'def test_\\|task_accept\\|await_acceptance\\|acceptance', 'tests/test_task_review.py'] — Check completion order and acceptance policy coverage
- read_file: tests/test_tasks.py — Read task test setup before adding the blocked state test
- read_file: tests/test_tasks.py — Read the project state test to add the blocked case beside it
- edit_file: tests/test_tasks.py — Pin that held work is awaiting a decision and the project state says so
- edit_file: tests/test_tasks.py — Keep the blocked-state assertion robust
- run: ['python3', '-m', 'unittest', 'tests.test_tasks', 'tests.test_model', 'tests.test_daemon'] — Verify the task, model and daemon changes together
- run: ['grep', '-rn', 'TASK_QA\\|TASK_REVIEW\\|task_qa\\|task_review', 'README.md', 'docs', 'src/forgel/templates/env.local.example'] — See whether disabling checks and review is a documented supported mode
- read_file: src/forgel/templates/env.local.example — See how the check/review switches are documented
- write_file: docs/engine-behaviour-audit.md — Record the area-by-area delivery audit and the one closed difference
- edit_file: docs/engine-behaviour-audit.md — Keep the state-history claim exactly what the record holds
- edit_file: docs/engine-behaviour-audit.md — State where the next attempt time is readable precisely
- edit_file: docs/engine-behaviour.md — Make the audit record reachable from the announcement it audits
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate after the engine and test changes
- read_file: docs/engine-behaviour-audit.md — Review the audit record before finishing
- edit_file: docs/engine-behaviour-audit.md — Do not claim the release class is runtime-owned when the planner chooses it
- read_file: src/forgel/daemon.py — Review the new retry scheduling helper
- read_file: src/forgel/daemon.py — Review the retry decision edit
- read_file: src/forgel/coding_agent.py — Confirm a retried run resumes from its recorded state
- run: ['grep', '-n', 'state.md\\|unlink\\|restart', 'src/forgel/runtime_ops.py'] — Check that restart starts a task over rather than resuming old state
- read_file: src/forgel/runtime_ops.py — Read the specification rewrite and restart path
- read_file: docs/engine-behaviour-audit.md — Confirm the final audit table is intact after edits
