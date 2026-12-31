<p align="center">
  <img src="brand/forgel-mark.svg" width="96" height="96" alt="Forgel">
</p>

<h1 align="center">Forgel</h1>

<p align="center"><strong>Brief in. Product out. Your cloud.</strong></p>

<p align="center">
  An open-source autonomous software studio. Describe a product; get a working
  web app with specs and independent QA — on your infrastructure, with your
  model key.
</p>

**Status:** pre-alpha. M0 — Skeleton: done. M0.5 — Self-Hosting: done — Forgel specifies, implements, reviews and QAs changes to its own engine and client through its own daemon (86 finished task results, 85 passing reviews and 95 passing QA runs, with the engine's release and version pipeline run on itself). Evidence: [PLAN.md §10](PLAN.md#10-roadmap).

## Install

On Linux or macOS, one action installs the engine for your user — no
administrator rights, no shared location and no start-up file edited by hand.
The installation creates and owns its own dependency environment holding every
runtime dependency the engine needs, including its repository-hosting
integration and token accounting, so no dependency or environment step is
needed before or after it. The only prerequisite is Python 3.11 or newer on
`PATH`; the installer never installs an interpreter itself. When a daemon is
running at installation time, the installation restarts it on the newly
installed copy.

Run the installer from the checkout root, once:

```bash
sh install.sh
```

That single step puts the engine under `~/.local/share/forgel` and its entry
point at `~/.local/bin/forgel`, and adds one delimited block to your shell
start-up file that puts `~/.local/bin` ahead of the rest of `PATH`. Start a new
terminal session — the one you are in has already read its start-up settings —
and run `forgel version`. The installer also checks a newly started session, states what
that session resolved for `forgel`, and stops with the cause and the next action
when the name does not reach the installed engine. When `forgel` is still not
found in your own session, run
`~/.local/bin/forgel` directly and check that your shell reads the start-up
file the installer named.
`FORGEL_BIN_DIR` places the entry point in another directory, and the start-up
block points `PATH` at that directory instead.

The same installer answers two narrower questions without repeating the step:

```bash
sh install.sh --resolve    # print the version the chosen target would install
sh install.sh --uninstall  # remove the engine and keep your data
```

Standard output carries one plain value: the installed engine version on
success, the version the target would install for `--resolve`, or an outcome
line for `--uninstall`. Confirm the installed version by asking the engine:

```bash
forgel version --json    # one JSON object; its "version" field is the answer
```

The answer needs no project, no model credential and no particular working
directory. It is exactly one JSON object on standard output, so another program
reads its `version` field directly instead of interpreting human-oriented text,
and that report is the supported way for another tool to judge engine
compatibility. When the engine cannot state a comparable version, the call
fails and reports no version instead of a partial answer.

A configured source and reference (`FORGEL_SOURCE`, `FORGEL_REF`) determine the
version a target would provide before anything is installed on the machine:
`sh install.sh --resolve` answers that question, changes nothing and leaves an
installed engine at its version. Its answer is what an already installed engine
is compared against, and the comparison rule is strictly newer: a tool driving
the installer replaces an installed engine only when the available version is
strictly newer, and an equal or older available version leaves the installed
engine untouched. `sh install.sh` itself installs the target it resolved, so
the comparison belongs to the caller that keeps the engine current.

`sh install.sh --uninstall` removes the engine, its entry point, the
dependency environment the installation created and the installer's block in
the start-up file; a new terminal session no longer reaches `forgel`, and your
configuration and project material under `~/.forgel` are kept. Target source,
target reference, runtime interpreter and locations are inputs with documented
defaults. See [docs/install.md](docs/install.md).

## Engine Entry Point

The engine's entry point is its parameterized operation surface: run
`forgel <operation> [arguments]`. A launch with no operation lists the
operations the engine offers and exits unsuccessfully without opening a session.
Interactive terminal work is Forgel Code (`forgel-code`), the separate client
that drives these operations.

```bash
cd /path/to/repo
forgel setup            # creates .env.local (gitignored)
# put FORGEL_MODEL_API_KEY in .env.local
forgel say --project <id> "add a health endpoint"
forgel live --project <id> --progress
forgel status <id> --json
```

After adoption, describe a change or ask what is happening as the free text of
`forgel say`. The model chooses the operation; see
[Scripted Client](#scripted-client) for the full surface.

- `forgel plan` needs a model key: set `FORGEL_MODEL_API_KEY` in `.env.local`
  (loaded automatically), in the environment, or with
  `forgel secret set model.api_key`.
- `.env.local` is the local setup (model, GitHub, task pipeline, peak hours,
  sandbox).
- One runtime works a queue at a time. The daemon holds the queue's lease and
  renews it while it runs; a lease left by a departed or silent holder is
  taken over. A second daemon refuses to start while a live one holds the
  lease, and the local console operation takes the same lease.
- An operation served by the daemon is executed inside the running daemon; the
  command line only forwards the invocation and relays the daemon's outcome
  unchanged — its reply, or its failure with the reason. A failed operation is
  reported as a failure with its reason, never as a silent or partial success.
  A forwarded command on the same machine that arrives while no daemon is
  running starts one first and completes through it, so a caller needs no
  separate start step and sees the same observable outcome whether or not a
  daemon was already running.
- Some operations stay direct in the invoking process, not forwarded into the
  daemon. The daemon lifecycle operations stay direct because they control the
  daemon rather than being served by it: `forgel daemon` runs the daemon in the
  foreground; `forgel daemon --ensure` starts a background daemon only when none
  is running and reports the daemon it started (its pid); `forgel daemon
  --status` reports whether a daemon is running and which installed engine copy
  it runs from; and `forgel daemon --stop` ends the daemon the engine identifies
  as its own so one daemon serves the project afterwards. Each answers with its
  own reported result: the running daemon, the started daemon's identity, the
  running state together with the engine copy in use, or the outcome of
  stopping.
- The pure reports `forgel version` and `forgel cost` stay direct: they must
  work before any setup and never start a daemon, and each answers with its
  report's own value.
- The long-lived sessions `forgel chat`, `forgel serve` and `forgel live` stay
  direct: they hold an ongoing connection instead of a one-shot request, and
  each produces its own continuous output for as long as it lasts.
- Every other engine operation is served by the daemon as described above.
  Forwarding changes nothing a caller observes: the operations offered, the
  arguments each accepts and the single result a call yields stay as described
  here, so what a caller reads is unaffected by where its outcome was produced.
- After each command the daemon runs until it reaches a real stop: a task in
  review, a stalled or finished milestone, or a scheduled retry (it waits
  through the backoff; Ctrl-C returns to the prompt). Review is the last stage,
  so a task is finished as soon as its review passes.
- Answers follow the language of your message. After a task the engine
  explains what actually broke and why, using the agent's actions, command
  exits, QA report, review defects and milestone state; it names the concrete
  cause or says which evidence is missing instead of restating the status.
- The home defaults to `FORGEL_HOME` (usually `~/.forgel`).
- Every operation has a parameterized `forgel` subcommand for scripts; add
  `--json` for one machine-readable object per call (see
  [Scripted Client](#scripted-client)).

## Daemon API and Remote Access

All client operations — messages, project and session operations, questions and
answers, interruption, status and the live work and event streams — go through
the documented HTTP REST daemon API contract in
[docs/daemon-api.md](docs/daemon-api.md). The daemon's own life cycle stays
direct: `forgel daemon` runs it in the foreground, `forgel daemon --ensure`
starts it in the background when none is running, `forgel daemon --status`
reports its state and `forgel daemon --stop` ends it.

**Same machine.** On the machine that runs the daemon, clients reach the API
automatically. The daemon listens on the loopback interface and issues a
per-user local credential readable only by the current operating-system user;
a local client picks it up on its own, so no token is configured for local use.
The trust boundary is the same as a local connection on your account: only the
current user on this machine reaches the daemon. A client operation invoked
while no daemon is running starts one first and completes through it; this
automatic start applies only to a client on the same machine.

**Remote access is off by default.** The daemon listens only on the loopback
interface and never terminates TLS itself. To let another machine in, open
access explicitly behind a TLS-terminating reverse proxy:

1. Enable network access explicitly: in the local console run
   `/config set daemon.network_access true` (the setting is
   `daemon.network_access` in `$FORGEL_HOME/config.toml`, off by default), then
   restart the daemon with `forgel daemon --stop` and `forgel daemon --ensure`.
   `forgel daemon --status` reports whether network access is enabled.
2. Place a TLS-terminating reverse proxy in front of the daemon on the daemon
   machine. The proxy accepts HTTPS from remote clients and forwards to the
   daemon's recorded loopback address and port (`daemon.endpoint` in the engine
   home), reporting the originating client's address and the HTTPS scheme in
   the standard forwarded headers (`Forwarded`, or `X-Forwarded-For` and
   `X-Forwarded-Proto: https`). The daemon refuses direct requests from another
   machine and remote requests without a confirmed protected channel.
3. Create an access token on the daemon machine:

   ```bash
   forgel token create laptop
   ```

   Copy the secret printed at creation: it is shown once and cannot be
   retrieved again. `forgel token list` shows each token's name, creation time
   and last use. Tokens are administered only on the machine that runs the
   daemon.
4. Configure the remote client with the remote address and the token, and run
   client operations as usual:

   ```bash
   export FORGEL_DAEMON_ADDRESS=https://daemon.example.com
   export FORGEL_DAEMON_TOKEN=<secret-shown-at-creation>
   forgel projects --json
   ```

   The address must be the `https://host[:port]` address of the daemon behind
   its reverse proxy. The client verifies the proxy's certificate and host name
   before sending the token. When the remote address or the token is missing,
   the client reports a clear error naming the missing one and starts no local
   daemon in its place.
5. Revoke a token that is no longer needed:

   ```bash
   forgel token revoke laptop
   ```

   Revocation takes effect at once and the revoked token no longer grants
   access. A client given a remote address never starts, stops or falls back
   to a local daemon.

## Scripted Client

Every engine operation is a parameterized `forgel` subcommand that needs no
interactive prompt; Forgel Code drives the same operations. With `--json` a
command writes exactly one JSON object to stdout and nothing else; without the
flag the human-readable text is the output, unchanged from before.

```text
forgel say --project <id> --text "..." [--session <key>] [--json]
forgel say "add a health endpoint" [--json]
forgel live [<id>] [--progress] [--session <key>]
forgel status <id> [--json]
forgel tasks <id> [--json]
forgel task retry|reject|cancel|add|review --project <id> [--task <id>] [--json]
forgel plan <id> --goal "..." [--release-class minor] [--dry-run] [--json]
forgel plan <id> --status [--json]
forgel projects [--json]
forgel session [<id>] [--session <key>] [--json]
forgel use <id> [--session <key>] [--json]
forgel history [--session <key>] [--limit N] [--json]
forgel daemon [--once|--loop] [--interval S] [--max-cycles N] [--ensure|--status|--stop] [--json]
forgel pause [--json]
forgel resume [--json]
```

The JSON envelope is flat and stable:

| field | meaning |
|---|---|
| `ok` | success flag |
| `kind` | `answer`, `action`, `plan`, `status`, `tasks`, `task`, `projects`, `session`, `use`, `history`, `control` or `daemon` |
| `text` | the reply text a human would see |
| `error` | empty on success, a description otherwise |
| payload | one operation-specific field: `actions` (with `request` for a plan), `task` (+ `task_id`), `tasks`, `plan`, `project`, `projects`, `history`, `paused` or `cycles` |

A failed call exits with a non-zero status and still writes one JSON object with
`"ok": false` and the reason in `error`; the same reason goes to stderr. The
payload never carries secrets.

`forgel say` is the single free-text entry point. It calls the same
`CommandRouter` the console and clients use and reports what the message
became — an `answer`, a `plan` (with the `plan` action the planner ran), or a
control `action` — together with the reply text. Every product request is a
plan: the planner decides whether it takes one task or several. The CLI layer
holds no second dispatch table.

`forgel live` keeps one session open and streams its work as ordered JSON
events. Naming a project opens the stream for that project alone; naming none
opens it for every project, which then streams the work of all of them. Every
event states the project it belongs to, and a project that does not exist is
reported as an error instead of another project's messages being served. The
assistant's answer arrives in pieces while the request runs, every action of
the agent as it begins and again when it finishes — with what it acted on
and whether it succeeded — and one final outcome per request: `completed`,
`failed` or `interrupted`, with `awaiting_confirmation` while a change of that
request still waits for a decision. A message is
taken exactly as it was sent, with no length limit. A running request can be
interrupted: its delivered part stays in the stream, marked as interrupted, and
its outcome is `interrupted`. A message sent while a request runs starts after
that request's outcome, and the session continues afterwards with its earlier
messages, answers, actions and decisions as context. A request whose work is
unreachable, refuses, takes too long or returns an answer that cannot be read
ends as `failed` with the cause and the next step; the session stays open and
takes the next message. The event contract is in
[docs/program/commands.md](docs/program/commands.md).

A request that would change the project's files writes nothing by itself. Each
change it intends becomes its own `proposal` event, naming the file with its
nature and the lines it adds and removes, and the request reports
`awaiting_confirmation`. The caller answers each change on the same stream with
`{"action": "accept", "proposal": "<id>"}` or
`{"action": "reject", "proposal": "<id>"}` and reads one `decision` event per
change that states its outcome and the file as it actually is. Confirmation
applies exactly what that proposal showed and nothing else; a rejection applies
nothing and is a normal outcome that leaves the session usable. Once every
change of a request is decided, its final outcome names what happened to each
file. A change that is still undecided is kept with the session, so a restarted
caller receives it again and can still decide it. A message sent while a change
is undecided is accepted and answered once the decisions are taken. `forgel say`
and the other scripted commands keep their previous behaviour.

The active project is a durable engine-side session, so the client keeps no
state between calls. The session key defaults to `local` (the console's chat id
0) and is switched with `--session`: `forgel session <id>` and `forgel use <id>`
set it, `forgel session` reads it back, `forgel projects` marks the selected one,
and `forgel history` returns the recent conversation of the session as JSON,
including the reported actions and the change decisions, in order.
`forgel active` reports the project the engine is working on and
`forgel project-for <folder>` reports the project that owns a folder; each names
one project, or says plainly that it names none, and neither changes any work or
any session's choice. `forgel session --release` releases the project chosen for
a session, which then reports plainly that it has none.
The full contract is in
[docs/program/commands.md](docs/program/commands.md).

## Try the M0 Skeleton

Requires Python 3.11+.

The engine needs no external service, no token and no server. Interactive
terminal work is Forgel Code; the engine's parameterized operations drive the
same work from a script or terminal:

```bash
PYTHONPATH=src python3 -m forgel init "My app" \
  --brief "A minimal SaaS with a landing page and a health check" \
  --home .forgel-demo
PYTHONPATH=src python3 -m forgel list --home .forgel-demo
```

The project lives in `.forgel-demo/`; the daemon runs it through the pipeline
to the staging gate.

For continuous work without a prompt, any forwarded command starts a daemon
when none is running. To start one directly, run it in another terminal:

```bash
PYTHONPATH=src python3 -m forgel daemon --home .forgel-demo
```

`forgel daemon --ensure` starts the same daemon in the background only when no
live one serves the home, so scripts and clients can ask for it safely; only
one daemon works a queue at a time. `forgel daemon --status` reports whether a
daemon is running and which installed engine copy it runs from, and
`forgel daemon --stop` ends the daemon the engine identifies as its own so one
daemon serves the project afterwards.

The pipeline parks at the staging approval gate; nothing reaches `done`
without a human decision:

```bash
PYTHONPATH=src python3 -m forgel list --home .forgel-demo
PYTHONPATH=src python3 -m forgel status <project-id> --home .forgel-demo
PYTHONPATH=src python3 -m forgel approve <project-id> --scope staging --home .forgel-demo
PYTHONPATH=src python3 -m forgel run <project-id> --home .forgel-demo
PYTHONPATH=src python3 -m forgel serve <project-id> --home .forgel-demo
```

Approvals are recorded in the ledger and in `docs/program/approvals.md` inside
the project's control repository, together with the release the human reviewed.
They are scoped to one generation, so a new generation asks again. Production
approval is only accepted for a completed release and requires
`--accept-compliance-responsibility`. For a multi-repository project the
release is a digest of every repository state; the per-repository SHAs are in
`docs/program/releases/g<generation>.json`.

**Autonomy vs gates.** The agent does not ask questions while it works. Before
a release it decides reversible details itself, records every assumption and
shows a finished result with evidence. It stops only for a material fork, an
irreversible or production action, or missing access. The staging and
production approvals are checkpoints on a finished result, not an
interrogation; production data, payments and secrets stay human-gated.

**Context and handoff.** The runtime owns the context window. A long task runs
in sessions: when the estimated prompt reaches the usable part of the window,
Forgel writes durable state to `docs/program/agent/<task>.state.md` and starts a
new session from it, telling the agent that the previous session ran out of
context and which earlier actions, commands and observations the state leaves
out. The handoff state never carries an observation that exceeds the context
budget: a long observation is carried only as a bounded reference to pages kept
in the run record, so an output larger than the context window never causes an
endless handoff. The model is told not to estimate tokens or ask to continue.
The report shows the session count, handoffs and estimated usage. The window defaults to
1M tokens; tokens are counted with `tiktoken` when installed (`pip install
'forgel[tokens]'`, included in the Docker image) and with a conservative
fallback otherwise. A task left `running` by a crash is requeued at the next
daemon start and continues from its state file, up to three resumes. See
`PLAN.md` §7.15 and [docs/agent-context.md](docs/agent-context.md).

**Task QA and milestones.** A task that the coding agent reports done is
followed by an independent QA pass over the project's `environment.yaml`
(`test`, then `e2e`) in the sandbox; a red gate fails the task with
`docs/program/agent/<task>.qa.md`. The `e2e` command is the program gate, not
another unit run: it tests the whole construction, and the planner refuses a
project that needs it (interacting repositories, a frontend/acceptance or
mobile repository, or sibling mounts) without one. The e2e suite
lives in the project's main repository, or in the control repository for a
project that started multi-repo; a red e2e returns to the coding agent with the
command, workdir and output. A database or cache covered by the unit-test
framework does not by itself require a program e2e; a browser, a mobile
simulator/emulator or an external tool without a standard harness is covered by
a real-interface command check in the task specification. A mobile simulator or
emulator is deferrable: when it is absent on the current machine, the e2e step
is `skipped` with instructions and the task is not blocked; heavy tools are
declared in `e2e_requires`. A red environment
`test` is a project failure, not
a code defect, and does not spend a coder rework. `forgel plan` (or `/plan`)
turns a
milestone goal into an ordered backlog of task intents; a separate
requirements writer expands each intent into a formal specification under
`docs/program/specs/<task>.md`, and a plan review checks the whole set against
the goal before queueing. `--dry-run` previews the specifications, and the
daemon runs the plan's tasks in the order the plan lists them. The plan is committed
as `docs/program/plans/<id>.md`. A free-text task that has no formal
specification gets one, plus the external-dependency report, before the coder
starts (`FORGEL_FREE_TEXT_SPEC=0` disables this). See `PLAN.md` §7.15.

**External dependencies.** While writing a specification, the requirements
writer lists every external service, tool, binary, API or format the task
touches. A separate dependency scout resolves each one before the task is
queued: `direct` when a local or test interface is available (with evidence
naming it), `stub` with documentation/source evidence and the stub code, or
`unavailable` when no reliable source exists — which stops planning instead
of guessing. The task record keeps the mode, the rendered specification
carries the stub, the coder follows it, and the reviewer checks the stub code
against the recorded evidence.

**Models and cost.** `deepseek-flash` is the default for every role; a more
expensive model is an explicit configuration choice. Autonomous work defaults
to DeepSeek's off-peak hours, when the rate is half the peak rate. During a
peak window the daemon holds model-using work and free text answers with the
window close time; a task that is already running holds before its next model
step and continues when the window closes, without being interrupted.
`/peak` shows the schedule, `/peak always` and `/peak off_peak` set the
policy, and `FORGEL_PEAK_HOURS` overrides the windows. See `PLAN.md` §7.16.

Run the tests:

```bash
make test
```

Run the core from the Docker image:

```bash
docker compose run --rm forgel init "My app" --brief "A minimal app."
```

## Local Console

`forgel chat` runs the local console over the same command router:

```bash
PYTHONPATH=src python3 -m forgel chat --home .forgel-demo
```

One daemon serves many projects. Each session selects a project with `/use`; a
message without a command goes to the agent of the selected project. The agent
receives only that project's files, configuration and conversation history.

```text
/help                     show this help
/start                    show this help
/new <name> | <brief>     create a template project and select it
/adopt <url> [| brief]    adopt a repository and select it
/repo [list | add <url> [id] [depends_on=<id,id>] | create <id> [org=<name>] [public] [depends_on=<id,id>] [| description] | publish [id] [org=<name>] [public] | link <id> depends_on=<id,id>]
                          manage project repositories
/control extract [path]   move project state to a separate control repository
/github [status | publish [repo] <title> | merge [repo] [pr]]
                          GitHub status, publish and merge
/release [--version X] [--notes ...] [--repo ID] [--draft] [--generate-notes]
                          tag and publish a release
/plan [--dry-run] <goal> | status  plan a milestone or show the current plan
/tasks                    list the project's tasks
/task cancel | retry | review <task-id>  act on a task
/projects                 list projects and the selected one
/list                     list projects and the selected one
/use <id>                 select the current project
/status [id]              show state, staging, approvals and recent stages
/run [id]                 ask the daemon to run the project now
/sync [id]                detect external changes
/reconcile [id] accept | fix | rollback | ignore [notes]  decide on external changes
/proposals [id]           list post-release proposals
/approve [id] [staging | production] [--accept-compliance-responsibility] [notes]
                          approve a release gate
/reject [id] [staging | production] [notes]  reject a release gate and stay at it
/config [set <key> <value>]  show effective settings or change one
/e2e on | off | status    show or set real end-to-end verification
/peak [always | off_peak | status]  show or set the model schedule
/secret [set <key> <value> | delete <key>]  list, store or delete local secrets
/pause                    pause the daemon
/resume                   resume the daemon
/cost [project]           show spend by stage and generation
/quit                     exit the console
/exit                     exit the console
```

Production approval asks for an explicit compliance acknowledgement
(`--accept-compliance-responsibility`). The engine answers with the release SHA
and records the decision in the ledger and `docs/program/approvals.md`.

### Configuration

The engine owns one settings catalog: every runtime setting it reads is
described there with the value it accepts and the rule it must satisfy, its
default (or that it has none), its scope — engine-wide, per project or a
secret — a description, whether it is a secret, whether a change takes effect
immediately or needs a restart, and the environment names that override it.

Only settings in the catalog can be stored or changed. A name outside it —
including a name shaped like an environment variable — is refused with a
clear message, and an invalid value names the setting and the rule it broke;
in both cases nothing is stored and the effective value stays as it was.

The effective value of a setting is the environment value over the stored
value over the default. Every answer reports where the effective value comes
from, and when an environment value overrides a stored one the answer names
the override and the stored value beneath it. A restart-requiring setting
says so when it is changed, and the running engine keeps its current value
until it restarts; an immediately applied setting is used by the engine's
subsequent work without a restart. Removing a stored value returns the
setting to its environment value or to its default.

Engine-wide settings live in `$FORGEL_HOME/config.toml`, project settings in
the project's `forgel.toml` and secrets in the engine secret store, and
configuration already present there or in the environment keeps its meaning
and its effect. Secrets are stored only in the secret store, are shown as a
masked placeholder with whether they are set and from where, are confirmed
without repeating the value, and are never part of an error message, a
conversation, an input history, a record or a report. A secret value must be
a single non-empty line.

Bootstrap and connection settings — where the engine and its data live and
which daemon a client talks to — are not configuration; they stay with the
command line and the installer.

`/config` shows every value with its source. Turn the real end-to-end
verification (`e2e.enabled`, on by default) off only by an explicit owner
command or an explicit owner decision in chat; while it is off, the e2e step
is skipped and the process works without it.

```text
/config set qa.runtime docker
/config set budget.per_feature_usd 20
/config set models.default deepseek-flash
/config set models.base_url https://api.deepseek.com/v1
```

### Model and agent

The project agent talks to an OpenAI-compatible endpoint. In production the
key and URL come from the environment or the local secret store:

```bash
export FORGEL_MODEL_API_KEY=...
export FORGEL_MODEL_BASE_URL=https://api.deepseek.com/v1   # optional
export FORGEL_MODEL_NAME=deepseek-flash                     # optional
```

The current agent takes a task end to end:

1. A request in plain language becomes a task with explicit requirements and
   acceptance criteria; for a milestone, `forgel plan` (or `/plan`) decomposes
   the goal into task intents, a separate requirements writer writes a formal
   spec for each, and a plan review checks the plan against the goal before the
   daemon starts the tasks in the order the plan lists them.
2. The agent works on the task in the sandbox: it reads the repository, edits
   the code, commits with a bot message and writes its report to
   `docs/program/agent/<task>.md`.
3. An independent QA pass then runs the commands declared in the project's
   `environment.yaml` (`test`, then `e2e`) in the sandbox, and an independent
   review checks the committed diff against the requirements.
4. A passing review completes the task and moves it to `done`. Review is the
   last stage; there is no separate acceptance step.

Long tasks run as bounded sessions that hand off state through
`docs/program/agent/<task>.state.md`. See `PLAN.md` §7.15.

For local runs without a model key, `FORGEL_MODEL_MODE=script` reads responses
from `$FORGEL_HOME/model-script.json` (`{"responses": ["..."]}`). This is how a
subagent given the same prompt can stand in for a model call.

### Secrets

`/secret set` stores the value in `$FORGEL_HOME/secrets.toml` with mode
`0600`; the value is never echoed or written to artifacts. Environment
variables take precedence. For production, prefer setting secrets over SSH:

```bash
forgel secret set model.api_key   # reads the value without echo
forgel secret list
```

### Adopt an Existing Repository

`/new` generates a project from a template. To bring an existing repository
under Forgel without regenerating it:

```text
/adopt <url> [| brief]
/adopt https://github.com/owner/backend
/adopt git@github.com:owner/backend.git
/adopt owner/backend
/adopt /srv/repos/backend | Internal billing service
```

A bare `owner/repo` is treated as a GitHub shorthand; for a local path use an
absolute path or prefix it with `./`.

A **local path** is adopted in place: the folder stays the repository, Forgel
does not clone or copy it, and the process artifacts (`forgel.toml`,
`program.yaml`, `FORGEL.md`, `AGENTS.md`, `docs/program/`) are written into the
repository root and committed to it. `.forgel/` is added to the folder's
`.gitignore` and holds only local state (`project.json`, chat history, agent
home, staging state, caches). The existing `origin` is used; if there is none, Forgel creates a
repository under `FORGEL_GITHUB_ORG` and pushes, or leaves the folder local and
reports why no remote repository was created. The folder is never added as a
git remote. This is the normal
way to hand over a repository you already work in: other tools keep using the
same folder.

When a single-folder project grows into a program, move its state into a
separate repository with `/control extract [path]` (or ask in plain language):
the process artifacts leave the product repository and get their own git
history and, when one can be created, a remote; otherwise the control folder
stays a local repository and the move still completes. Projects created as
multi-repository from the start
(`/new`) keep their state in the separate `program/` control repository.

**The first folder is the entry point, not a one-repository limit.** A linked
project is a normal multi-repository project: add another local folder with
`/repo add /srv/frontend web depends_on=main`, or create a new repository in a
sibling folder with `/repo create billing path=/srv/billing`. Each entry keeps
its own absolute path in `project.json`, its own git history, its own baseline
and its own environment contract. Tasks, plans and the daemon address a
repository by id exactly as in a container project.

A **remote URL** (`https://…`, `git@…`, `owner/repo`) is cloned into a project
container as before. Either way the repository receives a `forgel-baseline`
tag, the control repository gets `forgel.toml`, `program.yaml`, `FORGEL.md`,
`AGENTS.md` and `docs/program/adoption.md`, and the current branch becomes
`git.base_branch`, so a `master` repository publishes to `master` without
extra configuration. The project is brownfield: the template pipeline never
runs and Forgel never regenerates the code.

Add related repositories or change their edges:

```text
/repo add <url> [id] [depends_on=<id>]
/repo create <id> [org=<name>] [public] [depends_on=<id,id>] [| description]
/repo publish [id] [org=<name>] [public]
/repo link <id> depends_on=<id,id>
/repo list
```

```text
/repo add https://github.com/owner/frontend web depends_on=main
/repo create billing org=acme depends_on=main | Billing service
/repo publish                 # create GitHub remotes for the local repositories
/repo add https://github.com/owner/infra infra
/repo link web depends_on=main
```

`repo create` creates the GitHub repository, initializes the local repository
with `README.md`, `FORGEL.md` and `AGENTS.md`, registers it in `program.yaml`,
pushes it and records a ledger event. `repo publish` creates remotes for
existing local repositories. Both are private by default and never delete a
repository or force-push. The organization comes from `[git] org`,
`--org`/`org=`, or `FORGEL_GITHUB_ORG`; otherwise Forgel uses the single
GitHub owner already present in the project, and a PAT falls back to the
account's login.

Link repositories only when their code depends on each other: a frontend
consumes a backend contract, an E2E suite exercises both, an infrastructure
repository deploys a specific backend. Independent repositories can be added
to one project; nothing breaks, but Forgel maintains them separately and the
grouping adds no coupling.

**GitHub authentication.** The modes are interchangeable, and a failed
source falls back to the next available one:

1. **GitHub App** (preferred on a server): short-lived installation tokens.
   Create an App with Contents read/write, Pull requests read/write, Checks
   read and Metadata read, plus Administration write when Forgel should
   create repositories, then install it. Set `FORGEL_GITHUB_APP_ID`,
   `FORGEL_GITHUB_INSTALLATION_ID` (optional when there is one installation)
   and the private key as a mounted `0600` file
   (`FORGEL_GITHUB_APP_PRIVATE_KEY_PATH`) or an inline PEM. App auth needs
   `pip install 'forgel[github]'`; the Docker image includes it.
2. **PAT or an active session**: a fine-grained token with Contents
   read/write (plus Administration write for repository creation) or a
   classic `repo` token, via `FORGEL_GITHUB_TOKEN`, `GITHUB_TOKEN`,
   `GH_TOKEN`, `/secret set github.token` or
   `forgel secret set github.token`. When no token is set, an active
   `gh auth login` session is used (`gh auth token`).
3. **Git transport without a token**: an SSH key/agent or the host's cached
   HTTPS credential helper handles clone, fetch and push. `deploy_key`
   selects this transport; it cannot open pull requests.

The GitHub API (pull requests, checks, merging, repository creation) needs an
API token from modes 1–2. Without one, `github publish` still pushes the
branch and reports `pushed` with no pull request; `github merge` fails with an
explanation that the GitHub access credential is missing and names it. A
failed App call (for example a DNS failure)
falls back to a PAT or session, and an unreachable API after a push falls
back to the push-only result. URL parsing and the API live in the provider;
git transport lives in the core.

Public HTTPS clones need no credentials, and credential-bearing URLs are
rejected. Hosting sits behind a provider contract, so GitLab, Gitea or a
private server can be added without touching the core.

### Publish and Merge

Forgel publishes through a feature branch and a pull request. It never pushes
to the base branch and never force-pushes. `[git]` in `forgel.toml` controls
the policy:

```toml
[git]
provider = "github"
auth = "auto"            # auto | github_app | pat | deploy_key
base_branch = "main"
branch_prefix = "forgel/"
draft_pr = true
require_ci = true
merge = "auto"           # auto | human
auto_revert_on_failure = true
```

```bash
forgel github status <project>
forgel github publish <project> --title "Add dark mode" [--repo api] [--commit "message"]
forgel github merge <project> [--pr 12]
```

```text
/github
/github publish [repo] <title>
/github merge [repo] [pr]
```

`publish` fetches, rebases onto `origin/<base>` (a conflict stops the run),
commits when a message is given, pushes the feature branch, opens a draft PR
and records it in `docs/program/git/report.md` and the ledger. With
`merge=auto` it waits for checks and merges only when they are green; with
`require_ci=true` and no CI checks it stops at `no_ci`. `merge=human` leaves
the pull request open. Post-merge smoke and auto-revert are not implemented
yet; the config field is reserved.

## Releases

Every product request that becomes a release is recorded. The agent records the request and
hands it to the planner, which splits it into tasks — one task for an atomic
change, several for a milestone — and when every task is done the runtime
audits the whole change set and publishes one version in each repository the
request touched. A published tag is never moved: a change
after a release is a new version. A request that depends on several
repositories releases them together; versions still differ per repository.
Before publication the runtime writes the release plan and the audit under
`docs/program/releases/<release_id>/`, the repository gets `CHANGELOG.md` and
`releases/<version>/{plan,release}.md`, then an annotated `v<version>` tag and
the provider release are pushed. Publication retries a failed push and a
missing provider release on later daemon cycles.

The version comes from the repository itself. Release tags and `CHANGELOG.md`
set the base; without release history the first version is `0.1.0`. A patch
release increments the patch number, a minor release (new functionality or
changed behaviour) the minor number. A major release is only meaningful from
`1.0.0` onward: before that a breaking change is still a minor release, and
`1.0.0` is the first product release. A failed audit queues fix tasks in the
same release for its critical and major findings. A failure with nothing
blocking publishes the release; its findings stay in the audit report.

Version manifests are written by the repository's runtime preset, not by the
release train. A repository selects one explicitly with `preset:` in
`program.yaml`, or the runtime detects it from `pyproject.toml`/`setup.cfg`/
`requirements.txt`/`manage.py` (Python), `package.json` (Node) or `Gemfile`
(Rails). The Python preset updates static `pyproject.toml`/`setup.cfg`
metadata and `__version__` constants; the Node preset updates the root and
`apps/*/package.json`; the Rails preset updates `API_VERSION` in
`config/initializers/version.rb`. Presets are data under `presets` in the
registry; a project can add its own manifest layout there and select it by id.

The explicit command remains for a manual release outside the request flow.
It tags every code repository at a committed SHA and, when an API token is
available (GitHub App, PAT or `gh` session), creates the provider release
object — a GitHub release with notes. When no GitHub access credential is
configured, publishing a GitHub-hosted release — from this command or from
the release train — fails with an explanation that the credential is missing
and names it, and no tag is created for that repository. A repository without
a GitHub remote still creates and pushes its tag.

```bash
forgel release <project> --version 1.2.0 [--notes "..."] [--repo api] [--draft] [--generate-notes]
```

```text
/release [--version X] [--notes ...] [--repo ID] [--draft] [--generate-notes]
```

The tag is `v<version>` for a plain SemVer (or the version as given); without
`--version` it is `g<generation>`. Repositories must have no uncommitted
changes; a tag that already exists at a different SHA is refused, while the
same SHA is pushed idempotently. The manifest
`docs/program/releases/<tag>.json` records every repository SHA, the release
digest, release URLs and the staging/production approvals.
`--generate-notes` asks GitHub to build the notes from commits; the default
body lists the released repositories. GitHub Releases use the Contents
read/write permission already required for pushing — the App needs no extra
scope, a fine-grained PAT needs Contents read/write and a classic PAT needs
`repo`. The installation must include the repository; without the permission
the API returns a 403 and the release falls back to a tagged result. This is
the release step after the human-approved staging candidate.

## Coding Agent

Queue a task for a project:

```bash
forgel task add <project> \
  --title "Minimal blog platform" \
  --require "Build a blog in Python with the standard library" \
  --require "Tests run with python -m unittest discover -s tests" \
  --accept "The external validator exits 0" \
  --test-command "python -m unittest discover -s tests"
forgel task list <project>
```

A plain chat message is not just conversation: the project agent classifies it,
and every product request goes to the planner, which turns it into one or more
pending tasks with explicit requirements, acceptance criteria, a target
repository, optional constraints, a test command and recorded assumptions. The
planner picks the repository for each task. The bot reports the plan and its
tasks, and `/tasks` lists them. Cancel any task with `/task cancel <id>`.

`forgel plan <project> --goal "..."` (or `/plan <goal>` in the chat) asks the
same planner for an ordered backlog of task intents; a separate requirements
writer expands each intent into a formal specification, and a plan review
checks the whole plan against the request before queueing. `--dry-run` previews
the specifications. The plan is committed as
`docs/program/plans/<id>.md`, and the daemon runs the tasks in the order the
plan lists them.

The daemon picks up pending tasks and runs the coding agent inside the
project's repository. The model returns one JSON action per turn (list, read,
write, delete, run, done, fail). The runtime keeps paths inside the repository,
uses a small command allowlist, strips secret environment variables, caps the
step count, runs the final test command, commits with a bot message, writes
`docs/program/agent/<task>.md` and records a ledger event. It refuses to commit
secret-looking files. After a done task the independent QA pass runs the
environment contract again (sandbox or local); a red gate fails the task and
writes `docs/program/agent/<task>.qa.md`. Then an independent reviewer with a
clean context judges the committed diff against the explicit requirements and
writes `docs/program/agent/<task>.review.md`; a failed verdict fails the task.
A green review completes the task. A review-only criterion is judged by the
reviewer; only an errored review needs a human.

Every failure goes to the controlling agent: it sees the failing command, its
exit code and its output, and decides whether to retry, send the work back
with feedback, fix a broken check or limit, or stop and ask a human. There is
no fixed count of reworks or reviews; the controller decides each step from
the evidence. A stopped task never blocks the rest of its milestone. When a
review rejection repeats, an external arbiter decides whether the change or
the acceptance criteria are wrong; `criteria` fails the task with a proposed
revision. `forgel task retry` requeues a failed task; `forgel plan --status`
shows the milestone state.

Tasks carry executable acceptance checks, run by QA and stored outside the
agent's write scope. A criterion that cannot be automated is marked
`verification: review` and judged by the independent reviewer. Tests are
normally only added; a deletion needs a recorded reason (`removed`, `replaced`
with the replacement, or `wrong`), and an unjustified deletion fails the
review.

From the chat: send a plain message to the selected project to queue a change;
`/plan` decomposes a milestone; `/tasks` shows the queue; `/task cancel <id>`
cancels a task in any status —
it leaves the task list, its requirements document is marked cancelled at the
top and is never accepted for work again, and commits it already made stay in
the tree for the release audit to judge.

Free local runs can use a scripted model or a subagent bridge instead of a
provider key; a production run uses `FORGEL_MODEL_API_KEY`. The manual blog e2e
and its acceptance criteria are in [tests/e2e/README.md](tests/e2e/README.md);
it is run on explicit instruction and not part of `make test`.

## Project Layout

A local adoption links the folder in place:

```
my-repo/                 the source folder — the single source of truth
  forgel.toml            process config (committed)
  program.yaml           repository graph (committed)
  FORGEL.md · AGENTS.md  process canon (committed)
  docs/program/...       features, tasks, plans, QA/review evidence (committed)
  .forgel/               gitignored local state only
    project.json         layout, mode, repository ids and paths
    conversation.jsonl · agent-home/ · staging.json
  README.md · src/ · ...  the product, untouched and shared with your tools
```

The process artifacts are part of the repository history; `.forgel` is local
state and is never committed. `program.yaml` points at the repository with a
relative path (`.` for the folder itself). No copy of the code exists.

Remote adoption and template projects use a container:

```
project/
  project.json          machine state: layout, mode, repository ids
  program/              control repository
  repos/
    api/   web/   infra/   e2e/    one real git repository each
```

Every repository has its own history and a `forgel-baseline` tag. External
changes, rollback and the complexity patch are computed per repository and
aggregated into one project report. Existing M0 projects keep the flat layout
and remain readable.

## Configuration

- `forgel.toml` — project config: QA runtime, jurisdiction pack, model policy, context window, peak policy, budget.
- `environment.yaml` — the project environment contract: image or build, the `setup`, `test`, `e2e` commands Forgel runs, and optional `env`. It sits in the control repository, or in the repository itself for a single-repository project. The core carries no per-language commands. See `PLAN.md` §7.13.
- `FORGEL.md` → `AGENTS.md` → `CLAUDE.md` — instruction files, read in that order.
- `forgel config <project-id>` — show the effective project config.
- `forgel e2e <project-id> on|off` — enable or disable the real end-to-end verification; it is on by default.
- `forgel context <project-id> [--raw]` — show the resolved context files and their priority.
- `forgel doctor` — check the local installation: home, registry, jurisdictions, templates, SQLite, ledger, control state, context window, tokenizer, task pipeline, model schedule, sandbox, model, GitHub auth and tools.

## Edit Outside Forgel

Forgel never regenerates or overwrites external work. After editing a generated
project by hand or in another harness:

```bash
forgel sync <project-id>
forgel run <project-id>
```

`sync` records the diff in `docs/program/external-changes.md` and
`docs/program/reconciliation.md`, then asks for a decision:

```bash
forgel reconcile <project-id> --decision accept|fix|rollback|ignore [--notes "..."]
```

- `accept` — document the change in the feature spec.
- `fix` — keep it as a defect; the pipeline blocks at review until it is fixed.
- `rollback` — restore the changed files from the generated baseline.
- `ignore` — record the change and continue without documenting it.

Only then does `forgel run` continue, in a new ledger generation, from `review`.

For a brownfield project, reconcile does not start the template pipeline:
`accept` and `ignore` commit the accepted changes to the repository baseline,
`rollback` restores the files, and `fix` records the defect. The same decisions
are available from the chat with `/sync` and `/reconcile`.

## What it will do

- Chat and client interface → requirements → a validated recipe (stack + cloud + integrations).
- Multi-repo project: backend, frontend, infrastructure, E2E.
- Spec-driven development with clean-context roles: spec writer, developer, reviewer, QA.
- Independent end-to-end QA and review evidence — not "the agent said it works".
- Jurisdiction packs: legal constraints become default requirements and evidence — not a document attached at the end. A draft pack is usable; production carries an explicit compliance acknowledgement.
- Staging deploy; production behind human gates.
- Plugins for stacks, clouds, QA drivers, models, domain and jurisdiction packs.

## Principles

- **Own it** — your server, your model key, your code.
- **Prove it** — spec → implementation → independent QA → review, then an audited release; jurisdiction evidence and an auditable trail.
- **Extend it** — plugins and a recipe registry instead of a monolith.

## Not

- Not a code generator: the output is repositories and a running staging environment.
- Not no-code: the code is yours and exportable.
- Not an agency: humans only where the law or a platform requires them.

## Compliance Disclaimer

Forgel is a software development tool, not a law firm. Jurisdiction packs are draft
guidance, may be incomplete or out of date, and are not legal advice. Forgel does not
warrant that a generated product complies with the laws of any jurisdiction. The user
is responsible for regulatory compliance; approving a production deploy confirms that
responsibility. See [PLAN.md](PLAN.md) and [jurisdiction/README.md](jurisdiction/README.md).

## Brand

The mark, palette, ASCII wordmark and the GitHub field texts live in
[brand/README.md](brand/README.md).

## License

Core, plugin SDK, official plugins and templates: Apache-2.0. Generated project code belongs to the user. See [LICENSE](LICENSE).

## Agent Instructions

- [AGENTS.md](AGENTS.md) — cross-harness canon; **Prompt Rules** are binding.
- [FORGEL.md](FORGEL.md) — native Forgel instructions, read first.
- [docs/prompts.md](docs/prompts.md) — prompt discipline: role, state, task,
  constraints and context provenance only; never a concrete scenario.
- The main chat agent receives the runtime process model from
  `src/forgel/runtime_model.py` on every prompt: pipeline, stage owners, gates,
  release policy and current releases. A main-chat prompt without it is
  incomplete.
- [docs/scenarios.md](docs/scenarios.md) — the permanent scenario sandbox:
  real workflows, isolated home and repos, no provider, no push, no release on
  a real remote (`forgel scenario`).
- [docs/daemon-api.md](docs/daemon-api.md) — the standalone HTTP REST daemon
  API contract: operations, results, structured errors, live streaming, the
  access model and remote access.
- [docs/engine-behaviour.md](docs/engine-behaviour.md) — the agreed
  specification of the user-observable behaviour the current release delivers:
  the task run lifecycle, unattended engine behaviour, model communication and
  release advance, each with the acceptance by which its delivery is judged.
- [docs/agent-context.md](docs/agent-context.md) — what the agent that works a
  task is shown and may write: the bounds on its instructions, its conversation
  history and a file it reads, complete or page-by-page delivery of every
  inspection observation (repository listing, search results, file content) and
  command output to every inspecting role with its first and tail page, a
  manifest and the end obtainable, paginated recall by character range, the handoff
  state bounded by the context budget, the size a write may reach, and what the
  agent is told at each boundary.

## Contributing

Public roadmap, RFC process, DCO instead of CLA. See [PLAN.md](PLAN.md) §14.
