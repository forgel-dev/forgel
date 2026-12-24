# FORGEL.md

Native context file for Forgel. Forgel reads this file first, then `AGENTS.md`,
then `CLAUDE.md` if it is present.

## What Forgel Is

Forgel is an open-source autonomous software studio. The product plan and
decisions live in `PLAN.md`.

## Instruction Files

The project-level `FORGEL.md` and `AGENTS.md` apply to every repository. A
repository may add its own `FORGEL.md` and `AGENTS.md`; those rules are more
specific and take precedence on conflict. Forgel reads both layers.

## Language

All project documents and artifacts are English, regardless of the chat
language: task titles, task descriptions, specifications, plans, QA and
review reports, documentation and commit messages. Chat replies and
clarifying questions follow the user's language. Repository instruction files
may add conventions, but the artifact language stays English.

## Tests

Unit tests and the program end-to-end gates are separate. A task is proven by
the unit tests of its repository plus only the end-to-end commands and named
scenarios that its specification declares as affected by its change; it runs
only those scenarios, never the whole set, and never adds an end-to-end run to
its own test command. A task that does not touch the end-to-end surface is
proven by unit tests only. The release audit runs the full declared
end-to-end set once, and a failed command is a release defect.

## Prompts

A prompt is role, state, task, constraints and context provenance. It never
carries a concrete scenario: no failure example, incident, named provider,
tool, credential, environment or step sequence. A fix for one observed case
belongs in the context builder, the role boundary or the runtime, never in
prompt prose.

Each agent receives its own capabilities as structured state. Another run's
report is not this agent's state. The conversation stores the user's dialogue,
this agent's own turns and the user-visible reports, each labeled by producer.

This applies to every prompt: project agent, planner, spec writer, coder,
reviewer, QA, release audit, liveness judge, outcome explainer and conversation
compaction.
See [AGENTS.md](AGENTS.md) **Prompt Rules** and [docs/prompts.md](docs/prompts.md).

## Releases

A release tag points at the release's own commit: when finalization meets an
existing tag at another commit (for example, a tag left by an earlier attempt
that did not publish), the old tag is deleted and the tag is created again on
the current release commit. A change after a published release is a new
version, never a rewrite of the released version. The runtime release train
computes the next version from the repository's tags and `CHANGELOG.md` and
publishes it. Agents do not assign, promise or rewrite release
versions or tags. The release report is the source of truth for the version
and publication. A release without its audit is not published. Only a
critical or major audit finding holds a release back; a failed audit with
nothing blocking publishes, and its findings stay in the report.

## Runtime Process Model

The main chat agent receives the runtime process model from
`src/forgel/runtime_model.py` on every prompt: the pipeline, the owner of each
stage, control and human gates, the release policy and the current releases.
A main-chat prompt without this block is incomplete. The model is code-owned
and tested; the agent must know how work moves and who owns each stage,
otherwise it invents a process. Update the model when a stage, owner, gate or
the release policy changes.

## Native Rules

- The source of truth for agent instructions is `AGENTS.md`. This file adds
  Forgel-specific rules and the read order.
- Generated projects carry `FORGEL.md` and `AGENTS.md`. Forgel does not generate
  `CLAUDE.md`.
- Jurisdiction packs are advisory. Never claim legal compliance; the user is
  responsible. Production requires the compliance acknowledgement.
- Generated project code belongs to the user.
- **Never commit the whole working tree.** A task commit contains only the
  change set selected for that task (D-097). Unrelated changes are never
  staged, committed or attributed to a task. Committing everything makes the
  reviewer reject the extra file and the runtime commit again, forever. This
  has been tried and rejected repeatedly; do not do it, ever.
- **A specification states behavior, never an implementation file list.**
  There is no "Affected Files" section. The developer and the reviewer judge
  the change as a whole: every file the task needs is present, the change is
  internally consistent, and unrelated, temporary, debug or generated files
  are excluded (D-104).
- **Every uncommitted product file is decided at completion (D-105):**
  commit, revert (temporary/debug), ignore (artifact; a .gitignore rule is
  committed), or escalate (unrelated; the planner decides). Nothing is
  silently left or silently committed. A model failure falls back to
  committing the agent's own changed files and escalating the rest.
- **Documentation is text and is verified by review (D-106):** never add,
  require or accept a test, guard or automated check that reads a
  documentation file. A documentation task has review-only checks and no test
  command.
- **A respec issue is binding (D-107):** the rewritten requirements remove
  the rejected option and stay consistent with the acceptance; the writer
  decides the remaining details and never leaves an open alternative.
- **Every runtime operation is directly available (D-108):** drive, task
  retry/restart/cancel/process/qa/review/finalize/pause/handover and release
  resume/audit/finalize; a task can be retried or restarted from its
  requirements in any status. A cancelled task leaves the task list, its requirements document is
  marked at the top and is refused by the runtime on every work path; commits
  it already made stay for the release audit.
- **Documentation states behavior and contracts (D-109):** it may describe
  commands, API endpoints and request/response formats, but never volatile
  implementation details — internal structure, timings, runtime bounds, test
  durations, local environment. A divergence is fixed by removing the detail,
  not by changing code or tuning a limit.
- **A requirements document is stricter (D-110):** a task specification or a
  product request states functional requirements only, with no technical detail
  at all — no interface, contract, endpoint, request/response format, schema,
  command, file, identifier or runtime step. The stable-interface permission
  above applies to user documentation, never to a requirements document.
- **An unreleased release is always driven to completion (D-113):** it is
  never idle or terminal. A failed task is taken again automatically once no
  pending, running or review task remains; a paused or blocked task never
  holds that pickup; accepted tasks wait for the release; a DSML, XML or
  tool-markup answer is asked again; a transport error is retried a few times
  and only then reported as model unavailability. Do not revert these rules
  to an early decision stop, a controller backoff or a terminal pre-release
  state.
- **Escalated files are routed, never parked (D-114):** a file outside a
  task's change set goes immediately to the task whose recorded change set
  owns it; that task takes the file and resumes from implementation,
  regardless of a pause, a block marker or another task's state. A file no
  task owns stays in the escalation and reaches the controlling agent; the
  router never creates a task. No runtime marker, dependency edge or
  acceptance hold parks work between tasks: every stop reaches the
  controlling agent, which decides from the information it has.
- **Tasks are created only by a model decision (D-115):** the runtime passes
  the raw run result to the audit model and applies the action the model
  chose — create a new task with its title, functional request, acceptance
  and repository, return a named existing task to implementation, or take no
  action. The runtime never turns a finding, a failed command or an unowned
  file into a task on its own. A finding without a usable action stops the
  release for the controlling agent.
- **The finalizer decides every changed file (D-116):** before publication
  the model finalizer decides every uncommitted file, product and control
  record alike, with commit, revert or ignore. The runtime commits only the
  control artifacts it just wrote; a blanket commit of the control tree is
  forbidden because a manual or invalid edit would bypass the decision.
- **E2E tests follow the control layout (D-117):** when control is combined
  with the code repository, e2e tests live in a dedicated folder of that
  repository, separate from product code. When control is separate, or the
  project started with several repositories, e2e tests live in their own
  repository with the acceptance role, separate from control and product
  code. Splitting control moves the e2e folder into that repository. With
  e2e disabled no location is created; enabling e2e creates it.
- **Monorepo paths are configurable (D-118):** the standard paths are
  `docs/program` for the control layer and `e2e` for e2e tests. Adopting a
  repository whose standard folders are occupied calls a layout model to
  choose safe alternatives; every proposal is validated against the real tree
  and returned for correction until both folders are free. The chosen paths
  live in the fixed root file `.forgelpaths`; without that file the standard
  paths apply, and when they are free no model is called and no record is
  written.
- **The product is one binding description (D-119):** the project keeps one
  product description — goal, stacks, what each repository is responsible
  for, the product decisions the owner explicitly made or accepted, and an
  optional roadmap. A separate product agent updates it before planning and
  appends decisions only from the owner's real messages; it may not rewrite,
  narrow or remove an existing decision. An explicit owner replacement is
  recorded as a new decision that supersedes the old one, without asking
  again; a contradiction without a stated replacement is one owner question
  with options. The product block reaches the planner,
  coder, reviewer and auditor; code or a requirement contradicting a decision
  is rejected at any gate. The audit re-checks decisions recorded during the
  release against the real conversation and sends a mismatch to the product
  agent.
- **Review is the last stage (D-120):** a task whose independent review
  passes is done. There is no separate acceptance state, owner sign-off,
  acceptance policy or acceptance gate; an escalated file is routed and
  decided separately and never turns the reviewed task back into a wait.
  Only an explicit controller or audit decision may resume a finished task
  as separate work.
- **End-to-end verification is the real user experience (D-112):** the real
  UI on the full product stack — a real browser, emulator/simulator or real
  device, the real desktop application with its full UI, or a real
  interactive console session. User behavior is never replaced by a stub,
  fake screen, recorded transcript, simulated input or a bypass of the
  product's UI. Stubs are allowed only for genuinely external calls; a
  database, cache, broker or other production service and an integral part
  from a sibling repository are not external and run locally in the e2e
  stack. If the product has several independent user surfaces, each is
  verified separately with its own services, real UI path and way of
  exercising the behavior; one surface's check never stands in for another.
  Only a product with no UI at all may omit user-behavior e2e, and it still
  needs a real run with real input and a checked result. A missing capability
  blocks the work; a skipped e2e is never a pass, and only an explicit owner
  decision to change the product scope may remove the requirement. The
  project setting `e2e.enabled` is on by default and is turned off only by an
  explicit owner command or an explicit owner decision in chat; when off, the
  e2e step is skipped and the process works without it. The rules are in
  `AGENTS.md` **End-to-End Verification Rules** and in
  `src/forgel/runtime_model.py`.
- **End-to-end scenario outcomes are deterministic and reliably verifiable:**
  every scenario exercised end-to-end must have an outcome that is
  deterministic and can be verified reliably. When an outcome cannot be
  verified reliably, the criterion is changed to one that can be verified
  reliably; when that is not possible, the scenario is removed from the
  declared end-to-end set, and the removal is always recorded together with
  its justification so nothing is dropped silently. This rule binds every
  plan, specification, acceptance criterion, implementation, verification,
  review and release audit.
- **End-to-end state is fully reset between scenarios:** state must be fully
  reset between end-to-end scenarios, or between related groups of scenarios,
  so that the order in which scenarios run cannot affect any outcome. The cost
  of the reset must stay proportionate to the goal it serves; when the cost of
  a reset would grow out of proportion to that goal, the approach must change
  instead of the cost being accepted. This rule binds every plan,
  specification, acceptance criterion, implementation, verification, review
  and release audit.
- **A failed handover holds its source (D-121):** when a task hands its work
  over while failed, the source task is held at once. The same failure is
  never handed over twice and no duplicate task is created.
- **A pause is lifted only by an explicit decision (D-122):** the runtime
  never lifts a pause on its own. An accepted handover leaves its paused
  source paused; only an explicit retry, rework or restart resumes it.
- **The controlling agent owns task order (D-123):** the runtime has no task
  dependency or ordering graph. The controlling agent decides which task runs
  when, and the runtime never waits one task on another or reorders the queue
  by a declared dependency.
- **A silent judge stops the command (D-124):** a command the liveness judge
  cannot judge, because the model is unavailable, stops after five
  consecutive checks without a verdict. Every verdict on a command is written
  to the run log.
- **Unit tests belong to the repository gate (D-125):** the environment
  contract declares build, setup and end-to-end gates only. Unit tests
  belong to each repository's own gate, and the release audit runs each
  repository's unit suite once.
- **A failed publication never changes a task (D-126):** a task stays done
  when publishing its commit fails. Publication is retried automatically and
  the failure never changes the task's state or asks for it to be reworked.
- **The daemon lock survives long calls (D-127):** a failed heartbeat
  renewal is retried instead of stopping the heartbeat, and a watched long
  call renews the lock before asking the liveness judge, so the lock never
  depends on the model answering. The stale window is twenty minutes.
- All committed project artifacts are English; local working notes outside
  the repository may be Russian.

## Read Order

1. `FORGEL.md` (this file)
2. `AGENTS.md`
3. `CLAUDE.md` (local compatibility shim, not committed)

## Start Here

Read `PLAN.md`, then `CONTRIBUTING.md`. For a significant change, open an RFC.
