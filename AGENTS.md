# AGENTS.md

Canonical instructions for AI agents working on Forgel. `FORGEL.md` adds
Forgel-specific rules and the read order. `CLAUDE.md` is a local compatibility
shim and is not part of the public repository.

## Read First

1. `PLAN.md` — product, architecture, decisions, process, roadmap.
2. `FORGEL.md` — native context file and read order.
3. `CONTRIBUTING.md` — contribution, DCO, tests.
4. `jurisdiction/README.md` — jurisdiction packs and the compliance disclaimer.

## Project Rules

- All committed project artifacts are in English (D-025): task titles, task
  descriptions, specifications, plans, reports, documentation and commit
  messages. Chat replies follow the user's language. Code identifiers are
  English.
- Conventions live in plain-text `FORGEL.md` and `AGENTS.md`. Project-level
  files apply to every repository; a repository may add its own files, which
  are more specific and take precedence on conflict.
- The core, SDK, official plugins, templates and schemas are Apache-2.0.
  Generated project code belongs to the user.
- The orchestrator is deterministic; the LLM works only inside a step.
- Unit tests and the program e2e gates are separate. A task is proven by its
  repository's unit tests plus only the e2e commands and named scenarios its
  specification declares as affected; it runs only those scenarios, never the
  whole set, and never adds an e2e run to its own test command. A task that
  does not touch that surface is proven by unit tests only. The release audit
  runs the full declared e2e set once and counts a failed command as a
  release defect.
- Roles have clean context: spec writer, developer, reviewer, QA, acceptor.
- Artifacts in git are the source of truth; memory is an index.
- Process prohibitions live in code (gates, ledger, runners), not only in prose.
- Prompts describe the role, the state, the task, the constraints and the
  provenance of the context. Never embed concrete scenarios, expected
  failures, incidents, named providers/tools/credentials/environments or
  step-by-step scripts; pass structured evidence and let the model reason
  from it. See **Prompt Rules** below; they are non-negotiable.
- Work autonomously (D-075). Pre-release work proceeds without confirmation;
  record every assumption in the task and report. Ask only for a material
  fork, an irreversible or production action, or missing access. Finish the
  result, show the evidence, then rework on feedback.
- The runtime owns the context window (D-078). Do not estimate tokens, warn
  about context limits or ask to continue; a session may hand off durable
  state and a new session continues from it.
- Jurisdiction packs are advisory. Never claim legal compliance; the user is
  responsible. The production gate requires the compliance acknowledgement.
- Do not add tool attribution lines or session references to commits, pull
  requests or issues. Keep public history about the product.
- **NEVER commit the whole working tree.** A task commit contains only the
  change set selected for that task (D-097). Unrelated changes are never
  staged, committed or attributed to a task. Committing everything puts
  unrelated files into the task; the reviewer rejects the extra file; the
  runtime commits again; the cycle never ends. This has been tried and
  rejected repeatedly. Do not do it, ever.
- **A specification states behavior, never an implementation file list.**
  There is no "Affected Files" section. The developer and the reviewer judge
  the change as a whole: does it include every file the task needs to work,
  is it internally consistent, and does it exclude unrelated, temporary,
  debug or generated files? A hard file list was the root of endless
  rejections: a correct but unlisted file was dropped or rejected forever.
- **Every uncommitted product file gets one decision at completion (D-105):**
  commit (needed), revert (temporary or debug work made for the task),
  ignore (a useful artifact that must not be in the repository; add it to
  `.gitignore` and commit the rule), or escalate (unrelated; leave it
  uncommitted with a reason for the planner). No file is silently left or
  silently committed. If the model cannot decide, the runtime commits the
  files the agent itself changed and escalates the rest; an undecided path
  does not exist.
- **Documentation is text and is verified by review (D-106).** Never add,
  require or accept a test, guard, assertion or automated check that reads a
  documentation file. A documentation task has review-only checks and no test
  command.
- **A respec issue is binding (D-107).** The rewritten requirements and
  acceptance remove the option the issue rejected and cannot contradict each
  other; a requirement that permits an option the acceptance forbids is
  invalid. The writer decides the remaining details from the issue and the recorded
  decisions; it never leaves an open alternative or waits for an answer.
- **The project agent may run every runtime operation directly (D-108).**
  drive, task retry/restart/cancel/process/qa/review/finalize/pause/handover
  and release resume/audit/finalize are all available; no stage-specific
  allowlist hides one. A task can be retried or restarted from its
  requirements in any status — running, review or finished — and the runtime
  does not lock it. A cancelled task leaves the task list, its requirements
  document is marked at the top and is refused by the runtime on every work
  path; commits it already made stay for the release audit.
- **An unreleased release is always driven to completion (D-113).** While a
  release is not published it is never idle or terminal: a failed task is
  taken again automatically once no pending, running or review task remains;
  a paused or blocked task never holds that pickup; accepted tasks wait for
  the release; a DSML, XML or tool-markup model answer is asked again; a
  transport error is retried a few times and only then reported as model
  unavailability. These are architectural invariants; do not revert them to
  an early decision stop, a controller backoff, or a terminal pre-release
  state.
- **Escalated files are routed, never parked (D-114).** A file outside a
  task's change set goes immediately to the task whose recorded change set
  owns it; that task takes the file and resumes from implementation,
  regardless of a pause, a block marker or another task's state. A file no
  task owns stays in the escalation and reaches the controlling agent; the
  router never creates a task. No runtime marker, dependency edge or
  acceptance hold parks work between tasks: every stop reaches the
  controlling agent, which decides from the information it has.
- **Tasks are created only by a model decision (D-115).** The runtime passes
  the raw run result to the audit model and applies the action the model
  chose: create a new task with its title, functional request, acceptance and
  repository; return a named existing task to implementation; or take no
  action. The runtime never turns a finding, a failed command or an unowned
  file into a task on its own. A finding without a usable action stops the
  release for the controlling agent instead of inventing work.
- **The finalizer decides every changed file (D-116).** Before publication
  the model finalizer decides every uncommitted file, product and control
  record alike, with commit, revert or ignore. The runtime commits only the
  control artifacts it just wrote; a blanket commit of the control tree is
  forbidden because a manual or invalid edit would bypass the decision.
- **E2E tests follow the control layout (D-117).** When control is combined
  with the code repository, e2e tests live in a dedicated folder of that
  repository, separate from product code. When control is a separate
  repository, or the project started with several repositories, e2e tests
  live in their own repository with the acceptance role, separate from
  control and product code. Splitting control moves the e2e folder into that
  repository. With e2e disabled no location is created; enabling e2e creates
  it.
- **Monorepo paths are configurable (D-118).** The standard monorepo paths
  are `docs/program` for the control layer and `e2e` for e2e tests. Adopting a
  repository whose standard folders are occupied calls a layout model: it
  inspects the tree, proposes safe control and e2e folders, and every proposal
  is validated against the real tree until both are free. The chosen paths are
  recorded in the fixed root file `.forgelpaths`; its absence means the
  standard paths apply. When the standard folders are free, no model is called
  and no record is written.
- **The product is one binding description (D-119).** The project keeps one
  product description: its goal, stacks, what each repository is responsible
  for, the product decisions the owner explicitly made or accepted, and an
  optional roadmap. A separate product agent updates it before planning and
  appends decisions only from the owner's real messages; it may not rewrite,
  narrow or remove an existing decision. An explicit owner replacement is
  recorded as a new decision that supersedes the old one; the runtime does
  not ask again when the request already states the replacement. A
  contradiction without a stated replacement is one question for the owner
  with options, never a model choice. The product block reaches the planner,
  coder, reviewer and auditor; code or a requirement that contradicts a
  decision is rejected at any gate. The audit
  re-checks decisions recorded during the release against the real
  conversation and sends a mismatch to the product agent.

- **Review is the last stage (D-120).** A task whose independent review
  passes is done. There is no separate acceptance state, owner sign-off,
  acceptance policy or acceptance gate; an escalated file is routed and
  decided separately and never turns the reviewed task back into a wait.
  Only an explicit controller or audit decision may resume a finished task
  as separate work.

## Prompt Rules (Non-Negotiable)

A prompt carries only: role, state, task, constraints and the provenance of
its context. Nothing else. This applies to every prompt: project agent,
planner, spec writer, coder, reviewer, QA, release audit, liveness judge,
outcome explainer and conversation compaction.

1. Never put a concrete scenario in a prompt: no failure example, incident,
   bug, named provider, tool, credential, environment or sequence of steps.
2. Never turn one observed case into prompt prose. Fix the context
   construction, the role boundary or the runtime instead. A prompt is not a
   patch surface.
3. Capabilities are structured state passed to that agent, not text inferred
   from another agent's report.
4. Context is scoped by producer: a run, report or artifact describes the
   agent and environment that produced it, not the current agent.
5. The conversation stores the user's dialogue, this agent's own turns and
   the user-visible reports, each labeled by producer. A report is never
   relabeled as this agent's own state.
6. If a rule cannot be stated without an example, it is not a rule yet.
   Design the data and the boundary.
7. A prompt change that adds a scenario, incident, named
   provider/tool/credential/environment or step-by-step script is rejected in
   review.

The same rule, in longer form, is in [docs/prompts.md](docs/prompts.md).

## Documentation Rules (Non-Negotiable)

Documentation describes the product's behavior and contracts: commands, API
endpoints, request and response formats, configuration and user-visible
behavior. These are stable interfaces a reader depends on.

Documentation never carries concrete implementation details that change with
the code: internal structure, file layout, algorithm steps, timing or runtime
bounds, test durations, local environment specifics, measurements and other
volatile internals. A detail belongs in documentation only when it is a stable
interface, not when it is a copy of the current implementation.

- If a documented detail diverges from the implementation, the documentation
  is wrong: remove the detail. Do not change code, tune a limit or raise a
  bound to match documentation.
- A reviewer does not require such details; a reviewer reports a documented
  volatile detail as a documentation defect.
- The release audit does not treat the absence of a volatile detail as a
  defect, and does not turn a documentation mismatch into a code task.
- Every role that writes or reviews documentation receives this rule through
  the project and repository instruction files.

**Requirements documents are stricter.** A requirements document — a task
specification or a product request — describes functional requirements only. It
contains no technical detail at all, including an interface, contract,
endpoint, request or response format, schema, command, file, identifier or
runtime step. The permission above to document a stable interface applies to
user documentation; it does not apply to a requirements document.

## Test Progress Rules (Non-Negotiable)

- A test environment is brought onto the single test wrapper by first
  creating an adapter that translates that environment's own reporting into
  the structured progress event stream; the adapter is the single place where
  that environment's output is translated.
- Tests run through the wrapper expose progress as it happens, without
  accumulated buffering.
- No ready-made per-environment adapters or presets are offered; when no ready
  test environment exists, a task is created to build one in the required
  form.

## End-to-End Verification Rules (Non-Negotiable)

End-to-end verification tests the real user experience on the full product
stack. It is not a unit test, a contract check, a recorded transcript or a
model of the product.

- The real UI is exercised: a web product in a real browser; a mobile product
  on an emulator, simulator or real device; a desktop product as the real
  application with its full UI; an interactive console product as a real
  interactive session.
- User behavior is never replaced by a stub, a fake screen, a recorded
  transcript, simulated input or any path that bypasses the product's own UI.
  Such a test is not end-to-end and is never acceptance evidence.
- Stubs are allowed only for genuinely external calls — an external API or
  service outside the product. A database, cache, broker or other service
  used in the production version is not external. An integral part of the
  same product that lives in a sibling repository is not external either.
  They run locally as part of the end-to-end stack.
- If a product has several independent user surfaces, each surface is
  verified separately with the environment configuration that applies to it:
  its own set of running services, its own real UI path and its own way of
  exercising the user behavior. One surface's check never stands in for
  another.
- Only a product with no UI at all may omit user-behavior end-to-end
  verification. Even then its real executable is launched with real input and
  its real result is checked; stubs do not satisfy it.
- A missing capability for the real end-to-end verification blocks the work.
  A skipped end-to-end check is never a pass. Only an explicit owner decision
  to change the product scope may remove the requirement.
- The project setting `e2e.enabled` controls the step. It is on by default
  for every project; only an explicit owner command or an explicit owner
  decision in chat turns it off. When it is off, the e2e step is skipped and
  the process works without it.
- Every scenario exercised end-to-end must have an outcome that is
  deterministic and can be verified reliably. When an outcome cannot be
  verified reliably, the criterion is changed to one that can be verified
  reliably; when that is not possible, the scenario is removed from the
  declared end-to-end set, and the removal is always recorded together with
  its justification so nothing is dropped silently. This rule binds every
  plan, specification, acceptance criterion, implementation, verification,
  review and release audit.
- State must be fully reset between end-to-end scenarios, or between related
  groups of scenarios, so that the order in which scenarios run cannot affect
  any outcome. The cost of the reset must stay proportionate to the goal it
  serves; when the cost of a reset would grow out of proportion to that goal,
  the approach must change instead of the cost being accepted. This rule
  binds every plan, specification, acceptance criterion, implementation,
  verification, review and release audit.
- No duration or time budget or limit may ever be introduced anywhere — in
  requirements, acceptance criteria, specifications, checks, gates or code —
  because duration protection is already provided by the runtime's existing
  liveness supervision and any new duration limit is redundant and harmful.
  This rule binds every plan, specification, acceptance criterion,
  implementation, verification, review and release audit.

These rules are delivered to every agent role through
`src/forgel/runtime_model.py` and are enforced by the planner, the
requirements writer, the release requirements gate, the coding agent, the
quality check, the reviewer, the release audit and the controlling agent.

## Release Rules

- A release tag points at the release's own commit: when finalization meets
  an existing tag at another commit (for example a tag left by an earlier
  attempt that did not publish), the old tag is deleted and the tag is
  created again on the current release commit. A change after a published
  release is a new version, never a rewrite of the released version.
- The runtime release train computes the next version from the repository's
  tags and `CHANGELOG.md` and publishes it.
- Agents do not assign, promise or rewrite release versions or tags. The
  release report is the source of truth for the version and publication.
- A release without its audit is not published.
- Only a critical or major audit finding holds a release back. An audit
  that failed with nothing blocking publishes, and its findings stay in the
  report.

## Runtime Process Model

The main chat agent receives the runtime process model from
`src/forgel/runtime_model.py` on every prompt: the pipeline, the owner of each
stage, control and human gates, the release policy and the current releases.
A main-chat prompt without this block is incomplete.

- The model is code-owned and tested. Do not duplicate it in prompt prose and
  do not describe the runtime from memory.
- The agent must know how work moves and who owns each stage. Without the map
  it invents a process and gives harmful instructions.
- When a stage, an owner, a gate or the release policy changes, update the
  model and its test in the same change.

## Change Workflow

1. Read the relevant decision and feature documents.
2. For a significant change, open an RFC issue first.
3. Implement one logical change; add a test.
4. Run `make test` and `make lint`.
5. Update `PLAN.md` and related docs when a decision changes.
6. Commit in English, imperative mood, with `git commit -s`.
7. Stage only the files this coherent change needs. Never `git add -A`, never
   commit the working tree, never commit a file that belongs to another task
   (D-097). The completion step chooses the exact set from the reviewer's
   context; a needed file the specification omitted is included, an unrelated
   file is left uncommitted.

## Layout

| Path | Purpose |
|---|---|
| `src/forgel/` | Core: orchestrator, ledger, state, registry, CLI |
| `src/forgel/templates/` | Project templates |
| `environment.yaml` | Environment contract for Forgel itself: build, commands, env |
| `environment/` | Dockerfile for Forgel's own sandbox environment |
| `registry/` | Recipe registry data |
| `jurisdiction/` | Jurisdiction pack data |
| `brand/` | Brand assets: mark, palette, ASCII wordmark, GitHub fields |
| `tests/` | `unittest` suite |
| `PLAN.md` | Product and architecture plan |
| `FORGEL.md` | Native Forgel instructions |
| `INTERNAL.md` | Internal notes — gitignored, never commit |

## Guardrails

- Never commit secrets, private project names, customer data or internal docs.
- Do not start external services or cloud resources in tests.
- Scenario replays (`make scenario`, `make scenario-execute`, `forgel
  scenario`) use the configured real model and spend tokens. They are outside
  `make test` and run only on an explicit request. `make scenario-test` is the
  scripted, token-free sandbox suite.
- Do not weaken a test to make it pass; fix the product or the test's premise.
- Do not claim a state you did not verify in this session.
