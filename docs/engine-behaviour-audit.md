# Engine Behaviour Delivery Audit

**Status:** delivery audit of the four behaviour areas the current release
admits. Judged by reading.

## What this audit covers

The current release admits four user-observable behaviour changes beside its
installation and version-compatibility work: what a task run does, how the
engine behaves while running unattended, how it talks to the model, and how a
release advances. Its change description in `CHANGELOG.md` announces them, and
`docs/engine-behaviour.md` states the agreed behaviour and acceptance for each.

This document records the delivery check for those four areas: for every
announced behaviour, whether the engine produces it, and where the difference
was found, how it was closed. The release's installation and
version-compatibility work, its separate change to the process description the
engine gives its agents, the separate client and any behaviour of another
project are outside this audit.

A difference found here is either closed in favour of the announcement or
reported as a finding that names its area. No announced behaviour is removed or
weakened to match a weaker engine.

## How the audit was made

Each announced item was compared with what the engine does and with the record
it leaves, and the behaviour is exercised by the project's own checks. The
evidence below names the behaviour and the check that exercises it. Where the
release's wording and the engine's recorded wording differ, they were read as
the same thing: *waiting* is the engine's `pending`, *accepted* is a task whose
record carries the accepted decision, and *held back* is the engine's `blocked`.
*Resume* is the engine's retry of the recorded work: the specification and the
recorded run are kept, so the next attempt continues from where it stopped;
*restart* rewrites the requirements first and starts over.

## Result

- Area 1, task run lifecycle: delivered as announced.
- Area 2, unattended engine behaviour: one difference found and closed — a
  retried task now records its next attempt on the task's own backoff ladder,
  so each later attempt waits longer and the time is readable. The rest is
  delivered as announced.
- Area 3, model communication: delivered as announced.
- Area 4, release advance: delivered as announced.
- No announced behaviour was removed or weakened, and no finding is left open.

## 1. Task run lifecycle

| Announced behaviour | Result | Evidence |
|---|---|---|
| A task is in exactly one of waiting, running, review, held back, accepted, failed or cancelled at a time; accepted, failed and cancelled are the only final states; the states it passed through stay readable. | Confirmed | A task record carries one status value at a time. The record keeps when it was created, started and finished, and its result keeps the current failure, QA, review and acceptance; the durable ledger keeps every stage event of the run. The current state and the recorded history are visible through the task and status views. Exercised by the task state and project state checks. |
| A project works on one task at a time, its other tasks wait, and a finished or interrupted task does not delay the next waiting task. | Confirmed | The queue is ordered and a project takes one runnable task at a time; cancelled work leaves the working list and a finished task no longer blocks the queue. Exercised by the task ordering, cancellation and queue-draining checks, including the check that a project takes its next queued task until the queue is empty. |
| Completion runs the task's own checks, then an independent review finding the change acceptable, then acceptance; automatic acceptance completes a task with nobody present; a task left to a person stays in review until the decision is recorded; a task failing its checks or review does not complete. | Confirmed | The post-agent pipeline runs the task checks, then the independent review, and only a green review reaches acceptance; automatic acceptance records the decision, while a task parked for a person stays in review until the decision is recorded. A failing check or review fails the task instead of completing it. Exercised by the QA, review, acceptance-order, automatic-acceptance and parked-acceptance checks. |
| Interrupting a running task stops it, takes it out of the project's working task list, marks it interrupted at the top of its own requirements, makes those requirements refused on every later work path, and keeps the work it already produced for the audit of the change set. | Confirmed | Cancelling stops the task and marks its requirements document at the top; the marked document is refused by every operation and by the daemon even when the status alone does not say cancelled; the record keeps the commit range the task already produced. Exercised by the cancellation, refusal and marked-document checks. |
| Resume, retry and restart are available from a task's requirements while the task is waiting, running, in review, held back and finished; the engine locks a task against none of them; the resulting state is visible. | Confirmed | Retry requeues a task in any status and keeps its specification and recorded run, so it resumes; restart rewrites the requirements and starts over; both accept a running, review, blocked or finished task and the new state is visible. An interrupted process is resumed from its recorded run state. Exercised by the any-status retry and restart checks and the interrupted-run recovery check. |

## 2. Unattended engine behaviour

| Announced behaviour | Result | Evidence |
|---|---|---|
| With nobody present, the engine takes the projects with waiting work, advances one step at a time, works through a project's queue until it is empty, and then waits; a project with nothing left to do is not picked up again until new work arrives. | Confirmed | The loop advances one runnable task or release step per pass, takes the project's next queued task on the next pass, and idles when nothing is runnable; a finished project is not advanced again. Exercised by the single-step, queue-draining and finished-project checks. |
| The engine can be paused and resumed; while paused it starts no new work, and resuming lets new work start again. | Confirmed | Pause is a durable switch shared by the daemon, the client and the other entry points; a paused pass starts no task, and clearing the pause lets the next pass run one. Exercised by the pause/resume check. |
| When the peak-hour policy holds paid model work, the hold states the policy, the time the cheap window closes and how to override the policy. | Confirmed | The hold reports the model and the peak windows, the moment the window closes and how long that is, and the override; the peak status view states the active policy and the next cheap window. Exercised by the peak-window and deferral checks and the daemon deferral check. |
| A task that failed is retried on its own schedule with increasing waits, and the time of the next attempt is readable. | Confirmed — difference closed | A failure the controlling agent retries now records the next attempt on the task's own backoff ladder: the ladder is a list of increasing waits, later attempts move one rung further, and the recorded moment is readable in the task record and reported by the project state as the retry time. A manual retry clears the wait. Exercised by the increasing-wait check, the delayed-retry check and the retry settings check. |
| Work the engine cannot place is not dropped: it is held back awaiting a decision, and the project's state says so. | Confirmed | Work the engine cannot place is stored as blocked with the reason and stays in the blocked set awaiting a decision; the project state reports it as blocked. Exercised by the blocked-state check and the controller's block decisions. |

**Closed difference: the failed-task retry schedule.** The earlier engine
handed a retried failure back to the queue immediately: it recorded no next
attempt and no increasing wait, so the announcement's schedule was not
delivered even though the store already supported a delayed retry. The retry
decision now records the next attempt from the task's configured backoff
ladder, each later attempt moves one rung further, and the project state
reports the retry time. A manual retry still starts immediately and clears the
recorded wait.

## 3. Model communication

| Announced behaviour | Result | Evidence |
|---|---|---|
| The engine asks for one answer, sends the role and the conversation it wants answered, accepts a single text reply and works from it without the model calling tools. | Confirmed | A request carries the role and the conversation as ordered role-tagged messages and accepts one reply; the reply is consumed as text. Native tool calls are optional and are used only when a stage asks for them; no stage requires the model to call a tool. Exercised by the text-answer check and the existing model-request checks. |
| A deployment chooses where the model is reached and with which credentials, and a run served by a driver outside the engine completes while spending no paid model budget. | Confirmed | The endpoint, credentials and model name come from the deployment's configuration and secret store. A local run can use the file bridge instead: the engine writes the request and waits for the answer supplied outside it, without a provider credential or a paid call. Exercised by the external-driver check. |
| Each of no connection, a refused or failed response, an unreadable response and an empty answer is asked for again before the engine gives up; giving up ends the run as an infrastructure interruption handed to the controlling agent, with no fault recorded against the task's change and the recorded state still saying where the run stopped. | Confirmed | A dropped or refused connection, a retryable failed response, an unreadable body and an empty answer are each asked for again; when the attempts are exhausted the run stops with a model failure. The run records that failure as infrastructure, keeps the recorded state and transcript up to the stop, and the failure is handed to the controlling agent rather than recorded as a code fault. Exercised by the retry checks, the empty-answer and unreadable-answer checks, and the infrastructure-failure check. |
| The record of a run carries the number of model calls made and the tokens the provider reported, including the share served from its cache. | Confirmed | The run record keeps the number of model calls, the reported input and output tokens, and the cache hit and miss tokens; the same figures are written to the durable run event and the run report. Exercised by the run-record cost check and the run event cost check. |

## 4. Release advance

| Announced behaviour | Result | Evidence |
|---|---|---|
| Nothing is published while any task of the release is not accepted; nothing is published before the whole change set has been audited; a release without its audit is not published. | Confirmed | The train advances a release only when every active task is done and accepted, then audits the whole change set; a release with no audit available does not publish. Exercised by the waiting, audit-required and publish-after-audit checks. |
| The computed position advances the patch position for a change carrying only fixes, the minor position for new behaviour, and a major release starts the first major line and opens a new major line afterwards; a compatibility-breaking change made before the first product release still advances the minor position. | Confirmed | The version is computed from the repository's release history and the release's change description: fixes advance the patch position, new behaviour the minor position, and a major release starts at the first product version and afterwards opens a new major line. Before the first product release a compatibility-breaking change is carried as a minor change, so it advances the minor position. Exercised by the version-rule checks. |
| A published version never moves, and a change made after a release results in a new version. | Confirmed | Release history is read from the published tags and the change description, so a change after a release computes a new version; the train refuses to reuse an existing tag for a different change, and a published tag is left where it is. Exercised by the immutability check and the base-version check. |
| A critical or major finding sends the change set back through the owner of the affected stage instead of stopping the train; a failed audit without a blocking finding still publishes with its findings kept; the published version is the one the release's account of its publication names; and no version is chosen in advance by a person or assigned, promised or rewritten by an agent. | Confirmed | Only a critical or major finding is blocking; every blocking finding is routed back to work through the owning channel, while a failed audit with no blocking finding publishes with its findings kept in the audit report. The release report records the version the publication names; the version number is computed by the runtime from the release history and the change description, and no person or agent assigns, promises or rewrites one. Exercised by the finding-routing, non-blocking-audit and release-record checks. |

## Delivered against announced, area by area

A reader can compare each area above with `docs/engine-behaviour.md` and the
release's change description: every announced behaviour has a confirmed
delivery and the one difference found was closed in favour of the
announcement. Nothing announced was removed or weakened.
