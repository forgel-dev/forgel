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
