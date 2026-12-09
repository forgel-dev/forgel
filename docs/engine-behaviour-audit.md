# Engine Behaviour Delivery Audit

**Status:** delivery audit of the five behaviour areas the current release
admits, of the interactive session the delivered environment is used through, of
the engine's own console session, and of how the parameterized command surface
behaves beside such a session. Judged by reading.

## What this audit covers

The current release admits five user-observable behaviour changes beside its
installation and version-compatibility work: what a task run does, how the
engine behaves while running unattended, how it talks to the model, how a
release advances, and how a session request's file changes are proposed and
decided. `docs/engine-behaviour.md` states the agreed behaviour and acceptance
for each. The delivered environment is used through one interactive session, so
this audit also records what that session was observed to do end to end, what
the engine's own console session does, and what a script driving the
parameterized command surface gets while such a session is open.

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
session is driven through the engine's own live command over a fresh real
project by a plain program that speaks its documented line-JSON contract, twice
— once over ordinary pipes with no terminal present, and once with the
session's input and output attached to a real terminal device (a pseudo-terminal
in raw mode), with no window or terminal emulator present — and with its model
requests answered through the engine's file bridge, and one named observation
per behaviour is recorded in section 6 for each transport. `tests/test_e2e.py`
runs that demonstration with the rest of the declared environment gate, so a
regression in any recorded behaviour turns the project's own verification red
instead of passing unnoticed. The evidence below names the behaviour and the
check that exercises it. The script surface is exercised beside a session as
well: one session is held in the middle of an answer while the documented
non-interactive commands run as a script runs them, and their outcomes and
reported content are compared with the same commands run with no session open.
The engine's own console session is exercised by the console checks: the entered
text is compared with the text the work received, the reported work lines with
the order the steps happened, each kind of failure with the statement it leaves
behind and the message that follows it, and the documented non-interactive
commands with their own result while a console session stands open at its
prompt.
Where the
release's wording and the engine's recorded wording differ, they were read as
the same thing: *waiting* is the engine's `pending`, *in review* is its
`review`, *accepted* is a task whose record carries the accepted decision,
*held back* is the engine's `blocked`, and *interrupted* is the engine's
`cancelled` task whose requirements document is marked at the top.
*Resume* is the engine's retry of the recorded work: the specification and the
recorded run are kept, so the next attempt continues from where it stopped;
*restart* rewrites the requirements first and starts over.

## Result

- Area 1, task run lifecycle: one difference found and closed — a task's
  record now keeps the states it passed through, in order and with the moment
  each was entered. A pause on a task is delivered as announced: it is a
  non-final hold on that one task, its project's other queued work keeps running
  and is reported as it is without a pause, the project's state reports the
  paused task as paused, and an accepted handover returns its paused source to
  work. One interruption record was corrected: a reviewer that produced no
  verdict is recorded as an interruption of the run that can be asked for
  again, not as an external defect of the change. The rest is delivered as
  announced.
- Area 2, unattended engine behaviour: two differences found and closed — a
  retried task now records its next attempt on the task's own backoff ladder,
  so each later attempt waits longer and the time is readable, and the
  project's state now states the reason work was held back instead of naming
  the hold alone. The rest is delivered as announced.
- Area 3, model communication: three differences found and closed — an
  unreadable or empty answer served by a driver outside the engine is now asked
  for again before the engine gives up, as it already was for a paid endpoint;
  an empty streamed answer is asked for again instead of failing at once; and
  the judgement of a call that stops transferring data is stated with its
  acceptance. The rest is delivered as announced.
- Area 4, release advance: two differences found and closed — publication now
  refuses a change set whose audit verdict is missing, unfinished or made for
  another change set, and a version that is already published is refused for a
  later change before its record or change history is touched. The published
  version and the reported release outcome are checked against each other. The
  rest is delivered as announced.
- Area 5, proposed file changes and the owner's decision: delivered as
  announced.
- Interactive session: delivered; one fresh continuous session, carried twice —
  once over pipes and once on a real terminal device — produced every named
  observation recorded in section 6, S1 to S11, each backed by exactly one
  statement of what was seen in both transports. Beside the recorded run, the
  session checks exercise the separate regions of an open session, the many-line
  and pasted input it takes without a length limit, the order of the actions it
  reports and the four kinds of failure that leave it open, each with its own
  row in section 6. The recorded
  run was extended so the reopened session carries an undecided change, an
  earlier decision that reports its recorded outcome, and a message held by that
  outstanding decision, and so two messages are sent while an answer is still
  being produced. The evidence also states what the engine proves here and
  what remains the separate client's own proof. One difference in failure
  handling was found and closed: an unreadable answer now ends the request with
  the cause and the next step instead of continuing without an outcome.
- The engine's own console session: delivered — the text the person entered
  reached the work exactly as entered, a message continued over several input
  lines and a pasted block of more than seven thousand characters included; the
  work was reported line by line in the order it happened; and each of the four
  kinds of failure ended its request with the cause and the next step while the
  session stayed open and answered the next message. Three differences were
  found and closed here: the console trimmed the entered text before the engine
  saw it, an answer the engine could not obtain left the console without a next
  step, and the activity while the work ran was written as dialog lines that
  stayed on the screen instead of one line of its own cleared when the work was
  over. The console's own checks exercise each of these.
- Script surface beside an open session: delivered as announced — with a
  session held in the middle of an answer, the documented non-interactive
  commands returned the same outcome and the same reported content for their
  project as they returned with no session open, completed on their own instead
  of waiting or being refused, queued work normally, and left the session's own
  dialogue and answers untouched.
- No announced behaviour was removed or weakened, and no finding is left open.

## 1. Task run lifecycle

| Announced behaviour | Result | Evidence |
|---|---|---|
| A task is in exactly one of waiting, running, paused, review, held back, accepted, failed or cancelled at a time; accepted, failed and cancelled are the only final states; a pause is a non-final hold; the states it passed through stay readable. | Confirmed — difference closed | A task record carries one status value at a time, and it keeps the states it passed through in order with the moment it entered each, so a pause that was lifted is still readable afterwards. The record also keeps when it was created, started and finished, and its result keeps the current failure, QA, review and acceptance; the durable ledger keeps every stage event of the run. The current state and the recorded history are visible through the task and status views. Exercised by the state-history check and the project state checks. |
| A project works on one task at a time, its other tasks wait, and a finished or interrupted task does not delay the next waiting task. | Confirmed | The queue is ordered and a project takes one runnable task at a time; cancelled work leaves the working list and a finished task no longer blocks the queue, so the next waiting task is the one the queue offers. Exercised by the task ordering, cancellation and queue-draining checks, including the check that a cancelled task leaves the next waiting task free and the check that a project takes its next queued task until the queue is empty. |
| Completion runs the task's own checks, then an independent review finding the change acceptable, then acceptance; automatic acceptance completes a task with nobody present; a task left to a person stays in review until the decision is recorded; a task failing its checks or review does not complete. | Confirmed — one interruption record corrected | The post-agent pipeline runs the task checks, then the independent review, and only a green review reaches acceptance; automatic acceptance records the decision, while a task parked for a person stays in review until the decision is recorded. A failing check or review fails the task instead of completing it. A reviewer that produced no verdict is recorded as an interruption of the run that is asked again and handed to the controlling agent, never as a defect of the change. Exercised by the QA, review, acceptance-order, automatic-acceptance, parked-acceptance and reviewer-interruption checks. |
| Interrupting a running task stops it, takes it out of the project's working task list, marks it interrupted at the top of its own requirements, makes those requirements refused on every later work path, and keeps the work it already produced for the audit of the change set. | Confirmed | Cancelling stops the task and marks its requirements document at the top; the marked document is refused by every operation and by the daemon even when the status alone does not say cancelled; the record keeps the commit range the task already produced. Exercised by the cancellation, refusal and marked-document checks. |
| Resume, retry and restart are available from a task's requirements while the task is waiting, running, paused, in review, held back and finished; the engine locks a task against none of them; a retry continues from where the run stopped, a restart rewrites the requirements and starts over, and the resulting state is visible. | Confirmed | Retry requeues a task in any status and keeps its specification and recorded run, so it resumes from the stage that stopped it; restart rewrites the requirements first and starts over; both accept a running, paused, review, blocked or finished task and the new state is visible. An interrupted process is resumed from its recorded run state, and an interrupted task is the one case the engine refuses. Exercised by the any-status retry, paused-task, restart and interrupted-run recovery checks. |
| A pause holds only its own task: the paused task is never started, its project's other queued tasks keep running and are reported as they are without a pause, the project's state reports the paused task as paused, only an explicit retry, rework or restart lifts the pause by hand, an accepted handover returns its paused source to work from the stage the pause recorded, and a release that still contains a paused task is handed to the controlling agent and stays unaudited until the task is resumed or the release is stopped. | Confirmed | The queue offers the project's next runnable task and skips a paused one, so a paused task is never started while the project's other queued tasks still go through their own states and are reported exactly as they are without a pause; the project's state reports the paused task as paused, never the project as blocked, idle or waiting for a decision because of the pause, and the paused task stays in the project's task list. Only a retry, rework or restart lifts the hold by hand and the task then resumes at the recorded stage, while the automatic retry schedule leaves a pause as it is. Accepting the task a handover created resumes the paused source at its recorded stage without a manual step; a source whose handed-over task is not yet accepted, one already resumed by hand and one cancelled are each left as they are. A release whose tasks are not accepted with a paused task asks the controller for a decision instead of silently blocking. Exercised by the pause-holds-only-its-task, paused-task-list, paused-source-handover, automatic-retry and release-hold checks. |

**Closed difference: a task's record did not keep the states it passed
through.** The record carried one status value, so each new state replaced the
last one and a reader of the finished task could no longer see where it had
been — that a task was paused and later resumed, or how often it returned to
waiting, was visible only while it was happening. The record now keeps the
states a task passed through in the order it entered them with the moment of
each entry, so the states stay readable after later ones replace them.

**Closed difference: a reviewer that produced no verdict was recorded as an
external defect.** The review stage wrote such a stop as an external failure
that could not be asked for again, so a reviewer that simply answered nothing
readable stood against the change instead of against the run. It is now
recorded as an infrastructure interruption, the review can be asked for again,
and the controlling agent decides from a record that says where the run
stopped.

**Closed difference: a release-stage review was turned into a rework.** The
controlling agent's re-review reached the release as a rework when it was
chosen under the action's short name, so the change set went back to work
instead of being reviewed again. Both spellings of the re-review now reach the
review stage.

## 2. Unattended engine behaviour

| Announced behaviour | Result | Evidence |
|---|---|---|
| With nobody present, the engine takes the projects with waiting work, advances one step at a time, works through a project's queue until it is empty, and then waits; a project with nothing left to do is not picked up again until new work arrives. | Confirmed | The loop advances one runnable task or release step per pass, takes the project's next queued task on the next pass, and idles when nothing is runnable; a finished project is not advanced again. Exercised by the single-step, queue-draining and finished-project checks. |
| The engine can be paused and resumed; while paused it starts no new work, and resuming lets new work start again. | Confirmed | Pause is a durable switch shared by the daemon, the client and the other entry points; a paused pass starts no task, and clearing the pause lets the next pass run one. Exercised by the pause/resume check. |
| When the peak-hour policy holds paid model work, the hold states the policy, the time the cheap window closes and how to override the policy. | Confirmed | The hold reports the model and the peak windows, the moment the window closes and how long that is, and the override; the peak status view states the active policy and the next cheap window. Exercised by the peak-window and deferral checks and the daemon deferral check. |
| A task that failed is retried on its own schedule with increasing waits, and the time of the next attempt is readable. | Confirmed — difference closed | A failure the controlling agent retries now records the next attempt on the task's own backoff ladder: the ladder is a list of increasing waits, later attempts move one rung further, and the recorded moment is readable in the task record and reported by the project state as the retry time. A manual retry clears the wait. Exercised by the increasing-wait check, the delayed-retry check and the retry settings check. |
| Work the engine cannot place is not dropped: it is held back awaiting a decision, and the project's state says so together with the reason. | Confirmed — difference closed | Work the engine cannot place is stored as blocked with the reason and stays in the blocked set awaiting a decision; the project state reports it as held back and states the reason it was recorded with. Exercised by the blocked-state check and the controller's block decisions. |

**Closed difference: the project state named a hold without its reason.** A
project whose work was held back reported only that a task was blocked, so a
reader could not tell a hold from a stall or see why the work waited. The
project state now states the reason the work was held back with the hold, both
for the task the project is showing and for work held back when nothing else of
the project is runnable.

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
| Each of no connection, a refused or failed response, an unreadable response and an empty answer is asked for again before the engine gives up, whatever serves the answer; giving up ends the run as an infrastructure interruption handed to the controlling agent, with no fault recorded against the task's change and the recorded state still saying where the run stopped. | Confirmed — difference closed | A dropped or refused connection, a retryable failed response, an unreadable body and an empty answer are each asked for again: on a paid endpoint, on its streamed answer, and on an answer served by a driver outside the engine through the file bridge. When the attempts are exhausted the run stops with a model failure. The run records that failure as infrastructure, keeps the recorded state and transcript up to the stop, and the failure is handed to the controlling agent rather than recorded as a code fault. Exercised by the retry checks, the empty-answer and unreadable-answer checks, the infrastructure-failure check, the external-driver retry check, the empty-streamed-answer check and the driver-gives-up check. |
| A call that stops making progress is judged from the engine's own record of the call: the call's transfer counters beside the state of the processes that carry it; a connection that waits without moving bytes is not progress; a call whose transfers stop growing is frozen and stopped; and the judge's own request is not evidence about the call it judges. | Confirmed — difference closed | A watched call carries its own transfer counters, how long since either changed and whether the transport reports them, in the record the judge is given, next to the process tree with each process's transfer counters and open connection count. A wait on a connection counts as progress only while bytes move, bytes the platform reports without an owning process are credited to no process, and the caller receives a normal failure when the judge stops the call. Exercised by the transfer-progress check, the network-attribution checks, the frozen-call evidence check and the hung-call check. |
| The record of a run carries the number of model calls made and the tokens the provider reported, including the share served from its cache. | Confirmed | The run record keeps the number of model calls, the reported input and output tokens, and the cache hit and miss tokens; the same figures are written to the durable run event and the run report. Exercised by the run-record cost check and the run event cost check. |

**Closed difference: an unusable answer from a driver outside the engine was
not asked again.** The file bridge raised its failure as soon as the driver's
answer was empty, could not be read, or reported an error, so a locally served
run gave up on the first unusable answer while a paid endpoint asked again. An
answer that cannot be used is now asked for again before the engine gives up,
whatever serves it, and the error the run finally records still names the
driver's cause.

**Closed difference: an empty streamed answer failed at once.** A streamed
answer that produced nothing raised its failure without asking again, so the
session's answer could end on a single empty response. It is now asked for
again the same way a completed call is, and only the last attempt fails.

**Closed difference: bytes of a socket with no owner were credited to another
process.** On a platform that reports connection bytes per process, a
connection line without an owner inherited the previous connection's process,
so an idle process looked like it was moving data and a frozen call could be
judged alive. Such bytes are now credited to no process.

**Closed difference: the judgement of a call that stops transferring data was
not stated.** The engine judged a call from process state and CPU alone on the
platforms that expose no per-process bytes, so a call waiting on a silent
connection looked alive. The call's own transfer counters are now part of the
record the judge reads, and the behaviour is stated in the specification with
its acceptance.

## 4. Release advance

| Announced behaviour | Result | Evidence |
|---|---|---|
| Nothing is published while any task of the release is not accepted; nothing is published before the whole change set has been audited; a release without its audit is not published. | Confirmed | The train advances a release only when every active task is done and accepted, then audits the whole change set; a release with no audit available does not publish. Exercised by the waiting, audit-required and publish-after-audit checks. |
| The computed position advances the patch position for a change carrying only fixes, the minor position for new behaviour, and a major release starts the first major line and opens a new major line afterwards; a compatibility-breaking change made before the first product release still advances the minor position. | Confirmed | The version is computed from the repository's release history and the release's change description: fixes advance the patch position, new behaviour the minor position, and a major release starts at the first product version and afterwards opens a new major line. Before the first product release a compatibility-breaking change is carried as a minor change, so it advances the minor position. Exercised by the version-rule checks. |
| A published version never moves, and a change made after a release results in a new version. | Confirmed — difference closed | Release history is read from the published tags and the change description, so a change after a release computes a new version. A version that is already published is refused before any of the later release is written, and the published record and changelog entry stay exactly as published. Exercised by the immutability check, the base-version check and the published-version-reuse check. |
| A release without its audit is not published: publication is refused when no verdict exists for the change set, when the audit did not complete, or when the verdict was made for another change set, and the refusal names the missing audit. | Confirmed — difference closed | Publication checks the recorded audit before anything is written: a missing verdict, an audit that ended without one, and a verdict whose tasks or revisions differ from the change set are each refused with a statement naming the audit that is missing, and nothing of the release is published. Exercised by the publication-without-a-verdict, incomplete-verdict, other-change-set and runtime publication-operation checks. |
| A critical or major finding leaves the release unpublished and returns the change set to work; a failure without a blocking finding publishes with its findings kept. | Confirmed | Only a critical or major finding is blocking; every blocking finding is routed back to work through the owning channel, and a release carrying one is not published. A failed audit with no blocking finding publishes with its findings kept in the audit report. Exercised by the finding-routing, non-blocking-audit and blocking-publication checks. |
| The reported release outcome states the version assigned to each repository and whether it was published, and that statement matches the release's recorded state and the version in use. | Confirmed | The reported outcome names each repository with its version and its recorded state; the release record carries the same version, and the tag the report implies for a published repository is the tag actually created. Exercised by the reported-outcome check. |
| A critical or major finding sends the change set back through the owner of the affected stage instead of stopping the train; a failed audit without a blocking finding still publishes with its findings kept; the published version is the one the release's account of its publication names; and no version is chosen in advance by a person or assigned, promised or rewritten by an agent. | Confirmed | Only a critical or major finding is blocking; every blocking finding is routed back to work through the owning channel, while a failed audit with no blocking finding publishes with its findings kept in the audit report. The release report records the version the publication names; the version number is computed by the runtime from the release history and the change description, and no person or agent assigns, promises or rewrites one. Exercised by the finding-routing, non-blocking-audit and release-record checks. |

**Closed difference: publication did not check the audit it was publishing on.**
The train audited a change set before publishing it, but the publication step
itself accepted any release handed to it, so a publication started directly
could put a change set out with no audit verdict, with an audit that never
finished, with a verdict made for another change set, or with a blocking
finding standing against it. Publication now refuses each of those cases and
states the audit that is missing; a verdict for the change set with no blocking
finding publishes, and a version that is already published is refused for a
later change before its record or change history is touched.

**Closed difference: the release report was not checked against the release.**
The outcome reported to the person named a release without being compared with
what the release recorded. The reported outcome and the record are now checked
against each other: the version and the publication state the report states are
the ones the release record carries and the ones the published tags show.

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

## 6. Interactive session, recorded from one continuous session

The observation below was produced by one run of the project's own session
gate — `tests/e2e/run_session_e2e.py`, declared as an `e2e` command in
`environment.yaml` and executed by `tests/test_e2e.py`. The gate starts a fresh
project and drives the real live session command as another process's child,
speaking its documented line-JSON contract, once over ordinary pipes with no
terminal present and once with the session's input and output attached to a real
terminal device (a pseudo-terminal in raw mode), with no window or terminal
emulator present on either side. Its model requests are answered through the
file bridge, so the run uses no network, container service, cloud resource or
provider credential. The gate restarts the session once with an undecided change
still waiting. Each row below is the one named observation of the announced
session behaviour beside it, produced in both transports; the gate's
checks cover these behaviours and it fails, naming the behaviour and the
transport, when one is not produced.

| Named observation | Announced behaviour | Observed in the recorded run | Result |
|---|---|---|---|
| **S1 — a fresh session for a caller** | A fresh interactive session is observed end to end by a plain program, with no network access, container service, cloud resource or paid model call. | A newly started session for a new project with no earlier dialog ran as a child of a plain program, once over pipes with no terminal attached to either side and no controlling terminal of its own, and once with its input and output on a real terminal device with no window or emulator; in both runs the caller's lines reached the engine and the session's events came back on the same channel. Every model request was answered through the file bridge with no provider credential, and no network, container service or cloud resource was involved. | Confirmed |
| **S2 — live pieces before the end** | An answer is seen arriving in pieces before it is complete. | The first answer's text was read live in more than one piece before its request's outcome; the pieces joined equalled the finished answer, and the outcome was reported after the last piece with no event of that answer following it. | Confirmed |
| **S3 — messages submitted while the answer arrives** | Two messages submitted while an answer is still arriving are accepted immediately and answered afterwards, in the order the messages were sent. | Two messages were accepted while the first answer was still arriving; their own requests were accepted at once, their first work came after that answer's outcome in submission order, and both were answered in full and unchanged after the first request. | Confirmed |
| **S4 — a many-line request** | A request whose text is many lines long reaches the engine completely and unaltered. | The many-line request reached the work with every line and line break intact and read back unaltered from the recorded conversation; the short requests were handled the same way. | Confirmed |
| **S5 — an interruption** | Interrupting an answer that is still arriving stops it and leaves the session usable for the next message. | An answer in progress was interrupted after part of it had been read; it ended interrupted, the delivered part stayed readable and was marked interrupted in the recorded dialog, and the next request was answered normally. | Confirmed |
| **S6 — actions at their start and end** | Every action is reported when it begins and when it ends, naming its target and its outcome, including one that fails, in the order the actions happen. | `read_file` on `README.md` was reported as running and then completed, and `read_file` on `missing.py` was reported as running and then failed with its reason; each begin and finish shared one step name and happened in that order before the answer. The failed action did not end the session, and both action records stayed in the dialog in their original order. | Confirmed |
| **S7 — proposed changes shown** | Each proposed change is presented so additions and removals are distinguishable, before anything is applied. | One answer raised two proposals in the order the answer named them: `app/greeting.py` created with its added lines, and `README.md` modified with its added and removed lines. Both files were still unchanged while their changes awaited a decision, and a request that only asked which files were present produced no proposal. | Confirmed |
| **S8 — each change decided separately** | Each change is decided separately; an accepted change takes effect and a rejected one does not. | Accepting the first change applied exactly `app/greeting.py` and left `README.md` as it was; repeating that decision reported its recorded outcome and changed nothing; rejecting the second left `README.md` as it was and reported it unchanged; the engine recorded the accepted result itself. The request completed naming both changes with their decisions and the state of each file, and a further rejected change was absent from `notes.txt`. | Confirmed |
| **S9 — a reopened session and its dialog** | After the session is reopened the earlier dialog is readable and a new message continues it in the same context. | After the restart all earlier turns — messages, answers, actions, the interrupted answer and the decisions — read back unchanged and in order with the interrupted answer still marked. The continuation's request carried the earlier messages and decisions, all earlier turns stayed readable while the new answer was produced, and the new message and answer were appended without altering earlier entries. | Confirmed |
| **S10 — an undecided change and a held message** | An undecided change is presented again beside the earlier decision that reports its recorded outcome after reopening, and a message submitted while it is undecided is held and answered once the decision is recorded. | `docs/changes.md` was proposed with its added lines and left unwritten when the first session ended. After reopening the same proposal was shown again unchanged with no file on disk, beside a repeated earlier decision that reported its recorded accepted outcome without writing again. A message sent while the restored change still awaited its decision was accepted, its answer began only after that request completed, and confirming the proposal wrote exactly its added lines. | Confirmed |
| **S11 — a request that could not be answered** | A request whose answer cannot be obtained ends with the cause and the next step, leaves the session open, and a later message in that same session is answered normally. | The refused request ended `failed` with its cause and the next step, every earlier turn was intact, and the following message completed and delivered a new answer rather than a continuation of the failed one. | Confirmed |

The run's request outcomes, in order, were the same in both transports:
`r1:completed`, `r2:completed`, `r3:completed`, `r4:interrupted`,
`r5:completed`, `r6:awaiting_confirmation`, `r6:completed`,
`r7:awaiting_confirmation`, `r7:completed`, `r8:awaiting_confirmation`,
`r8:completed`, `r9:completed`, `r10:completed`, `r11:failed`, `r12:completed`.

### Session behaviour exercised beside the recorded run

The announced session behaviours below are exercised by the session checks of
the project's own suite and by the session command's own input path rather than
by the recorded run above, because they are read from the session's record
while a request is still running and from the message path a long input takes.

| Announced behaviour | Result | Evidence |
|---|---|---|
| With a request running, the dialogue already held, the answer being produced, the state of the work and the input line are separate and none overwrites another; the dialogue stays readable while work is in progress. | Confirmed | With an answer held part-way, the dialogue already recorded read back unchanged, a message sent then became its own request, and the pieces of the running answer joined to the whole answer with the earlier turns intact afterwards. Exercised by the dialogue-stays-readable check. |
| A request of many lines and a pasted block of several thousand characters reach the work complete and unchanged, with no request-length limit. | Confirmed | A block of more than eight thousand characters over many lines reached the work as one request with its line breaks intact, was read back unaltered from the recorded dialogue, and appeared whole in the work the engine then did; the same block sent through the session command arrived complete. Exercised by the pasted-block check, the session-command pasted-block check and the many-line check. |
| Every action appears in the order it happened, each naming its target, its result and its state. | Confirmed | Three actions of one answer — two reads, the second of a missing file, and a listing — were reported as running and then finished, in that order, with their targets, a failed result and its reason; every action was reported before the answer. Exercised by the ordered-action check, and recorded as S6. |
| An unreachable engine, a refused request, a timed-out request and an unreadable answer each leave the session open, stating what happened and what to do next. | Confirmed | Each of the four ended its request as failed with the cause and the next step, and the next message in the same session was answered normally. Exercised by the four-failure-kinds check, and the refused case is recorded as S11. |

**What this evidence proves, and what remains the client's own proof.** The runs
prove the engine side of one continuous session, both over pipes and on a real
terminal device: an answer read piece by piece while input is accepted, two
messages taken during an answer and answered in order, actions and
their outcomes in order, file changes proposed and decided inside the session,
an interruption that keeps its delivered part, a reopened session that restores
its dialog and an undecided change, and a model failure that leaves the session
open with its cause and next step. It does not prove the separate client's
screen, keyboard handling, marked-up rendering, installer or release: those
belong to the client project and remain that project's own proof. This
repository delivers the session behaviour a client reads and drives; whether
that client presents it faithfully is judged there, not here.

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

### The engine's own console session, recorded from its checks

The console the engine runs itself for a person at a terminal carries the same
session behaviour on its own terms. Its behaviour is compared with the
announcement by the console checks of the project's own suite, each of which
names the observation it produced:

| Named observation | Announced behaviour | Observed | Result |
|---|---|---|---|
| **K1 — a request continued and a request pasted** | A message of many lines and a pasted block of several thousand characters reach the work complete and unchanged, with no request-length limit. | A message continued over three input lines reached the work with its line breaks and its inner spacing intact; a message entered with leading and trailing spaces arrived with exactly those characters; and a pasted block of more than seven thousand characters over many lines arrived complete and unchanged. | Confirmed — difference closed |
| **K2 — the work reported in order, line by line** | Every step of the work is shown in the order it happened, naming its target, its result and its state, and none overwrites another. | The steps the console reported while it worked were captured in the order the steps happened, each as its own line naming its target and its state, with nothing reordered, rewritten or moved back over a line already reported. | Confirmed |
| **K3 — every failure kind leaves the session open** | An unreachable engine, a refused request, a timed-out request and an unreadable answer each leave the session open, stating what happened and what to do next. | A model that could not be reached, one that refused, one that timed out and one whose answers could not be read each ended their request with the cause and the next step, and the next message in the same session was answered normally. | Confirmed — difference closed |
| **K4 — a script beside an open console session** | The documented non-interactive commands keep their behaviour while a console session is open, complete on their own, and are neither consumed nor altered by it. | With a console session open at its prompt, the documented non-interactive commands returned exactly the outcome and the content they returned with no session open, completed on their own, and the session ended normally afterwards. | Confirmed |

**Closed difference: the console trimmed the entered text before the engine saw
it.** The console reduced every message to its trimmed form before handing it to
the work, so whitespace the person entered at the edges of the message was gone
and a continued entry lost the spacing before its continuation mark — the text
the work received was not the text the person entered. The console now
recognises only a command from the trimmed form and delivers the entered text
exactly as entered; a continued entry keeps every character of every line, and a
pasted block arrives whole.

**Closed difference: an answer the engine could not obtain left the console
without a next step.** When the model could not be reached, refused, timed out
or answered nothing readable, the console printed the cause and returned to its
prompt without saying what to do — the session stayed open, but the person was
left with a failure and no next step. The console now ends that request with the
cause and the next step and answers the next message as its own request.

**Closed difference: the activity of a running task was written into the
dialog.** While the console waited for work, it appended a new line about the
running task each time the state changed and never removed it, so the dialog
filled with repeated status lines and the input line could follow one of them on
the same line. The activity now occupies one line of its own, redrawn where it
stands, and is cleared before the next dialog line and when the work is over.

## 7. The script surface beside an open session

| Announced behaviour | Result | Evidence |
|---|---|---|
| The parameterized command surface keeps its documented behaviour while a session is open: a script's invocation returns the same outcome and the same reported content for its project, and an open session neither blocks it nor has it refused. | Confirmed | With a session held in the middle of an answer, the documented non-interactive commands returned exactly the outcome and content they returned with no session open, the same listing showed the scripted project unchanged, and every invocation completed on its own instead of waiting. Exercised by the same-result check. |
| An open session neither consumes nor alters the outcome of a script's invocation, and the invocation leaves the session's dialogue and answers as they are. | Confirmed | The session's own answer and its recorded turns were unchanged after the script's invocations, the next message in that session was answered normally, and a task queued by a script while the session worked appeared in its own project's queue. Exercised by the same-result and scripted-queue checks. |
| The same holds while the engine's own console session is open: the documented non-interactive commands keep their behaviour, complete on their own, and are neither consumed nor altered by the console session. | Confirmed | With a console session open at its prompt, the documented non-interactive commands returned exactly the outcome and the content they returned with no session open, each completed on its own instead of waiting or being refused, and the console session ended normally afterwards. Exercised by the console's script-beside-a-session check, and recorded as K4. |

## Delivered against announced, area by area

A reader can compare each area above with `docs/engine-behaviour.md` and the
release's change description: every announced behaviour has a confirmed
delivery, every recorded session behaviour names what was observed, the engine's
own console session has its own named observations, the script surface beside an
open session has its own rows, and the differences found were closed in favour
of the announcement. Nothing announced was removed or weakened.

The engine behaviour that changed in this release range is part of this audit
rather than outside it, and each part of it is stated in the specification with
its acceptance, exercised by the project's own verification, and judged against
those requirements here: the task record and its queue, the unattended run of a
project's queue, the advance of a release, completion and control handoff, model
communication and the judgement of a call that stops transferring data, and the
engine's own console session with the words it shows. No behaviour of the change
set that alters how a task is recorded or requeued, how a release advances, how a
run completes or is handed over, how the engine talks to the model, or how the
console behaves is left without a requirement and a verdict; had one been found,
it would stand here as a blocking finding.
