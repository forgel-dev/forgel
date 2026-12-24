# Daemon API contract

This document is the standalone contract of the Forgel daemon API. A client
author implements a client from this document alone: it names the endpoint, the
frames, the compatibility version, every base client operation with its
parameters and result fields, every structured error outcome and the live
work-event stream. Nothing here depends on reading engine code.

The daemon's own life cycle — starting it, stopping it and asking its status —
is not part of this contract. Those three operations stay direct engine
operations (see [Daemon life cycle](#daemon-life-cycle)).

## Endpoint

The daemon listens on one local stream socket endpoint. Two endpoints are
defined for an engine home — the folder holding the engine's state. Both are
derived from the engine home path, which is the absolute path of that folder
with symbolic links resolved, encoded as UTF-8.

- **Standard endpoint**: the socket named `daemon.sock` directly inside the
  engine home.
- **Alternate endpoint**: the socket named `forgel-<digest>.sock` inside the
  operating environment's temporary directory — the directory it designates for
  temporary files — where `<digest>` is the first 24 lowercase hexadecimal
  characters of the SHA-256 digest of the engine home path.

An endpoint is **private to the current user** when the socket at it is owned
by the current user and either the socket itself carries no permission for any
other user, or the folder holding it is owned by the current user and carries
no permission for any other user. The daemon makes the endpoint it binds
private to the current user. When it cannot make the endpoint it bound
private, it does not expose that endpoint and does not listen on it.

The rule is complete and deterministic:

1. The daemon listens on the standard endpoint when it can bind that endpoint
   and make it private to the current user, and on the alternate endpoint
   otherwise. When it can make neither endpoint private, no daemon listens for
   the engine home.
2. A client inspects the standard endpoint first:
   - When a socket exists at the standard endpoint and it is private to the
     current user, the standard endpoint is the endpoint. The client connects
     to it. When no daemon accepts the connection there, the client starts a
     daemon and connects to the standard endpoint; the alternate endpoint is
     never used merely because the standard endpoint did not answer.
   - When a socket exists at the standard endpoint and it is not private to
     the current user, the client never connects to it: that listener receives
     no connection, no request and no request context, and the client reports a
     clear daemon-unavailable failure naming the refusal.
   - When no socket exists at the standard endpoint, the client inspects the
     alternate endpoint in the same way: a socket there that is private to the
     current user is the endpoint, a socket there that is not private to the
     current user is never connected to: it receives no connection, no request
     and no request context, and the client reports a clear daemon-unavailable
     failure naming the refusal; no socket there means no daemon is listening.
3. When no endpoint accepts a connection, the client starts a daemon and then
   connects to the endpoint that daemon listens on by applying the inspection
   above: the standard endpoint first, and the alternate endpoint only when no
   socket exists at the standard endpoint.

A client sends a request and its request context (including its environment)
only after it has established a connection to an endpoint that is private to
the current user; it never sends them to any other endpoint. No other endpoint
is used. A client operation invoked while no daemon is running starts a daemon
first and completes through it. When a daemon is already running, that daemon
serves the operation and no second daemon is started.

When a socket private to the current user exists at the selected endpoint but
the listener there does not answer as the daemon does, the client fails with a
clear message within a bounded time instead of waiting indefinitely, and it
starts no daemon in place of that listener. A client never waits indefinitely
when the listening location does not answer as the daemon. An operation that a
daemon serves is not cut short by that bounded wait: it may take as long as its
work takes and still delivers its streamed output, questions, interruption and
result unchanged.

## Transport

Both directions exchange newline-delimited JSON frames over the endpoint: one
UTF-8 JSON object per line. A frame is independent of the frames around it.

## Compatibility version

Every request and every reply frame names the contract version in the integer
field `api_version`. This daemon supports version `1`.

- A request whose `api_version` is one this daemon supports is served.
- A request whose `api_version` is missing or is not one this daemon supports is
  rejected with the structured error `version_mismatch`. The error names the
  version the request carried (`client_version`, `null` when it named none) and
  the versions the daemon supports (`supported_versions`), and its message
  states that the daemon and client API versions do not match.
- A client that receives a reply which does not name a version it supports
  reports the same version mismatch to its caller and does not guess at the
  reply's meaning.

The live work-event stream described below is part of version `1`.

A version is introduced or withdrawn by changing this document and the daemon
together. After a version is published, a compatible extension uses a new
version rather than adding fields to it.

## Request frame

One client operation is one request frame:

| Field | Type | Required | Meaning |
|---|---|---|---|
| `api_version` | integer | yes | The contract version the client speaks. |
| `type` | string | yes | Always `"request"`. |
| `operation` | string | yes | One of the operations in [Operations](#operations). |
| `params` | object | no | The operation's parameters; absent means an empty object. |
| `context` | object | no | How the operation runs on the client's behalf; absent means the defaults below. |
| `request_id` | string | no | A client-chosen identifier for this request; non-empty when present. |

A `request_id` names the request while it is in flight so an `interrupt`
operation can stop it, and the daemon echoes it in the request's result frame.
An identifier already in flight is refused with `invalid_params` before any work
starts. A request that names no identifier cannot be interrupted by name.

### Request context

| Field | Type | Default | Meaning |
|---|---|---|---|
| `cwd` | string | the daemon's engine home | The folder the operation runs in. |
| `env` | object | the daemon's environment | Name-to-string environment variables for the operation. |
| `surface` | string | `"json"` | `"json"` keeps the output stream for progress events and returns the outcome in the result; `"text"` writes the human-readable rendering of the outcome to the output stream while it is produced. The structured result is returned in both cases. |
| `stdin` | object | absent | Whether the operation receives the client's answer input: `present` (boolean, default `false`), `isatty` (boolean, default `false`) and `answerable` (boolean, default `true`). |

A parameter outside the operation's parameter list, a wrongly typed parameter
or an unknown context field is rejected with the structured error
`invalid_params`.

## Reply frames

While the operation runs the daemon may send output frames and at most one
input request frame; the operation ends with exactly one terminal result frame.

| `type` | Meaning |
|---|---|
| `output` | A piece of the operation's output or a progress event. Fields: `stream` (`"stdout"` or `"stderr"`) and `data` (string). The client relays or renders it in the order received. |
| `need_stdin` | The operation reads the client's answer input. The client answers with input frames or states that it has no input. |
| `subscribed` | Acknowledges an accepted `subscribe` request: it carries the `operation` and the selected `project` (empty when every project is streamed). |
| `event` | One event of the live work-event stream; see [Live work-event stream](#live-work-event-stream). |
| `result` | The terminal frame of the operation: its successful result or its structured failure. |

Every reply frame carries `api_version` of the daemon that produced it.

### Input frames

In reply to `need_stdin` the client sends:

| `type` | Fields | Meaning |
|---|---|---|
| `stdin` | `data` (string) | A piece of answer input. |
| `stdin_eof` | — | No more answer input follows. |

### Result frame

| Field | Type | Meaning |
|---|---|---|
| `api_version` | integer | The daemon's contract version. |
| `type` | string | Always `"result"`. |
| `operation` | string | The operation this result belongs to. |
| `request_id` | string | The identifier the request named; present only when the request carried one. |
| `ok` | boolean | `true` for a successful outcome, `false` for a failure. |
| `exit_code` | integer | The status the operation ended with: `0` on success, non-zero on failure. |
| `result` | object | The structured result. Present when the operation produced one: every successful base client operation produces one, and an operation failure may carry one. |
| `error` | object | Present when `ok` is `false`; see [Errors](#errors). |

## Result envelope

The structured result of a base client operation is one object with these
common fields and the operation-specific fields listed under
[Operations](#operations):

| Field | Type | Meaning |
|---|---|---|
| `ok` | boolean | Whether the operation itself succeeded. |
| `kind` | string | The kind of outcome the operation produced. |
| `text` | string | The human-readable rendering of the outcome; an interrupted request carries the answer text already delivered, and a failed operation may carry a human-readable failure message. |
| `error` | string | The failure reason; empty on success. |

A client distinguishes success from failure from `ok` alone; it never has to
parse `text` or any other free-form text. The text carried alongside a failed
operation is for people; the failure reason is `error`.

## Errors

A failed outcome is structured: the result frame's `ok` is `false` and its
`error` object carries a stable `code` and a human-readable `message`. A code may
carry further fields as listed.

| `code` | Meaning |
|---|---|
| `version_mismatch` | The request's contract version is missing or not supported. Carries `client_version` and `supported_versions`. |
| `malformed_request` | The frame is not one JSON object, is not of type `"request"`, names no operation, or carries a non-object `params`. |
| `unsupported_operation` | The named operation is not part of this contract. Carries `supported_operations`. |
| `invalid_params` | A parameter or context field is unknown or wrongly typed. |
| `operation_failed` | The operation ran and did not succeed. The message states the failure; when the operation produced its own failure result, that object is the frame's `result`. |
| `interrupted` | The request ended because a client interrupted it. Its `result` carries the interrupted outcome and the answer text already delivered. |
| `internal_error` | The operation could not complete because of an internal failure. |

A rejected request does not disturb the daemon: the daemon stays running and
answers the next request with its normal result.

An operation that fails is reported with `ok` `false` and one of the codes above
— never as a silent or partial success, and never as ambiguous output. A
malformed request, an unknown operation or an incompatible version is rejected
with the same structured outcome.

## Operations

The operations below are the base client operations. Each has its own parameters
and its result fields; every parameter is optional unless marked required, and
a parameter left out takes its stated default.

### `say`

Send one free-text message and receive the reply, the progress updates the
existing client shows and the outcome the message produced.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `text` | string | `""` | The message text. |
| `project` | string | the session's project | The project the message belongs to. |
| `session` | string | `local` | The client session the message belongs to. |
| `actor` | string | `local` | The actor the message is recorded under. |

Result: `kind` is the outcome's kind — `answer`, `action`, `plan` or
`file_changes`; `text` is the reply. Alongside the common envelope the result
carries, as they apply, `actions` (the actions the message became), `request`
(the request the message made), `changes` and `repo` (the proposed file
changes and the repository they apply to), `queued` (`true` when the message
was queued for later handling), `task` and `task_id` (the task the message
touched), and — after proposed changes were settled — `proposal` (one entry per
proposal with its `proposal` identifier and `decision`: `accept`, `reject` or
`undecided`) and `files` (the number of files the proposal covered).

While the message is handled, the output stream carries the existing progress
updates in the order they happen. When the client's answer input is answerable,
a proposed change is reported on the output stream before any file is written
and its decision is read from the client's input frames; a request whose input
carries no decision changes no file.

A `say` request that names a `request_id` can be interrupted while it is in
flight. While its answer is written, the answer's own text is reported on the
output stream as progress events, each a JSON object with `kind` `text`, `text`
(one piece of the answer) and `live` (`true` when the piece is the answer's own
text as it was written, `false` when the answer arrived whole). An interrupted
`say` request ends with the terminal frame's `ok` `false` and error code
`interrupted`; its `result` carries `ok` `false`, `kind` `interrupted`,
`interrupted` `true`, `text` the part of the answer already delivered (empty
when none was delivered) and `error` stating that the request was interrupted.
It delivers no further text or step. The delivered part is recorded in the
conversation as an interrupted answer, and the session keeps its dialogue as
the context of the next message.

### `projects`

List the projects known to the engine and which one the session selects.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `session` | string | `local` | The session whose selection is reported. |

Result: `session` and `projects`, a list of objects with `id`, `name`,
`generation`, `state` and `selected` (boolean).

### `session`

Read the session's selected project, or set it, or release it.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `session` | string | `local` | The session to read or change. |
| `project` | string | — | Selects this project for the session. |
| `release` | boolean | `false` | Releases the session's selected project. |

Result: `session`, `project` (an object with `id` and `name`, or `null` when the
session selects none) and `questions` (the pending questions of the selected
project, empty when it selects none).

### `use`

Select the active project for a session.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | required | The project to select. |
| `session` | string | `local` | The session that selects it. |

Result: `session` and `project` (an object with `id` and `name`).

### `history`

Read the recent conversation of a session.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `session` | string | `local` | The session whose conversation is read. |
| `limit` | integer | `20` | The maximum number of turns returned. |

Result: `session`, `project` (an object with `id` and `name`, or `null`) and
`history`, a list of turns in the order they happened. A turn carries `role`
(`user`, `assistant`, `tool`, `question` or `answer`), `text` and `at`; a tool
turn may carry `tool`, `path`, `repo` and `state`; an interrupted answer carries
`interrupted`; a question turn carries `agent`, `question`, `options` and
`multi_select`; an answer turn carries `agent`, `question`, `choices`,
`own_text` and `declined`.

### `tasks`

Read the task queue of a project.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | the session's project | The project whose tasks are listed. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |

Result: `project` (an object with `id` and `name`) and `tasks`, a list of task
objects, each with `id`, `title`, `status`, `repo_id`, `plan_id`, `release_id`,
`summary`, `requirements`, `acceptance`, `constraints`, `spec` and
`created_at`.

### `active`

Read the project holding the engine's active work.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `session` | string | `local` | The session the request belongs to. |

Result: `project` — an object with `id` and `name`, or `null` when no project
holds active work.

### `project-for`

Read the project that owns a folder.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `folder` | string | required | The folder to resolve. |
| `session` | string | `local` | The session the request belongs to. |

Result: `folder` and `project` (an object with `id` and `name`, or `null`).

### `questions`

List the pending decisions agents wait for the owner to make, oldest first, as
one ordered list.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | the session's project | The project whose pending questions are listed. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |

Result: `project` (an object with `id` and `name`, or `null` when no project is
set) and `questions`, a list of pending question objects, each with `id`,
`agent`, `session`, `prompt`, `options` (a list of objects with `label` and
`description`, in the order offered), `multi_select`, `free_text` (`true`: the
owner's own typed answer is always available), `asked_at`, `status`, `answer`
(`null` while the question waits) and `project` (the `id` and `name` of the
project the question belongs to).

With a project set — by the `project` parameter or for the request's session —
only that project's pending questions are returned and no other project's
question is visible. With no project set, every project's pending questions are
returned as one ordered list, each labelled with its project. The daemon's
active project is never used as the scope. A project id naming no project is
reported with error `operation_failed`: a scope that cannot be resolved is a
failed reading, never an empty list. A scope that holds no pending question
still succeeds and its `text` states in plain words that no decision is waiting.
Listing is read-only: it never answers, declines, withdraws or advances a
question, and an approval or staging gate is never presented as an agent
question.

### `answer`

Record the owner's answer to, or decline of, one pending question.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | the session's project | The project holding the question. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |
| `question_id` | string | required | The question being answered. |
| `options` | list of strings | `[]` | The labels of the selected options. |
| `text` | string | `""` | The owner's own answer text. |
| `decline` | boolean | `false` | Declines the question instead of answering it. |
| `actor` | string | `owner` | The actor the answer is recorded under. |

A single-select question takes exactly one offered option or the owner's own
text, never both; a multi-select question takes any number of offered options,
optionally together with the owner's own text; own text alone is accepted, and
`decline` records a settled decline instead of an answer. An answer with no
chosen option and no text, an unknown option, more than one option for a
single-select question, an offered option together with own text for a
single-select question, a question id unknown in the project, answering a
question that already has an answer, or declining a question that is already
settled is refused with error `operation_failed` and a message stating the
reason; the question keeps its state. An explicit project confines answering to
that project, so another project's question is not found.

Result: `project`, `question` (the question object after the answer) and
`decision` (the recorded decision: `question`, `agent`, `prompt`,
`multi_select`, `declined`, `choices` with each chosen option's `label` and
`description` in the order offered, `text` and `own_text`). An answered
question is closed: it leaves the pending list and every further answer or
decline against it is refused, leaving the recorded answer unchanged. A decline
records no decision: the declined question leaves the pending list and cannot be
declined again, and it stays answerable later, so a later answer given for it is
still recorded and settles it. Its answer or decline is attached to that
question and to the agent that asked it,
reaches
that agent exactly once, is never applied to another question, and a group of
questions asked together is delivered only once every question of the group is
settled. An answer or decline recorded here is the same settled question every
client sees, and recording it lets the waiting agent continue while the daemon
keeps running.

### `interrupt`

Ask the daemon to stop a named request that is in flight.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `request_id` | string | required | The identifier of the running request to stop. |
| `project` | string | the session's project | The project the caller's scope is confined to. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |

The daemon accepts the interruption while the named request is still running
rather than queuing it behind that request. It completes at most the step of
that request already in progress and starts no later step of it; other requests
and other projects are unaffected. With a project set, only a running request of
that project can be interrupted; a request of another project is not visible
and reads as an unknown request. A project id naming no project is reported
with error `operation_failed`. A missing or empty `request_id` is refused with
`invalid_params` before any work changes.

Result: `request_id` (the identifier of the request asked to stop),
`interrupted` (`true` when this operation stopped the request, `false`
otherwise), `reason` (`""` when interrupted, otherwise `unknown`, `finished`,
`not_interruptible` or `already_interrupted`), `operation` (the interrupted
request's operation when known) and, when a project is set, `project`. The
operation succeeds (`ok` `true`) in both cases:
when nothing was interrupted, `interrupted` is `false` and `text` states that
nothing was interrupted. A request that completed naturally before the
interruption arrived keeps its natural outcome and reads `finished`; repeating
an interruption of the same running request reads `already_interrupted` and has
no further effect.

Interruption stops only the named request's own work. It never answers,
declines, withdraws or removes a pending agent question and never accepts or
rejects a pending file-change confirmation; an answer recorded afterwards
settles its question normally and never restarts or resumes the interrupted
request.

### `status`

Read the project's status, its tasks and its current release.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | the session's project | The project whose status is read. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |

Result: `project`, an object with `id`, `name`, `layout`, `recipe`,
`generation`, `checkpoint`, `state`, `task` (the latest task object or `null`),
`tasks` (the task objects), `staging` (`status` and `url`, or `null`),
`approvals` (for `staging` and `production`: `decision`, `actor` and `at`, or
`null`), `reconciliation`, `proposals` (the number of proposals) and `events`
(the recent stage events, each with `stage` and `status`); and `release` — the
current release as an object with `id`, `title` and `status`, or `null` when
the project has none.

### `task`

Decide or queue a task.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | the session's project | The project whose task is changed. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |
| `action` | string | required | One of `accept`, `reject`, `retry`, `cancel`, `add`, `review`. |
| `task_id` | string | `""` | The task the action applies to; not used by `add`. |
| `actor` | string | `owner` | The actor the decision is recorded under. |
| `notes` | string | `""` | Notes for the decision; a reason is required to reject. |
| `title` | string | `""` | The new task's title; used by `add`. |
| `requirements` | list of strings | `[]` | The new task's requirements; used by `add`. |
| `acceptance` | list of strings | `[]` | The new task's acceptance criteria; used by `add`. |
| `constraints` | list of strings | `[]` | The new task's constraints; used by `add`. |
| `repo` | string | `""` | The repository the new task changes; used by `add`. |
| `test_command` | string | `""` | The new task's test command; used by `add`. |

Result: `project` and `task` (the task object after the action).

### `plan`

Plan a goal for a project, or show the project's plan.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | the session's project | The project being planned. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |
| `goal` | string | `""` | The goal to plan; required unless `status` is set. |
| `status` | boolean | `false` | Reports the project's current plan instead of planning. |
| `max_tasks` | integer | `8` | The most tasks the plan may hold. |
| `release_class` | string | `minor` | The release class: `patch`, `minor` or `major`. |
| `dry_run` | boolean | `false` | Plans without changing the project's plan. |

Result: `project` and `plan`. For `status`, `plan` carries the plan's status
summary: `plan_id`, `goal`, `status` (`none`, `running`, `review`, `paused`,
`stalled` or `done`), `counts` (the number of tasks per status) and `tasks`
(each with `id`, `title`, `status` and `blocked_by`); a project with no plan
reports `status` `none`, an empty `plan_id` and no tasks. For planning, `plan`
carries `id`, `goal`, `notes`, `dry_run`, `artifact` and `tasks` (each with
`title`, `repo_id` and `task_id`); a plan that waits for an owner answer
carries `id` (empty), `goal`, `paused` (`true`) and `questions`.

### `pause`

Pause new daemon work.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `session` | string | `local` | The session the request belongs to. |

Result: `paused` (`true`) and `kind` `control`.

### `resume`

Resume daemon work, optionally continuing the session's selected project.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | the session's project | The project whose session continues. |
| `session` | string | `local` | The session that continues. |

Result: `paused` (`false`), `session` and, when a project is continued,
`project` (an object with `id` and `name`); `kind` is `control`.

### `command`

Run one engine command line through the daemon. This operation carries the
engine's own command surface for engine operations that are not base client
operations; a client implements the base client operations above.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `argv` | list of strings | required | The engine command line without the program name. |

Result: `kind` `command` and `exit_code`. A non-zero status is reported with
`ok` `false` and the error code `operation_failed`.

## Ordering and concurrency

- One operation is carried out at a time in the daemon's single main loop;
  operations are served in the order they arrive and never overlap one another.
- An operation and an owner message (`say`) submitted while work runs are both
  processed: neither is lost, reordered or duplicated.
- An owner message taken up while background work runs suspends that work after
  the step in progress — one model call or one action of the work — and the work
  resumes from the step it reached once the message is handled. Work is never
  interrupted beyond the step in progress.
- An `interrupt` operation submitted while a request runs is taken up at the
  next step boundary rather than queued behind the request it names; that
  request then ends at that boundary. Other requests arriving while a message is
  handled wait in arrival order and start once that request's outcome is known.
- Several clients share one question state and one set of running requests: an
  answer or interruption from one client is observed and acted on by the others
  while the daemon keeps serving them.

## Live work-event stream

The daemon exposes one live work-event stream through this contract. A
connected subscriber receives events describing the work the daemon performs
while it performs it — the actions of models and of the runtime at every work
stage, task status changes and release stage changes — without asking for
status and without reading command output.

The stream is part of the versioned contract. A subscriber that names an
incompatible `api_version` receives the structured `version_mismatch` result
frame described under [Compatibility version](#compatibility-version), and the
daemon and its running work continue unaffected.

### Subscribing

A client opens the stream with one `subscribe` request frame on a connection:

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | absent | Stream only this project. Absent streams every project's work. A parameter naming an unknown project is rejected with `operation_failed`. |

The request carries `api_version` and `type` `"request"` like every other
request. On acceptance the daemon sends one `subscribed` frame and then sends
`event` frames on the same connection, in the order the work happens, until the
client closes the connection. A subscription has no terminal result frame.

Every event frame carries `api_version` and `type` `"event"`. It always carries
these attribution fields:

| Field | Type | Meaning |
|---|---|---|
| `project` | string | The project the event belongs to; empty only when the event applies to no project, such as `idle` over every project. |
| `release` | string | The release the event belongs to; empty when the event belongs to no release or the work has none. |
| `task` | string | The task the event belongs to; empty when the event belongs to no task. |
| `stage` | string | The work stage the event belongs to: the action's stage for an activity, the status entered for a task status change, the stage entered for a release stage change, and the active work's stage for a snapshot; empty when none applies. |

An event also carries `event` naming its kind. When the record the event
reports carries a moment, the event also carries `at` as an ISO-8601 timestamp.
Events of every kind may carry `text`, the human-readable rendering for people;
a client never has to parse it.

### Event kinds

| `event` | Meaning and fields |
|---|---|
| `snapshot` | The current state of one project in scope; a subscriber receives one for each project in scope before any other event. Carries `work` (the active work kind, `task`, `release` or empty), `tasks` (each with `id`, `title`, `status` and `release`) and `releases` (each with `id`, `title` and `status`). Its `task`, `release` and `stage` fields name the work the project is on right now, or are empty when nothing is running. |
| `activity` | One actual action of a model role or of the runtime: `id` marks the action, `actor` names the role or `runtime`, `action` and `target` say what was done, `state` is `running`, `completed` or `failed`, and `detail` carries the result or cause. The same `id` marks the start and the end of one action; a retried action names the failed action in `retry_of`, and a repeated attempt carries `attempt`. It carries `work` (`task` or `release`) when the recorded action names its work item, and `work_id`, `title` and `history` (`true` for an action recorded before the subscription) when they apply. |
| `activity_progress` | On-going progress for an `activity` whose `id` is still running: `id`, `actor`, `action`, `target`, `state` `running`, and `elapsed` in seconds, so work in progress is distinguishable from a stalled action. |
| `progress` | One task status or release stage the work entered: `work` is `task` or `release`, `id` names the task or release, `title` names it, `stage` is the status or stage entered, `activity` says what the work does there, and `final` says whether the work stops in that state. |
| `idle` | Nothing is running for the subscription's scope: `project` is empty when every project is streamed and names the project when one project is streamed. |

### Ordering, state and disconnection

- Events for one work item arrive in the order in which the daemon performed
  the work: an action that started before another event is reported first, and
  a transition is reported only after the work's own state already holds the
  state it names.
- A client that subscribes while work is already running first receives the
  `snapshot` of the current state, then the recent recorded actions marked
  `history` and the stage running work has already reached, and then the live
  events. It never receives an incomplete picture of the work already done.
- The same work is reported to every subscribed client. Several clients may
  subscribe at once; subscribing or disconnecting never affects another client
  or the running work.
- A disconnecting client is dropped; a client that cannot consume events as
  fast as they arrive never blocks or slows the daemon or its work. Such a
  client may miss events it fell behind on, and the stream stays available to
  the remaining clients and to later subscribers.
- Events a client fell behind on are not replayed to it: the next event it
  receives is the newest one, so any stretch it missed appears as a gap
  between the last event it read and the next event it receives.
- A client joins again after a disconnect or a gap by opening a new connection
  and sending a new `subscribe` request. It first receives the `snapshot` of
  the current state and then the events that follow, so it recovers from that
  state and continues without a separate history request.
- Work that the daemon carries out inside its single main loop, including owner
  messages and commands processed there, appears in the stream as runtime
  `activity` events: an owner message is reported as `handle the owner
  message`, a command as `run the command`, and another client operation as
  `serve the client operation`, in the order the daemon handled them.

## Daemon life cycle

Starting the daemon, stopping the daemon and asking its status remain direct
engine operations and are not contract operations. The pure reports and the
long-lived interactive and server sessions stay direct engine operations as
well. A client does not need to run the daemon's life-cycle operations before
an operation: when a client operation is invoked while no daemon is running, a
daemon is started first and the operation completes through it, and when a
daemon is already running that daemon serves the operation without a second
daemon appearing.
