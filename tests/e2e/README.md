# Forgel E2E

Nine end-to-end drivers live here:

- `run_self_hosting_e2e.py` — the offline self-hosting gate declared in
  `environment.yaml`.
- `run_client_e2e.py` — the cross-repository daemon + Forgel Code gate declared
  in `environment.yaml`.
- `run_session_e2e.py` — the one-continuous-session gate declared in
  `environment.yaml`.
- `run_control_e2e.py` — the separate-control-repository gate declared in
  `environment.yaml`; it also declares the long-output delivery scenario.
- `run_release_session_e2e.py` — the whole release behaviour proven in one
  interactive session, declared in `environment.yaml`.
- `run_client_terminal_e2e.py` — the installed client on a real interactive
  terminal, declared in `environment.yaml`.
- `run_daemon_api_e2e.py` — the documented daemon API contract and test
  progress reporting against a real local daemon, declared in
  `environment.yaml`.
- `run_planner_gates_native_e2e.py` — the planner-facing gates, the converted
  roles, the quality check verdict and the completeness decision on native tool
  calling in the real engine, declared in `environment.yaml`.
- `run_blog_e2e.py` — a manual end-to-end test of the Forgel harness.

## Self-hosting gate

`environment.yaml` declares the `e2e` commands a run executes. The first is
the self-hosting smoke:

```bash
python3 -m forgel.test_wrapper --adapter forgel-e2e -- env FORGEL_MODEL_MODE=script PYTHONPATH=src python tests/e2e/run_self_hosting_e2e.py
```

The driver is an offline smoke of Forgel on itself:

1. adopt a local fixture repository (a tiny git repository made in a
   temporary directory);
2. plan a milestone with the scripted model (`FORGEL_MODEL_MODE=script`);
3. run one task through the coding agent, task QA and task review;
4. stop at the approval gate;
5. drive one project through a whole cycle of the pipeline, across a recorded
   staging decision, and observe it settle at the outcome it reached.

The run never touches the network, Docker or cloud resources. A green review
completes the task, and the driver observes the project reach `done` through
its recorded review. The temporary home and
fixture repository are removed on exit.

The driver exits non-zero when any gate is red (missing scripted model, a task
that did not stop at the gate, QA or review failure, a stage that ran a second
time, a cycle that returned to its first stage, a project that left the staging
approval gate without a recorded decision, or a settled project that started
work on its own). `tests/test_e2e.py` invokes every declared `e2e` command and
asserts exit code 0, so the suite covers both gates.

## Client gate

The second `e2e` command is the cross-repository integration gate:

```bash
python3 -m forgel.test_wrapper --adapter forgel-e2e -- env FORGEL_MODEL_MODE=script PYTHONPATH=src python tests/e2e/run_client_e2e.py
```

It provisions the **real client** from the `code` repository together with the
project's **real client library** from the `sdk` repository in its own isolated
environment, built offline without a stand-in, copy or subset of either, and
drives the **installed** client against a **real running daemon** of this
repository through that library over the daemon API. The scenario:

1. create a temporary project and engine home with no daemon running;
2. the client's first operation starts exactly one local daemon through the
   engine's own direct life-cycle operation, and reaches it as a same-machine
   client with no address or token configured;
3. `forgel-code projects` sees the project through the daemon API;
4. `forgel-code use <id>` selects it;
5. `forgel-code status` and `forgel-code session` report the project through
   the daemon API;
6. `forgel-code say "..."` sends the phrase through the daemon API, the daemon
   answers with the scripted model, and the client returns the answer.

Every invocation of the engine executable made on behalf of the client is
recorded and judged: only the local daemon's life cycle (starting it when none
is running, stopping it and reporting its state) and the engine's own version
report are permitted, so a client operation carried out by running the engine
command line makes the gate red. The run's own inspections of engine state are
kept apart from the client's recorded invocations.

The client repository is located through `FORGEL_REPO_CODE` and the SDK
repository through `FORGEL_REPO_SDK`. The environment contract declares
`mounts: [code, sdk]`, so the QA runner points these variables at the real
sibling paths locally and at `/code` and `/sdk` inside the sandbox. Without a
variable the driver falls back to the matching sibling next to this repository.
No network, Docker or provider model is used.

## Session gate

The third `e2e` command drives one continuous interactive session:

```bash
python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_session_e2e.py
```

It runs the real `forgel live` command as another process's child and speaks its
documented line-JSON contract. The same scenario is carried twice: once over
ordinary pipes, so the session is usable by a caller that is not a terminal, and
once with the session's input and output attached to a real terminal device (a
pseudo-terminal in raw mode), so the delivered session is also observed on a
terminal without any window or terminal emulator. It answers the session's model
requests through the engine's file bridge, so the run is offline and uses no
container, cloud resource or provider credential. One fresh session exercises,
in order: an answer arriving in pieces, two messages sent while that answer is
still arriving, an interruption, a large multi-line request, actions reported as
they begin and as they end (one of them failing), one answer whose two file
changes are each decided on its own — one accepted, one rejected — a further
change rejected, a change left undecided when the session ends, a restart in
which that change is offered again and an earlier decision reports its recorded
outcome, a message held by that outstanding decision and answered once it is
settled, the recorded conversation read back, a continuation of it, and a
request that fails followed by one that is answered normally. The run closes its
session processes on exit. Every check names what it observed and the transport
it was observed on; the observations are the evidence recorded in
`docs/engine-behaviour-audit.md`.

## Control gate

The fourth `e2e` command extracts the project control into a separate
repository and drives a scripted task through planning, review, the internal
alpha version, the audit, the version finalizer and publication. It declares
the named scenarios `control_extraction` and `acceptance_e2e`, and
`long_output_reaches_reading_roles`.

The `long_output_reaches_reading_roles` scenario starts from its own fresh
home, project and repository, so it runs alone or in any order with the same
outcome and depends on no state another scenario produced. The project gives
the model a small context, and one real task step runs a command whose output
is larger than that whole context window and ends with a distinctive failure
summary. The product's own coding agent executes the command, pages the
observation into the model prompt, serves the requested page and the read-back
of the earlier step over a requested character range, and hands a bounded
state to the next session; only the external model service is answered
deterministically from what the prompt actually says.

The reported observations state the first page, the tail page and the manifest
the model received within the context budget; the exact end text returned for
the requested page and for the requested character range, with the command run
once; the complete output kept and reachable page by page; the bounded state
handed to the next session; and the run continuing without a second handoff.
A run in which the end is withheld, an observation larger than one page is
handed whole or carried into the handoff state, or a handoff repeats is
reported as failed with the broken property named, never as passed or skipped.

The same scenario also drives the real task review and the real release audit
with a real command producing the same long failure. It records the first page,
the tail page and the manifest each role's material carries, the exact end text
served when that role requests the stored tail page, and one command execution.
Separately it withholds the tail from the reviewer's material and from the
audit's material and records that each outcome is reported as failed naming the
missing tail, never as passed or skipped; those cases also confirm the command
runs once and the stored tail stays reachable on a later pass.

## Release session gate

The fifth `e2e` command proves the whole release behaviour in one real
interactive session:

```bash
python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
```

It runs the real `forgel live` session as another program's child on a real
terminal device, with a real project behind it, and the real runtime loop in a
second child process. Only the answers of the external model service come from
outside the stack, through the engine's file bridge.

The session reports, step by step, with the expected outcome and the observed
one:

0. a status question with no work in progress answered plainly that no release
   and no task is in progress and that nobody is working, naming none and
   changing no record of the work;
1. a large product request answered, before any plan of it exists, with the
   sizing that was taken and with every resulting release named together with
   the functionality it covers;
2. the roadmap of the split request listing the later releases in order with
   their functionality, and the plan covering only the first release — a plan
   holding three tasks, the third adding a help screen that shows what every
   command does and the first two asking for work different from it and from
   each other;
3. the release worked by the runtime in a process of its own while the session
   stays open;
4. a message the owner writes while the task is worked: the daemon takes it up
   after the single step in progress while the task is still running, answers it
   from the live work state — naming the release stage, the task and its
   concrete stage, and the coder and what it is doing at that moment — reports
   the step boundary and the resumption, and the task then continues from the
   step it reached to its own recorded result without a step lost or repeated;
5. each of the three planned tasks followed to the end of its life: the task
   completing through its own checks and its independent review, the tasks
   taken in the order the release's own queue decides and none of them chosen,
   skipped or cancelled by the run;
6. the release still running after the second planned task and taking up the
   third, so it does not end with the second;
7. a status question answered with the current release and its concrete stage
   with its task counts, the current task and its concrete stage, the roadmap,
   and that nobody is working at that moment, matching the state the project
   recorded at the moment of the answer;
8. a question about the order in which control passes between the agents
   answered from the project's process description;
9. the owner's request to move an item to a later release, carried out and
   stated, with the roadmap holding it in the later release and no longer in
   its earlier place;
10. a later status question of the same session answered with the whole roadmap,
    the moved functionality shown in its new release and gone from its earlier
    one, and the task state of that moment;
11. the owner's request to replan the release with an added feature, carried out
    and stated, with the release's plan holding the feature;
12. the owner's request to cancel a task the release runs, carried out by the
    chat agent and stated as carried out, with the task no longer running
    afterwards;
13. the owner's request to change a task's requirements, carried out and stated,
    with the task's requirements holding the change;
14. the owner's request to stop the release, carried out and stated, with the
    release no longer running;
15. a compact request sized as one release and planned with no later release
    recorded, then the owner stops that release and a request bundling several
    unrelated compact features is sized as one release and planned with no
    later release recorded.

Every step names what was expected and what was observed. A step that cannot be
exercised counts as a failure and never as a skip, and one failed step leaves
the session red, naming the behaviour that is missing. A run in which one of the
three planned tasks does not reach completion — including a run whose record
ends the release with the second task — is reported as that failure, naming the
behaviour that is missing, and no step of the three is ever reported as skipped.

The same run also declares named scenarios for next-release selection, roadmap
entry activation, version timing and a confined replan of an active release,
listed in `e2e_scenarios` in `environment.yaml` so a task can run one scenario
or the set in another order:

- `release_lifecycle` — the release lifecycle steps above;
- `selection_none` — with no release active and no candidate, no release is
  selected and no work starts;
- `selection_single_planned` and `selection_single_roadmap` — one candidate
  becomes the active release by itself without a selection-agent consultation;
- `selection_multi_releases`, `selection_multi_roadmap` and
  `selection_release_and_roadmap` — several candidates are offered to the
  selection agent, it chooses, and exactly the chosen candidate becomes the
  active release;
- `selection_criterion_dependency`, `selection_criterion_continuation` and
  `selection_criterion_importance` — the owner's criteria in their order decide
  which candidate becomes active;
- `roadmap_activation` — the chosen roadmap entry leaves the roadmap, is carried
  exactly once as the active release and its description reaches the planner and
  shapes the plan;
- `version_timing_at_start` — the planned version is derived from the actual
  latest version at the moment active work begins, not from the planning-time
  record;
- `confined_replan` — the owner replans an active release through the real
  studio with an added requirement: the release's new plan contains that added
  requirement, no volume sizing runs, and the product description, the
  roadmap, the sizing of other requests and every other release and its tasks
  stay unchanged;
- `owner_message_step_boundary` — with the real daemon working on a task, two
  owner messages are taken up in order after the single step in progress while
  the task still runs, answered from the roadmap, release, task, concrete task
  stage and working agent, and the task then resumes from the step it reached
  to completion; then, in the real interactive session, a status question asked
  while the daemon plans a chosen release whose plan and tasks are not recorded
  yet is answered with that release named and planning under way, never that no
  release is in progress;
- `owner_message_other_agent` — the same step-level interruption holds for the
  requirements writer, whose interrupted work is kept and continues;
- `owner_message_planning` — a message sent while the planner works is taken up
  after the planner's single step and before its next step, answered with the
  chosen release named and planning under way, and planning carries on to its
  recorded plan;
- `owner_message_quality_verification` — a message sent while a task's check
  command runs waits for that command to finish, is taken up before the next
  step, and the task completes;
- `owner_message_review` — a message sent while the reviewer works is taken up
  after the reviewer's single step and before the next review step, and the
  task completes;
- `owner_message_release_audit` — a message sent while the release audit works
  is taken up after the auditor's single step and before the next audit step,
  and the release is audited and published;
- `owner_message_release_finalization` — a message sent while release
  finalization decides the uncommitted files is taken up after that single step
  and before the release is published;
- `owner_message_sizing` — a request handed to work is sized in the background
  and a message sent while sizing runs is taken up after that single step and
  before planning starts, with the sizing and the plan completed;
- `owner_message_product` — the same for the product description upkeep, whose
  single step finishes before the message is taken up and sizing follows;
- `owner_message_requirements_gate` — a message sent while the planner's
  requirements gate judges the plan is taken up after that single step and
  before the release's tasks are worked;
- `owner_message_review_gate` — a message sent while the review verdict gate
  judges a returned review is taken up after that single step and before the
  release moves on to its audit;
- `owner_message_selection` — a message sent while the selection agent chooses
  between offered candidates is taken up after that single step and before
  planning starts;
- `owner_message_task_respec` — requests to change the current and a queued
  task's requirements rewrite both, keep the queued task queued and let the
  current task continue;
- `owner_message_confined_replan` — changing the running release replans that
  release confined to it while work is suspended, leaving the roadmap, product
  description, other releases and sizing untouched;
- `owner_message_roadmap_request` — a new unrelated request during an active
  release is recorded on the roadmap while the task resumes and completes;
- `owner_message_new_request` — with no release active, a new request is handed
  immediately to sizing and planning instead of being recorded on the roadmap;
- `owner_message_planned_release_request` — while the only current release is
  planned and not started, a new unrelated request is recorded on the roadmap
  as one entry with no sizing, planning, new release or new task, and the
  planned release keeps its plan, tasks and state;
- `owner_message_paused_release_request` — the same outcome while the current
  release's work is paused;
- `owner_message_between_tasks_request` — the same outcome while the current
  release sits between its tasks with no task in progress;
- `owner_message_after_finished_release` — after a finished release a new
  request is sized and planned at once into a new release with its task, while
  the roadmap and the finished release stay unchanged;
- `owner_message_after_stopped_release` — the same outcome after a release the
  owner stopped;
- `owner_message_work_actions` — cancelling the running task and stopping the
  release while work runs are each carried out at the step boundary;
- `daemon_command_surface` — the installed engine is driven from a real
  interactive terminal session: the first command sent with no daemon running
  starts one daemon and completes through it, a later command is answered by
  that same daemon without starting another, reporting and stopping stay
  direct lifecycle operations that never start a daemon and end only the
  engine's own daemon, and a failing command keeps its documented baseline
  outcome while leaving the daemon running and usable. The run then executes
  the delivered Forgel Code installation, supplied with the project's real
  client library from the `sdk` repository, against that real installed engine,
  whose worker handling reports the daemon worker state, stops the engine's own
  worker and starts a worker without meeting an unsupported operation, and
  compares every exercised outcome and what program callers receive with the
  documented baseline of the previous direct handling path. The scenario fails
  on a regression, a substitute engine or daemon, or missing terminal
  capability.
- `command_surface` — the cleaned engine command surface is proven on the real
  product from a real terminal, from fresh state, with each property reported
  under its own name: the real interactive engine console runs on a terminal
  and its help, its suggestion and completion offering and the commands it
  handles name the same live commands, every one of them works in the session,
  and a removed command is absent from the offering and refused clearly without
  changing state; the real engine command line lists no deploy and refuses it
  as an unknown command without changing recorded project or task state, and
  its listing, help and installation diagnostic name only commands that exist;
  the chat agent offers only actions the engine can execute and performs no
  removed action; and the controlling agent refuses an unknown operation and
  the obsolete accept operation without rework, naming the refusal and leaving
  the recorded task state unchanged. A regression in any one property turns
  the run red naming that property.

Each named scenario starts from its own fresh, short-lived project state and
discards it afterwards, so running it alone, repeatedly or in another order
gives the same outcome, and the reset stays proportionate by preparing only a
small temporary project. The run executes the named scenarios again in the
opposite order and requires every outcome to match. The release-lifecycle
message step now asserts the step-level uptake and resumption instead of the
superseded iteration-boundary rule, while the other release-lifecycle steps and
their assertions remain in force; no scenario was removed from the declared
set.

## Client terminal gate

The sixth `e2e` command drives the **installed** client on a **real interactive
terminal**:

```bash
python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
```

The run happens in an isolated environment of its own, with its own fixtures and
client state, a real display with a real terminal emulator on it, and an
installation of the real client from the `code` repository together with the
project's real client library from the `sdk` repository, built offline without
a stand-in, copy or subset of either. The launched client reports its own
version, and that identity is part of the reported evidence. It reaches a real
running daemon of this repository through that library over the daemon API as a
same-machine client with nothing configured for access, and in the remote-daemon
scenario described below it reaches a daemon addressed remotely through an
explicit protected address and access token; only the answers of the
external model service come from outside the stack, through the engine's file
bridge. The engine executable is used only for the local daemon's life cycle
and the engine's own version report, and every invocation the client makes of
it is recorded and judged per scenario; a client operation that falls back to
the engine command line makes the scenario red.

Nothing on the terminal is simulated. Keystrokes, pointer drags and releases,
wheel turns, window resizes and interrupts are delivered to the session as real
terminal events, and every judgement is made on what the terminal shows and what
its selections hold: the screen and each row are read back through the terminal's
own selection, and a copy is read back from the clipboard the terminal filled.
The scenario reports, step by step, with the expected outcome and the observed
one: the client drawing its prompt, the first screen showing a text-art logo
with the installed client's version and the running engine's version, the
current project, the task list, the current work and the input window drawn in
four colours read back from the terminal's own pixels and different from one
another, the input window enclosed by a visible border, a selection over the
identity block and a selection crossing a section border staying selected and
copying exactly what they cover, the selected project's work drawn in a
working-state area of at most two rows that names the task in progress, the last
completed task with the completed count and the next queued task with the queued
count and prints no listing of the finished tasks, the same area following the
work while that session stays open — the in-progress task finishing and the next
queued task starting, in the same two rows and with no history block — a second
project's work named only for that project, a session started inside a repository
attached to a project showing that project with the startup folder named as its
source although the engine's session held another project, a session started
where neither the folder nor a command names a project stating that none is set,
showing every project unfiltered while the engine works on one of them, and
naming no project as active with no source claiming the engine's, a sent message
showing the work in progress while the engine works and that work moving on in
the same two rows, the session settling on the answer once the work ends, the
release the engine runs named with its stage and that stage following the release
while it runs, a message longer than one row wrapped over several rows with Up
reaching its beginning, Down reaching its end and a row between them reached and
edited, every keystroke of a typed message measured on the terminal's own screen
from its key event to its character's visible appearance while the session is
idle and settled, while an answer arrives progressively and while live work
events arrive with a populated session on screen, with the slowest measured
value reported and any keystroke beyond the accepted bound failing the gate, the
whole message echoed without rewriting the rows above it, a project picked through the
client itself followed by a resume command that continues that project's session
instead of refusing it as unusable, an answer shown, a state line that is not repeated while the state is unchanged,
the action a turn took shown as its own entry while the turn runs, the detailed
view opened with the whole target of that entry on the terminal and then left
for the ordinary view with the conversation and the prompt still there, markdown
and code drawn as their constructs, a selected row still selected after the
release and after the pointer moves, the clipboard holding exactly the selected
text, a change drawn as a diff while the file is still untouched, the session
asking for the decision and writing nothing while it waits, the decision applying
exactly the shown diff, a message written over several rows of the input window
and reaching the engine whole, text
corrected in place inside one line and inside a message of several lines with
the edited text arriving exactly as edited, an answer longer than the window,
scrolling through earlier output without a reprint, an idle session that writes
nothing, a resized window that stays readable, an interrupted answer with the
session still usable, and a continued conversation. A step that cannot be
exercised is reported as a failure, never skipped, and one red step makes the
gate red.

The same run proves the client behaviours of this release. It types a message
in the input window and presses Enter once: the message is sent, the input
window no longer holds it and the engine's reply appears. After a task list
command whose result is empty, the empty result states that there is nothing to
show, the input window keeps focus, text typed afterwards appears in it and the
first Enter sends it to the engine; while a task list with tasks is open the
arrows and Enter navigate and choose in it, and once it closes the input window
regains focus so the next Enter sends a typed message. Free text naming a task
identifier, or reading like a former client action, reaches the engine as a
model request exactly as typed, and no local answer about a task without an
action appears. A session-exit word ends the client session locally with no
request to the engine, while a phrase merely containing that word reaches the
engine and keeps the session open. It resizes the
session repeatedly, narrower and wider than the starting width and at narrow and
short sizes, judges the whole visible screen and its bottom for stray frame
characters, borders or misplaced text, and resizes again while an answer is
being drawn and while the input window holds text, checking that the input and
the caret are intact afterwards. It pastes a block of several lines through the
terminal's own clipboard and paste key, proves the block lands whole in the
input window with nothing sent, and then presses Enter and proves exactly that
text with its line breaks reached the engine once. It poses agent questions
through the engine's own question mechanism: a single-select question answered
by picking an option, a single-select question answered in the owner's own
words, a multi-select question answered with checked options and typed text, and
three questions pending at once shown as one ordered list carrying every
question's prompt and every option's label and description, stating which
question is being answered and how many remain, and answered one after the
other, with each answer checked against the question that asked it and the
asking agent's delivery. It proves the declared project modes: a project set by
the owner's command and a project taken from the startup folder each show only
that project's work, never another project's new work, and attribute what the
owner sends to it; and a session started where neither the folder nor a command
names a project no longer inherits the engine's project.
It proves the slash suggestion list: a slash opens the engine's commands, a
prefix narrows them, the arrows move the highlight and Enter runs the highlighted
command, the same command typed by hand gives the same result, and with no list
open the arrows stay in the input and Enter sends ordinary text. Each of these
behaviours is a named scenario of its own.

The run also proves the live work visibility of this release. A request made
through the installed client shows several distinct concrete work actions and
their results arriving one after another in the terminal rather than in one
block at the end, together with a message for each task status change and for
each release stage transition that happens while the request runs, all without
another request from the owner. A delayed request shows a persistent
current-action indicator from submission until the answer arrives, naming the
action in progress, changing as the action changes, and disappearing once the
session is idle. The task list of the current release is shown as compact
structured entries coloured by status with the active task marked and the
session's current action named, without any requirements document expanded;
selecting one task shows only that task's name, status and requirements
document, and selecting another replaces it. A client opened with a long
stored history shows a bounded visible history that leaves the logo, both
versions, the coloured regions and the input border present. Repeated resizes,
including narrow and short windows and resizes while typed input and live work
content are on screen, leave exactly one clean input frame with no stray
fragments or duplicated borders. Each is a named scenario of its own, and the
earlier scenarios of the gate keep their behaviour.

The same gate also proves the live work visibility added by this release on the
real terminal against the running engine. The `message_visibility` scenario
holds an earlier request and sends another message from the installed client,
then samples the terminal screen continuously from the sending until the work
output for that message appears, presenting the sampled screens, passing only
when the sent message is never absent and failing naming the moment it was.
The `pickup_planning`, `pickup_requirements`, `pickup_coding`, `pickup_quality`,
`pickup_review`, `pickup_audit` and `pickup_finalization` scenarios drive a real
planning, requirements writing, coding, quality verification, review, release
audit and release finalization stage, send an owner message from the terminal
while that stage works, and record the stage, the agent, the completed step and
the moment the message was taken up; a message that waits for a handover
between agents, a task end, a stage end or a release end fails naming the
boundary it waited for. The `work_block_live` scenario reads the two-line block
directly below the input window, proves it names the current project, the
release with its stage and the finished and total task counts and the task
with its concrete stage agreeing with the engine's state, and proves that it
changes by itself while the session stays open and keeps its two lines with no
artefacts elsewhere on the screen. The `oversized_diff` scenario proposes a
change larger than one page and proves it is drawn as at most one page with a
visible truncation marker and that the remaining part is reached from the
terminal without the change being worked out a second time. The
`release_history_actions` scenario proves the main area shows the concrete
actions of the work individually and successively with their attribution and
keeps the history of work on the release — its stages and its tasks. The
`status_answers` scenario asks the chat agent about the live state while work
runs and compares the answer with the state the engine holds and the state
given to the chat agent at that moment; the planning pickup scenario also asks
while a release is being planned. The existing scenarios whose screen
expectations the delivered screen changes — the two rows directly below the
input window, the live entries, the one-page shortened diff and the release's
work history — expect that screen on the display and keep every other check
they carried.

### Engine-side changes required by these proofs

The real-terminal proofs above required these engine-side changes, and the
project's own checks cover each of them. No scenario was removed from the
declared set for them: every previously declared scenario stays declared, and
the no-project scenarios retired earlier remain recorded in this section
together with their justification.

- **The concrete stage of the current task in the owner-facing state.** The
  status and live reports the client reads name the concrete stage the
  current task is at — never a coarse state presented as a stage. Required by
  `work_block_live`, which compares the task line of the two-line block with
  the concrete task stage the engine holds at the sampled moment, and by
  `status_answers`, whose answer and the state given to the chat agent must
  name the task's concrete stage.
- **The concrete stage of the current release with its finished and total
  task counts.** The status and live reports the client reads name the
  concrete stage the current release has reached from planning through audit
  and finalization, together with how many of that release's tasks are
  finished and how many it has in total. Required by `work_block_live`, which
  compares the release line of the block — its stage and its counts — with the
  state the engine holds at the sampled moment, and by `status_answers`, whose
  answer and the state given to the chat agent must name the release's stage
  and counts.
- **The project's name on every live report.** Every frame of the live
  work-event stream names the project it belongs to, so a report never
  carries another project's work. Required by `work_block_live`, which proves
  the block names only the session's own project, and by
  `release_history_actions`, whose history entries must stay attributed to
  the project whose work they name.
- **State reads answered without being reported as work or queued behind
  running work.** A read of the owner-facing state is answered from the state
  the engine holds at the moment of the read: it is never reported as an
  action of the work and never waits behind the work running for the project
  it reads. Required by `work_block_live` and `status_answers`, which read the
  state while work runs and require the answer to agree with the live state
  without waiting for the work to end, and by `release_history_actions`, whose
  action list shows the work's own actions and never a state read.
- **One shared ordinary wording of stages and roles.** Every concrete stage of
  a task and of a release and every working role has one ordinary name, used
  by the screen and by the chat agent's answers alike; the review stage reads
  as its own ordinary word ("in independent review") rather than a label
  naming a stage the process no longer has, and no stage or role reads as an
  internal identifier. Required by `work_block_live` and `status_answers`,
  which compare the wording read on the terminal and in the answer with the
  engine's own wording, so the same stage reads the same way on the screen and
  in the answer.

The run also carries the owner's own task decisions. In one terminal of its own
the installed client is asked to accept a finished task both as the client's own
command and as words typed after a slash at the interactive prompt; the run
reads the terminal and the engine's own task store: the client refuses the
accept command itself and names the commands it offers, the slash request offers
no suggestion entry, the prompt states that none of the commands it offers
matches what was typed, pressing Enter sends nothing and the typed text stays in
the input window, nothing reaches the engine, no acceptance is recorded and the
task stays exactly as finished as it was — same status, same finish, same state
history — while the engine reports no acceptance action and no acceptance stage
for it. From that same prompt the owner then sends the same finished task back
for rework with a stated reason, and the task waits for implementation again
with the reason readable as the reason for the return. In another terminal of
its own the installed client carries a finished task sent back from the command
line with the reason the owner states, and the terminal reports the engine's
outcome with the task waiting for implementation again with the stated reason
readable as the reason for the return. Both are named scenarios of their own,
each starting from the reset fixture state.

The run also proves the remote-daemon connection at the surface the owner uses.
The `remote_daemon` scenario starts a real daemon of this repository in its own
engine home with network access explicitly enabled and an access token the owner
created, places a real TLS-terminating reverse proxy in front of its loopback
listener, and starts the installed client on a real terminal with that explicit
remote address and access token. The terminal shows the client's prompt and its
startup identity — the logo, the client's own version and the engine version
named by the engine's own version report — for a project the remotely addressed
daemon holds, and the answer to the message the owner types is produced by that
daemon and shown on the terminal while the daemon's own recorded state shows the
work performed there. Nothing local serves the session: no local daemon is
started, no engine life-cycle operation is performed, no local access record is
created or used, no client operation is carried out through the engine command
line — the engine's own version report for the startup identity is the only
direct use of the installed engine — and no work is recorded locally. The entry
point's own observations show the connection established over the verified
protected channel and forwarded to the daemon, while the daemon itself
terminates no encrypted connection. In terminals of their own a remote target
given an address but no token states a clear error naming the missing token, and
one given a token but no address names the missing address; both perform
nothing, send no request to the daemon and start nothing locally. A wrong access
token, and the token the owner later revokes after it had been served, are
refused clearly in the terminal with no work performed and no local start, and
the daemon keeps serving afterwards. The access token's secret appears nowhere
on any terminal screen and nowhere in the run's recorded observations. The
scenario starts from freshly reset state of its own and is a named scenario of
the gate, runnable on its own or as part of the whole set.

The run also proves configuration from the client and the broken key/endpoint
explanation on the real terminal against a real engine. The
`configuration_lifecycle` scenario starts one continuous interactive session
against a fresh engine holding no model key: the opening screen states that the
engine is not configured, names the data the engine itself reports as missing
and the configuration, help and exit actions, and shows no setting as missing
that the engine does not report as missing; the help action lists every action
the session offers with what each does and a listed settings action is exercised
successfully;
free text is explained as not sent to the model with no model request and the
session stays usable; the model key is entered through the client's settings
with no character of the value drawn while it is typed, after which the client
reports the engine configured; an ordinary message then reaches the model and
its answer appears; the secret appears on no terminal screen, in no answer, in
no stored conversation transcript and in no input history; and one setting
shows its stored source, an outside value from the engine's own runtime
environment in force with the environment source and precedence over the stored
value, the stored value and source again once that outside value is gone, and
the default value and source after a reset from the client, with the engine's
own state holding no old stored value afterwards. The `broken_key_endpoint`
scenario runs its own engine daemon with its runtime environment pinned to the
provider path and to no pause holding model work, so the calendar and the
surrounding run's settings cannot change its outcome and no answer comes from
the file bridge; its project also stores the always policy for the scenario and
the prepared value is put back afterwards. The client configures a model key and
a model service address from the client, where the address is a locally
reachable stand-in for the external model service that answers only as that
service does — it refuses a wrong path, a malformed request and any credential
other than its own, answers its own credential normally, and never echoes a
credential; the engine's own state holds both values and counts as configured;
an ordinary message makes the engine's real model call, and the recorded
requests show the request really arrived presenting the configured key and was
answered with the credential refusal, whose refusal reaches the engine, without
the configured key being kept in the recorded observation. The terminal shows
the clear explanation that the key and address pair does not work and that one
of the two is specified incorrectly, naming the pair, the address and the
credential refusal instead of a generic model failure or a deferred, queued or
substitute answer, and a following action in the same session is still answered
normally, while the configured key appears on no terminal screen, in no answer,
in no recorded observation, in no stored conversation transcript and in no input
history. Both scenarios start from fully reset state of their own, run on the
installed client in a real terminal against a real engine, give the same
outcome alone or in any order with the other scenarios, and fail naming the
broken property on regression. The shared run's engine carries a model key so
the scenarios whose subject is not the unconfigured state still run against an
engine that counts as configured, while the model answers of the run still come
from outside the stack through the file bridge; the broken key/endpoint
scenario replaces that engine and its environment for its own daemon.

The same run proves the two configuration surfaces the owner uses besides the
interactive setting subcommands. The `settings_panel` scenario starts one
continuous interactive session of the installed client against a really running
engine from freshly reset state and opens the client's configuration panel: the
panel presents the engine's settings grouped as the engine groups them, and for
every setting its key, the effective value, the source of that value and what
the setting is for; every setting whose value is secret appears only in the
masked form the engine reports, and the secret the scenario put into the
engine's own secret store appears on no terminal screen and in no observation
the check records. From the panel one setting is given a new value and one
stored setting is reset; the panel reports the engine's own answer for each
action, the engine's own state read outside the client holds the new value and
no stored value for the reset setting, and after the panel closes the session
still handles a further command without a restart. The `configuration_commands`
scenario drives the installed client's non-interactive configuration surface in
the folder the owner works in against the really running engine and exercises
listing the settings, reading one setting, giving a setting a value and removing
a stored value, each reporting the engine's own answer together with a success
outcome; naming a setting the engine does not know is reported as the engine's
own refusal with a failure outcome and a clear explanation while the engine's
state stays unchanged; and no secret value appears in the check's output or in
any observation it records. Both scenarios start from fully reset state of their
own, run against the installed client and the really running engine, give the
same outcome alone or in any order with the other scenarios, and fail naming the
broken property on regression.

Every declared scenario runs in isolation: the prepared fixture projects are
restored to their recorded state, the daemon serving the run's home is stopped
so each scenario begins with no daemon, and the scenario opens its own real
terminal session; for the same-machine scenarios its first client operation
starts exactly one local daemon through the engine's own direct life-cycle
operation and that daemon serves the whole scenario, while the remote-daemon
scenario starts its own remote daemon and protected-channel entry point from
fresh state and leaves no local daemon or local access record behind, and the
configuration-lifecycle scenario restarts its engine daemon to put the outside
value in force and release it again, and the broken key/endpoint scenario runs
its own engine daemon with its environment pinned and stops it, each leaving no
daemon serving the run's home behind, so running the set in any order, or a
single scenario on its own, gives the same outcome for that scenario, and the
reset stays proportionate to the gate run. The
working-state steps start sessions of their own: one in which the owner selects
a project and leaves it open from the first screen through the work moving, one
on the second project, one started inside a project's repository while the
engine's session holds the other project and one started where no attached
repository exists while the engine works on a release with every task stopped.
Each session starts on the project the owner picks with the client itself, so
the command step judges a resume that follows that pick. The startup identity
step reads the first screen of a session before any typed input, and the region
step judges that live screen. The `e2e_scenarios` entry in `environment.yaml`
names each scenario, so a task can run only the scenarios its change affects,
and a selection is executed in the order it names so the same set can be
exercised in a different order; the driver selects scenarios by the
comma-separated `FORGEL_E2E_SCENARIOS` variable, including the two new
scenarios by their names `configuration_lifecycle`, `broken_key_endpoint`,
`settings_panel` and `configuration_commands`,
and refuses an unknown name instead of skipping it. A step that reads output it would otherwise
depend on opens that output through the session's own interface first, so it is
exercised on a real terminal even when it runs alone. A step that cannot be
exercised, an unknown scenario, and a required terminal capability that is
absent are failures of the run, never a skip or a pass.

The run reports every declared scenario's start and its finished outcome as it
proceeds, and one failed scenario never stops the remaining declared scenarios:
each still runs and reports its own outcome in the same run, and the run
succeeds only when every declared scenario reports a pass. Every wait for a
screen, a terminal action, an engine state, a display or a running process is
bounded; when the awaited outcome does not appear, the check fails naming the
missing behaviour with the screen or state it observed, and the run continues
with the next declared scenario. Each scenario opens its own displays and terminals
from freshly reset state, closes every terminal it opened — including the
sessions working-state, decision and remote-daemon steps open beside their main
session — and waits until no display or terminal process it started remains
before the next scenario begins; the run judges that per scenario and reports
that no such process remains afterwards. No duration or time budget or limit is
imposed on the declared set or on the reset between scenarios: the reset's cost
stays proportionate to the goal it serves, without a numeric threshold, and its
timing, where shown, is information only. No duration or time budget or limit
may ever be introduced anywhere — in requirements, acceptance criteria,
specifications, checks, gates or code — because duration protection is already
provided by the runtime's existing liveness supervision and any new duration
limit is redundant and harmful.

Two no-project scenarios are not declared and not run: `no_project` (a session
with no project selected showing the daemon's work for every project) and
`project_unfiltered` (a session with no project set showing each project's own
state unfiltered while each project's work changes). Their outcome could not be
verified reliably: the three checks of `project_unfiltered` failed in the audit
of release 20261214184720470682 and passed in other runs, and two checks of
`no_project` failed in one real-terminal run and passed in the next. Under the
rule that every declared end-to-end scenario has a deterministic outcome — a
criterion that cannot be verified reliably is changed to a verifiable one, and
when that is impossible the scenario is removed with its justification — they
were removed from the declared set rather than redefined. The client's unfiltered
no-project behaviour is unchanged and stays covered by the unit tests of that
behaviour.

The run needs `Xvfb`, `xterm` and the machine's X11 client library with its
input extension, and the environment contract's image provides all of them, so
the run opens its own display and drives a real terminal instead of stopping
before it drives anything. The driver loads the library the machine has, so a
host needs no package for it beyond the one the terminal emulator already uses.
A capability the environment cannot supply is reported as a failure of the run
and named, because a terminal run that cannot be made is not a pass.

## Daemon API gate

```bash
python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
```

The declared entry starts a real local daemon with its own direct life-cycle
operations (`forgel daemon --ensure`, `--status`, `--stop`) and stops it the same
way. The real daemon keeps its real storage and services; only the external
model provider is answered by a deterministic stand-in outside the product. A
client built from the documented contract alone talks to the running daemon over
its loopback HTTP REST interface using the automatic local credential and
exercises the documented client operations: the project
and session operations, reading task and release state, a message whose reply is
streamed with live progress while it is written, the live work-event stream with
its snapshot and ordered delivery, agent questions with options — a
single-select question, a multi-select question answered with several choices
and free text, several questions listed as one ordered list — the agent
continuing with the recorded answer, interruption of an in-flight request with
the part already delivered recorded in the conversation, and the clear
incompatibility statement for a protocol version the daemon does not support.

The `live_delivery` scenario proves the live work-event stream against a real
running daemon with real work: a subscriber following a project receives, while
the work runs and without asking again, the current release's stage from
planning through the work on its tasks and their verification to its audit and
finalization, the finished and total task counts as the first task finishes and
again as the second finishes, the current task's concrete stage, each concrete
action as it begins and ends including the release's audit and finalization
actions, and the ordered history of the release — its stages, its tasks and the
actions taken on it. A subscriber joining mid-way first receives the current
state with the release stage and task counts and the current task's concrete
stage, followed by the release history, before any later event. Every reported
value equals the project's own record at that moment, and the scenario reports
failure when any of these is missing or contradicts that record.

The `endpoint_rule` scenario drives the product's own client surface under the
documented local access rule. With no daemon running, a forwarded client
operation starts one daemon, completes within a bounded time and returns its
documented result through the private loopback HTTP interface, with both the
interface record and the local credential private to the current user; a second
operation is served by the same daemon and no second daemon appears. A local
interface whose access files the client may not trust draws a clear refusal
within a bounded time, receives no connection and no payload, and no daemon is
started; a private listener that does not answer as the daemon fails clearly
within a bounded time instead of hanging. A missing property names the broken
behaviour in the failed check.

The `http_local_access` scenario proves the HTTP access of a same-machine client
that configures nothing: the running daemon issues its own private local
credential and loopback interface record, and a client with no token in its
configuration performs the documented client operations over HTTP and receives
their results while the run shows that credential in no reply, in no command
output and in no project record. An access presenting no local credential, a
different credential, or reaching an interface whose access files are not
private to the current user is not served as trusted local access, and the
daemon keeps serving afterwards. The same scenario proves the real-time channel
over HTTP: the reply text and progress of a running operation, the live work
events and the operation result arriving in the documented order before the
operation ends, an owner question with its options and the applied answer, the
continuing work, and the interruption of an in-flight request with the part
already delivered recorded in the conversation, none of it obtained by polling.

The `http_remote_token_access` scenario proves remote access: the owner creates
a named access token whose full secret appears only at creation and is stored in
no readable form, a later listing reports the token's name, creation time and
last use with no secret, and no operation returns the secret again. A client on
another machine reaches the daemon through a real TLS-terminating reverse proxy
that reports the originating address and the HTTPS scheme, the daemon itself
terminates no TLS connection, and the request carrying the valid token receives
the same service as a local client — the same results, streamed output and
progress, live work events, owner question and answer, interruption and result —
while a same-machine client with no token keeps being served.

The `http_access_refusals` scenario proves the refusals: the same remote token
is served before it is revoked and afterwards refused with the documented
structured error, before any work starts and disclosing no work, project or
session information; a remote request with no token is refused the same way; a
direct plaintext request claiming a non-local origin without the protected
channel is refused, serves nothing and produces no token; a daemon with its
default configuration listens only on the local interface and refuses remote
access until the owner enables network access; and the same-machine client keeps
being served after the revocation.

The `remote_target_validation` scenario proves that a client addressing a remote
daemon without its token, and one given a token without an address, each fail
with the documented clear error naming what is missing and start no daemon, open
no listener and leave no process behind, while the same invocation with nothing
configured still reaches the same-machine daemon path.

The `sdk_real_daemon` scenario drives a real running daemon through the real SDK
of the project's separate SDK repository from a separate client program whose
only path to the daemon is the SDK. Starting from fresh engine state with fresh
fixture repositories, the client connects on the same machine with nothing
configured for access and invokes every base client operation of the published
contract, receiving a structured result for each and structured refusals where
the contract refuses. It receives the partial output of a running operation
before its final result, the daemon's live work events and, on joining again, a
fresh snapshot before further events, option-choice and free-text owner answers
that carry the work to its result, the interruption of an in-flight request with
the delivered part recorded, the incompatibility error of an unsupported
caller-stated protocol version expressed by the real daemon while it keeps
serving, and remote access through a real TLS-terminating proxy with an
owner-created token together with the structured refusal of a missing or wrong
token and the absence of any token secret from the recorded observations. The
separate SDK repository is located through `FORGEL_REPO_SDK` or the sibling
`sdk` repository; when it or another real component is missing the scenario ends
red naming the missing component.

The `parallel_projects` scenario proves that one daemon works on two
independent projects at the same time under its shipped defaults. A real
long-running command in one project is held running until the scenario releases
it; while it is held, the other project's work is accepted, runs and reports
its own outcome, and project list, status, project selection and sessions are
answered without waiting behind the held command. One event stream serves both
projects and every work event carries the project it belongs to, in order.
Operations of one project execute one at a time in the order they were
accepted while operations of the two projects overlap in time, and no order
between the projects is asserted. An invalid request returns its structured
error and an unsupported protocol version receives the clear incompatibility
statement while the daemon keeps serving both projects. The held command ends
only when the scenario releases it, so the outcome does not depend on machine
speed or elapsed time.

The `parallel_invariants` scenario proves that the per-project guarantees stay
in force while two projects are active at once, each case starting from its own
clean state. Owner questions of every supported form — a single-select
question, a multi-select question answered with several choices and free text,
and several questions as one ordered list — reach their project, the recorded
answer is applied and the work continues with it while the other project keeps
working. An in-flight request in one project is interrupted with the part
already delivered recorded in the conversation, and an owner message preempts
background work in its project after one completed step; the task resumes from
the step it reached, its completed step stays recorded, and the other project's
work continues undisturbed to its own outcome.

The `sqlite_version_refusal` scenario proves the database-library gate on the
real start and diagnostic path. The declared end-to-end stack builds, next to
the compliant SQLite library, a real SQLite library whose version is below the
supported minimum from a pinned older source release. The environment image
carries that built library; on a local host the gate's stack build compiles the
same pinned older release with the repository's SQLite build script before any
scenario runs and reuses the built library on later runs, so the scenarios
themselves need no download and no build. The scenario runs the
unmodified engine start and the unmodified installation diagnostic in the
runtime that actually loads that older library. Both refuse cleanly with a
clear message naming the version that running process read from the library it
loaded, the required minimum and how to obtain a compliant library; no daemon
stays running and no project data is created or changed. With the compliant
library the engine starts, serves projects, the diagnostic reports the loaded
version as passed, and a subsequent start succeeds. No version value is
supplied to the check and no library is replaced by a stand-in; when the
genuinely older library is absent from the stack the scenario is red naming
the missing capability instead of skipping or passing.

Every scenario is order-independent and starts from fully reset state of its own
fresh engine home, so no scenario depends on state left by another: each gives
the same outcome when run alone, inside the whole set, or in another order, and
the run repeats the set in another order to show it. The reset stays proportionate by preparing only a
small temporary project and engine home per scenario and discarding it
afterwards. One scenario proves that the structured progress events of the
scenarios reach the watchdog while the run is still going and that a run without
them, or one that loses them, is red; a run in which a scenario's progress
reports are missing is reported as failed, never as passed or skipped.
Correctness of the API documentation itself is judged by reviewing its text; no
check of this gate reads documentation.

## Planner gates native gate

```bash
python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_planner_gates_native_e2e.py
```

The run exercises the real engine and its real model client against a local
stand-in for the external model service that speaks native structured calls.
It drives the release requirements gate, the planner's correction decision,
the audit and review verdict gates — the release-completeness decision and the
quality-check verdict — and the next-release selection agent through their
real paths. Each role must declare only its stage-allowed actions natively,
execute returned calls in order and receive their results back, and refuse
action syntax in prose or a fixed JSON action while native calls are available;
a regression that stops a role from declaring or using native structured calls
fails the run even when the old text path would still reach the same outcome.
The selection agent chooses by the recorded criteria through its declared
action, refuses an action outside its stage and a candidate that was never
offered, records the same selection as the free-text fallback, and fails the
run when it accepts markup or a fixed-form choice while native calls are
available. Each role's scenario starts from a fresh engine home and project
state, and the selection is repeated in another order to show that the reset
is complete. Its named scenarios are
`release_requirements_gate`, `planner_correction_decision`, `audit_verdict_gate`,
`quality_check_verdict`, `completeness_decision`,
`selection_declared_action` and `converted_roles_native_tools`.

The `converted_roles_native_tools` scenario drives all eleven converted
roles — the release auditor, task reviewer, release train, prerelease,
adoption, repository-initialisation and dependency roles, the watchdog judge,
the selection agent, the quality check and the completeness decision —
through their real engine paths with native tools offered by a local
deterministic stand-in for the external model service. For every role it
checks that only the stage actions are declared natively, that returned
structured calls run in order with their results fed back, that tool markup or
a fixed JSON answer is refused and asked again without a limit, that a call
outside the stage receives a failed result while the role still reaches its
result, and that the textual path reaches the same result without native
tools. The selection agent is also checked against the recorded ranking
information: dependency-free first, then direct continuation, then
importance, and the existing queue order when none of the recorded
information decides; a criterion the recorded information cannot decide is
passed over. Each role starts from fresh state and the run repeats the
scenario in another order, so the outcome does not depend on the order. A
regression that removes a role's native declaration or accepts markup or fixed
JSON as its result turns the scenario red even while the textual path still
works. The scenario reports its progress while it runs through the project's
single test-progress wrapper, and is named in `e2e_scenarios` in
`environment.yaml`.

A live run of the same roles against the configured model service is
`tests/e2e/run_converted_roles_live.py`, which records the structured calls
observed per role and whether any reply carried tool markup or fixed JSON. It
spends provider budget and runs only on explicit request; the observations of
its recorded run are kept in `docs/native-tools-real-run.md`.

## Where the e2e lives

The program e2e suite lives in the project's main repository — the one the
project started from. For a project that was multi-repo from the start, it
lives in the control repository. It is not duplicated into every repository;
sibling repositories are exposed to it through `environment.yaml`'s `mounts`
(`FORGEL_REPO_<ID>` locally and `/<id>` in the sandbox).

A program e2e is required when repositories interact through a `depends_on`
edge, when the project has a frontend/acceptance or mobile repository, or when
the environment mounts siblings. A database or cache covered by the unit-test
framework does not by itself require a program e2e; a browser, a mobile
simulator/emulator or an external tool without a standard test harness belongs
in the task specification's real-interface command check. The planner refuses
to plan such a project without an e2e command; QA fails a task whose project
needs one and does not declare it. A red e2e is returned to the coding agent
with the command, workdir and output.

Heavy tools are declared in `e2e_requires` (`ios-simulator`,
`android-emulator`, `mobile-simulator`, `docker`). The QA runner probes them on
the current machine; when one is absent, the e2e step is recorded as `skipped`
with an explanation and installation instructions instead of failing the task.
A mobile simulator is deferred, never a hard blocker, and the e2e can be added
later once the tool is installed. A browser is not probed: it is installable
almost everywhere and a missing browser is reported by the e2e command itself.

## Blog harness

A manual end-to-end test of the Forgel harness: a local daemon receives a task,
a coding agent builds a minimal blog platform from scratch, and an external
validator checks the result.

This is the foundation for testing Forgel while the development process moves
onto Forgel itself. It is deliberately small, local and budget-gated. It can
later be moved to a separate repository or wired into a pre-release process.

**Not part of `make test`.** Run it only on explicit instruction. `api` mode
spends provider budget.

### Scope

Included:

- a minimal blog platform written from scratch in a local git repository;
- a local daemon and a local SQLite database;
- Python standard library only, no third-party dependencies;
- deterministic external acceptance checks.

Excluded by design:

- any third-party API integration; everything works and is tested locally;
- an external repository or GitHub; only local `.git`;
- deployment; everything runs locally;
- Telegram; interaction is through the CLI.

### Run

Deterministic harness check (free; no model calls):

```bash
make e2e-blog
# or
python tests/e2e/run_blog_e2e.py --mode script --strict
```

Bridge mode: the daemon's model calls are served by an external driver, which
can be a subagent CLI or another harness. The command reads a prompt on stdin
and prints the answer. No provider budget is spent inside Forgel.

```bash
python tests/e2e/run_blog_e2e.py --mode bridge --strict \
  --driver-command "your-agent-cli --print"
```

The bridge protocol is files: `<id>.request.json` in
`$FORGEL_HOME/model-bridge`, answered with `<id>.response.json`
(`{"content": "..."}`), a raw `<id>.response.txt`, or `<id>.error.json`.
A request that asks for a streamed answer carries `"stream": true`; the driver
may append the answer to `<id>.response.txt` while it produces it and finish it
with `<id>.response.json`. A driver that writes only the whole text file is
read as one piece once that file stops growing.
`subagent_driver.py` implements the watching loop. `scripted_responder.py` is a
bridge test double, not a model. A manual run can start the e2e with
`--home <empty-dir> --mode bridge` and write `response.txt` files itself (for
example, an external subagent can write one per request).

Sandbox mode: `--sandbox docker` runs the agent's commands in a per-project
container on the Docker daemon behind `DOCKER_HOST` (a remote engine or the
output of `compose.yaml --profile sandbox`). The project gets only its
own repository, `network=none` by default, and the image from its
`environment.yaml`. The local mode stays the default and needs no daemon.

```bash
DOCKER_HOST=tcp://127.0.0.1:2375 \
python tests/e2e/run_blog_e2e.py --mode script --strict --sandbox docker
```

API mode: a real OpenAI-compatible model. Requires a key and explicit `--yes`:

```bash
export FORGEL_MODEL_API_KEY=...
python tests/e2e/run_blog_e2e.py --mode api --strict --yes
```

The script prints the artifacts directory; `--clean` removes it.

### The task

The generated task is stored in the project's control repository under
`docs/program/tasks/`. It asks for:

- `python app.py --host 127.0.0.1 --port <port>` starts the app; the SQLite
  path comes from `BLOG_DB`;
- `GET /health` returns `{"status":"ok"}`;
- `GET /` shows "Mini Blog", a create form and the post list;
- `POST /posts` stores the form fields `title` and `body` and redirects;
- `GET /posts/<id>` shows the post; unknown ids return 404;
- posts persist across restarts;
- tests under `tests/` pass with `python -m unittest discover -s tests`;
- `README.md` documents run and test commands.

Constraints: standard library only, no external calls, no deployment, no
Telegram, no unrequested features, no secrets or database files in git.

The task also fixes the **run contract** (the command, port and form fields).
Without that contract the acceptance would depend on an implementation guess.
Everything else — file layout, HTML, SQL schema — is the agent's decision.

### Acceptance

Two independent groups, reported separately.

#### Product (depends on the model)

`validate_blog.py` is an external, deterministic validator. It starts the app,
checks the HTTP behaviour, restarts it for persistence, runs the unit tests and
scans for third-party imports, external URLs and secret files.

An independent external reviewer can be run after the validator:

```bash
python tests/e2e/run_blog_e2e.py --mode script --strict \
  --review-command "your-agent-cli --print"
```

The reviewer receives the task and repository path, must not modify the code,
and checks adherence to the explicit requirements plus safety and scope.

#### Harness (independent of model quality)

These must hold even when the model produces bad code:

- the daemon starts and exits cleanly;
- the pending task is picked up and reaches `done` or `failed`;
- the agent report is written;
- a committed change exists when the task is `done`, and the worktree is clean;
- the task result carries a summary;
- a failed model run is reported as a product failure, not a harness failure.

A harness failure means the orchestration, tool loop, ledger, git or reporting
broke. A product failure with a passing harness is a model/implementation
quality result.

Exit codes: `0` harness passed (and product passed in `--strict`), `1` harness
failed, `2` product failed in `--strict`, `3` configuration error.
