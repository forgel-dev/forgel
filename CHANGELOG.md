# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

**Scope of this release.** This release comes from an installation and
version-compatibility request, and that work stays its declared scope. The
release also ships the additional changes admitted below. Those changes are
part of the release, not beside it, and the declared scope is not the whole of
the release.

#### Installation and version compatibility

- One-command engine installer for the invoking user on Linux and macOS: it
  installs the engine, places its entry point in a command directory, makes that
  directory reachable in newly started terminal sessions and verifies the
  result before reporting the installed version.
- Pre-install version determination: the installer reports the version a
  configured source and release reference would install, without installing or
  changing anything, so a caller can compare it against an installed engine.
- A documented comparison rule for keeping an engine current: only a strictly
  newer available version replaces an installed engine; an equal or older
  available version leaves it untouched.
- Removal that takes back the engine, its entry point and the installer's
  start-up contribution, and keeps the user's configuration and project
  material.
- A directly consumable engine version report: the engine answers which version
  it is with one JSON object on standard output, without a project, a model
  credential or a particular working directory, as the supported compatibility
  judgement for another tool.

#### Admitted additional change: what a task run does

- A task you give the engine is queued and run one at a time per project. You
  can follow it through these states: waiting, running, paused, review, held
  back, accepted, failed or cancelled — one at a time, with the states it
  passed through kept in its record. A task that is already finished or
  cancelled does not hold a later task back; a pause is held on that one task,
  so its project's other queued tasks keep running while it waits.
- You can interrupt a running task: it stops, leaves the working task list and
  is marked cancelled at the top of its own requirements document, and the
  engine refuses to run that document again on any work path. Any commit the
  cancelled task already made is kept and still counts for the release audit.
- You can resume, retry or restart a task from its requirements in any state,
  including running, review and finished, and the engine does not lock it.
- When a task stops because of a failure, a block or an internal error, a
  controlling agent decides what happens next from the recorded evidence: it
  continues the same attempt from where it stopped, retries, reworks, asks for
  a new requirements document, cancels, or brings the question back to you. You
  see the resulting state, not an improvised recovery path.
- A task completes only after its checks and an independent review, and then
  acceptance, which is automatic or yours. A reviewer that answers nothing
  usable is an interruption of the run, not a defect of your change: it is
  recorded as infrastructure, the review can be asked for again, and the
  controlling agent decides from a record that says where the run stopped.
- About a run you can read what happened: each task keeps a record with its
  identity, its status, the states it passed through and when it entered them,
  when it started and finished, and its result; the
  runtime keeps a durable ledger of every stage event; and the agent's working
  transcript of a run is kept with the project artifacts. These records, in
  git, are the state of record rather than any memory of the engine.

#### Admitted additional change: how the engine behaves while running unattended

- Left alone, the engine takes the projects that have pending work, advances
  one of them a step at a time, and then waits; a project with nothing left to
  do is not picked up again until new work arrives.
- While you are away it keeps taking the next queued task in a project until
  the queue is empty, so a batch of queued tasks advances without you.
- You can pause and resume it, and while paused it starts no new work.
- A work item that is held gets a stated reason instead of silent idling: the
  peak-hour policy holds paid model work outside the cheap window and tells you
  when the window closes and how to override the policy.
- A task that failed is retried on its own schedule with increasing waits, and
  you can see when the next attempt is due.
- A task the engine cannot place is not silently dropped: it is held as
  blocked and waits for your decision, and the project's state says so together
  with the reason it was held back.

#### Admitted additional change: how the engine talks to the model

- The engine requests a completion: it sends the role and conversation it wants
  answered, and asks for one answer in return. It accepts that answer as text
  and works from it; it does not require the model to call tools.
- A deployment can point the engine at its own compatible endpoint and
  credentials. A local run can use a file bridge instead: the engine writes the
  request, waits for the answer file, and the driver outside the engine — a
  subagent, another agent or a person — supplies it, so a local run spends no
  provider budget.
- When the model is unavailable or answers unusably — no connection, a refused
  or failed response, a response that is not readable, an answer that is empty —
  the engine asks again before giving up, whether a paid endpoint or a driver
  outside the engine serves the answer. When it does give up, the run stops
  with a model failure, which is treated as an infrastructure interruption and
  is handed to the controlling agent rather than blamed on the task's code.
- While the engine waits for an answer it watches the call and judges it from
  the call's own transfer counters beside the state of the processes that carry
  it: a connection that waits without moving bytes is not progress, a call whose
  transfers stop growing is stopped, and the engine's own judging request is not
  evidence about the call it judges.
- Model failures and provider limits do not lose a task: the recorded state
  still says where the run stopped, and the recovery decision is made from it.
- What a run cost is recorded with the run: the number of model calls and the
  tokens the provider reported, including the share it served from its cache.

#### Admitted additional change: how a release advances

- A release moves only after every task in it is accepted. Its change set is
  then audited as a whole before anything is published, and a release without
  its audit is not published.
- The next version is computed by the engine from the repository's tags and
  its change description. A release carrying only fixes advances the patch
  position; a release carrying new behaviour advances the minor position; a
  major release starts at 1.0.0, and after that opens a new major line. An
  agent never assigns, promises or rewrites a version.
- A published tag never moves. A change made after a release is a new version,
  never a rewrite of the published one.
- An audit finding does not stop the train. A critical or major finding sends
  the change set back to work through the owner of the affected stage; an audit
  that fails without a blocking finding still publishes, and its findings stay
  in the audit report.
- The published version is the one the release report names; the engine
  computes it, and neither a user nor an agent chooses it in advance.

#### Admitted additional change: the process description the engine gives its agents

- Every agent the engine runs receives the same process description as
  structured state with its prompt: the stages, the single owner of each stage,
  the control handoffs, the human gates, the release policy and the current
  releases.
- The stages are intake and control (project agent); project setup (project
  agent and the runtime); planning (planner and requirements writer); execution
  (daemon and coding agent); verification (QA, reviewer and acceptor); release
  (runtime release train and release audit); deploy (human gate); and external
  changes (sync and reconcile).
- The description states the human gates as staging approval, production
  approval, and jurisdiction and compliance decisions, which the runtime never
  takes on your behalf.
- The description states the release policy listed above, so an agent reads the
  same rule the release train applies: published tags are immutable, versions
  are the runtime's, no release publishes without its audit, and a critical or
  major finding returns the change set to work.
- Each agent also receives its own capabilities, its own role boundary, where
  it is in that process, and the handoffs that lead into and out of it. It
  passes one instruction to the next owner and does not describe the rest of
  the chain, because the next owner receives the same description.
- Where the release changed a stage, an owner, a gate or the release policy,
  the description presents the new arrangement and no longer presents the one
  it replaced.

#### Admitted additional change: the session state reports the questions agents wait on

- A client that follows a session learns of the questions without sending
  anything: the session's own report carries the questions its project's agents
  wait on, in the order they were asked, each with its text, whether it takes one
  answer or several, every option's label and description in the order offered
  and the always-available own-words answer. A question raised while the session
  is open appears in the report from then on, an answered question stops being
  reported as waiting, and a session with no project reports none. Reporting a
  question answers nothing and changes no work.

#### Admitted additional change: what the client's real-terminal verification proves

- The client's real-terminal end-to-end run judges the first screen of the
  installed client before any keystroke: a text-art logo over at least two rows
  together with the installed client's own version and the version the running
  engine reports for itself, each beside its own label. A missing logo, a logo
  reduced to one plain line, or a missing or different version turns that step
  red.
- On the live screen of the same run, the current project, the task list, the
  current work and the input window are read back from the terminal's own
  pixels and each must show a colour different from the other three; the run
  records which colour it observed for each region. The input window must be
  enclosed by a border visible on the screen. A region that cannot be
  identified, two regions sharing one colour, or a missing border turns that
  step red.
- A selection made over the startup identity block and a selection crossing a
  section border both stay selected after the release and after the pointer
  moves, and the terminal copies exactly the selected text.
- The client's real-terminal end-to-end run starts the installed client on a
  real terminal in a disposable project that holds finished, in-progress and
  queued tasks, and reports a step that judges the working-state area as the
  terminal draws it: at most two rows naming the task in progress, the last
  completed task with the number completed and the next queued task with the
  number still queued, and no listing of the finished tasks.
- In that same open session the in-progress task finishes and the next queued
  task starts, and the run judges that the same two rows, in the same place,
  now name the new task in progress, the task that has just finished with the
  completed count and the following queued task with the number still queued,
  with no completed-task history block and no line added per change.
- A session started on a second project that also holds work names only that
  project's tasks and counts, and a session with no project selected states
  plainly that none is selected and names no task of any project.
- The run starts the installed client in a folder inside a repository attached
  to a project while another project is selected for the engine's session, and
  judges that the folder's project is shown as active, that the screen says the
  startup folder determined it, that only that project's work appears and that
  a message sent in the session belongs to it. It starts the client where
  neither the folder nor a command names a project while the engine is working
  on a release with every task stopped, and judges that the screen states the
  unfiltered mode, that the engine's project is not presented as the active one
  and that no source names the engine. It starts the client with no project set
  and judges that the messages of several projects appear unfiltered and none is
  hidden. It names a project with the owner's own command and judges that the
  project becomes active with the owner named as its source, that only that
  project's new work appears, that another project's new work never does and
  that a message sent in the session belongs to it. A wrong project, a missing
  or wrong source, a message of another project, or a project inherited from the
  engine turns those steps red.
- The run resizes the session repeatedly, narrower and wider than the starting
  width and at narrow and short sizes, and judges the whole visible screen and
  its bottom for stray frame characters, borders or misplaced text; it also
  resizes while an answer is being drawn and while the input window holds text,
  and judges that the screen stays readable with the input content and the caret
  intact.
- The run pastes a block of several lines through the terminal's own clipboard
  and paste key and judges that the block lands whole in the input window with
  nothing sent; after Enter it judges that exactly that text, line breaks
  included, reached the engine as one message and only once.
- The run poses agent questions through the engine's own question mechanism and
  judges from the screen and the engine's record: a single-select question
  answered by picking an option delivers exactly that option, a single-select
  question answered in the owner's own words delivers exactly that text and no
  option, a multi-select question delivers exactly the checked options together
  with the typed answer, and three pending questions are shown together as one
  list, answered one after another and delivered to the asking agent only after
  all are settled.
- The run types a slash and judges that the list of the engine's commands opens,
  that a prefix narrows it to the matching command, that the arrows move the
  highlight and Enter runs the highlighted command, that the same command typed
  by hand gives the same engine result, and that with no list open the arrows
  stay in the input and Enter still sends ordinary text.
- The run sends a message in a real session and judges that the work in progress
  is named while the engine works, that the same two rows follow that work as it
  moves on, and that the session settles on the answer and stops saying it is
  working once the work ends.
- The run sends a message longer than one row of the input window, judges that
  it is wrapped over several rows, and judges from what the input window draws
  that Up moves the caret to the beginning of the message, Down to its end, and
  that a row between them is reached and edited.
- The run writes a message over several lines, reads the rows back from the
  input window before sending it, and reports the composed message as its own
  outcome; the engine is then judged to have received the whole text with its
  line breaks, and an answer that never reaches the screen turns the step red.
- The client's status answer names the release the engine is working on for the
  project — its title and the stage its own record holds — and names none while
  no release runs. On that answer the run judges that a running release is shown
  with its current stage and that the shown stage follows the release while the
  session stays open.
- The run keeps its earlier failures — a status message printed again, a
  selection that disappears, a keystroke that arrives late — and fails as well
  when the working-state area goes missing, stops following the work or prints
  the completed tasks as a list.

#### Admitted additional change: the engine's own console session

- While the console waits for work, the activity it shows occupies one line of
  its own: the line is redrawn where it stands instead of being appended to the
  dialog, and it is cleared before the next dialog line and when the work is
  over, so the dialog keeps exactly the lines that belong to it and nothing is
  printed over the input line that follows.
- An answer the engine cannot obtain — a model that cannot be reached, refuses,
  times out or answers nothing readable — ends that request with its cause and
  the next step while the session stays open and answers the next message.

## [0.18.0] - 2026-12-24

### Added

- Preempt any agent's background work only at a step boundary inside the daemon — Deliver the foundation: every user-message handler lives inside the daemon's main loop, and a user message that arrives while background work is running is taken up only after the current step completes — one model call or one tool call — for every agent, not only the coding agent, without aborting the task; once the message has been handled the interrupted work resumes from the step it reached. Unit tests cover the step boundary across several agent roles and the order in which messages are taken up while a task is still running.
- Prove daemon-owned user-message handling and routing in a real end-to-end run — Add a declared real-run end-to-end scenario over the real daemon and chat path with background work on several agents: messages are taken up only after the step in progress and the task resumes, the chat agent answers a question from live state, a respec of the current task and of a queued task behaves as specified, a current-release change replans that release, and an unrelated request is recorded on the roadmap with a current release but starts immediately when none is current. The scenario has deterministic outcomes, resets state between cases in proportion to the goal, runs through the declared end-to-end set, and fails on regression.
- Record unrelated requests on the roadmap whenever a release is current — Routing of an unrelated owner request follows the recorded owner answer to q-c0c4bc127209: while any current release exists — running, planned, paused or between its tasks — the request is recorded on the roadmap, and only when no release is current is it handed straight to sizing and planning. Unit tests cover each current-release state and the no-release case, and the next-release selection stage keeps its own behaviour.
- Replan the current release for a request that changes it — A request that changes the current release is routed to replanning of that release alone while background work is suspended, and the release continues under the new plan once handling finishes; nothing outside the replanned release changes. Unit tests cover the routing decision and the confinement of the replan.
- Respec a task named by a user request without disturbing the queue — A request that changes a task's requirements respecs that task while background work is suspended: when it names the current task, the current task continues from where it was after the respec; when it names a queued task, that task stays queued with its rewritten requirements and the coder returns to the current task. Unit tests cover both the current-task and queued-task cases.
- Route a taken-up message through the chat agent with the live work state — When a user message is taken up mid-work, control passes to the chat agent until it finishes handling it, and the background work stays suspended meanwhile. The chat agent answers questions directly from the roadmap, the current release and its stage, the current task and its stage, and the runtime control flow, and decides which operation the request needs. Unit tests cover direct answers from live state and the suspension of background work until the chat agent is done.
- Deliver full command output, tail included, to every role that reads it — Every role that reads command output — independent QA, the release auditor, the reviewer, the coding agent and the builders of failure context — receives that output in full or as pages through which any part, including the tail with the failure summary, is reachable, and no character-based cut remains in the material those roles are given or in the observations they receive. Failure context carries the tail of a failed command rather than only its opening. Tests verify that the tail of a long command output reaches QA, the release audit evidence and the failure context, and no test asserts truncation as expected behaviour.
- Describe complete command output in the project documentation — The documentation that currently presents command output as bounded and states that it is truncated is corrected to describe the delivered behaviour: command output is delivered completely, or page by page with every part including the tail reachable, and the full output of a failed command is kept as an artifact for the roles that read it. No other behaviour is documented as truncated, and the correctness of the text is established by review.
- Prove in a declared real end-to-end scenario that long command output reaches the reading roles — A deterministic end-to-end scenario is declared and runs in a real session: a command whose output is far longer than any former character limit fails, and the scenario checks that its full output, including the summary at the tail, is available to QA and to the release audit path. The scenario resets its state between runs so its outcome does not depend on order, and it fails if command output is cut again.
- Stop cutting command output by character limit and keep full output of a failed command — Command execution in the engine returns the complete output of any command instead of stopping at a fixed character budget, so no leading-only cut exists in local, sandboxed or wrapped command runs. When a command produces very long output the complete text remains obtainable, either directly or page by page with access to any part of it including the tail, and when a command fails its full output is preserved as a durable artifact that the reading roles can open. Tests prove that the tail of a long output is reachable through the engine's command path and that no execution path silently discards it.
- Restore the engine unit suite to green after this release — The engine's complete unit test suite must pass again on the delivered tree: no unit test fails or errors. Any behaviour the release changed that the failing test guards must be corrected in the product, and no existing check is removed, skipped or weakened.
- Deliver file-content observations whole and page-reachable with no character cut — Reading a file whose line is longer than a page must not drop any part of that line: the complete file content, including the end of an overlong line, must reach the reading role whole when it fits or as pages through which every part, including its end, can be requested. No observation may lose text to a character limit so that the lost part is unreachable, and the documentation must describe whole, page-reachable delivery of file content instead of presenting a truncated line as normal.
- Prove long command output, tail included, reaches the release auditor and the reviewer — The release auditor and the task reviewer must receive the complete output of a long command, or a paginated view through which every part, including the closing failure summary, is obtainable, so that a long failure is visible to them; a release whose audit or review evidence loses the tail of a long failed command must not be treated as verified, and the documentation must describe this behaviour.
- A forwarded client operation never hangs and the daemon-contract end-to-end gate passes in any order — A client operation issued while no daemon is running starts a daemon and completes through it without waiting indefinitely, and when the endpoint is already occupied the client reports a clear refusal instead of hanging. The daemon-contract end-to-end verification of this behaviour has an outcome independent of the order in which its scenarios run, starting each from fully reset state.
- Deliver every inspection observation completely or page by page to the read-only roles — Every observation a role receives from inspecting a project — the repository listing, search results and file content, whether the role is working or inspecting read-only — is delivered completely when it fits one page and otherwise page by page with every part, including its end, obtainable. No fixed number of entries or matches leaves a remainder unreachable, and the project documentation describes that behaviour instead of presenting a bounded listing or search as normal.
- Make the declared real-terminal client e2e complete and pass for every declared scenario — The declared real-terminal end-to-end run of the delivered client against the running engine must complete every declared scenario in one run and report a deterministic outcome for each, with no scenario blocking on the terminal or the display and no later scenario left unrun. The pending-question list scenario must show the pending questions with their options on the live terminal screen and finish the owner's interaction; task acceptance and sending a task back must then run and report their results. The run must be stopped or failed only by a checked behaviour regressing, never by lack of progress, and a regression in any scenario must still fail the run naming the broken behaviour.


## [0.17.0] - 2026-12-23

### Added

- Move the adoption, repository-init and dependency roles onto native tool calling — The adoption, repository-initialisation and dependency roles declare their stage-allowed actions through the provider's native tool-calling surface and execute structured calls, keeping the JSON/text path as fallback and leaving the existing native paths untouched.
- Move the quality check and completeness decision onto native tool calling — Both gates that judge a task's checks and whether a release is complete declare their stage-allowed actions as native tools and execute structured calls, keeping the JSON/text fallback and the existing native paths, so neither gate relies on markup or fixed JSON produced as prose.
- Move the release auditor onto native tool calling — The release auditor declares the actions valid at its stage through the provider's native tool-calling surface and executes the structured calls it returns, keeping the JSON/text answer path as fallback for models and services without tool support, so a release audit no longer depends on the model emitting a fixed JSON shape in free text; the existing native paths of the coding agent, controller and chat agent stay unchanged and no retry counter is added.
- Move the release train and prerelease roles onto native tool calling — The release train and the prerelease role declare the actions valid at their stages through native tool calling and execute structured calls, with the JSON/text path kept as fallback and the existing native paths unchanged, so release preparation and version handling do not depend on text-encoded responses.
- Move the task reviewer onto native tool calling — The independent task reviewer declares its stage-allowed review actions as native tools and executes structured tool calls, with the JSON/text path preserved as fallback and the existing native paths left in force, so task review verdicts no longer depend on guessed JSON or tool markup in text.
- Move the watchdog judge and selection agent onto native tool calling — The liveness judge and the selection agent that chooses the next release declare their stage-allowed actions as native tools and execute structured calls with the JSON/text fallback preserved; the selection agent keeps choosing only by the dependency, continuation and importance information already recorded on releases and roadmap entries, falling through to the next criterion and finally to queue order when a criterion cannot be judged.
- Prove in a real run and an end-to-end check that no converted role falls back to markup or fixed JSON — A real run of the converted roles together with a declared end-to-end scenario, deterministic and state-isolated per the binding e2e rules, drives the release auditor, task reviewer, release train, prerelease, adoption, repository-init, dependency, watchdog judge, selection agent, quality check and completeness decision with native tools offered and fails when any of them answers with tool markup or text-encoded JSON instead of structured calls; the real-model run is recorded as evidence in the task report.
- Make the engine unit suite green for this release — The engine repository's unit tests must all pass with this release's change set: a failing unit test is diagnosed and its cause fixed, so the release's unit gate is green. No existing test may be deleted, skipped or weakened to obtain the result.


## [0.16.0] - 2026-12-22

### Added

- Extend the shared native tool-calling layer to single-shot decision roles — The shared tool-calling layer lets any model-using role declare its stage-allowed actions through the provider's native tool-calling API and execute the structured call it returns, falling back to the existing JSON/text path when the service does not support tools; no hard limit or retry counter interrupts the loop. This is the foundation the request-shaping roles and gates build on.
- Give the shared owner-question mechanism native tool declarations — The shared question-and-answer mechanism used by the product agent, planner and requirements writer declares a question through the native tool API with its options and optional multi-select, executes the structured call, records the owner's answer and resumes the asking role from it, keeping the text/JSON fallback.
- Move the audit and review verdict gate onto native tool calling — The gate that judges a returned audit or review verdict against the recorded evidence declares its allowed decisions through the native tool-calling API and executes structured tool calls instead of text markup or guessed JSON, keeping the text fallback for services without tool support.
- Move the planner gates onto native tool calling — The release requirements gate and the planner's correction decision declare their stage-allowed actions through the native tool-calling API and execute structured tool calls when judging the plan and its findings, instead of emitting markup or guessed JSON, with the text fallback kept.
- Move the planner onto native tool calling — The planner declares its allowed stage actions through the native tool-calling API and executes the structured tool calls it returns, including asking the owner a clarifying question, instead of emitting markup or guessed JSON in text, with the text fallback kept when tools are unavailable.
- Move the product agent onto native tool calling — The product agent declares its allowed actions — updating the product description, sizing a request by volume and raising an owner contradiction question — through the native tool-calling API and executes structured tool calls instead of text markup or guessed JSON, with the text fallback kept when tools are unavailable.
- Move the requirements writer onto native tool calling — The requirements writer declares its allowed stage actions through the native tool-calling API and executes structured tool calls instead of text markup or guessed JSON, keeping the text fallback for services without tool support.
- Keep every planned task of a release running to completion in the release session — In the release session, every task of a planned release runs through its own checks and its independent review and completes; a release whose plan holds several tasks never ends a later task as failed while its checks and review have not run.
- Make the engine unit suite pass as one run — With this release's changes in place, the engine's complete unit test suite passes when it is run as a whole, and no unit test is weakened or removed to get there.


## [0.15.0] - 2026-12-21

### Added

- Define the versioned daemon API contract and publish its documentation — Establish one documented contract for the daemon API that every client will build on: a protocol version exchanged when a client connects and the compatibility rule for mismatched versions, the catalogue of client operations with their parameters, the shape of a successful result and of an error envelope, and the guarantee that daemon lifecycle operations (start, stop, status) are not part of the API. Without a single defined contract the remaining capabilities would be invented per call site, and the later SDK, client and bot releases could not target it. The documentation describes the contract as a stable interface and is judged by review.
- Deliver agent questions and answers through the daemon API — Make the question-and-answer surface part of the API contract: a pending question from an agent appears on the event stream with its options, its free-text possibility and its single- or multi-select nature, and a client submits the chosen answer as an API operation that resumes the waiting work. Several queued questions are presented as a list and answered in order, and an answer that arrives for a question no longer pending is reported with a defined error. The universal question mechanism already used inside the engine keeps working unchanged for the agents that have access to it.
- Expose the real-time event stream over the daemon API — Let a client subscribe to the daemon's live event stream and receive ordered, per-request-correlated events while an operation runs: streamed model output, agent actions and runtime status and stage transitions, delivered without polling and without the client asking again. Events carry enough ordering information for a subscriber to detect gaps or a reconnect, and the stream is part of the documented contract. The client work that renders these events is a later release; this task delivers the engine side of the stream.
- Remove the legacy built-in Telegram bot from the engine — Delete the embedded Telegram gateway from the engine together with everything that exists only to serve it: its command and interactive handling, its configuration and secrets handling, its health reporting, its deployment settings, its documentation references and its tests. The engine keeps only the daemon and its own life-cycle commands, and no remaining engine behaviour or test depends on a Telegram token. Removal is complete rather than disabled, so the replacement bot in its own later repository starts from a clean engine.
- Serve every client operation as a structured daemon API request — Move the whole client-facing operation surface onto the contract: each operation is submitted to the daemon as a named request with parameters, executes in the daemon's main loop, and returns a correlated result or a structured error envelope with a defined outcome code, instead of the engine merely replaying a command line. Existing client-visible behaviour stays intact, a request that no running daemon can serve starts one as the recorded owner answer to q-8399274988fb requires, and daemon start, stop and status remain direct command-line operations. This is the deliverable the SDK and Forgel Code releases consume later.
- Support interrupting an in-flight request over the daemon API — Add request interruption to the contract: a client names the request it wants stopped and the daemon terminates it at a safe boundary, reports a defined terminal outcome to that request, leaves no stuck work behind and keeps serving other requests through the same loop. Interruption is versioned as part of the API and documented with its error cases, so a client never has to kill the daemon process to cancel one operation.
- Verify the daemon API contract in a real end-to-end run — Add a declared end-to-end scenario that runs the real engine: the operator starts the daemon with a direct life-cycle operation on a fresh project home, a real client connects over the API, negotiates the protocol version, submits an operation and observes its streamed events, answers an agent question, interrupts a second request, and receives a defined error for a malformed or unknown request. The scenario has a deterministic outcome, resets its state fully between cases, and fails on regression; it is the release gate proving the contract works against the real daemon and not against a stand-in.
- Add a structured test-progress stream, one test wrapper and the adapter-first process rule — Every test run performed inside a task, by quality assurance, by the release audit and in end-to-end verification reports progress as a real-time stream of structured events — which test started, which finished, its status and its duration — and is launched through one wrapper that hands that progress to the liveness watchdog. The binding rule that a test environment starts with an adapter to that wrapper, streams progress as it happens without an accumulated buffer, and offers no presets is delivered to every planning, requirements, implementation, verification and review role through the shared process instruction block and recorded in the project's process documentation. Unit tests cover the event format, the wrapper, the watchdog hand-off and the shared process rules; documentation is verified by review only.
- Carry user questions, answers and in-flight interruption over the daemon API — Agent questions, the owner's answers and the interruption of an in-flight request are operations of the daemon API contract, so a client can present a pending question, answer it and cancel running work without touching the engine command line.
- Deliver the documented versioned daemon API contract and serve every client operation through it — The daemon exposes one documented, versioned API contract for client operations — operations, results, error envelopes and protocol versioning — and every client operation is served as a structured request through it while client-visible behaviour stays as it is. The daemon's own start, stop and status remain direct command-line operations, and a client operation invoked while no daemon is running starts one first and completes through it.
- Move this project's own test environment onto the wrapper adapter — After the wrapper and the process rule exist, an adapter for Forgel's own test environment is built and the project's tests, quality assurance, release audit and declared end-to-end runs are reconfigured onto the wrapper, so this project's own test runs also stream structured per-test progress to the watchdog.
- Remove the legacy built-in Telegram bot from the engine — The built-in Telegram bot is removed from the engine together with its related logic, configuration, documentation and tests; its replacement lives in a separate new repository in a later release, so nothing of the legacy bot remains.
- Stream real-time work events over the daemon API — The daemon API delivers a real-time stream of events describing running work, so a client can show progress as it happens instead of polling or parsing command output.
- Verify the daemon API contract and test-progress reporting in a real end-to-end run — A declared real end-to-end scenario exercises the daemon API contract end to end — operations, the real-time event stream, questions and answers, interruption and the absence of the legacy bot — while every test run it performs reports structured per-test progress through the wrapper, and the scenario fails when either surface regresses.
- Attribute only a task's own commits and review its final net change — A task's review judges the final state of that task's own work. When one of a task's attempts finds nothing new to commit, the repository's current head is recorded as one of the task's own commits; that head may be a pipeline commit that only records process artifacts, so process-artifact files join the task's attributed change and the change shown for review stops being the final state of the task's work and becomes a per-commit history cut off early. An addition that a later commit of the same task reverted is then presented to the reviewer as still shipped, and the task fails review although the repository's final state meets its requirements. Required behaviour: a step that has nothing new to commit records no commit as the task's own; a task's attributed change lists only the commits and files its own work changed, never files that only pipeline bookkeeping touched; and the change shown for review is always the final state of the task's own work, so a change later reverted by the same task reads as reverted or as no change of its own, and nothing about the length of the diff hides the reverting commit from the reviewer. A task whose own final state satisfies its requirements and whose tests pass is accepted at review.
- Add the structured test-progress stream, the single test wrapper and the adapter-first rule — Every test run at every stage reports a real-time stream of structured per-test progress events (start, finish, status, duration) that the watchdog can consume, all tests are invoked through one wrapper that hands that progress to the watchdog, and the rule that a test environment is first given an adapter to the wrapper is carried by the process model and the prompts of every role that plans, writes requirements, implements, verifies or audits; no ready-made per-environment adapters are offered.
- Carry user questions, answers and request interruption over the daemon API — Agent questions, the user's answers (including multi-select and free text) and interruption of an in-flight request are first-class daemon API operations with the documented result and error envelopes, so a client can drive them without relying on any other channel.
- Deliver the documented, versioned daemon API contract and serve all client operations through it — The engine exposes one documented, versioned daemon API — operations, results, structured errors, protocol compatibility — and serves every client operation through it, starting a daemon when none is running and completing through it, while the daemon's own start, stop and status stay direct command-line operations and the existing client-visible behaviour is preserved.
- Fix the watchdog verdict logic so a missing verdict is re-asked and only a missing answer stops the process — When the model returns an answer that carries no valid verdict, the runtime asks again until a valid verdict arrives, never counting that answer as an attempt and never stopping the development loop because of it; when there is no answer from the model at all — unavailable or hanging — the existing attempt counter applies and the process stops only after five calls that received no answer; both the command path and the model path behave identically, so on either path an invalid answer without a verdict is asked again and a stop happens only after five calls with no answer at all. No hard limit or retry counter that interrupts the development loop on a missing verdict is introduced.
- Move this project's own test environment onto the wrapper adapter — The project's own unit and end-to-end test environment reports through an adapter for the single wrapper, so its tests stream progress as it happens instead of a buffered summary and their progress reaches the watchdog.
- Remove the legacy built-in Telegram bot from the engine — The built-in Telegram bot and everything only it needed — its command entry, configuration, documentation and tests — are removed from the engine, leaving the daemon and its API as the only way a client reaches work; no behaviour of the remaining engine changes.
- Stream real-time work events over the daemon API — The daemon API carries a live work-event stream so clients see model, runtime and state-transition activity as it happens instead of polling for it, with the event kinds, ordering and reconnection behaviour documented and tested.
- Verify the daemon API contract and test-progress reporting in a real end-to-end run — A declared real end-to-end scenario in the tests/e2e folder of the engine drives the real daemon and a real client session through the documented API operations, the live event stream, a question and its answer, an interruption, and the structured test-progress stream reaching the watchdog, and fails on regression; scenarios have deterministic outcomes and reset their state between them.
- Forgel Code rewritten on the SDK — Rewrite the interactive terminal client Forgel Code in its existing repository so that it works through the SDK over the daemon API instead of invoking the engine's command surface and parsing its text output. All current user-facing behaviour must remain unchanged: sending messages, streamed replies and live progress, answering agent questions that offer options, multi-select and free text, interrupting a running request, selecting a project and running without one, and viewing task and release state, all rendered in a real terminal.
- New Telegram bot in its own new repository — Deliver a new Telegram bot in its own new repository of the project: a simple process the owner starts explicitly that polls the external Telegram service, forwards user messages and commands to the daemon only through the SDK, and streams the daemon's answers and live progress back into the Telegram chat. It contains no engine logic and depends only on the SDK and the external Telegram service.
- SDK for the documented daemon API in its own new repository — Provide a client SDK for the documented daemon API as a library in its own new repository of the project. It must talk to a running daemon only through the documented contract, depend on nothing inside the engine, and cover every client operation the contract defines: sending a message, receiving streamed replies and live progress, answering agent questions that offer options, multi-select and free text, interrupting an in-flight request, selecting and inspecting projects, and reading task and release state.
- SDK repository for the daemon API — Provide an SDK in its own repository that lets a client drive every operation of the documented daemon API contract, including command forwarding, project/session selection, questions and the live event stream, and that is verified against a real running daemon.
- Forgel Code on the daemon API SDK — Rewrite the Forgel Code client so that all of its operations go through the daemon API SDK, keeping every user-facing behaviour of the client unchanged.
- Telegram bot on the daemon API SDK — Provide a Telegram bot in its own repository that serves the daemon's operations over Telegram by talking to the daemon exclusively through the SDK, with the closed-by-default access rule the legacy bot had.
- Attribute and review the delivered release-audit gate and reviewer flow — Every audit result, pass or fail, is judged on the same data before anything is published: an incorrect result is returned to the auditor naming the concrete errors and never reaches publication, and a correct result proceeds. The release audit and reviewer flow behaves the same whichever way the audit is carried out, and the whole change is covered by a reviewed task of its own.
- Report the release audit and finalizer steps in the live activity stream again — While a release is audited and finalized, every step of the release audit and of the finalizer is reported in the live work-event activity stream as it happens, for a client that follows the stream, and the repository's own unit gate passes again on that behaviour.
- Restore release finalization: final version in product files and a clean, pushed control repository — When a release is published, the release finalizer replaces the internal alpha version with the final version everywhere the release's product files carry it, and the control repository is left clean and pushed, so a published release carries one consistent version and no pending control change. The declared control end-to-end run passes on this behaviour as it did before this release.
- Make the engine unit suite pass again — Running the engine repository's own unit suite finishes with every test passing and no test weakened, skipped or removed, so the release's repository test gate is green.


## [0.14.0] - 2026-12-20

### Added

- Add daemon worker status and stop operations to the engine — The engine can report whether a background daemon worker is running and stop it reliably, including when none is running, so the shipped Forgel Code installer's expectations are met by the real engine instead of only by a stub. These are lifecycle operations performed directly by the command-line entry point, because they control the loop rather than being served by it; status gives a clear running/not-running answer and stop terminates the worker and reports the outcome. Unit tests cover both operations with and without a running worker; no documentation is changed and no test reading documentation is added.
- Document the daemon command surface and lifecycle operations — Public engine documentation states the contract: commands are processed by the daemon's main loop, the command-line interface forwards calls and relays results, daemon start, stop and status are direct lifecycle operations, and a forwarded command starts a daemon when none is running. The text describes behavior and stable contracts only, never volatile internals. Text-only change verified by review, with no test or guard that reads a documentation file.
- Process every engine command inside the daemon main loop with the CLI forwarding it — One cohesive change delivering the single command surface: the daemon accepts and executes every non-lifecycle engine command inside its single main-loop thread, at iteration boundaries so forwarded work is serialized with background work instead of running beside it, and returns the outcome or error in the documented machine-readable envelope; the command-line entry point no longer performs a command's work itself but forwards every non-lifecycle command to the daemon, starting one first when none is running, and relays the result or error unchanged including human text, the single JSON object and exit codes. Daemon start, stop and status stay direct lifecycle operations that control the loop rather than being served by it. Tests prove for every command that it is executed by the daemon loop, that concurrent forwarded calls are processed one at a time without corrupting state, and that the relayed outcome matches the outcome the command produced when processed directly, recorded as the parity baseline; errors keep their documented envelopes and non-zero exit codes. The task declares only the named end-to-end scenarios it actually adds or changes inside the declared end-to-end commands, never a whole command that covers other scenarios.
- Verify the daemon single command surface in a real end-to-end run — A declared real end-to-end scenario exercises the installed engine from a real terminal session: commands are answered by a running daemon (one is started when none runs), daemon status and stop behave as direct lifecycle operations, and machine-readable results keep their documented shape. For each operation the scenario compares the outcome obtained through the running daemon with the documented or recorded outcome of the previous direct path — the parity baseline produced by the forwarding change — and not with a live directly processed execution, which no longer exists in this release. The scenario has a deterministic, reliably verifiable outcome, resets state between scenarios, and fails on regression; the task declares that one new or changed scenario by name and no other scenario of the declared end-to-end commands, and records it in the declared end-to-end set with its justification.
- Explain GitHub failures that happen without API credentials — When an owner publishes or merges through the engine while no GitHub API credential is configured, the engine reports a clear explanation of the missing credential instead of surfacing the provider's raw error, and the engine's unit suite ends green.
- Handle owner messages inside the daemon main loop — A user message sent while the daemon is working is handled inside the daemon's own main loop: the agent currently working finishes only the single step it is in (one model call or one tool call, for every agent and not only the coding agent), background work is suspended, and the chat agent handles the message before background work resumes. The chat agent answers a question directly, rewrites a task's requirements (a queued task stays queued while the current task resumes, a current task continues afterwards), replans the current release for a change that belongs to it (confined to that release), records a new unrelated request on the roadmap while an active release has work in progress, or hands it immediately to sizing and planning when no release is active. The interrupted task is not abandoned or restarted by the interruption.
- Installers build their own isolated dependency environment and run everything from it — Both the engine installer and the client installer create their own isolated environment for the installation, place every runtime dependency there — including the GitHub integration and token counting — and switch all installed executables and launchers (engine, client and daemon) to it, so nothing relies on system Python or globally installed packages. Installing and updating are one self-contained action with no manual dependency or environment steps that works immediately after it finishes, including from a newly started terminal, and a daemon that is already running is restarted on the newly installed copy.


## [0.13.0] - 2026-12-18

### Added

- Carry the end-to-end launch declaration into the acceptance repository — This task owns the sole place the end-to-end launch declaration is written. When a project's end-to-end scenarios live in their own acceptance repository — both when that location is created and when the control layer is separated out — the declaration that launches them is written there: the declared end-to-end commands, the named scenarios each command exposes, the stated requirements, and the setup that installs the engine as an installed version rather than from the working repository's sources. The project's own settings left in the working repository declare no end-to-end commands afterwards, so there is exactly one place that launches the scenarios and nothing is left behind in a repository the acceptance repository does not contain. Nothing else in those settings is removed or narrowed: their other declarations and gates stay intact, and only the end-to-end runs stop being declared in the working repository. End-to-end scope: the declared end-to-end command that extracts project control, only the scenario(s) that assert this declaration and change with it; no other declared command and no other named scenario is named.
- Run the declared end-to-end commands from the acceptance repository — One cohesive change: read the launch declaration from the repository that owns the scenarios and run the commands it declares there. For a project whose end-to-end scenarios live in a separate acceptance repository (control separated), the engine reads the launch declaration from that acceptance repository and runs its commands with that repository as their working directory, against the installed engine version the declaration names and not against engine sources of any working repository; for a project whose control is combined with the code repository the declaration continues to be read from the repository that owns the scenarios, as the layout rule requires. The same reading applies wherever the engine runs the declared end-to-end set — a task's affected end-to-end verification and the release-level run of the whole set alike. The engine keeps owning the verification stage; the commands themselves come only from the declaration. When a separated acceptance repository does not hold a readable declaration the work fails naming what must be provided, instead of running nothing or falling back to an earlier location. This change does not place, move, rewrite or remove the declaration in the acceptance repository; it only consumes what that repository declares. Included in the same change is the declared real-run scenario that proves the behaviour in a real run: a project whose control has been separated runs its declared end-to-end commands from the acceptance repository against the installed engine version the declaration names, with no engine sources of a working repository present, passes, and fails on regression; it follows the deterministic-outcome and state-reset rules. End-to-end scope: the declared end-to-end command that runs the control-extraction scenario, only the scenario(s) this task adds or affects together with that control-extraction scenario; the other declared commands and named scenario sets stay declared and unchanged.


## [0.12.0] - 2026-12-18

### Added

- Deliver complete failure contexts without tail truncation — QA output, failed test output and the respec issue reach the prompts of the roles that read them as complete text, with no tail cut applied anywhere on those paths; long-context tests prove that the tail of a long failure context arrives in the prompt. Needed because a truncated failure context hides the very end of a failure and makes the working roles reason from a partial picture.
- Require recorded owner answers for request ambiguities — Every ambiguity in the owner's request is resolved through a question to the owner and its recorded answer instead of a planner assumption: a planner question is recorded in the question store, pauses the plan and continues from the recorded owner answer rather than ending in an error; all recorded questions and answers reach the planning gate and the release audit, plan notes cite the recorded owner answer for each ambiguity, and both the planning gate and the release audit verify each ambiguity against the recorded store and the conversation.
- Split oversized audit diffs among reviewer subagents and re-verify findings — The release auditor measures the diff against the model's context limit and audits it directly in a paged window when it fits; otherwise it splits the diff into chunks with stated scopes, hands each chunk to a reviewer subagent with the same task and rules limited to that chunk (chunks may overlap, no once-only rule), aggregates the subagents' findings and re-verifies each concrete finding against the full diff through paged context before returning the audit result, treating subagent output as evidence and not a verdict, while preserving the existing audit prompt rules and audit result format.
- Oversized audit change sets split among scoped reviewer subagents and their findings re-verified — When a release change set is too large to fit the audit's context, the release audit examines it in several chunks, each given to a reviewer with its own stated scope, aggregates the findings those reviewers report, and re-verifies every concrete finding against the full change set before deciding; a change set that fits is audited in one pass, and the audit's existing rules and result shape stay unchanged.


## [0.11.0] - 2026-12-18

### Added

- Add a confined replanning mode to the planner — Planning a release that is being replanned must not start a volume sizing, must not run the product agent's description refresh, and must not recalculate or rewrite the roadmap, the product description or another request's sizing. The planner works only from the replanned release and the owner's added requirements, which become part of that release's scope. Needed because `plan_project` currently calls the product agent refresh, then sizing (which records sizing and the later releases on the roadmap) on every plan, so any replan mutated the roadmap and the product record. Delivered together with unit tests proving the product record, roadmap and sizing are unchanged by a replan plan.
- Confine the release replan operation to its release — The runtime operation that replans a release must exercise only the confined path: no sizing run, no product-description or roadmap change, no request document rewritten, and the owner's added requirements enter the new plan of that same release. Needed because the operation currently refreshes the request record and runs the full planning path, which is what disturbed the product description, sizing and other releases. Delivered with tests that snapshot the product description, roadmap, sizing, request documents and every other release before the replan and prove them unchanged afterwards, while the replanned release's plan contains the added requirements.
- Keep the replanned release's own record intact — Recording the new plan of a replanned release must update that one release in place: its existing repositories, carried completed tasks and superseded-task bookkeeping survive, its audit state resets for the new change set, and no other release's record is touched. Needed because the release record creation currently writes a fresh record, which would discard the release's own accumulated state and would make a replan indistinguishable from a new release. Delivered with unit tests proving another release's record is byte-identical after a replan.
- Verify confined replanning in a declared real-run scenario — One of the declared end-to-end scenarios must drive a release replan through the real runtime and fail if the surrounding state changes: the product description, roadmap, sizing and other releases stay the same, the replanned release's new plan carries the owner's added requirements, and nothing is resized. Needed so the behaviour is proven by the real run the release audit executes, not only by unit tests. The scenario must have a deterministic, reliably verifiable outcome and reset its state between scenarios.


## [0.10.0] - 2026-12-17

### Added

- Add a shared native tool-calling foundation for engine roles — Give every engine role one shared way to talk to the model: a per-role declaration of the actions the role may take, sent to the model through the provider's native tool-calling capability, execution of the structured tool calls the model returns, and keeping the existing text/JSON path as the fallback for clients or models without tool support. The execution loop runs until the role produces its final answer and introduces no hard limit or counter of repeated attempts that would interrupt the development loop. Unit tests cover the declaration of a role's actions, the delivery of tools to the model, execution and dispatch of returned calls, the fallback path and the loop behaviour, so individual roles can be moved onto it without re-implementing any of this.
- Move the chat agent onto native tool calling — The chat agent declares the actions it may take — answering about the running work and acting on the roadmap, the release, tasks and requirements — as native tools through the same shared foundation and executes the structured calls the model returns, with the existing text/JSON path kept as the fallback when tools are unavailable. No hard limit or counter of repeated attempts interrupts its work. Unit tests cover its tool declarations, execution of returned calls, answers and actions taken through tools, and the fallback path.
- Move the controlling agent onto native tool calling — The controlling agent declares its decision actions and its read-only inspection actions, including requests for pages of context, as native tools and acts on the structured calls the model returns, instead of depending on the model guessing a JSON shape in free text; when tools are unavailable it keeps using the existing text path. As a result the controller stops cycling through re-asks triggered by text-formatted markup answers, and the development loop is never cut short by a hard limit or repeat counter. Unit tests cover its decisions, its inspection and context-page requests, the absence of re-ask cycling when native tools are available, and the fallback path.
- Stop the daemon reliably on an operator interrupt regardless of inherited signal disposition — When the engine's background daemon is asked to stop by an operator interrupt, it must always stop promptly and release the live work lock it holds, even when the environment it was started from had the interrupt ignored. Today the daemon only installs its stop handling for the terminate signal, so a daemon launched from an environment that ignores the interrupt keeps running and keeps its lock, and messages that arrive afterwards are deferred instead of being answered. This task delivers: the daemon stops and releases its lock on the interrupt signal as well as on the terminate signal, regardless of the inherited disposition, restoring both handlers afterwards; and repository tests proving that an interrupt stops the daemon and frees its lock even when the interrupt was ignored before startup. Escalated uncommitted paths from the chat-agent native tool-calling task carry this change: src/forgel/daemon.py and tests/test_daemon_lock.py.
- Activate a selected roadmap entry as the active release — When the selected candidate is a roadmap entry, the entry leaves the roadmap — it becomes the active release rather than staying on the roadmap — and its description is passed to the planner as the release's request, so work on it starts from the recorded roadmap text instead of the owner restating it.
- Add the next-release selection stage when no release is active — The engine gains a stage that runs when the daemon starts or the active release finishes and no release is active: it inspects pending planned releases and roadmap entries that have never been planned, does nothing when there are none, selects the only candidate on its own when there is one, and when several candidates exist hands the choice to a model-backed selection agent that decides by dependency-free first, direct continuation of the previous work second, importance of the affected functionality third, and otherwise the existing queue order. The runtime process model presented with this stage is updated in the same change so the stated process matches the real one.
- Compute the planned version when active work on the release begins — The planned version of a release is determined at the moment active work on that release starts, from the actual latest version at that time, rather than being carried over from planning time, because the planning record can be stale by the time the release becomes active.
- Verify selection, roadmap activation and version timing in declared real-run end-to-end scenarios — The declared end-to-end set gains deterministic scenarios, with full state reset between them, that run the real engine executable and show: nothing selected when there are no candidates, automatic selection with a single candidate, selection among several candidates and among a release plus a roadmap entry, a roadmap entry leaving the roadmap and reaching the planner as the active release, and the planned version being taken from the actual latest version at the start of active work. Each scenario is reliably verifiable and any removal is recorded with its justification.


## [0.9.0] - 2026-12-17

### Added

- Re-invoke the auditor when a test exited non-zero behind a PASS verdict — After the auditor model returns its verdict, the release audit compares it with the recorded unit and end-to-end test results for the release and, when any test command exited non-zero while the verdict was PASS, calls the auditor again pointing at the failing result, so a failing suite can never be published behind a PASS. Needed because a failed audit gate currently publishes when the model says PASS.
- Remove the old interactive Forgel client started with no arguments — Launching the engine with no command must no longer open the legacy interactive console chat session; the parameterized engine commands the client drives stay exactly as they are, and every documented command keeps working. Needed because the separate interactive client replaced that mode and one product story must remain.
- Verify Enter-to-send and no-project behaviour in the real-terminal gate — The real-terminal end-to-end gate must exercise the installed client for the fixed input behaviour (Enter sends a typed message, pasted multi-line text only fills the input) and for the no-project behaviour (no project named, every project's state shown unfiltered and following work changes), failing when either regresses. Needed so the two repaired behaviours are proven on the real terminal instead of being trusted from unit tests.
- Declare deterministic-outcome and state-isolation rules for end-to-end work — The canonical end-to-end rules block every role receives gains two binding rules: every tested end-to-end scenario must have a verifiable deterministic outcome (the criterion is changed to a verifiable one, or the scenario is removed with a justification), and state is fully reset between scenarios or related groups so execution order cannot affect the outcome while the cost of the reset stays proportionate to the goal. The rules are carried by the code-owned runtime process model so they reach the planner, requirements writer, coder, QA, reviewer, release audit and controlling agent, are reflected in the project instruction documents, and are covered by tests of the process model and its delivered block.
- Re-invoke the auditor when a test failed despite a PASS verdict — After the auditor model returns its verdict, the runtime checks the recorded unit and end-to-end test outcomes; when any of them exited non-zero while the verdict is PASS, the auditor is called again with that failing evidence instead of the passing verdict standing as the audit result.
- Remove the old interactive Forgel client started without a command — Launching the engine with no arguments no longer starts the legacy interactive client; the parameterized command surface stays and is the only engine entry, so the interactive experience lives solely in Forgel Code as decided.
- Remove the unstable no_project scenarios from the declared end-to-end set — The intermittently passing/failing no_project scenarios are removed from the declared end-to-end set so the release gate stops depending on an unreproducible outcome, and the task report records the justification; existing unit tests of no-project behaviour remain untouched. This replaces the cancelled repair of those scenarios.
- Restart a running daemon after the engine is installed or updated — Installing or updating the engine while a daemon is already running restarts that daemon on the newly installed engine so the new code takes effect without manual action and no running process keeps serving an older installed copy; repeated installs at the same version are safe.
- Verify the release's client behaviour in the real-terminal gate — The declared real-terminal end-to-end gate proves the release's client behaviours in a real interactive terminal session, on the now deterministic scenario set with isolated state: a message typed in the input window is sent by Enter (including after a task-list command with an empty result), and the release's ordinary input, project-mode and terminal behaviours still hold. A missing capability or a skipped scenario is a failure, not a pass.
- Make the empty-streamed-answer re-ask deterministic and the unit suite green — When the model service streams an empty answer, the engine asks the model again exactly once and records no further request for that answer; the engine repository's unit suite passes.
- Star the binding end-to-end rules in the native context instructions — The project's native context instructions that every role reads first must state the two binding end-to-end obligations — every end-to-end scenario needs a deterministic, reliably verifiable outcome, with the criterion changed or the scenario removed with a recorded justification, and state is fully reset between scenarios or related groups at a proportionate cost — together with the remedies and the roles they bind, in the same terms as the other end-to-end rules.


## [0.8.0] - 2026-12-15

### Added

- Stream real model and runtime activity plus state transitions to the client — The engine continuously emits, for an active request and release, the actual actions taken by the models and runtime at every stage together with task status changes and release stage transitions, attributed to the project scope when one is set, so the client can show them without polling. Needed because the client cannot display actions the engine never reports.
- Verify live progress, in-flight indicator, resize, bounded startup and task list in a real terminal — Extend the real-terminal end-to-end scenario so it runs the real client against the real engine in an interactive terminal session (no stubs, no simulated input) and covers: continuous live progress with status/stage transitions from submission onward, the persistent in-flight action indicator, clean redraw across resizes, bounded startup history, and the structured task list with detail shown only for a selected task; the check fails on regression. Needed because the owner requires real-terminal evidence for all five fixes.


## [0.7.0] - 2026-12-14

### Added

- Give the chat agent live state about the running work — The chat agent answers from the roadmap, the current release and its stage, the current task and its stage, and the order in which control passes between agents, so an owner question about where the work stands gets a true answer instead of a guess.
- Handle an owner message during a running release without interrupting the iteration — A message the owner sends while work runs is taken up on the next iteration of the main loop while the iteration in progress finishes undisturbed, so asking a question or requesting a change never cuts running work short and never waits for a release to end.
- Let the chat agent add, remove, change and move roadmap items — The owner can change what later releases contain without touching a running release: the chat agent adds, removes, changes and moves roadmap items on request, and the roadmap it later reads and plans from reflects that change.
- Let the chat agent cancel a task, change its requirements, replan the release and stop the release — While work runs, the chat agent determines which of these the owner's request needs — cancel a task, change a task's requirements, replan the release with new requirements, stop the release — and performs it or hands it to the agent that owns it, telling the owner which it did.
- Make the planner and the release auditor work from the bounded release and the roadmap — The planner and the release auditor receive the roadmap and the one release being planned, and judge the work against that bounded scope instead of the owner's full request. Otherwise the split has no effect and the planner and auditor keep planning and auditing the whole request at once.
- Prove the whole behaviour in a real interactive session — A real interactive session against the real engine shows the sizing statement on a large request, the roadmap it records, truthful answers about the release and task, each action carried out through the session, and a message answered without interrupting running work; the check fails on regression, so the behaviour cannot silently dissolve as it has before.
- Record the later releases of a split request on a living roadmap — When the sizing decision is a split, the later releases are written to the roadmap with the functionality each covers, and only the first release is handed to planning; the owner can see which releases were recorded and what each one contains. Without this a split request would either lose its later parts or be planned as a whole.
- Size a new product request by volume before planning — The product agent estimates the volume of a new owner request, using the repository-reading and web research tools when the estimate needs them, and states the resulting decision to the owner: the request is compact and goes to planning as one release, or it is genuinely several large iterations and is split. This must exist first because every later behaviour depends on a sizing decision existing before a plan does.
- Attribute a task's reviewed change to its own commits only — When other tasks' commits land between a task's own commits, the change a task is reviewed for consists only of the changes its own commits made: work committed in between by other tasks never appears in its reviewed change, in its reported file list or in its report, and never causes the task to fail review for changes it did not make. A task whose own commits are limited to its requirements therefore passes review even though unrelated commits were interleaved with them, and a genuinely unrelated change inside a task's own commits is still detected and still fails review.
- Keep the watchdog's judgement reachable and compare each progress run on its own record — Deliver two behaviours in the engine repository, both already implemented and left uncommitted for the planner:

1. Process watch: evidence collection must never delay the judgement. A watched command that outlives the observed threshold is still judged — including when the first process sample is slow on a loaded host — and when no sample has landed yet the watched process itself is used. The watch lease is renewed before the judgement, and the verdict is still written to the log. Evidence collection is bounded so it cannot push the judgement past its next check.

2. Progress verification: comparing two independent runs of the same work inside one project must compare what each run produced. Because a project keeps one conversation stream, the second run's history also holds the first run's turns; the comparison must give each run its own project stream so reader independence is verified without a false duplicate, with every existing assertion unchanged.

Observable outcome: the repository's test gate stays green — the process-watch and progress suites pass, the compile check passes, and the whole unit suite still passes. No behaviour of the mid-cycle owner message itself changes.
- Plan a third task in the real release-session end-to-end scenario — The real release-session end-to-end scenario drives the engine through a release whose plan holds three tasks, the third being 'Add the help screen', and its assertions follow all three tasks to completion, so the scenario proves a release that continues past extra planned work. This fixture work is not part of any other task's behaviour and must be proven by the real end-to-end run declared for the repository.
- A large request is sized, roadmapped and planned inside the real session — When the owner writes a large product request in the interactive session, the answer states before any plan exists whether the request is one release or several, naming every later release together with the functionality it covers, and records the later releases on the roadmap. Only the first release is planned, the plan holds the tasks of that release, the tasks run one after another while the session stays open, and the work visibly moves as they run.
- Declared end-to-end gates are not stopped by the provider's peak-hours policy — An end-to-end run whose model answers are supplied from outside the product completes all its steps and reports a verdict; the model provider's peak-hours pause never stops such a run before its steps.
- Verify the client's unfiltered no-project mode on a real terminal — When no project is set for the Forgel Code session, neither by the startup folder nor by a command, the session shows the daemon's work for every project it holds, unfiltered and attributed to no project of its own, and never presents one project's work under another project's name. The project's real-terminal verification of that client exercises this mode and the project-scoped mode, and fails when either stops holding; it no longer requires the removed behaviour in which a session with no project named no task at all.


## [0.6.0] - 2026-12-13

### Added

- Add a structured agent question mechanism to the engine — Give the engine a universal way for an agent to put a decision question to the owner: ready-made options plus a way for the owner to answer in their own words, several pending questions delivered as a list, and a separate multi-select variant where more than one option may be chosen. The capability is granted only to the agents that need it, and the owner's answer is returned to the asking agent so it can continue with that decision instead of guessing.
- Carry an explicit project scope on the engine message stream — The engine's message stream identifies which project each message belongs to and lets a reader request either one project's messages or all messages, without attributing anything through the engine's own current project. This is the contract the client needs in order to implement exactly two project modes honestly.
- Prove all new client behaviours in a real terminal session — Extend the real-terminal end-to-end verification so a freshly installed client is driven in a real terminal session through cleaning up after a resize, pasting multi-line text that must not send, answering single- and multi-select agent questions with a pick and with typed text, both project modes with and without filtering, and slash suggestions driven by arrows and Enter alongside hand-typing. The verification fails the release when any of these behaviours regresses.
- Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent — While the owner is sitting at an interactive client prompt and sends nothing, the engine's reported session state must name every question an agent is waiting on, together with that question's text, each predefined option with its label and description, whether it takes a single answer or several, and the project it belongs to; a session that reads it must therefore see a pending question appear without first sending anything of its own. When the owner answers such a question, with a predefined option, with typed words, with several options, or with a combination of checked options and typed words, exactly that decision must be recorded against that same question so that it no longer waits, and it must be handed to the agent that asked it, which continues its work with exactly that decision and receives it once and only after every pending question of that delivery is settled. An answer must never be applied to a different question, a question with no answer must keep waiting, and reporting a question or recording an answer must never present an approval or staging gate of the engine as an agent question.
- Report pending agent questions in the engine session state — The engine's session state reports the questions a project's agents are waiting on, so a client reading that state can show them and answer them. Each reported question carries its identifier, the asking agent, the question text and its answer form (free text only, one option to choose or free text, or several options to choose). The questions of the session's project are reported for as long as they wait, including while the session is idle, and a question stops being reported once the owner's answer is recorded. With no project selected the session state reports no questions. Documentation of the session command states this behaviour and stays consistent with what the engine actually reports.
- Keep the owner's accept and send-back decisions working from the client — A task decision the owner gives in Forgel Code must not fail as an unknown engine request: accepting a finished task or sending a task back with a reason must produce a stated, defined outcome in the session.
- Make the engine's unit suite pass again — The engine's delivered behaviour must hold under its own verification: a full run of the engine's unit checks currently ends in failure without naming the failing behaviour, and the failing behaviour must be found and corrected so the checks pass reliably.
- Restore the green self-hosting and control end-to-end runs — Creating a project and planning its first change must succeed end to end, and the self-hosting run of a release through its stages must complete, both against the environment contract the product actually accepts; neither may fail on a project's own environment description.
- Review the delivered review-is-the-last-stage behaviour — A task whose independent review passes must be complete, with no separate acceptance state, no owner sign-off and no acceptance policy, and an escalated file must be routed and decided without turning the reviewed task back into a wait; a finished task's state must stay finished while the owner's confirmation of it is recorded.
- Review the delivered unbounded agent context and file writes — What an agent is shown — its instructions, its conversation history, its file reads, its command output — and what it may write must be the product's declared behaviour, and an agent must not silently receive a truncated view or be refused a write for a size the product does not limit.


## [0.5.0] - 2026-12-09

### Added

- Prove all four behaviours in a real terminal session — The client's real-terminal end-to-end run drives the freshly started client in a real interactive terminal session against the real engine and covers the four behaviours together: starting in a repository attached to a project shows that project and starting elsewhere shows the engine's project, a sent task shows its progress updating while the engine works, and a long wrapped message is navigated to its end and back to its start with Up and Down. The run fails when any of the four regresses, so a client that silently loses live progress or traps the caret inside a wrapped line can never be released again.
- Report the active project and the project that owns a folder from the engine — The engine answers, in machine-readable form, which project currently has active work and which project a given directory belongs to when that directory lies inside a repository attached to a project. The client cannot decide its active project from a folder or inherit the engine's project before the engine can state both facts itself; today neither is exposed, so the client guesses and stays on its own default key. A folder inside no attached repository is reported as no match rather than as an error, so the caller can fall through to inheritance.
- Stream the live progress of the running task and release from the engine — While a task or a release is being worked on, the engine reports its progress as ordered, updating events on its session stream — which stage the work is in, what it is doing, and when the task or release reaches its next state or finishes — instead of answering only when the whole job is done. Without this the client has nothing to show during the work, which is the reported symptom of a task being handed over and then silence.
- Make the test suite terminate and the real-terminal run able to drive a terminal — The repository's own test suite must always finish: when a controller decision cannot get an answer from the model client, the decision ends and the failure is reported instead of the same client being asked again forever, and the daemon and controller tests reflect that ending so the full suite completes and reports pass or fail. The real-terminal verification run must be able to exercise a real terminal in its own isolated environment: the X11 client library that the terminal driver needs is available to the run, so the run drives the installed client in a real terminal session and reports its named outcomes instead of stopping with a missing-library error.
- End a decision when the model client cannot answer — When the model client cannot produce an answer, a decision or failure-handling step must end with a recorded failure instead of asking the same client again without bound, so that the repository's own test command runs the whole suite to completion and no test process keeps spinning after its scripted answers are used up. Today the suite hangs at full CPU for minutes and is killed by the watchdog: a controller decision loops on a client that raises an error once its scripted answers are exhausted, and the only exception that would end the loop is never raised in those tests, so every test that reaches such a decision never returns. An earlier attempt to deliver this outcome is recorded as done, but the suite still spins the same way, so the recorded done state must not be relied on.
- Make an engine pause hold only the task it pauses — Pausing a task holds only that task: it is never started while paused, and the other tasks queued in the same project continue to run and are reported as they are today. An accepted handover resumes its paused source, and the project state reports the paused task as paused rather than blocking the queue behind it. The engine's own behaviour documentation and its test suite describe this same pause semantics consistently, so the environment test gate is green.
- Stop the pipeline from repeating itself at the approval gate — A project that has been advanced through its pipeline and is waiting at the staging approval gate must not run its pipeline again on its own: after an approval is recorded and the pipeline completes, the project settles at the outcome it reached and starts no further work until the owner asks for it. The project's whole gate must run to completion and end green; today the run keeps showing the pipeline stages over and over — intake, jurisdiction, planning, specification, development, review, QA, acceptance, audit, approval awaiting staging approval, approval, done, and then intake again — instead of reaching its end.
- Make the installer's fresh-login-shell PATH check complete and pass — After the installer installs the client, a fresh login shell must find the client on its PATH and the installer's verification of that must finish and pass instead of being stopped after a second with no record of what the shell resolved. The project's test suite must then finish with no failures.
- Release audit: Escalated files outside a task's change set are routed to the task whose recorde — Escalated files outside a task's change set are routed to the task whose recorded change set owns them and resumed from implementation, an unowned file gets its own task, no runtime marker or plan note parks work, and a stopped task no longer stops the rest of its milestone.
- Release audit: the unit suite command 'python3 -m unittest discover -s tests' exited 1: l-code\ — the unit suite command 'python3 -m unittest discover -s tests' exited 1: l-code\ninstall.sh: PATH block written:\n# >>> forgel-code >>>\ncase ":$PATH:" in\n    *":/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-hx3u2usu/bin:"*) ;;\n    *) PATH="/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-hx3u2usu/bin:$PATH" ;;\nesac\nexport PATH\n# <<< forgel-code <<<\ninstall.sh: PATH in the fresh shell: <empty>\ninstall.sh: forgel-code resolves to: <not found>\ninstall.sh: check that /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-hx3u2usu/stubs/bash reads /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-hx3u2usu/home/.bash_profile when it starts a login session\n'

----------------------------------------------------------------------
Ran 806 tests in 1259.874s

FAILED (failures=2)
- Release audit: Starting the client in a folder that lies in no repository attached to a project — Starting the client in a folder that lies in no repository attached to a project does not show the project the engine is currently working on as the active project, and the screen does not say that the project was inherited from the engine, in the real terminal run the release requires.
- Release audit: the program e2e command 'env PYTHONPATH=src python tests/e2e/run_client_terminal — the program e2e command 'env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py' exited 1: ───────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS continued conversation: earlier output stays in the scrollback [ease: unknown state: ready for the next message project: terminal-e2e-b496d703 (from the startup folder) release: unknown state: 1 more message(s) accepted, waiting for the engine accepted: Show the greeting module as code. you Show the greeting module as code. project: terminal-e2e-b496d703 (from the startup folder) release: unknown state: the agent is working, the answer arrives as it is written]
FAIL client terminal e2e is red: active project: a session started where no attached repository exists shows the project the engine is working on, active project: the screen says the active project was inherited from the engine


## [0.4.0] - 2026-12-07

### Added

- Identitätsblock und Bereichsfarben im echten Terminal prüfen — Die Ende-zu-Ende-Prüfung des Clients im echten Terminal muss den neuen Startbildschirm am installierten Client in einer echten Terminal-Sitzung ausüben: dass die Sitzung mit dem ASCII-Logo zusammen mit der Engine-Version und der Forgel-Code-Version öffnet und dass aktuelles Projekt, Aufgabenliste, aktuelle Arbeit und Eingabefenster in unterscheidbaren Farben mit einem sichtbaren Rahmen um das Eingabefenster gezeichnet werden. Derselbe Lauf muss weiterhin rot werden bei wiederholter Statusausgabe, verschwindender Auswahl und verzögerter Tasteneingabe, und kein Schritt darf übersprungen oder durch simulierte Eingaben ersetzt werden.
- Kompakte Arbeitszustands-Sektion im echten Terminal prüfen — Die Ende-zu-Ende-Prüfung des Clients im echten Terminal muss die neue Arbeitszustands-Sektion am installierten Client in einer echten Terminal-Sitzung ausüben: dass sie höchstens zwei Zeilen belegt, die laufende Aufgabe nennt, die zuletzt abgeschlossene Aufgabe mit ihrer Anzahl und die nächste wartende Aufgabe mit ihrer Anzahl für das gewählte Projekt zeigt, dass der Start des Clients nicht mehr die Historie abgeschlossener Aufgaben ausgibt und dass der Fall ohne gewähltes Projekt klar sagt, dass nichts gewählt ist. Der Lauf muss weiterhin rot werden bei wiederholter Statuszeile, verschwindender Auswahl und verzögerter Tasteneingabe und darf weder durch simulierte Eingaben noch durch eine aufgezeichnete Mitschrift erfüllt werden.
- Assert the compact work state in the real-terminal end-to-end run — The client's real-terminal end-to-end run must exercise a real interactive terminal session of the installed client over the engine and assert the new working-state section: at most two rows scoped to the selected project, showing the in-progress task, the last completed task with its completed count and the next queued task with its queued count, and the plain no-project statement when no project is selected. The run fails when the client prints the completed-task history again, and it keeps failing on repeated status output, a vanishing selection and a delayed keystroke.
- Assert the startup identity block and region colours in the real-terminal end-to-end run — The same real-terminal end-to-end run must assert that opening the client shows an ASCII logo with the engine version and the Forgel Code version, and that the current project, the task list, the current work and the bordered input window are visually distinct. The run fails when the logo, either version, the region colours or the input border is missing, and it still fails on repeated status output, a vanishing selection and a delayed keystroke.
- Release audit: The engine's task-store, watchdog, release-train, task-review, controller and mo — The engine's task-store, watchdog, release-train, task-review, controller and model behaviour ships changed without an attributed, reviewed task; the reviewed `main` work of this release is limited to the e2e test additions of tasks 5 and 6.
- Release audit: After the owner selects a project through the client's own interface, asking to — After the owner selects a project through the client's own interface, asking to resume must continue the session for that project and never be reported as an invalid-request rejection, and the client's real-terminal end-to-end verification against the real engine must prove this and turn red when resume is rejected or the session cannot be resumed.


## [0.3.0] - 2026-12-05

### Added

- Verify the client in a real terminal end to end — A verification that starts the real installed client in a real interactive terminal session and drives the main usage scenarios: typing, entering commands, scrolling, selecting and copying, multi-line input, long output, diffs with the in-session decision, markdown and code answers, and continuing an earlier session. It must fail when one of these basic behaviours regresses, and it is declared so that a release cannot pass without it. It belongs to the control repository because that repository owns the environment contract and the cross-repository end-to-end runs.
- Gate the client on a real-terminal end-to-end run — The project's end-to-end run launches the real client, as installed, inside a container in a real interactive terminal and drives it with real keystrokes and real terminal events through typing a message, entering a command, scrolling, selecting and copying, an answer in each format, a long answer, multi-line input and a continued session, failing whenever one of these behaviours regresses; the environment contract declares this run as the client's end-to-end verification. This is the proof the owner asked for, and it cannot be satisfied by a stub, a recorded transcript or simulated input.
- Release audit: A user who opens the detailed view of tool activity or edits input in a real ter — A user who opens the detailed view of tool activity or edits input in a real terminal has no evidence from this release that those offered capabilities still respond; the release verifies typing, commands, scrolling, selection and copying, diff with confirmation, markdown/code, long output, multi-line input and continuation, but not these two capabilities named in FR-10 and AC-8.


## [0.2.0] - 2026-12-02

### Added

- Confirm a file change inside the request — A change the agent wants to apply is either applied or not at all, with no way for the owner to see it first. The engine must be able to withhold such a change, present it in a form the owner can read as a difference, wait for the owner's decision on the same running request, apply it only when accepted, leave the files untouched when refused, and continue the request afterwards with the outcome recorded. Without this, diffs cannot be presented and confirmed inside the interface.
- Gate the experience end to end in a real terminal — Acceptance is the experience, and today the cross-repository gate only drives one-shot machine-readable commands in captured output. A scenario must start the real engine with a scripted model and the real client in a real terminal, then prove from that terminal what the owner sees: a multi-line message of unbounded length submitted as one request, an answer that becomes visible before it ends, a tool call with its result, a change shown as a difference and confirmed inside the interface, rendered markdown and code, an interrupted answer that keeps its shown part, and a restarted session that shows the earlier dialogue and continues it.
- Report the agent's work while it answers — One free-form request currently produces nothing until the whole answer exists, so no client can show activity while the agent works. The engine must report, to a caller that asks to follow the work, the answer text as it grows and each repository inspection or other agent action together with its outcome, and still end the request with exactly the one closing answer that callers which ask for nothing extra read today. This is the engine half of the live dialogue and the precondition for every visible tool call and action the owner must see.
- Gate the client experience end to end in a real terminal — The engine repository's environment check drives the installed client through a real terminal session and fails with a non-zero result when the interactive behaviour regresses: keyboard editing and history, streaming answers with formatted markup, visible actions and tool calls, and diff confirmation. Unit tests cannot stand in for this gate.
- Stream a live interactive session from the engine — The engine can serve one live session with the agent and emit its progress as a machine-readable event stream rather than a single final reply: assistant text as it is produced, tool calls with their arguments and results, file changes, and task and release state transitions. The client depends on this stream, so it comes first; without it no terminal client can show the agent's work while it answers.
- Offer proposed file changes as diffs and take the decision inside the session — When the agent proposes file changes, the session reports them as a diff of what is added and removed and waits for the user's decision inside the session; that decision is delivered back and the work continues or stops accordingly. The engine keeps performing the change while the client only displays the change and relays the answer.
- Report the agent's actions and tool calls while the session runs — While a session runs, the driving program receives each action and tool call the agent performs, in the order it happens, together with the outcome of each. The client needs this to show what the agent is doing instead of only the final text.
- Stream one interactive session from the engine — Another program can drive the engine as one session that survives many turns: a user turn is delivered, the agent's answer becomes readable while it is still being produced rather than only after it exists whole, and the same session keeps its context for the next turn. Without this the client can only fire one-shot commands and cannot show a live dialogue.
- Emit one conversation turn as an ordered stream of events — The engine can run a single turn of a conversation and report what happens while it happens: answer text arriving in pieces, each action the agent starts with the parameters it acts on, each action's outcome, and the end of the turn, all delivered in the order they occur and readable by another program as they arrive. Without this the client has only a finished answer to print and can never show progress or actions live.
- Interrupt a running turn and hold a message delivered meanwhile — The engine can stop a turn on request without discarding what the turn already produced: the partial answer stays in the session and is marked as interrupted, and the turn reports that it ended early rather than as complete. A message delivered while a turn is still running is accepted and not lost — it is processed once the current turn ends. This gives the client a defined behaviour for the two moments the previous replan could not decide.
- Stream a session request as live events — A session request made over the engine's machine interface reports its progress while it runs instead of only its finished answer: parts of the answer as they are produced, each action of the agent as it starts and as it ends with its result, and a request for the owner's confirmation when a change needs one. Without this the client can only ever print one finished block, which is the console-wrapper behaviour the milestone rejects.
- Confirm proposed file changes inside a session — When a session proposes changes to files, the engine presents them as a reviewable proposal and accepts an approval or rejection from the same session, applying the change only after that decision. This gives the client a real confirmation step to offer rather than an unreviewable side effect.
- Report agent actions and their results as session events — The engine surfaces what the agent is doing while it works — which action runs, in what order, and how it ended — as part of that same live session stream, so a client can display the work instead of only the final text.
- Stream a session reply as live events — A session reply reaches the calling program incrementally while it is still being produced, as a sequence of events that ends in a completion, instead of arriving only as one finished block. Without this the client has nothing to display before the whole answer exists, which is exactly the one-shot request/response behaviour the owner rejected.
- Continue a running request on the owner's decision and stop on request — While one request runs, the engine accepts the owner's accept or send-back for the change it withheld, applies it and continues the same request, and an interrupt stops the arriving answer while keeping what was already produced and recording the reply as interrupted. This is what lets the client confirm a change inside the session instead of asking the owner to rerun a command.
- Drive an interactive session in the cross-repository end-to-end gate — The end-to-end gate that exercises the engine and the client together drives a real interactive session in a terminal and fails when the reply does not appear while it is being produced, when the agent's actions and their results are not shown in order, or when a diff presented in the session is not applied to the engine after the owner accepts it. This keeps the whole interactive surface covered by the environment check instead of by structural assertions.
- Report a session request's work as it happens — A request driven from a terminal client returns its work while it is produced: each piece of output text, each action the agent performs with its target and result, each changed file, and each decision the owner must make arrive as one machine-readable event, and the closing answer ends the stream. Without this the client can only show a finished reply, which is why the previous attempt at an interactive client could not exist.
- Propose a session request's file changes and apply them only after confirmation — The engine presents the file changes a session request intends to make as a reviewable proposal, keeps the session open while the owner decides, applies the changes only on an explicit confirmation, and reports a rejection as a normal outcome with the session continuing. The client needs this to show and confirm diffs inside the session while the engine keeps ownership of the sandbox and the commit.
- Stream one interactive session's work from the engine as ordered events — The engine serves a long-lived interactive session for one repository: a caller opens the session, sends a user message, and receives the request's work as it happens — assistant text arriving incrementally, every action the agent takes with what it acted on and whether it succeeded, and a final completion or failure — and the caller can interrupt a running request and receive an unambiguous interrupted outcome. This is the foundation of the terminal client: without a live session the client can only show one completed reply and cannot be an agent environment.
- Release audit: The owner must be able to rely on the delivered session to stream answers, accep — The owner must be able to rely on the delivered session to stream answers, accept keyboard input while the agent works, show tool calls and diffs and continue the conversation after restart in a real terminal; the release does not demonstrate any of that end to end, so a regression in the installed pair would ship unnoticed.
- Release audit: The owner cannot rely on the delivered client to show a streaming answer, accept — The owner cannot rely on the delivered client to show a streaming answer, accept keyboard input during a run, display actions and diffs, and continue after restart as one real terminal session; only the engine's event stream is demonstrated end to end.
- Release audit: With a slow agent the owner sees no text until the entire answer exists and only — With a slow agent the owner sees no text until the entire answer exists and only then sees slices printed, so the live reading experience required by the 20/80 benchmark is absent.
- Release audit: The owner cannot rely on a fresh session to stream an answer while still typing, — The owner cannot rely on a fresh session to stream an answer while still typing, show actions and diffs and decide them, and continue after a restart, because no bounded recorded real-terminal observation of that behaviour exists; the release proves the engine's stream and unit-level client pieces only.
- Release audit: The owner cannot rely on the installed client to show a streaming answer, accept — The owner cannot rely on the installed client to show a streaming answer, accept keyboard input while the agent works, display and decide file changes, and continue after restart, because no bounded real-terminal observation of the delivered client exists.
- Release audit: The owner has no recorded observation that the installed terminal client streams — The owner has no recorded observation that the installed terminal client streams an answer on screen while it is being produced, accepts typing and an interrupt during the run, and shows and decides a proposed file change inside the session; a regression in the client screen would ship unnoticed, which is precisely the outcome the owner's acceptance criteria and risk notes forbid.
- Release audit: The release-train and console behaviour of the engine changed without a task tha — The release-train and console behaviour of the engine changed without a task that specifies, checks and reviews it, so the owner has an unreviewed change to how releases advance and how the console behaves.


## [0.1.0] - 2026-11-29

### Added

- Add the engine's one-command installer with pre-install version resolution — Ship an installer for the engine that performs a per-user install into a private prefix, writes a `forgel` launcher on PATH through a marked profile block verified in a fresh login shell, is idempotent on re-run, supports uninstall, and prints the version it installed. Before installing, it reports the version provided by a configured target source or ref without changing anything, so another installer can compare against an installed engine and decide whether to install. Source, ref and interpreter configuration come from its environment.
- Document the engine installer and version contract — The engine repository's README and CHANGELOG describe the one-command engine installer, the launcher and PATH behaviour, uninstall, the machine-readable version, and how the version a configured source or ref provides is obtained and compared.
- Emit a machine-readable engine version — The `forgel` engine reports its version in a stable machine-readable form that an installer or a client can read and compare without parsing prose. This is the foundation for the version comparison and the startup check in later tasks.
- Release audit: The main repository diff contains changes to `src/forgel/daemon.py` and `tests/t — Remove these changes from the release, or attach them to a task, specification, and review that justify and verify them.
- Release audit: The release ships unreviewed changes to the engine's daemon, coding-agent, contr — The release ships unreviewed changes to the engine's daemon, coding-agent, controller, release-train and runtime-model behaviour — outside the install-and-version scope the release describes — so the way tasks are run, the daemon behaves, model calls are made and the release train advances can change without any specification, review or acceptance for this release.
- Release audit: User-observable behaviour changes are delivered without a reviewed specification — User-observable behaviour changes are delivered without a reviewed specification or acceptance: how a task run is started, interrupted, resumed, retried and completed; how the engine behaves while running unattended; how it talks to the model; and how a release advances.
- Release audit: How a task run starts, stops, resumes and is retried, how the engine behaves una — How a task run starts, stops, resumes and is retried, how the engine behaves unattended, how it talks to the model, and how a release advances all change for users, but those changes are only described in CHANGELOG and docs/engine-behaviour.md, not covered by a task whose acceptance reviews the implementation.
