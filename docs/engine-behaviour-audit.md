# Engine Behaviour Delivery Audit

**Status:** delivery audit of the five behaviour areas the current release
admits, and of the interactive session the delivered environment is used
through. Judged by reading.

## What this audit covers

The current release admits five user-observable behaviour changes beside its
installation and version-compatibility work: what a task run does, how the
engine behaves while running unattended, how it talks to the model, how a
release advances, and how a session request's file changes are proposed and
decided. `docs/engine-behaviour.md` states the agreed behaviour and acceptance
for each. The delivered environment is used through one interactive session, so
this audit also records what that session was observed to do end to end.

This document records the delivery check for those areas: for every announced
behaviour, whether the engine produces it, and where the difference was found,
how it was closed. The release's installation and version-compatibility work,
its separate change to the process description the engine gives its agents, the
separate client's own screen and keyboard work, and any behaviour of another
project are outside this audit.

A difference found here is either closed in favour of the announcement or
reported as a finding that names its area. No announced behaviour is removed or
weakened to match a weaker engine.

## How the audit was made

Each announced item was compared with what the engine does and with the record
it leaves, and the behaviour is exercised by the project's own checks. The
interactive session is additionally exercised as a whole: one continuous
session is driven through the engine's own live command over a real project,
with its model requests answered through the engine's file bridge, and one
observation per behaviour is recorded in section 6. `tests/test_e2e.py` runs
that demonstration with the rest of the declared environment gate, so a
regression in any recorded behaviour turns the project's own verification red
instead of passing unnoticed. The evidence below names the behaviour and the
check that exercises it. Where the release's wording and the engine's recorded
wording differ, they were read as the same thing: *waiting* is the engine's
`pending`, *accepted* is a task whose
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
- Area 5, proposed file changes and the owner's decision: delivered as
  announced.
- Interactive session: delivered; one continuous session was observed to
  produce every behaviour recorded in section 6. The recorded run was extended
  so the reopened session carries an undecided change, an earlier decision that
  reports its recorded outcome, and a message held by that outstanding decision.
  The evidence also states what the engine proves here and what remains the
  separate client's own proof. One difference in failure handling was found and
  closed: an unreadable answer now ends the request with the cause and the next
  step instead of continuing without an outcome.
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

## 5. Proposed file changes and the owner's decision

| Announced behaviour | Result | Evidence |
|---|---|---|
| An answer that would change the project's files states each change as its own proposal before anything is applied, naming the file with its nature and showing the added and the removed content distinguishably; a request that only asks a question or reads state produces no proposal. | Confirmed | The session's file-change outcome becomes one proposal per declared file, in the order the answer named them, each with its change and its added and removed lines, and nothing is written while a proposal awaits its decision; an answer with no file change produces none. Exercised by the proposal checks and by the recorded session in section 6. |
| While a proposal is undecided nothing is applied and the request is not reported as done; an explicit confirmation applies exactly what that proposal showed, and the request is reported as done only once every change of it is decided. | Confirmed | The record keeps each pending proposal beside the session; a confirmation writes exactly the file and content its proposal showed, and the accepted result is recorded by the engine only after that write. A request reports `awaiting_confirmation` while a change of it is pending and its completion only after the last decision. Exercised by the confirm-exactly check, the per-change decision check and the recorded session. |
| One decision covers one change, and a decision on one change never applies, discards or reports another. | Confirmed | The session's decision carries the file of its own proposal and its state; accepting the first change of an answer applied that file and left the second as it was, and rejecting the second left the accepted one in place. Exercised by the per-change decision, rejection and failed-application checks. |
| When every change of a request is decided, the request completes with the outcome of each of its changes — which files were applied and which were rejected — and a request one of whose changes failed is not reported as done. | Confirmed | The completion event names every change of the request with its decision and the state of its file; the recorded run named the accepted and the rejected change, and a failed application completed the request as failed with every change named. Exercised by the per-change decision, failed-application and recorded-session checks. |
| A rejection applies nothing, is a normal outcome and the session continues; a repeated decision changes nothing, applies nothing twice and reports the outcome already recorded. | Confirmed | A rejection records its outcome without writing, and a second decision on a decided proposal reports the recorded outcome and changes no file. Exercised by the rejection, repeated-decision and recorded-session checks. |
| A pending proposal remains readable and decidable after a client restarts, a message sent while a decision is outstanding is answered afterwards, an outdated proposal applies nothing and a fresh one is shown, and a failed application keeps the session open and reports the file as it actually is. | Confirmed | The pending proposals are reloaded from the session record, a message sent while a change awaited its decision was held and answered after the decisions were taken, an outdated one is reported and replaced by a fresh proposal, and a failed write keeps the session open with the real state of the file. Exercised by the restart, held-message, outdated-proposal and failed-application checks. |
| The engine applies, checks and records the accepted result itself, and a scripted command keeps its previous outcome. | Confirmed | Applying, reporting and recording stay in the engine; the scripted command keeps its previous outcome and produces no proposal. Exercised by the recorded-acceptance check and the scripted-command checks. |

## 6. Interactive session, recorded from one continuous run

The observation below was produced by one run of the project's own session
gate — `tests/e2e/run_session_e2e.py`, declared as an `e2e` command in
`environment.yaml` and executed by `tests/test_e2e.py`. It drove the real live
session command for one project, answered its model requests through the file
bridge, and restarted it once with an undecided change still waiting. Each line
names what that run observed; the gate's named checks cover exactly these
observations and it fails when any of them does not hold.

| Behaviour | Observed in the recorded run | Result |
|---|---|---|
| An answer arrives in live pieces before it ends, and the finished answer contains every piece. | 22 live pieces; the assembled text was 10,940 characters and equalled the answer exactly. | Confirmed |
| The end of an answer is reported separately, and no piece arrives after it. | One outcome, `completed`, after the last piece; no event of that answer followed it. | Confirmed |
| A message submitted while an answer is in progress is answered after that answer, in submission order, with nothing merged. | The message was accepted during the first answer, its first work came after that answer's outcome, and it produced its own answer unchanged. | Confirmed |
| A long and a short request are handled the same way. | 7,501 and 25 characters, both completed and answered in full; neither was rejected or shortened. | Confirmed |
| A request is accepted without truncation, its line breaks and formatting intact. | The 7,501-character multi-line message reached the work unchanged and read back unaltered from the recorded conversation. | Confirmed |
| An answer in progress can be interrupted; its delivered part stays readable, marked interrupted, and the session stays ready. | Interrupted after 477 of the 15,625 characters had been delivered live; the delivered part was kept with the interrupted mark at its place, and the next request was answered normally. | Confirmed |
| Every action appears as it begins, naming its target, in the order it happened. | `running` on `README.md`, then `running` on `missing.py`, in that order. | Confirmed |
| Each action's state moves to its outcome, and failed actions are distinguishable. | `README.md` completed; `missing.py` failed with its reason; each begin and finish shared one step name. | Confirmed |
| A failed action does not end the session. | The answer continued after the failed action and completed. | Confirmed |
| Actions and their outcomes stay in the recorded conversation, beside the answer, in their original order. | A completed `README.md` record, a failed `missing.py` record with its reason, then the answer, in that order. | Confirmed |
| A proposed change appears before it is applied, naming the file, with added and removed content distinguishable. | One answer raised two proposals, in order: `app/greeting.py` created with its added lines and `README.md` modified with added and removed lines. | Confirmed |
| Nothing changes until a decision; accepting applies the change, rejecting leaves the file as it was, and the session says which happened. | Both files were unchanged while their changes awaited a decision; the accepted change applied its file exactly and the rejected one left its file unchanged, each decision stating its outcome. | Confirmed |
| Recording the same decision twice leaves the file content as it was after the first decision. | The second decision on the accepted change reported the recorded outcome and both files stayed identical. | Confirmed |
| Each change of one answer is decided on its own, and a decision on one never applies or discards another. | The session showed two proposals for the one request; accepting the first applied `app/greeting.py` and left `README.md` as it was, and rejecting the second left the accepted file in place. | Confirmed |
| The request completes with an outcome naming each of its changes. | Its completion named `app/greeting.py` accepted and applied and `README.md` rejected and unchanged. | Confirmed |
| After a restart the earlier conversation is readable in its original order. | All 19 recorded turns — messages, answers, actions, an interrupted answer and the decisions — read back unchanged after the restart, the interrupted answer still marked. | Confirmed |
| After a restart, a change left undecided when the session ended is offered again unchanged and can still be decided. | `docs/changes.md` was proposed with its added lines and left unwritten when the first session ended; after the restart the same proposal was shown again with the same added lines and no file on disk, and confirming it wrote exactly them and completed the request. | Confirmed |
| After a restart, a change decided earlier reports its recorded outcome instead of being applied a second time. | Repeating the accepted greeting decision after the restart reported its recorded accepted outcome without applying it, and the file kept the content of its single application. | Confirmed |
| A message sent while a change awaits its decision is held and answered once that decision is settled. | The message was accepted while the reopened proposal still awaited its decision; its first work came after that request completed and its answer arrived in full. | Confirmed |
| A message after a restart is answered in the same context and appended without altering earlier entries. | The continuation's request carried the earlier messages and decisions, and the 22 earlier turns were unchanged with the new message and answer appended. | Confirmed |
| Earlier history stays readable while a new answer is produced. | All 22 earlier turns were readable while the continuation was answering. | Confirmed |
| A failure of the work behind the session leaves the session open, states the cause and the next step, and keeps the earlier dialog intact. | The refused request ended `failed` with its cause and the next step, and every earlier turn was intact; the session checks observe the same for an unavailable model, a model timeout and an answer that cannot be read. Exercised by the recorded run and by the unavailable-model, timeout and unreadable-answer checks. | Confirmed |
| After such a failure the next message is accepted and answered normally. | The following message completed and delivered its answer. | Confirmed |
| One continuous session exercises the whole set in order. | The outcomes, in order: `r1:completed`, `r2:completed`, `r3:interrupted`, `r4:completed`, `r5:awaiting_confirmation`, `r5:completed`, `r6:awaiting_confirmation`, `r6:completed`, `r7:awaiting_confirmation`, `r7:completed`, `r8:completed`, `r9:completed`, `r10:failed`, `r11:completed`. | Confirmed |

**What this evidence proves, and what remains the client's own proof.** The run
proves the engine side of one continuous session: an answer read piece by piece
while input is accepted, actions and their outcomes in order, file changes
proposed and decided inside the session, an interruption that keeps its
delivered part, a reopened session that restores its dialog and an undecided
change, and a model failure that leaves the session open with its cause and next
step. It does not prove the separate client's screen, keyboard handling,
marked-up rendering, installer or release: those belong to the client project
and remain that project's own proof. This repository delivers the session
behaviour a client reads and drives; whether that client presents it faithfully
is judged there, not here.

The differences this section closed are recorded in the notes below the area
tables: an action was reported only when it finished, a session did not keep
what it delivered as its own conversation record, an unreadable answer could
keep a request running without an outcome, and the recorded run decided every
change before it ended so nothing showed the owner returning to a change that
still waited. All are exercised by the session checks in the suite, and the
recorded run above exercises the reported actions, the kept and marked
interrupted answer, the refused model and the undecided change carried across a
restart.

**Closed difference: actions were reported only when they finished.** The
earlier session reported one event for an action after it had already run, so
the person could not see what the agent was working on while it worked, and a
failed action was not distinguishable before its result. The session now
reports each action when it begins, naming its target, and again when it
finishes as completed or failed with the reason.

**Closed difference: the session's own record did not keep what it delivered.**
The earlier session left the whole answer in the conversation even when it was
interrupted part-way, and the conversation it restored left out the reported
actions. The session now records exactly the answer it delivered, marks a
delivered part that was interrupted, and the restored conversation keeps
messages, answers, actions and decisions in the order they happened.

**Closed difference: an unreadable answer could keep a request running without
an outcome.** A model that repeatedly returned an empty reply or one that could
not be shown left the request without an outcome, so the session could not say
what happened or take the next message. The request now ends as `failed` after
the corrections, with the cause and the next step, and the session answers the
next message normally.

**Closed difference: the recorded run carried no undecided change across a
restart.** The engine already kept an undecided proposal with its session and
decided it once, but the single recorded run decided every change before it
ended, so the evidence never showed the owner returning to a change that was
still waiting. The run now ends a session with an undecided change, shows the
same proposal offered again on reopening and applied exactly on confirmation,
shows an earlier decision reporting its recorded outcome instead of applying a
second time, and shows a message held by that outstanding decision answered once
it was settled. The session checks cover the same behaviour on their own.

## Delivered against announced, area by area

A reader can compare each area above with `docs/engine-behaviour.md` and the
release's change description: every announced behaviour has a confirmed
delivery, every recorded session behaviour names what was observed, and the
differences found were closed in favour of the announcement. Nothing announced
was removed or weakened.
