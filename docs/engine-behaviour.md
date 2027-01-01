# Engine Behaviour Specification

**Status:** specification of the five user-observable behaviour changes the
current release admits, of the interactive session the delivered environment is
used through, of the engine's own console session, and of how the parameterized
command surface behaves beside such a session. Judged by reading.

## What this document covers

Beside its installation and version-compatibility work, the current release
admits five user-observable behaviour changes. Its change description names
them as what a task run does, how the engine behaves while running unattended,
how the engine talks to the model, how a release advances, and how a file change
requested in an interactive session reaches the project's files. This document
is the agreed specification of exactly those five changes, together with the
interactive session the delivered environment is used through, how the
parameterized command surface used by scripts behaves while that session is
open, and the acceptance by which the delivery of each is judged:

1. what a task run does: how it starts, which states it passes through, when it
   completes, and what interrupting it does;
2. how the engine behaves while it runs unattended;
3. how the engine talks to the model;
4. how a release advances;
5. how the file changes of a session request are proposed and applied;
6. what the interactive session does while it is used: how an answer arrives,
   how input during a run and interruption behave, how actions and file changes
   are shown and decided, how the session continues after it is reopened, and
   how a model failure leaves it open — for the session the delivered
   environment is used through, and for the engine's own console session;
7. where operations invoked from the parameterized command surface run, what a
   caller receives back, how the daemon lifecycle operations behave, and what
   the parameterized command surface returns to a script while a session is
   open, whether that session is the one the delivered environment is used
   through or the engine's own console;
8. how an agent that needs a decision puts a structured question to the owner,
   how the owner answers in one of the offered ways or in their own words, and
   how the answer or the decline returns to the agent that asked.

It describes behaviour and outcomes as a person or another program observes
them. It describes the behaviour this release delivers, not a proposal. It
states no instruction for producing the behaviour and no detail that changes
with the implementation, and it introduces no process step, gate or approval.
The release's installation and version-compatibility work is outside its
coverage, and so are the release's separate change to the process description
the engine gives its agents, the separate client's own screen, keyboard
handling, marked-up rendering, installer and release, and any behaviour that
lives outside this repository.

Model access, the sandbox, independent QA, review and release approval stay in
the engine. A client is a view over the engine: submitting work, reading the
state of a task and recording a person's decision are the engine's own
operations, and no part of the behaviour described here moves out of it.

Where this document and the release's own account of these changes disagree,
the disagreement is a defect in this document. Delivery of each area against
this specification is recorded in the
[behaviour delivery audit](engine-behaviour-audit.md).

## 1. Task run lifecycle

### Required behaviour

**Starting a run.** A task run starts when a task is given to the engine for a
project — as one of the tasks a product request or milestone plan produced, or
as a task queued directly. The engine places it in that project's queue and
runs at most one task per project at a time; the project's other tasks wait
their turn in the same queue.

**Observable states.** From submission to a final state, a task is observably
in one state at a time:

- *waiting* — queued for its project and not started;
- *running* — being worked on;
- *paused* — on an explicit hold: it is not started, and only a retry, a
  rework or a restart lifts the hold, or the completion of the task a handover
  produced from it; a pause is not a final state;
- *review* — its own checks have passed and an independent review is deciding
  whether the change is acceptable;
- *blocked* — held because the engine cannot place the work, awaiting a
  decision, with the project's state saying so together with the reason;
- *done*, *failed* or *cancelled* — the final states a run ends in.

A task's record names exactly one current state at a time, and the states the
task passed through before stay readable afterwards from the same record, in
the order it entered them and with when it entered each.

**No blocking.** A task that has finished — done, failed or cancelled —
does not hold a later task back: the next task in the project's queue proceeds,
and a cancelled task also leaves the project's working task list. A pause holds
only its own task: the held task is never started, and the project's other
queued tasks keep running.

**Completion.** A task completes after two things, in this order: its own
checks pass and an independent review finds the change acceptable. A green
review is the last stage and completes the task. There is no separate
acceptance state or owner sign-off. A task whose own checks or whose
independent review do not pass does not complete.

**Interruption.** Interrupting a running task:

- stops the task;
- removes it from the project's working task list;
- marks it as cancelled at the top of its own requirements document;
- makes the engine refuse that requirements document on every later work path,
  so the cancelled task is never accepted for work again;
- keeps any work the task already produced, which still counts when the release
  is audited.

**Resume, retry and restart.** A task can be resumed, retried or restarted from
its requirements in any state, including while it is running, while it is in
review and after it has finished. The engine does not lock a task against these
operations. A retry continues from where the run stopped, so the work already
produced is not thrown away; a restart rewrites the requirements first and
starts the task over from the beginning. Either way the resulting state is
visible, and a pause is lifted by the same operations. An interrupted task is
the one task this does not reopen: its own requirements were marked and are
refused on every later work path.

### Acceptance

Delivery of this area is judged by reading, and is accepted when a reader can
confirm each of the following from the text above:

- every observable state of a submitted task is named, a task's record names
  one current state at a time, and done, failed and cancelled are its final
  states while a pause is a non-final hold;
- the states a task passed through stay readable afterwards, in order and with
  when each was entered;
- a finished or cancelled task does not delay the next task of its project, and
  a pause holds only its own task;
- completion requires, in order, the task's own checks and an independent
  review, and a green review completes the task; there is no separate
  acceptance process;
- interrupting a running task stops it, takes it out of the working list, marks
  it cancelled at the top of its own requirements document, makes it refused on
  every later work path, and keeps the work it produced for the release audit;
- resume, retry and restart are available from the task's requirements in any
  state, running, in review and finished included, a retry continues from where
  the run stopped, a restart rewrites the requirements and starts over, and the
  resulting state is visible.

## 2. Unattended engine behaviour

### Required behaviour

**Progress.** Left alone, the engine takes the projects that have pending work,
advances one of them a step at a time, and then waits. It keeps taking the next
queued task of a project until that queue is empty, so a batch of queued tasks
advances without a person present.

**Dormancy.** A project with nothing left to do is not picked up again until
new work arrives for it.

**A message during running work.** A message the owner sends while the engine
is working on the project is handled inside the daemon's own loop after the
single step of agent work in progress completes — one model call, one tool call
or one command — and before that agent takes its next step. This holds for
every agent role and at every stage of the work: the product stage, sizing,
next-release selection, planning, requirements writing, coding, quality
verification, review, the release audit together with its separate review parts,
and release finalization together with its per-repository and per-file
decisions. It never waits for a handover between agents, for a task to end, for
a stage to end or for a release to end, and no agent and no stage is exempt at
its own step boundaries. Work that a message itself starts is background work
in exactly the same way: a message arriving while that work runs is taken up at
its next step boundary and answered before the work takes its next step.
Background work is suspended while the chat agent
handles the message, and then resumes from the step it reached: the step in
progress always finishes and keeps its effect, the task is neither abandoned,
failed, cancelled nor restarted, and no completed step is lost, repeated or
rolled back. Messages that arrive while an earlier one is being handled wait
for that handling to end and are then taken up one at a time in the order the
owner sent them, none lost and none merged. With several projects worked at the
same time, a message of one project is taken up by that project's own work and
never by another project's work, which is neither suspended nor delayed. The
relation between the message and the running work is visible to the owner: the
message is taken up at a step boundary, handled while work is suspended, and
the work is then resumed; when the daemon finishes its working cycle no owner
message is left waiting. A message sent while nothing is working on the project
is handled at once.

**Pausing.** The engine can be paused and resumed. While it is paused it starts
no new work; a resume lets new work start again.

**A pause holds its own task.** A paused task is never started. The hold is on
that task alone: the project's other queued tasks keep running and are reported
as they are without a pause, and the project's state reports the paused task as
paused instead of describing the project as blocked, idle or waiting for a
decision. Only an explicit retry, rework or restart lifts the pause by hand, and
the task then continues from the stage the pause recorded; the runtime never
lifts a pause on its own. A source task paused pending a handover stays paused
even after that handover task finishes, and runs again only when it is retried
explicitly. A release that still
holds a paused task is handed to the agent that controls the run for a decision
instead of waiting silently, and stays unaudited until the task is resumed or
the release is stopped.

**Held paid work.** When the peak-hour policy holds paid model work, the hold
carries a stated reason instead of silent idling: it names the policy, the time
the cheap window closes and how to override the policy. A task that is already
running checks the policy before its next step: inside a window it waits for
the window to close and then continues; the task is not interrupted and its
state is not changed.

**Work that spends nothing at the provider.** The policy guards paid model
spending, so it holds only work that needs the provider's own answers. A run
whose model answers are supplied from outside the product — a scripted run, a
run driven through the file bridge or by an external subagent — executes every
step of its scenario and finishes with its own pass or fail verdict while a
peak window is open: no step is held, delayed or aborted, and a step that did
not execute is a failure in the run's record, never a pass. A run that does
need the provider's answers reports the paused state instead of a verdict,
exactly as before.

**Retries.** A task that failed is retried on its own schedule, and each later
attempt waits longer than the one before. The time of the next attempt is
visible in the task's own record. The schedule is not a way out of a pause: a
paused task waits for an explicit retry, a rework or a restart.

**A decision without an answer.** A decision asked of the controlling agent
ends either with the operation the model service returned or, when no readable
answer can be obtained, with a failure stating that no answer was obtained. The
affected work stops with that failure recorded instead of the same decision
being asked again, and the path that does read an answer is unchanged. At every
stop the controlling agent is offered only the operations the engine carries
out; an operation outside what that stop offers is refused, naming the
operation, and leaves the task, the release, the recorded findings and the
history unchanged instead of being carried out as another operation.

**Escalated files.** A file outside a task's change set is not left in place
and is not passed to another task as a question. The runtime names the task
whose recorded change set owns the file; that task takes the file and continues
from implementation, regardless of a pause, a block marker or another task's
state. A file no task owns stays in the escalation and reaches the controlling
agent; the runtime never creates a task for it. The task that escalated the
file finishes as soon as nothing it escalated is unresolved, and the files
are audited with their owner's work. No runtime state holds a file between
tasks.

**Where e2e tests live.** In a project whose control state is combined with
its code repository, e2e tests live in a dedicated folder of that repository,
separate from product code. When the control state is a separate repository,
or the project started with several repositories, e2e tests live in their own
repository with the acceptance role, separate from control and product code.
Splitting the control state moves the combined e2e folder into that
repository. When e2e verification is disabled, no e2e repository or folder is
created; enabling it creates the location the layout requires.

When a project's e2e scenarios live in their own acceptance repository, the
declaration that launches them lives there too: the declared end-to-end
commands, the named scenarios each command exposes, the requirements those
commands state and a preparation step that installs the engine as an installed
version. The working repository's settings then declare no end-to-end runs,
while every other declaration they make stays intact, and preparing the same
project again leaves that single declaration. A project whose scenarios live in
the repository that owns the code keeps its declaration where it is.

**Adopted monorepo paths.** A combined project normally keeps the control layer
in `docs/program` and e2e tests in `e2e`. When an adopted repository already
uses those folders, a model inspects the tree and chooses safe alternatives;
the runtime checks every proposal against the real tree and asks again with the
rejection until both folders are free. The chosen paths are recorded in the
fixed root file `.forgelpaths`; without it the standard paths apply, and when
both standard folders are free no model is called and no record is written.

**The product layer.** The project keeps one product description: its goal,
the stacks in use, what each repository is responsible for, the product
decisions the owner explicitly made or accepted, and an optional roadmap. A
separate product agent updates it before planning and appends decisions only
from the owner's real messages; it never rewrites, narrows or removes an
existing decision. When the owner explicitly replaces an earlier decision, the
new decision is recorded as superseding it and the product agent does not ask
again; only a contradiction without a stated replacement becomes one question
for the owner with options, with the current list unchanged until the answer.
The product description reaches the planner,
coder, reviewer and auditor; a requirement or a code change that contradicts a
decision is rejected at any gate. The audit re-checks decisions recorded
during the release against the real conversation and sends a mismatch to the
product agent.

**Volume sizing before a plan.** Every new product request is sized by the
volume of work it carries before any plan for it exists. The product agent
judges whether the request is one release or several by that volume, not by
the number of features it names: a compact request that bundles unrelated
features is one release, and only a request that genuinely needs several large
iterations becomes several releases. When the estimate needs facts the request
does not carry, the product agent reads the project's own material and the
public web itself instead of asking the owner. The owner is told the sizing
while no plan for the request exists yet, and planning starts after it: a
one-release request says so and planning starts, and a split request names each
later release with the functionality it covers and says that only the first
release is planned now. The planning that follows works
from that stated sizing, covers the first release only and states in the
recorded plan which release it covers. Every release after the first is
recorded on the project's roadmap, in its order and with the functionality it
covers, and the owner reads them there in the product description; nothing is
recorded for a one-release request. The planner and the release auditor work
from the roadmap as it stands when the run starts: its later releases in their
recorded order, each with the functionality it covers, so a change the owner
made to the roadmap before a run is what that run sees. Every part of a
split request belongs to exactly one release, and a later release is recorded
only because the owner's request was sized as a split: no agent adds, renames,
reorders or removes one. Sizing the same request again, and reopening the
project, read the same recorded releases without a duplicate. A request keeps
its sizing until the owner explicitly asks for another one, and a message that
answers a question or changes work already under way is not sized as a new
request.

**Editing the roadmap from chat.** The roadmap is the owner's working tool. On
an explicit owner instruction, the chat agent adds a later release together
with the functionality it must cover, removes a later release or a named piece
of its functionality, changes what a later release must cover, or moves a
named piece of functionality from one later release to another. An added
later release takes the place the owner named, or goes after the last later
release when no place was named. An edit preserves every entry the owner did
not name exactly as it was, with the same wording, the same order and the same
later release. Only later releases that have not started are changed: a
release already in progress keeps its plan, its tasks and its stage. An edit
never plans, starts, resumes or publishes a release and never creates a task,
so bringing a later release forward stays a separate owner decision. The edit
is recorded inside the product description at once, so the same answer and
every later answer read the roadmap as it stands after the change, and the
answer names the later release and the functionality that changed. When one
instruction both edits the roadmap and asks for a change to work already
running, the roadmap part is applied and the running-work part is performed or
handed to the agent that owns it, and the answer states which of the two
happened. A target that matches no roadmap entry, or matches several, changes
nothing and the answer asks the owner to name or choose the item. The roadmap
changes only on an explicit owner instruction; no agent adds, removes, changes
or moves a roadmap item on its own initiative.

**Acting on running work from chat.** While a release has work in progress, an
owner message is decided by the chat agent inside the daemon at the step
boundary, which performs the action directly or hands control to the role that
owns it. A request to cancel a task, to change what a task must do, to add or
correct the owner's requirements, to replan the release with an added
requirement, to update later roadmap items or to stop the release is carried out
and never silently dropped. A cancelled task is no longer taken for work, keeps
what it already produced for the release, and stays visible in the release as
cancelled, distinct from a failed, paused or completed task; the release
continues with its other tasks. Changing a task's requirements replaces the
requirements that govern it and shows the new ones; a current task continues
from the step it reached afterwards, and a queued task stays queued while the
current task resumes; a paused task stays paused. A change to the current
release replans that release confined to it: no sizing runs, the roadmap, the
product description, the sizing of other requests and other releases stay
untouched, and the added requirements enter that release's plan. The current
release is the open release work is in progress on — running, planned, paused
or between its tasks; a finished or stopped release is not current, and when
the owner names no release that current release is the one replanned.
Replanning keeps completed tasks completed, records every task it replaced, and
continues the release by the new order without a further owner instruction. A
new request unrelated to the current release is recorded on the roadmap whenever
a release is current — planned and not started, running, between its tasks,
paused or otherwise open — and is not started; a finished or owner-stopped
release is not current, so with none current a new request is handed
immediately to sizing and planning instead of being recorded on the roadmap.
Recording such a request leaves the current release, its plan, its tasks and
its stage untouched and places the entry after the last later release. Stopping
a release lets the running work finish with its result kept
and starts no further task of that release; it stays stopped until the owner
resumes it. The answer to every such request states the action taken, the task
or release it affected, whether the chat agent carried it out or handed it to
the agent that owns it, and the work as it stands after the action. A message
asking for none of these leaves the work unchanged and the answer says that no
action was taken; a request that cannot be carried out is reported as not
carried out with its reason and leaves the work unchanged. The chat agent is
offered only actions the engine carries out, and an answer naming an action it
does not offer changes nothing and is reported as not carried out. When one
message asks for several of these, each is carried out and each appears in the
answer.

**Answers about the current work state.** The chat agent answers any question
about the current state of the work from the live state as it stands at the
moment of the answer: the current release and its concrete stage — including a
release that has just been chosen and whose planning is under way, before any
plan or task of it is recorded — the current task and its concrete stage, the
agent working at that moment and what it is doing, and the later releases on
the roadmap in recorded order. A change of release, stage, task, working agent
or roadmap appears in the next answer without a restart, and answering a
question changes no record of the work. The answer is put in ordinary product
language about what is happening now, what has already happened and what comes
next, never using the engine's internal stage names or agent role names as the
explanation unless the owner asks for them, and it contradicts nothing in the
state: no stage, task, working agent or release is presented as current when
the state says otherwise, and no next step is promised that the state does not
hold. Work left unfinished by a process that stopped is never reported as a
working agent or as a release still being planned, and the engine's own actual
current release stands instead. When nothing is in progress the answer says so
plainly and names no release or task; when the roadmap holds no later release
or is not recorded the answer says so and names no entry.

**Held work awaiting a decision.** Work the engine cannot place is not dropped
silently: the controlling agent receives it together with the reason and
decides the next step. The runtime does not park work behind a dependency
marker, and a plan note never stops another task. The project's state reports
what is waiting and why.

### Acceptance

Delivery of this area is judged by reading, and is accepted when a reader can
confirm each of the following from the text above:

- the engine takes the projects with pending work, advances one step at a time
  and then waits;
- a project with nothing left is not picked up again until new work arrives;
- the engine continues through a project's queue until it is empty;
- pausing stops new work from starting and resuming lets it start again;
- a paused task is never started, the pause holds only that task while it
  stands, the project's other queued work keeps running and is reported as it is
  without a pause, the project's state reports the paused task as paused and
  never the project as blocked, idle or waiting because of it, only an explicit
  retry, rework or restart lifts it by hand, a handover task that finishes
  leaves its paused source paused until an explicit retry, and a release that still
  holds it is handed to the controlling agent and stays unaudited until the task
  is resumed or the release is stopped;
- the owner can cancel a task, correct its requirements, replan the release
  around an added requirement and stop a release from chat; each is carried out
  inside the daemon after the single step in progress while work is suspended
  and the task then resumes from the step it reached, a current task continues
  after its requirements change while a queued task stays queued, a release
  change replans only that release, an unrelated request is recorded on the
  roadmap whenever a release is current, including planned and not started, and
  sized and planned at once when none is current, the answer states what was
  done and by whom,
  cancelled work stays visible with what it produced, a replan keeps completed
  tasks and records every replaced one, and a stopped release stays stopped
  until the owner resumes it;
- held paid work states its reason, the time the window closes and how to
  override the policy;
- a failed task is retried on a schedule of increasing waits, the time of the
  next attempt is readable in the task's own record, and that schedule never
  lifts a pause;
- a decision either yields the operation the model service returned or ends
  with a recorded failure that no answer was obtained; a model that does not
  answer at all is reported as unavailable, and the affected work stops with
  that reason instead of repeating the decision;
- an escalated file goes immediately to the task whose recorded change set
  owns it; when no task owns it the file stays escalated for the controlling
  agent, the runtime creates no task for it, and it never waits on a pause, a
  block marker or another task;
- work the engine cannot place reaches the controlling agent with the reason
  and is never parked behind a dependency marker or a plan note;
- combined control and code keeps e2e tests in a dedicated folder of that
  repository, separate control puts them in their own acceptance repository
  that carries their launch declaration and installs the engine as an installed
  version, a multi-repository project has that repository from the start,
  splitting control moves the folder there with its declaration while the
  working repository stops declaring end-to-end runs, and a disabled e2e
  setting creates no location until it is enabled;
- an adopted monorepo uses `docs/program` and `e2e` when they are free, a
  model chooses alternatives when they are not, every proposal is checked
  against the real tree until both are free, and the chosen paths live in the
  fixed root `.forgelpaths` while its absence means the standard paths;
- the product is one description of goal, stacks, repository responsibilities,
  owner decisions and optional roadmap; the product agent appends only
  owner-made decisions and never rewrites history, a contradiction becomes one
  owner question with options, every relevant role receives the decisions, and
  code or a requirement contradicting one is rejected at review and audit;
- every new product request is sized by volume before any plan exists; a
  compact request that bundles unrelated features is one release, a request
  that needs several large iterations names its later releases and their
  functionality to the owner and plans only the first, each later release is
  recorded on the roadmap in order with its functionality and read by the owner
  in the product description while nothing plans or starts it, the records
  survive sizing the request again and reopening the project without a
  duplicate, and no agent adds, renames, reorders or removes one; facts the
  estimate needs are researched rather than asked of the owner, and a stated
  sizing is what planning works from until the owner explicitly asks for
  another;
- an explicit owner instruction adds, removes, changes and moves later releases
  on the roadmap while every entry the owner did not name keeps its wording,
  order and later release, the edit is read back at once from the product
  description, the answer names the changed release and functionality, a
  release already in progress keeps its plan, tasks and stage, no release is
  planned or started and no task is created, and a target that matches nothing
  or several entries changes nothing and asks the owner to choose the item;
- a split request's plan covers only the release being planned and states which
  release it covers, the audit of that release judges it against the same
  bounded scope and reports only that release's own missing functionality while
  never reporting a later roadmap release as missing, both work from the
  roadmap as it stands when the run starts, and a request that was never split
  is planned and audited as the whole recorded request;
- a message that arrives while the engine is working on the project is taken up
  inside the daemon after the single step in progress — one model call, one
  tool call or one command — and before the next step, for every agent role and
  at every stage of the work, including the stages driven apart from a task's
  own work; it never waits for a handover, a task end, a stage end or a release
  end, work is suspended while the chat agent handles it and then resumes from
  the step it reached with the finished step's effect kept and nothing lost or
  repeated, messages that arrive meanwhile wait for the running handling and
  are taken up one at a time in arrival order with none lost or merged, a
  message of one project is taken only by that project's own work while another
  project's work is undisturbed, the owner sees the step-boundary take-up and
  the resumption, the interrupted work is neither failed, paused, cancelled nor
  restarted, no message is left waiting when a working cycle ends, and a
  message sent while nothing is working is handled at once;
- a question about the current state is answered from the live state as it
  stands at the moment of the answer — the current release and its concrete
  stage including a release chosen and being planned, the current task and its
  concrete stage, the agent working at that moment and what it is doing, and
  the later releases on the roadmap in recorded order — in ordinary product
  language about what is happening, what has happened and what comes next,
  without internal stage names or role names as the explanation, contradicting
  nothing in the state, with a change showing up in the next answer without a
  restart and with the answer changing no record of the work, and with no work
  of a stopped process reported as a working agent or as a release still being
  planned.

## 3. Model communication

### Required behaviour

**One request, one answer.** The engine asks the model for one answer: it sends
the role and the conversation it wants answered and accepts a single reply. It
works from that reply as text; it does not require the model to call tools.

**Where the model is reached.** A deployment chooses where the model is reached
and with which credentials. A local run can be served by a driver outside the
engine that supplies the answer, so a local run spends no paid model budget
while the engine still makes the request and works from the reply.

**Configured state.** The engine reports whether it is configured without
calling the model: a model key is the only required setting, the model address
and the model name have defaults or stored values, and every other setting is
optional. When it is not configured the report names the minimal settings that
must still be set, and the engine's diagnostic report reaches the same
conclusion and names the same missing setting. No secret value appears in any
report.

**A key/endpoint pair that does not work.** When a model call fails because the
endpoint refuses the presented credential, the configured address serves no
model, or a model key is present with no usable address, the failure delivered
to the caller explains that the model key and endpoint pair does not work and
that one of the two is specified incorrectly. It names the model key setting,
the model address setting and the address in use, never contains the model key
value, is attempted once without retry, and is not reported as model-service
unavailability. Rate limiting, temporary model-service failures, timeouts,
dropped or refused connections and empty or unusable answers keep their own
wording, retry behaviour and outcome.

**Retry and give-up.** An answer that is unavailable or unusable — no
connection, a refused or failed response, a response that cannot be read, an
empty answer — is asked for again before the engine gives up, whether a paid
endpoint or a driver outside the engine serves the answer. Giving up ends the
run as an infrastructure interruption that is handed to the controlling agent;
it is never blamed on the task's change. Model failures and provider limits
lose no work: the recorded state still says where the run stopped, and the
recovery decision is made from it.

**A call that stops making progress.** While the engine waits for an answer it
watches the call, and the record it judges carries the call's own transfer
counters — the bytes its transport read and wrote, how long since either
changed, and whether the transport reports them at all — beside the state of
the processes that carry the call. A wait on a connection is progress only
while bytes move: a call whose transfers stop growing for the whole time the
engine watched it is frozen and is stopped, and the stopped call is reported
the same way as an answer that never came. Evidence about the engine's own
judging request is never evidence about the call it judges.

**Recorded cost.** What a run cost is recorded with the run: the number of
model calls and the tokens the provider reported, including the share it served
from its cache.

**Complete inspection observations.** Every observation a role receives from
inspecting a project — the repository listing, search results and file content
— is delivered whole when it fits one page and otherwise page by page: its
first page and its tail page together with a manifest naming its full size, its
page count and how to request any page. Requesting a page serves that part of
the stored observation without repeating the inspection, and the complete
observation stays available for the run, so every part including the end is
obtainable. A repository listing returns every entry in the inspected scope and
a search returns every match; neither stops after a fixed number of entries or
matches, and no matching line is cut to a fixed number of characters. This
holds for every role that inspects a project, whether it carries out the work
or inspects it read-only.

### Acceptance

Delivery of this area is judged by reading, and is accepted when a reader can
confirm each of the following from the text above:

- one answer is requested and worked from as text, without requiring the model
  to call tools;
- a deployment chooses where the model is reached and with which credentials,
  and a local run can be served by a driver outside the engine that supplies
  the answer at no paid model budget;
- the engine reports whether it is configured without a model call, naming the
  model key as the only required setting with defaults or stored values for the
  model address and model name, naming what is still missing, and disclosing no
  secret value;
- a key/endpoint pair that does not work is explained as a pair failure naming
  both settings and the address in use, without the key value, attempted once
  and not as model-service unavailability, while other failures keep their
  wording, retry behaviour and outcome;
- an unavailable or unusable answer is asked for again before the engine gives
  up, whatever serves the answer;
- a call whose transfers stop growing is frozen and stopped, a connection that
  waits without moving bytes is not progress, and the engine's own judging
  request is not evidence about the call it judges;
- giving up ends the run as an infrastructure interruption handed to the
  controlling agent, not blamed on the task, with the recorded state still
  saying where the run stopped so recovery is decided from it;
- the recorded cost is the number of model calls and the reported tokens,
  including the share served from cache;
- every inspection observation reaches every role that inspects a project whole
  or page by page with the end obtainable, without a fixed entry, match or
  character cut hiding part of it, and requesting a page serves the stored
  observation without repeating the inspection.

## 4. Release advance

### Required behaviour

**Nothing publishes unaudited.** A release advances only after every task in it
is done. Its change set is then audited as a whole, and only after that
audit may anything be published. A release without its audit is not published:
publication is refused when no audit verdict exists for the release's change
set, when the audit did not complete, or when the recorded verdict was made for
a different change set, and the refusal names the audit that is missing.

**A release is judged by its own scope.** A request that was sized as one
release is planned and audited as the whole recorded request, exactly as
before. For a request the sizing split into several, the release audit judges
the change set against the bounded scope of the release being audited — that
release's own functionality together with the part of the owner's request that
belongs to it — while the roadmap's later releases stand beside it in their
recorded order with the functionality each covers. The audit reports every
functionality of the audited release that the change set does not deliver, and
a functionality the roadmap allocates to a later release is never reported as
missing from the release. The audit report states the release scope it judged.
A later release is never a reason to pass a gap in the audited release.

**The computed version.** The engine computes the next version from the
repository's release history and the release's change description. A release
carrying only fixes advances the patch position. A release carrying new
behaviour advances the minor position. A major release starts at `1.0.0`, and
after that opens a new major line; before the first product release, a change
that would break compatibility still advances the minor position. Neither a
person nor an agent chooses the version in advance, and an agent never assigns,
promises or rewrites one.

**Release tags.** A release tag points at the commit the release produced.
When finalization meets an existing tag at another commit (for example a tag
left by an earlier attempt that did not publish), the old tag is deleted and
the tag is created again on the current release commit, and the remote tag is
replaced; a change made after a published release is a new version.

**The release auditor acts through declared actions.** The release auditor
declares the actions valid at its stage to the model service through native
tool calling and acts on the structured calls it returns, feeding each result
back into the audit conversation until the audit verdict, with its summary,
findings and coverage, is stated through the declared audit action. A call
naming an unknown, disallowed or malformed action receives a failed result and
the audit continues; an answer carrying action syntax or a fixed structured
answer as text is not taken as the verdict, and the auditor is asked again
without a repeat counter or hard limit. A model service without native tool
calling, and answers supplied from outside the product, reach the same audit
result through the plain text path.

**The release train and the prerelease finalizer act through declared
actions.** A reviewer subagent the release train delegates a change chunk to
declares its findings action to the model service through native tool calling
and reports its findings from the structured call it returns; a call naming an
unknown or malformed action receives a failed result and the review continues.
An answer that carries no structured selection — written as text, fixed
structured text or action markup — is not taken as findings while native tool
calling is available, and the subagent is asked again without a repeat counter
or hard limit. A model service without native tool calling reaches the same
review result through the plain text path.

The release finalizer that replaces internal pre-release versions with the
final release version declares its replacement action to the model service
through native tool calling and applies the replacements from the structured
selection; an action outside its stage or a malformed call receives a failed
result, performs no version change and the model is asked again. A reply with
no structured selection, written as text, fixed structured text or action
markup, is not taken as the replacements while native tool calling is
available, and the finalizer is asked again without a repeat counter or hard
limit. For the same versions and files the native path and the plain text path
reach the same replacements and recorded state, and a model service without
native tool calling keeps the plain text path.

**The task reviewer acts through declared actions.** The task reviewer
declares the actions valid at its review stage to the model service through
native tool calling: the read-only inspection actions and the two review
decisions, recording a pass or returning the task for rework with its
summary, requirements and blocking findings. A call outside the review stage
or a malformed decision call receives a failed result and is not taken as a
verdict, and the review continues; the verdict and blocking findings come
from the structured call rather than from the text of the answer. An answer
that carries no structured call — written as text, action syntax or action
markup — is not taken as the review verdict while native tool calling is
available, and the reviewer is asked again without a repeat counter or hard
limit. For the same review input the native path and the plain text path
record the same verdict, blocking findings and review result, and a model
service without native tool calling keeps the plain text path.

**Every verdict is judged before anything is published.** Every release audit
result, whether it reports a pass or a fail, is judged before any publication
step against the same recorded evidence the audit was performed on: the
delivered change set, the recorded outcomes of the checks run for that audit,
the acceptance evidence of the release's tasks, the recorded scope of the
release and the recorded owner decisions. A result is incorrect when its
verdict contradicts that evidence — a pass while a required check failed, while
the result records a blocking finding or while an acceptance criterion has no
evidence; a fail that states no finding or a finding the evidence does not
support; a verdict that is missing or contradicts the result's own content; or
a result that does not cover with evidence an acceptance criterion it was asked
to judge. An incorrect result is never accepted for publication: nothing is
published on its basis and the auditor is asked again with the concrete errors
named. An answer that carries no valid verdict is asked again and does not end
the release on its own, without a repeat counter or hard limit. Judging a
result adds no findings of its own and never replaces the auditor. The gate
declares its allowed decisions to the model service through native tool
calling and acts on the structured choice, keeping the text path for services
without that capability; an answer that carries no usable structured decision
is never taken as one and the gate asks again without a repeat counter or hard
limit. A finding the recorded evidence does not support is not enforced as
blocking, while a supported finding stays available for routing and reporting;
the gate records its decision, the evidence relied on and the retained and
rejected findings, and the returned verdict stays unchanged and
distinguishable.

A correct result proceeds by the release policy: a pass publishes after the
internal alpha versions have been replaced by the final version; a fail
carrying a critical or major finding sends that finding back to work and
publishes nothing; a fail carrying only non-blocking findings publishes with
its findings kept in the audit report. The task review result is judged by the
same validity check before the task becomes complete: a review that does not
cover every acceptance criterion it was asked to judge, that passes while a
criterion failed or lacks evidence, or whose verdict contradicts the recorded
outcomes of the checks run for that task is never accepted and the reviewer is
asked again with the concrete errors named. A result produced in one audit
pass and one produced through helper reviewers is judged by the same rules,
helper output is evidence and never the verdict, and a result delivered
through declared actions or as text when none are declared receives the same
decision. The release record reports the returned verdict and findings, the
gate's decision, the errors named on a re-ask, and the internal alpha versions
replaced by the final version.

**Audit findings.** A finding does not stop the train by itself. The audit
model receives the unit and program run results and decides the action for
each finding: create a new task with its title, functional request, acceptance
and repository; return a named existing task to implementation; or take no
action. The runtime applies that decision and never invents a task from a
finding or a failed command. A critical or major finding sends the change set
back to work, and nothing of that change set is published; a blocking finding
without a usable action stops the release for the controlling agent. An audit
that fails without a blocking finding still publishes, and its findings stay in
the audit report.

**The finalizer decides every changed file.** Before publication the model
finalizer decides every uncommitted file, product and control record alike,
with commit, revert or ignore. The runtime commits only the control artifacts
it just wrote; a manual or invalid edit under a control path therefore cannot
be published without a decision.

**The published version.** The published version is the one the release report
names. The engine computes it and performs the publication; no approval of a
version is asked of a person. The outcome reported to the person states the
version assigned to each repository of the release and whether that repository
was published, and that statement matches the release's recorded state and the
version actually in use.

### Acceptance

Delivery of this area is judged by reading, and is accepted when a reader can
confirm each of the following from the text above:

- nothing is published before every task in the release is done and the
  whole change set has been audited, and a release without its audit is not
  published;
- publication is refused, naming the missing audit, when no verdict exists for
  the change set, when the audit did not complete, and when the verdict belongs
  to another change set;
- the engine computes the version from the release history and the change
  description, with fixes advancing the patch position, new behaviour the minor
  position, and a major release starting at `1.0.0` and afterwards opening a new
  major line;
- a release tag points at the commit the release produced: an existing tag at
  another commit is deleted and recreated on the current release commit and
  the remote tag is replaced; a later change is a new version;
- a release of a request sized as several is judged against that release's own
  bounded scope, its own missing functionality is reported, a functionality the
  roadmap allocates to a later release is never reported as missing, the report
  states the scope it judged, and a request sized as one release is planned and
  audited as the whole recorded request;
- the audit model receives the run results and decides for each finding
  whether to create a task, return an existing task to implementation or take
  no action, the runtime creates no task from a finding or a failed command,
  and a blocking finding without a usable action stops the release for the
  controlling agent;
- the release auditor declares its stage actions through native tool calling,
  executes the returned calls with their results fed back, returns a failed
  result for an unknown, disallowed or malformed call and continues, refuses
  action syntax or a fixed structured answer in text while native calls are
  available and asks again without a repeat counter or hard limit, and reaches
  the same audit result through the plain text path when the service lacks that
  capability or the answers come from outside the product;
- the release train's delegated reviewer subagent and the release finalizer
  declare their stage actions through native tool calling, act on the
  structured selections they return, refuse text, fixed structured text and
  action markup while native calls are available and ask again without a
  repeat counter or hard limit, and reach the same review findings and version
  replacements through the plain text path when the model service lacks that
  capability;
- the task reviewer declares its review-stage actions through native tool
  calling, records the verdict and blocking findings from the structured call
  and not from the answer text, refuses other-stage actions and malformed
  calls, refuses an answer with no structured call, action syntax or action
  markup while native calls are available and asks again without a repeat
  counter or hard limit, and reaches the same verdict, blocking findings and
  review record through the plain text path when the model service lacks that
  capability;
- every audit result, pass or fail, is judged before publication on its
  recorded evidence, an incorrect result publishes nothing and is returned to
  the auditor with the concrete errors named, an answer without a valid verdict
  is asked again without a repeat counter or hard limit, a correct pass
  publishes after the internal alpha versions are replaced by the final
  version, a fail with a critical or major finding goes back to work without
  publication, and a fail with only non-blocking findings publishes with its
  findings kept in the audit report;
- a task review that does not cover every acceptance criterion, passes while a
  criterion failed or lacks evidence, or contradicts the recorded check
  outcomes is never accepted and is returned to the reviewer with the concrete
  errors named;
- findings the recorded evidence does not support do not block while supported
  findings stay available for routing and reporting, and the gate records its
  decision, the evidence relied on and the retained and rejected findings
  without altering the returned verdict;
- one audit pass and helper reviewers receive the same decision with helper
  output treated as evidence and never the verdict, and declared actions and
  text answers receive the same decision;
- the release record states the returned verdict and findings, the gate's
  decision, the errors named on a re-ask, and the internal alpha versions
  replaced by the final version;
- only a critical or major finding sends the change set back, and a failing
  audit without a blocking finding still publishes with its findings kept in
  the audit report;
- the finalizer decides every changed file before publication, including
  control records, while the runtime commits only the artifacts it wrote;
- the release report names the published version, neither a person nor an agent
  chooses it in advance, and the reported outcome states the assigned version
  and the publication state that actually hold.

## 5. Proposed file changes and the owner's decision

### Required behaviour

**A proposal per change, before application.** When a request made in an
interactive session would change the project's files, the engine states each
change as its own proposal before any of it takes effect. A proposal names the
file it would change, states whether that file is created, modified or deleted,
and shows the content that would be added and the content that would be removed,
so that additions and removals are distinguishable. An answer that changes
several files raises one proposal per file, in the order the answer named them.
A request that only asks a question or reads state produces no proposal and
behaves as before.

**Awaiting a decision.** Each proposal belongs to the session and to the request
it came from, and says that it awaits the owner's decision. While a proposal is
undecided no part of it is applied and the request is not reported as done: the
session reports the request as awaiting confirmation and keeps its dialogue
readable.

**The decision.** The owner confirms or rejects each proposal from inside the
same session, one decision for one change. A decision never applies, discards or
reports another change of the same request. Confirmation applies exactly the
file, the additions and the removals that proposal showed — no file, no addition
and no removal outside it — and reports the outcome for that file. A rejection
applies nothing, leaves that file as it was, and is reported as a normal outcome
of the request rather than as an error. A decision is taken once: a second
decision on an already decided proposal changes nothing, applies nothing twice,
and reports the outcome already recorded.

**The request's outcome.** When every change of a request is decided, the session
reports the request as completed together with the outcome of each of its
changes — which files were applied and which were rejected. A request one of
whose changes could not be applied is not reported as done.

**An outdated proposal.** A proposal whose intended change no longer matches
the file is not applied. The owner is told which file changed, nothing of the
outdated proposal takes effect, and a fresh proposal for the same change is
shown and can be decided in its place.

**A failed application.** If applying a confirmed proposal fails, the session
stays open, states what failed and what the owner can do next, reports that
file as it actually is, and never reports the request as done.

**Continuity.** After a decision the session stays open and accepts the next
message; a message sent while a change still awaits its decision is accepted,
kept, and answered once the decisions of the request that raised it are taken. A
proposal that still awaits a decision remains readable and decidable after the
client restarts and returns to the same conversation.

**The engine owns the change.** A client's confirmation only expresses the
owner's decision: running the work, applying the change, checking it and
recording the accepted result stay with the engine, and a session writes to the
project's files only through a confirmed proposal. The parameterized command
surface used by scripts keeps its previous behaviour: a change submitted from a
script produces the outcome it produced before, without a proposal.

### Acceptance

Delivery of this area is judged by reading, and is accepted when a reader can
confirm each of the following from the text above:

- an answer that would change the project's files states one proposal per change
  before anything is applied, naming the file with its nature and showing the
  added and the removed content distinguishably;
- while a proposal is undecided nothing of it is applied and the request is not
  reported as done, and a request that only asks a question or reads state
  produces no proposal;
- an explicit confirmation applies exactly what its proposal showed and nothing
  of another change, and a decision on one change never applies or discards
  another;
- when every change of a request is decided, the request is reported as
  completed with the outcome of each of its changes — which files were applied
  and which were rejected;
- a rejection applies nothing, leaves that file as it was, is a normal outcome
  of the request, and the session continues with the next message;
- a repeated decision changes nothing, applies nothing twice and reports the
  outcome already recorded;
- an outdated proposal applies nothing and a fresh proposal is shown for the
  same change;
- a failed application keeps the session open, states what failed and the next
  step, reports the file as it actually is and never reports the request as
  done;
- a pending proposal remains readable and decidable after a client restarts,
  and a message sent while a decision is outstanding is answered once the
  decisions of the request that raised it are taken;
- the engine applies, checks and records the accepted result itself, and a
  scripted command keeps its previous outcome.

## 6. Interactive session behaviour

### Required behaviour

**An answer arrives while it is produced.** In an open session the answer to a
message reaches the reader while the answer is still being written: its
already-produced text is readable piece by piece before the answer completes, in
the order the model produced it, and the pieces together are exactly the
finished answer. When the model can only hand the answer over whole, the answer
reaches the reader as soon as it exists, with nothing added, and the session
states that it arrived whole rather than live. The request's own outcome is
reported after the answer's text.

**Input during a run.** A message sent while a request is running is accepted
into the same session. It is kept exactly as it was sent — its line breaks and
formatting included — and it is answered only after that request's outcome;
nothing sent is dropped, moved ahead of the running work or merged into it.

**Separate regions.** In an open session the dialogue already held, the answer
being produced, the state of the work and the input line are separate, and none
of them overwrites another: the earlier dialogue stays readable while a request
runs, the text an answer already delivered is never replaced, reordered or
rewritten by the work that follows, and a message sent while the work runs
becomes its own request beside the answer in progress.

**Input without a length limit.** A request is taken as it was entered. A
message of many lines and a pasted block of several thousand characters reach
the work complete and unchanged: no request-length limit applies, and nothing
is trimmed, split into further messages or discarded. The same holds when the
message is handed to the engine through its session command.

**Interruption.** An answer in progress can be interrupted from the same
session. It stops, the part already delivered stays readable and is marked
interrupted, the request is recorded as interrupted, and the session remains
usable for the next message.

**Actions.** Every action the session takes appears in the order it happened,
naming what it acts on and whether it is running, completed or failed. A failed
action states the reason it failed, and a failed action does not end the
session.

**Live work reporting.** While the work runs the session reports where the work
stands: the current release and its stage from planning through the work on its
tasks and their verification to the release's audit and finalization, together
with how many of its tasks are finished out of the total; the current task and
the concrete stage it is passing through, naming the role or stage it is at,
including a return to an earlier stage; each concrete action as it begins and
ends or fails; and the ordered history of the work on the release — its stages,
its tasks and the actions taken on it. A caller that starts following while work
is already running first receives the current state and the release's history
before any later change, and every reported value is the one the project's own
record holds at that moment.

**File changes.** A request that would change the project's files writes
nothing by itself. The session states each change as its own proposal naming the
file and the lines it adds and removes, and waits for a decision. Each proposal
is confirmed or rejected inside the same session; only a confirmation applies
exactly what that proposal showed, a rejection applies nothing, and the
request's outcome names every change of it with its decision and state. The
engine applies, checks and records the accepted result itself.

**Continuity.** Reopening a session for the same project restores the dialog it
already had — messages, answers, actions, interrupted answers and decision
outcomes in the order they happened, with an interrupted answer marked — and a
new message continues in that same context. A change left undecided when the
session ended is offered again and can still be decided; an already decided
change reports its recorded outcome instead of being applied a second time; and
a message sent while a decision is outstanding is held and answered once that
decision is settled.

**A model failure keeps the session open.** When the model cannot be reached,
refuses, times out or answers nothing usable, the session stays open. An answer
that fails while it is being written keeps its already-produced text readable
and marked incomplete. The cause is recorded with that request's outcome rather
than as a fault of the change, and the person is told what happened and what to
do next; the session answers the next message normally. A later retry starts a
new answer and never continues the text the failed one left behind.

### Delivered observation

This area is delivered. It is observed in one fresh continuous session driven
twice by a plain program inside the project's own verification: once with the
session on ordinary pipes, with no terminal present, and once with the session's
input and output attached to a real terminal device (a pseudo-terminal in raw
mode), with no window or terminal emulator present. Both runs use no
network access, container service, cloud resource or paid model call. The
[behaviour delivery audit](engine-behaviour-audit.md) records exactly one named
observation for each session behaviour this observation covers; every
observation below was produced in both transports:

- **S1 — a fresh session for a caller:** a newly started session for a new
  project with no earlier dialog ran as a child of a plain program, once over
  pipes with no terminal attached to either side and no controlling terminal of
  its own, and once with its input and output on a real terminal device; in both
  runs its model requests were answered through the engine's file bridge with no
  provider credential.
- **S2 — live pieces before the end:** an answer's text was read in more than
  one live piece before the request's outcome, the pieces together equalled the
  finished answer, and the outcome was reported after them.
- **S3 — messages submitted while the answer arrives:** two messages were
  accepted as their own requests while the first answer was still arriving,
  began only after that answer's outcome, and were answered in full in
  submission order with their text unchanged.
- **S4 — a many-line request:** a request of many lines reached the work
  complete with its line breaks intact, and read back unaltered.
- **S5 — an interruption:** an answer interrupted while it was arriving stopped,
  kept the part already read marked interrupted, and the session answered the
  next message.
- **S6 — actions at their start and end:** every action was reported when it
  began and again when it ended, naming its target and its outcome, in order,
  including one that failed with its reason; the failure did not end the
  session.
- **S7 — proposed changes shown:** one answer raised two proposals in order,
  each naming its file and its nature with its added and removed lines, and
  nothing was written before the decisions; a request that only asked which
  files were present produced no proposal.
- **S8 — each change decided separately:** accepting the first change applied
  exactly its file and left the other as it was, repeating that decision changed
  nothing, rejecting the second left its file as it was, the engine recorded the
  accepted result itself, and the request completed naming both decisions and
  the state of each file.
- **S9 — a reopened session and its dialog:** after reopening, the earlier
  dialog — messages, answers, actions and decisions — read back unchanged and in
  order with the interrupted answer marked, and a new message continued it in
  the same context with the earlier messages present to its request.
- **S10 — an undecided change and a held message:** a change left undecided when
  the session ended was offered again unchanged after reopening beside the
  earlier decision that reported its recorded outcome without applying again,
  and a message submitted while that change was undecided was held and answered
  once the decision was recorded.
- **S11 — a request that could not be answered:** a refused request ended with
  its cause and the next step, left the session open with the earlier dialog
  intact, and the following message was answered normally as a new answer rather
  than a continuation of the failed one.

The verification passes only while every named observation is produced, and a
run in which one of them is absent fails and names the behaviour that was not
observed.

### Acceptance

Delivery of this area is judged by reading this behaviour together with the
recorded session in the [behaviour delivery audit](engine-behaviour-audit.md),
and is accepted when a reader can confirm each of the following:

- with a request running, the answer's text is read before the request's own
  outcome; a model that writes in parts yields more than one live piece, the
  pieces together equal the finished answer, and a whole answer arrives at once
  and is marked whole;
- a message sent during a running request appears as its own request, is
  answered only after that request's outcome, and its text arrives exactly as
  sent;
- while a request runs, the dialogue already held stays readable and unchanged,
  the part of the answer already delivered is not replaced or reordered, and a
  message sent then becomes its own request beside the answer in progress;
- a request of many lines and a pasted block of several thousand characters
  reach the work complete and unchanged, with no request-length limit and
  nothing trimmed, split into further messages or discarded;
- an interrupted answer ends marked as interrupted with the part already
  delivered kept, and the next message is answered in the same session;
- a failure while an answer is being written leaves the part already read
  marked incomplete, states what happened and what to do next, and a later
  request starts a new answer instead of continuing that part;
- while a request runs, its actions are read in the order they happened with
  what they act on and their state, and a failed action states its reason;
- a file-changing request reaches no file before a decision and states one
  proposal per file with the lines it adds and removes;
- confirming one proposal applies exactly its shown content, rejecting another
  applies nothing, and the request's outcome names both with their decisions;
- after reopening, the earlier dialog is read in the order it happened with the
  interrupted answer marked, and a new message is answered in that same context;
- after reopening, an undecided change is offered again and can be decided, a
  decided change reports its recorded outcome without a second application, and
  a message held by an outstanding decision is answered once it is settled;
- an unreachable, refused, timed-out or unusable answer leaves the session open,
  records the cause with that request's outcome rather than as a fault of the
  change, and states what happened and what to do next.

### Scope of the proof

The engine's side of the session is what this area specifies and what the
recorded session proves. The separate client's screen, keyboard handling,
marked-up rendering, installer and release are that project's own proof and are
not claimed here.

### The engine's own console session

The engine's own console is the interactive session the engine runs itself for a
person at a terminal, beside the session the separate client drives. It
delivers the session behaviour above on its own terms, and the behaviour stated
here is the requirement by which its delivery is judged.

**Regions and scrolling.** In an open console session the dialog already held,
the answer to the current request, the state of the work and the input line are
separate regions and none overwrites another. Every line of the dialog is
written once and stays where it was written, so the terminal's scrollback keeps
the whole dialog readable and scrollable while the work runs; the answer to a
message is written into that dialog as its own lines, apart from the steps that
produced it; and the activity the console shows while it works occupies one line
of its own, cleared when the work is over, so the input line that follows is
neither lost nor overwritten. The activity line is redrawn where it stands and
is never appended to the dialog: the dialog gains no line from it, and a change
of the work does not repeat the state on the screen.

**Input as entered.** A request entered in the console reaches the work exactly
as it was entered. A message continued over several input lines, a message of
many lines and a pasted block of several thousand characters all arrive
complete and unchanged: every character, every line break and the inner spacing
are kept, nothing is trimmed, split into further messages or discarded, and no
request-length limit applies. Only a command is recognised from the trimmed form
of what was entered. The console takes one message at a time: while it works it
reads no input, keys pressed before the next prompt are not taken as a message,
and the prompt after the work starts from an empty input line.

**Actions in order.** While the work runs the console reports every step it
takes in the order the steps happen, each step naming what it acts on — the
project and the task — and the state the step reached, including a step that
fails and the reason it gives. A failed step does not end the session.

**A failure keeps the session open.** When the answer cannot be obtained — the
engine cannot be reached, refuses, times out, or answers with content that
cannot be read — the console ends that request stating what happened and what to
do next, keeps the session open with the dialog it already holds intact, and
answers the next message as its own request. An operation that stops with an
error is reported the same way.

#### Delivered observation

The console's session behaviour is exercised by the project's own console
checks, and each observed behaviour is named here:

- **K1 — a request continued and a request pasted:** a message entered over three
  input lines reached the work with its line breaks and its inner spacing
  intact; a message entered with leading and trailing spaces reached the work
  with exactly those characters; and a pasted block of more than seven thousand
  characters over many lines arrived complete and unchanged, with no
  request-length limit applied.
- **K2 — the work reported in order, line by line:** the steps the console
  reported while it worked were captured in the order the steps happened, each
  naming its target and its state, each as its own line, and nothing reordered
  or rewrote a line already reported.
- **K3 — every failure kind leaves the session open:** a model that could not be
  reached, one that refused, one that timed out and one whose answers could not
  be read each ended their request with the cause and the next step, and the
  next message in the same session was answered normally.
- **K4 — a script beside an open console session:** with a console session open
  at its prompt, the documented non-interactive commands returned exactly the
  outcome and the content they returned with no session open, completed on
  their own instead of waiting or being refused, and the session ended normally
  afterwards.

A run in which one of these observations is absent fails and names the
behaviour that was not observed.

#### Acceptance

Delivery of this area is judged by reading this behaviour together with the
recorded observations above, and is accepted when a reader can confirm each of
the following:

- a message continued over several input lines keeps every character, and a
  pasted block of several thousand characters reaches the work whole;
- a message reaches the work exactly as it was entered — inner and outer spacing
  included — with no request-length limit and nothing trimmed, split or
  discarded, while keys pressed before the next prompt are not taken as a
  message;
- every step of the work is reported in the order it happened, each naming what
  it acts on and the state it reached, as its own line, and a failed step states
  its reason without ending the session;
- the activity while the work runs occupies one line that is redrawn in place
  and cleared when the work is over, and it never adds a line to the dialog or
  repeats the state on the screen;
- an unreachable, refused, timed-out or unreadable answer ends that request with
  the cause and the next step, leaves the session open with its dialog intact,
  and the next message is answered;
- a script's documented non-interactive command returns the same outcome and the
  same content while the console session is open as it does with no session
  open, and completes on its own.

## 7. The script surface beside an open session

### Required behaviour

**Where a command runs.** An operation served by the daemon is executed inside
the running daemon; the command line only forwards the invocation and relays the
daemon's outcome unchanged — its reply, or its failure with the reason. A failed
forwarded operation is reported as a failure with its reason, never as a silent
or partial success. A forwarded command that arrives while no daemon is running
starts one first and completes through it, so a caller needs no separate start
step and sees the same observable outcome whether or not a daemon was already
running.

**Operations that stay direct.** Some operations are not forwarded; they are
carried out directly in the invoking process, each for its own reason.

- The daemon lifecycle operations control the daemon rather than being served by
  it. Running the daemon runs it in the foreground; starting a background daemon
  starts one only when none is running and reports the daemon it started;
  reporting answers whether a daemon is running and which installed engine copy
  it runs from; and stopping ends the daemon the engine identifies as its own,
  so one daemon serves the project afterwards. Each answers with its own
  reported result — the running daemon, the started daemon's identity, the
  running state together with the engine copy in use, or the outcome of
  stopping.
- The pure reports — the version report and the cost report — must work before
  any setup and must never start a daemon; each answers with its report's own
  value.
- The long-lived sessions — the engine's interactive console session, its
  project server and its streaming session — hold an ongoing connection
  instead of a one-shot request; each produces its own continuous output for as
  long as it lasts.

Every other operation the engine offers is served by the daemon as described
above.

**The same caller view.** Forwarding changes nothing a caller observes: the
operations offered, the arguments each accepts and the single result a call
yields stay exactly as described, so what a caller reads is unaffected by where
its outcome was produced.

**The same result.** The parameterized command surface used by scripts keeps its
documented behaviour while a session is open — whether that session is the one
the delivered environment is used through or the engine's own console session. A
command run by a script returns the result it returns when no session is open:
the same outcome, the same reported content for the project it asks about, and
the same success or failure.

**Completion and independence.** An open session does not make a script's
invocation wait, and does not make it be refused: the invocation completes with
its normal outcome. Nor does an open session consume, delay beyond its normal
run or alter the outcome of the script's invocation, and the script's invocation
likewise leaves the session's own dialogue and its answers as they are. Two
channels of the same engine — an open session and a script's command — work
beside each other without one standing in for the other.

### Acceptance

Delivery of this area is judged by reading this area together with the checks
named in the [behaviour delivery audit](engine-behaviour-audit.md), and is
accepted when a reader can confirm each of the following:

- an operation served by the daemon is executed inside the running daemon, the
  command line only forwards the invocation and relays its outcome unchanged —
  its reply, or its failure with the reason — and a failed operation is reported
  as a failure with its reason, not as a silent or partial success;
- a forwarded command that arrives while no daemon is running starts one first
  and completes through it, so a caller needs no separate start step and sees
  the same observable outcome whether or not a daemon was already running;
- the daemon lifecycle operations stay direct because they control the daemon
  rather than being served by it: running the daemon runs it in the foreground,
  starting a background daemon starts one only when none is running and reports
  the daemon it started, reporting answers whether a daemon is running and which
  installed engine copy it runs from, and stopping ends the engine's own daemon
  so one daemon serves the project afterwards;
- the pure reports — the version report and the cost report — stay direct
  because they must work before any setup and must never start a daemon, and
  each answers with its report's own value;
- the long-lived sessions — the engine's interactive console, its project
  server and its streaming session — stay direct because they hold an ongoing
  connection instead of a one-shot request, and each produces its own continuous
  output for as long as it lasts;
- every other operation the engine offers is served by the daemon, so a reader
  determines for each operation whether its outcome is produced in the invoking
  process or inside the daemon;
- forwarding changes nothing a caller observes: the operations offered, the
  arguments each accepts and the single result a call yields stay as described;
- a script's invocation returns the same outcome and the same reported content
  for its project while a session is open as it does with no session open,
  whichever of the two sessions is open;
- an invocation run while a session is open completes with its normal outcome
  instead of waiting indefinitely or being refused;
- the session's own dialogue and outcomes are unchanged by the script's
  invocation, and the session answers its next message normally.

## 8. Agent questions to the owner

### Required behaviour

**One structured question.** An agent that needs a decision the owner alone can
make puts a question instead of guessing: a short prompt, an ordered set of
ready-made options each carrying a label and a short description, and an
always-available way for the owner to answer in their own words. A question
carries at least one option, and two options never carry the same label.

**Only a granted agent asks.** The capability is granted per agent. An agent
that does not hold it cannot put a question through this mechanism and its work
continues as it does today. An agent granted the capability later can ask
without any other change.

**A single answer for a single-select question.** A single-select question is
answered by exactly one thing: one of the offered options or the owner's own
words. An answer that carries an option together with own words is refused, and
so is an answer that carries neither. The delivered answer names the chosen
option, or states that it is the owner's own words, and carries those words
exactly as the owner wrote them. A chosen option keeps the label and the
description it was offered with.

**A multi-select question.** A multi-select question accepts more than one of
the offered options at once and, in addition, the owner's own words. The
delivered answer carries exactly the chosen options, in the order they were
offered, plus the owner's words when they were given, and never an option that
was not chosen. A multi-select answer with nothing chosen and no own words is
refused: no decision is delivered and the question stays open for the owner to
answer again.

**Suspension.** An agent that puts a question suspends its own turn until an
answer or a decline exists; it neither continues nor assumes a default decision
meanwhile. The suspended agent reports the open question instead of doing work
that depends on it.

**Several pending questions.** The open questions of a project are read together
in the order they were asked. The owner answers them one at a time, and each
answer is attached to the question it answers and to the agent that asked it. An
answer is never applied to another question, whether the questions come from
different agents or from the same agent at different times. An agent receives
only the answers to its own questions.

**A question is reported without a request.** While a client follows a session
and the owner sends nothing, the reported session state names every question an
agent waits on for that session's scope, in the order the questions were asked.
Each reported question states its text, the project it was asked in, whether it
takes one answer or several, and every offered option with its label and its
description in the order the agent offered them, and it offers the owner's own
typed answer besides those options. A session following one project reports that
project's questions only; a session following every project reports each
question with the project it was asked in and never attributes a question to
another project. A question raised while the session is open becomes part of the
reported state without the owner sending anything and stays reported while it
waits; once an answer is recorded it no longer waits and no longer appears as
pending. Reporting a question answers nothing and changes no work, and an
approval or staging gate of the engine is never reported as an agent question.

**One delivery per set of waiting questions.** The questions an agent waits on
together are answered as one delivery: an answer is handed to the asking agent
only once every question of that delivery is settled, so a question still
waiting holds the whole set, and an answer that does not fit its question is
recorded nowhere and leaves that question waiting. The handed answer names the
question it answers and the decision taken, with the chosen options' labels and
descriptions and the owner's own words as recorded, and only a granted agent
receives it. Handing happens once: a further read of the session state and a
session reopened after the answer was recorded never hand it over again. A
question raised before the owner next follows the session and the answer
recorded for it both survive, so the waiting question is reported and the
recorded decision is handed over once.

**A decline.** The owner may decline a question. A declined question is a
legitimate outcome, not an error: the asking agent is told that no decision was
given and does not proceed as though an answer existed.

**The record.** Every question, the answer given or the decline, and the agent
that asked stay readable in the project's conversation history for both the
owner and the agent.

### The engine commands

The parameterized command surface exposes the mechanism to a client:

- `forgel session` — the session state a client reads while the owner sends
  nothing. While the session has a project, its report carries that project's
  waiting questions in an ordered `questions` list, and an empty list once none
  waits. Each entry carries the same fields the `questions` command returns:
  its `id`, unique within the project and unchanged for as long as the question
  waits, the asking `agent`, its `prompt`, its answer form and the offered
  `options`, each with its `label` and, where the agent supplied one, its
  `description`, in the order the agent offered them. The answer form tells
  apart a question answered only in the owner's own words, which offers no
  `options`, a question answered with exactly one of the offered options or in
  the owner's own words, and a question reported as `multi_select` and answered
  with any number of the offered options together with the owner's own words.
  A waiting question stays in the report on every read for as long as no answer
  is recorded, including while the session is idle, and a question stops being
  reported once the owner's answer is recorded while the project's other
  waiting questions remain. A session with no project reports no questions,
  even while questions wait in projects, and one project's questions are never
  reported for another. Reading the state answers nothing and changes no work.
- `forgel questions` — the open questions of a project in the order they were
  asked, as a `questions` list. Each entry carries `id`, `agent`, `session`,
  `prompt`, `options` (each `label` and `description`), `multi_select`,
  `free_text`, `asked_at`, `status` and `answer`.
- `forgel answer --question <id>` — records the owner's answer. `--option`
  names one offered option by its label or its position counting from zero and
  repeats for a multi-select question; `--text` carries the owner's own words;
  `--decline` records that no decision was given. The answer names one of the
  two kinds for a single-select question and at least one of them for a
  multi-select question.

The answer command returns the answered question and the `decision` the asking
agent receives: `question`, `agent`, `prompt`, `multi_select`, `declined`,
`choices` (each chosen option's `label` and `description`, in the order offered)
and `text` (the owner's own words exactly as written) with `own_text`. A refused
answer reports the error and returns the same question in its open state, so the
owner is asked again.

### Acceptance

Delivery of this area is judged by reading this area together with the engine's
tests, and is accepted when a reader can confirm each of the following:

- an agent holding the capability puts a single-select question with options
  carrying labels and descriptions and the owner's own words available, and the
  delivered answer names the chosen option and the agent resumes with it;
- an answer carrying an option and own words at once, or neither, is refused,
  and the delivered answer carries the owner's words exactly as written;
- a multi-select answer carries exactly the chosen options in the order offered
  plus the owner's words, and an empty multi-select answer is refused and asked
  again;
- a suspended agent performs no work that depends on its open question until an
  answer or a decline exists;
- several open questions are read as one ordered list, and each answer reaches
  only the agent and the question it belongs to;
- an agent without the capability cannot put a question and its work continues
  as before, and an agent granted the capability later can ask;
- a declined question tells the asking agent that no decision was given;
- a session that sends nothing reports every waiting question of its scope with
  its identifier, the asking agent, its text, its project, whether it takes one
  answer or several and each option's label and description, a question raised
  while it is open appears without a message, a waiting question stays reported
  on every read including while the session is idle, an answered question stops
  being reported while the others remain, and a session with no project reports
  none;
- an answer reaches the asking agent once, naming the question it answers and the
  decision recorded, only after every question waiting with it is settled, and
  neither a later read nor a reopened session hands it over again;
- every question, answer and decline stays readable in the conversation history
  together with the asking agent.

## No open questions

Every choice this document could have left open is decided above: the state a
task is in and how it reaches a final one, what interruption does, which
operations remain available in any state, when the engine works and when it
waits, when it retries and what a hold states, what a model answer is, what
giving up means and what makes a running call frozen, how a version is computed
and published, how a session
request's file changes are proposed, decided and applied, how a session
delivers an answer, takes input during a run, shows its actions and changes,
survives interruption and reopening, and stays open on a model failure, how a
waiting agent question reaches an idle session and when its answer is handed to
the agent that asked, where an operation invoked from the command line runs,
what a caller receives back and what happens when no daemon is running, and
what the parameterized command surface returns to a script while a session is
open.
No alternative is deferred to a later decision.
