# Daemon API contract

This document is the standalone contract of the Forgel daemon API. A client
author implements a client from this document alone: it names the endpoints,
the frames, the compatibility version, every base client operation with its
parameters and result fields, every structured error outcome, the live
work-event stream and the access model for the same machine and for remote
clients. Nothing here depends on reading engine code.

The daemon's own life cycle — starting it, stopping it and asking its status —
is not part of this contract. Those three operations stay direct engine
operations (see [Daemon life cycle](#daemon-life-cycle)).

## HTTP interface and access

The daemon exposes one HTTP REST interface. By default it listens only on the
loopback interface of the machine it runs on and opens no listener on any other
interface. The daemon never terminates encrypted transport itself.

Two kinds of access exist:

- **Automatic same-machine access** needs no configuration by the owner: a
  client running as the operating-system user of the daemon machine obtains the
  per-user local credential on the loopback listener automatically.
- **Remote access** is an explicit owner decision: the owner enables network
  access, places the daemon behind a TLS-terminating reverse proxy and creates
  an access token for each remote client (see [Remote access](#remote-access)).

### Automatic same-machine access

For an engine home — the folder holding the engine's state — the daemon records
its loopback interface and issues a local access credential for the current
operating-system user.

Two files in the engine home carry the local access:

- `daemon.endpoint`: one JSON object `{"address": "<loopback address>",
  "port": <port>}` naming the loopback address and port the daemon for that
  home listens on.
- `daemon.token`: the local access credential, one line of text.

A file is **private to the current user** when it is owned by the current user
and carries no permission for any other user, or the folder holding it is owned
by the current user and carries no permission for any other user. The daemon
writes both files privately for the current user. When it cannot keep them
private, it opens no interface for the engine home and reports that it could
not do so.

The trust boundary of same-machine access is the boundary of the local
connection the same machine had before this interface: only the current
operating-system user holds the local credential and reaches the daemon
automatically, and the owner configures no token for local use.

The rule is complete and deterministic:

1. The daemon listens only on the loopback interface, records its address and
   port in `daemon.endpoint` and issues its local credential in `daemon.token`.
2. A same-machine client inspects `daemon.endpoint` and `daemon.token`:
   - When either file exists and is not private to the current user, the client
     never connects to the recorded interface: the listener there receives no
     connection, no request and no request context, and the client reports a
     clear daemon-unavailable failure naming the refusal.
   - When `daemon.endpoint` names an address that is not a loopback address,
     the client never connects to it and reports a clear daemon-unavailable
     failure naming the refusal.
   - When both files exist and are private to the current user, the client
     connects to the recorded loopback interface and first establishes that
     the interface answers as the daemon with `GET /v1/handshake`. Only after
     that does it send the credential, its request and its request context
     (including its environment). When the listener there does not answer as
     the daemon does, the client fails with a clear message within a bounded
     time and starts no daemon in place of that listener. A client never waits
     indefinitely when the listening location does not answer as the daemon.
   - When no interface accepts a connection, no daemon is listening for the
     home. The client starts a daemon and then applies this inspection again.
3. A client sends a request, its credential and its context only to the
   loopback interface it has established belongs to the daemon of its engine
   home. An operation invoked while no daemon is running starts a daemon first
   and completes through it. When a daemon is already running, that daemon
   serves the operation and no second daemon is started. Automatic starting of
   a missing daemon applies only to a client on the same machine; a remote
   client never starts a daemon in place of the one it addresses. An operation
   that a daemon serves is not cut short by the bounded wait: it may take as
   long as its work takes and still delivers its streamed output, questions,
   interruption and result unchanged.

## HTTP interface

Every request is an HTTP/1.1 request: a same-machine client sends it to the
recorded loopback address and port, and a remote client sends it to the
daemon's address behind its TLS-terminating reverse proxy over the protected
channel (see [Remote access](#remote-access)). Every request carries:

- `X-Forgel-Api-Version: <version>`, naming the contract version the client
  speaks.
- `Authorization: Bearer <credential>`, where `<credential>` is the content of
  `daemon.token` for a same-machine request, and the secret of an active access
  token for a request from another machine. A same-machine handshake carries no
  credential.

A same-machine request that carries no valid local credential, or a credential
that is not the one issued for that engine home and user, is refused with HTTP
status `401`. A request from another machine whose token is absent, unknown or
revoked is refused with HTTP status `401` as well. Either refusal carries one
JSON object as its body; the same shape carries the access refusals listed
under [Errors](#errors), with the matching HTTP status and error code:

| Field | Type | Meaning |
|---|---|---|
| `api_version` | integer | The daemon's contract version. |
| `type` | string | Always `"error"`. |
| `ok` | boolean | Always `false`. |
| `error` | object | `code` and a human-readable `message`. |

No operation is performed, the daemon stays available and the next valid
request is served normally. A credential or token is never echoed in a reply or
a message.

| Request | Purpose |
|---|---|
| `GET /v1/handshake` | Establishes that the interface answers as the daemon of the client's engine home. A same-machine handshake carries no credential and no request context; a request from another machine carries its token like every request from another machine. It replies `200` with one JSON object: `api_version` (the daemon's contract version), `type` `"daemon"`, `ok` `true` and `instance`, the engine home's identifier: the first 24 lowercase hexadecimal characters of the SHA-256 digest of the engine home path (absolute, symbolic links resolved, UTF-8). A listener that answers with another identifier is not the daemon of that engine home. |
| `POST /v1/operations/{operation}` | Runs one client operation, where `{operation}` is one of the operations in [Operations](#operations). |
| `GET /v1/events` | Opens the live work-event stream; the optional query parameter `project` names the one project to stream. |
| `POST /v1/requests/{request_id}/input` | Delivers answer input to one running request. |

### Request body

A `POST /v1/operations/{operation}` request carries one JSON object body:

| Field | Type | Required | Meaning |
|---|---|---|---|
| `params` | object | no | The operation's parameters; absent means an empty object. |
| `context` | object | no | How the operation runs on the client's behalf; absent means the defaults below. |
| `request_id` | string | no | A client-chosen identifier for this request; non-empty when present. |

A `request_id` names the request while it is in flight so an `interrupt`
operation can stop it, and the daemon echoes it in the request's result frame.
An identifier already in flight is refused with `invalid_params` before any work
starts. A request that names no identifier cannot be interrupted by name. An
operation that reads the client's answer input names a `request_id`, so its
input can be addressed to that request.

A body that is not one JSON object, a `params` or `context` of the wrong shape,
a wrongly typed field, an unknown parameter, an unknown context field or an
unsupported operation is refused with the corresponding structured failure in
one terminal result frame.

## Remote access

Remote access is off by default. The daemon listens only on the loopback
interface also when network access is enabled, refuses every direct request
that does not come from its own machine, and never terminates encrypted
transport itself; remote access works only behind a TLS-terminating reverse
proxy that the owner places in front of the daemon on the daemon machine.

### Network access and the protected channel

- Network access is a daemon setting, `daemon.network_access`, disabled by
  default. It is changed explicitly; the daemon reports whether network access
  is enabled in its status, and a change takes effect when the daemon starts
  again.
- The TLS-terminating reverse proxy accepts HTTPS from remote clients and
  forwards each request to the daemon's recorded loopback interface. It reports
  the originating client's address and the HTTPS scheme in the standard
  forwarded headers (`Forwarded: for=...;proto=https`, or `X-Forwarded-For` and
  `X-Forwarded-Proto: https`).
- A request is treated as coming from another machine when its connection is
  not made on the daemon's machine, or when a reported originating address is
  not a loopback address or cannot be read as one. A request that reports no
  forwarded origin, or no originating non-local address, is treated as a
  same-machine request and is served only with the local credential.
- A request from another machine is refused with one JSON object body (the
  shape above) and no operation runs when:
  - the connection was not made on the daemon's machine, so a direct request
    from another machine, plaintext or not, is refused: HTTP `403` with error
    `untrusted_peer`;
  - network access is disabled: HTTP `403` with error `remote_access_disabled`;
  - the protected channel is not confirmed, because the reverse proxy did not
    report the HTTPS scheme on every hop: HTTP `403` with error
    `unprotected_channel`;
  - the request carries no valid active access token: HTTP `401` with error
    `unauthorized`.

### Access tokens

The owner creates, lists and revokes named access tokens on the machine that
runs the daemon. Token administration is available only on that machine; a
request from another machine that tries to administer tokens is refused with
error `forbidden` and changes nothing.

- Creating a token shows its full secret once, at creation. The secret cannot
  be retrieved again: a later listing reports only the token's name, creation
  time and last use, and a token never used reports no last use.
- Revoking a token stops it granting access at once. A request carrying a
  revoked token is refused like one carrying an unknown token.
- An active token stays usable until it is revoked, across daemon restarts.
- A token secret is never echoed in a reply, a message, a record or a log.

A request from another machine carries `Authorization: Bearer <token>` with the
secret of an active token. A request whose token is absent, unknown or revoked
is refused with HTTP `401` and the structured `unauthorized` outcome: no
operation is performed and never served, and the daemon stays available for the
next valid request.

### Remote clients

A client addresses a daemon on another machine with an explicit remote address
and a token supplied for that invocation only. It never starts, stops or
reconfigures a daemon on its own machine and never falls back to a local
daemon.

- The remote address names the daemon behind its TLS-terminating reverse proxy
  as an `https://host[:port]` address. Any other scheme, a path, a query, a
  fragment and an embedded user name or password are refused with a clear error
  before any connection.
- The client verifies the peer's identity through the protected channel's own
  certificate and host-name verification before sending the token, and sends
  the token only over that verified channel, in the authorization header.
- A client given a remote address reports a clear error naming the missing
  address or token when either is not set: a token without an address names the
  missing address, an address without a token names the missing token, and
  neither sends a request nor starts a local daemon.
- A remote request the daemon refuses is reported with the error code the
  daemon named, including a disabled network access, an unconfirmed protected
  channel and a refused token.

## Compatibility version

Every request carries the contract version in the `X-Forgel-Api-Version` header
and every reply frame names it in the integer field `api_version`. This daemon
supports version `1`.

- A request whose header names a version this daemon supports is served.
- A request whose header is missing or names a version this daemon does not
  support is refused with the structured error `version_mismatch`. The error
  names the version the request carried (`client_version`, `null` when the
  header named none) and the versions the daemon supports
  (`supported_versions`), and its message states that the daemon and client API
  versions do not match.
- A client that receives a reply which does not name a version it supports
  reports the same version mismatch to its caller and does not guess at the
  reply's meaning.

Relaxing the ordering a client may rely on does not change the version this
daemon supports: it still supports version `1`, and a client written against
the earlier ordering wording continues to be served.

The live work-event stream described below is part of version `1`.

The runtime settings operations described under [Operations](#operations) are
part of version `1` as well.

A version is introduced or withdrawn by changing this document and the daemon
together. Adding operations that leave every existing operation unchanged
extends the version this daemon supports and keeps that version; adding or
changing fields of an existing operation's result uses a new version rather
than changing that version.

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

An accepted operation or stream subscription is answered with HTTP status
`200` and `Content-Type: application/x-ndjson`. The response body is
newline-delimited JSON: one UTF-8 JSON object per line, each line independent
of the lines around it, written as the frames are produced so output, progress
and events reach the client without the client asking again. The response ends
when the daemon closes it: after an operation's terminal result frame, or when
the client closes the stream.

While the operation runs the daemon may send output frames and at most one
input request; the operation ends with exactly one terminal result frame.

| `type` | Meaning |
|---|---|
| `output` | A piece of the operation's output or a progress event. Fields: `stream` (`"stdout"` or `"stderr"`) and `data` (string). The client relays or renders it in the order received. A structured progress event is one JSON object with a `kind` field, written as one complete line of output. |
| `need_stdin` | The operation reads the client's answer input. The client delivers the input for the request and states when it has no more input. |
| `subscribed` | Acknowledges an accepted event-stream subscription: it carries the `operation` and the selected `project` (empty when every project is streamed). |
| `event` | One event of the live work-event stream; see [Live work-event stream](#live-work-event-stream). |
| `result` | The terminal frame of the operation: its successful result or its structured failure. |

Every reply frame carries `api_version` of the daemon that produced it.

### Answer input

In reply to `need_stdin` the client sends one `POST` to
`/v1/requests/{request_id}/input` for the running request's identifier. The
body is one JSON object naming the input kind:

| `type` | Fields | Meaning |
|---|---|---|
| `stdin` | `data` (string) | A piece of answer input. |
| `stdin_eof` | — | No more answer input follows. |

Each accepted input request is answered `200` with one JSON object
`{"api_version": <daemon version>, "type": "input", "ok": true}`.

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
| `malformed_request` | The request is not a valid request of this interface: its body is not one JSON object, its `params` or `context` is not an object, or its target or method is not part of the interface. |
| `unsupported_operation` | The named operation is not part of this contract. Carries `supported_operations`. |
| `invalid_params` | A parameter or context field is unknown or wrongly typed. A refused runtime settings request carries the setting name, the refusal reason or the refused parameter as described under [Runtime settings](#runtime-settings). |
| `operation_failed` | The operation ran and did not succeed. The message states the failure; when the operation produced its own failure result, that object is the frame's `result`. |
| `interrupted` | The request ended because a client interrupted it. Its `result` carries the interrupted outcome and the answer text already delivered. |
| `forbidden` | The request is valid but not allowed from where it arrived, such as token administration requested from another machine. |
| `internal_error` | The operation could not complete because of an internal failure. |

### Request refusals

A request refused before an operation runs carries a matching HTTP status and
one structured outcome:

| HTTP status | `code` | Meaning |
|---|---|---|
| `400` | `malformed_request` | The HTTP request could not be read. |
| `401` | `unauthorized` | A same-machine request carries no valid local credential, or a request from another machine carries no valid access token. |
| `403` | `untrusted_peer` | The connection was not made on the daemon's machine. |
| `403` | `remote_access_disabled` | The request comes from another machine and network access is disabled. |
| `403` | `unprotected_channel` | The request comes from another machine without a confirmed protected channel. |
| `404` | `malformed_request` | The request target is not part of the daemon API. |
| `405` | `malformed_request` | The HTTP method is not allowed for this resource. |
| `411` | `malformed_request` | A request body arrived without a content length. |
| `413` | `malformed_request` | The request head or body exceeds the size the daemon accepts. |

The `unauthorized`, `untrusted_peer`, `remote_access_disabled` and
`unprotected_channel` refusals carry the error object shape described under
[HTTP interface](#http-interface); the malformed request refusals and the
operation-level `forbidden` outcome carry the terminal result frame.

A rejected request does not disturb the daemon: the daemon stays running and
answers the next request with its normal result.

An operation that fails is reported with `ok` `false` and one of the codes above
— never as a silent or partial success, and never as ambiguous output. A
malformed request, an unknown operation or an incompatible version is rejected
with the same structured outcome.

## Operations

The operations below are the base client operations. Each has its own parameters
and its result fields; every parameter is optional unless marked required, and
a parameter left out takes its stated default. Which operations address a
project and which are answered without waiting for any project's work is stated
under [Ordering and concurrency](#ordering-and-concurrency).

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
and its decision is read from the client's answer input; a request whose input
carries no decision changes no file.

A `say` request that names a `request_id` can be interrupted while it is in
flight. While its answer is written, the answer's own text is reported on the
output stream as progress events, each a JSON object with `kind` `text`, `text`
(one piece of the answer), `live` (`true` when the piece is the answer's own
text as it was written, `false` when the answer arrived whole) and `project`,
the identifier of the project the request belongs to. A client that shows one
project's messages attributes each piece of answer text to that project, so the
answer is shown while it is written and after it ends; a client with no project
active shows every message unfiltered. An interrupted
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
objects, each with `id`, `title`, `status`, `stage`, `repo_id`, `plan_id`,
`release_id`, `summary`, `requirements`, `acceptance`, `constraints`, `spec`
and `created_at`; `stage` is the concrete stage the task is at while it is
being worked — what the task is doing now, in the project's ordinary words —
and empty when the task is not being worked.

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
and other projects are unaffected, and it never suspends, ends or delays the
work of another project. With a project set, only a running request of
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
current release as an object with `id`, `title`, `status`, `stage`, `finished`
and `total` (the finished and total task counts of that release), or `null`
when the project has none. The task objects and the current release
carry the concrete stage the work has reached in the project's ordinary words:
the stage a task is at while it is being worked (empty when it is not) and the
stage the release has reached across its life from planning through the work
on its tasks and their verification to its audit, finalization and release.

### `task`

Send a task back, retry, review, cancel or queue a task.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | the session's project | The project whose task is changed. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |
| `action` | string | required | One of `reject`, `retry`, `cancel`, `add`, `review`. |
| `task_id` | string | `""` | The task the action applies to; not used by `add`. |
| `actor` | string | `owner` | The actor the action is recorded under. |
| `notes` | string | `""` | Notes for the action; a reason is required to send the task back. |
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

### Runtime settings

The runtime settings operations — `settings-list`, `settings-get`,
`settings-set`, `settings-unset` and `settings-state` — serve the engine's
runtime settings catalog and its configured state, and are part of contract
version `1`. The engine owns the catalog, the
validation, the precedence, the restart requirement and the secret store behind
them; a client reads and changes configuration through these operations and
needs no engine command line. The same operations, with the same results and
the same refusals, serve a client on the engine's machine and a client reaching
the engine from another machine under the access the owner grants.

Every catalog setting is reported as one object with these fields:

| Field | Type | Meaning |
|---|---|---|
| `key` | string | The canonical setting name. Only this name addresses the setting in these operations. |
| `kind` | string | The value type: `string`, `boolean`, `integer`, `number`, `choice` or `list`. |
| `validation` | string | The validation rule the value must satisfy, in readable words. |
| `scope` | string | `engine` (engine-wide), `project` (one project) or `secret` (the engine's secret store). |
| `description` | string | What the setting controls. |
| `secret` | boolean | `true` when the setting is a secret. |
| `restart` | boolean | `true` when a change applies only after the engine restarts. |
| `aliases` | list of strings | The external override names (environment variable names) the engine understands for the setting. An alias is never a setting name of these operations. |
| `default` | any | The declared default; `null` when the setting declares none. |
| `has_default` | boolean | Whether the setting declares a default. |
| `value` | any | The effective value. A secret's value is never shown: `********` when the secret is present and `null` when none is set. |
| `source` | string | Where the effective value comes from: `environment` (a value supplied from outside the stored configuration), `stored` (the stored configuration, or the engine secret store for a secret), `default` or `none` (no value is present, as for a secret with nothing stored and no outside value). |
| `stored` | boolean | Whether a value is stored in the stored configuration or the engine secret store. |
| `stored_value` | any | The stored value beneath the effective one; `null` when nothing is stored, and `********` for a stored secret. When an outside value overrides a stored value, the outside value is the effective one and this field shows the stored value beneath it. |
| `override` | boolean | `true` when an outside value is in force above a stored value. |
| `present` | boolean | Whether a value is present, including a secret's presence. |

The `settings-state` operation reports whether the engine is configured. A
model key is the only required setting: the model address and the model name
have defaults or stored values, and every other setting is optional. The report
carries these fields without calling the model and without ever including a
secret value:

| Field | Type | Meaning |
|---|---|---|
| `configured` | boolean | `true` when the model key is present and the model address and model name resolve to usable values. |
| `missing` | list of strings | The canonical setting names that must still be set; empty when the engine is configured. |
| `requirements` | list of objects | One object for each of `model.api_key`, `models.base_url` and `models.default` with `key`, `satisfied`, `source` (`environment`, `stored`, `default` or `none`) and `secret`. |

The precedence is an outside value over a stored value over the declared
default. A project-scoped setting is read and stored for the project the
request names or the project selected in the request's session; with no
project available it reports the outside value in force or the declared default
and nothing is read from any project. Settings the engine does not read,
bootstrap and connection settings (the engine home, registry and jurisdiction
data, the daemon address and the access token) and values used only for
testing are not in the catalog and never appear.

A request to any of these four operations is refused with the structured error
`invalid_params` when its parameters or its value cannot be accepted. Besides
its `message`, the error carries the fields that apply:

| Field | Type | Meaning |
|---|---|---|
| `setting` | string | The setting name the request named or the declared setting the value failed for; absent when the refusal names no setting. |
| `reason` | string | The refusal: `unknown_setting` (the catalog declares no such setting name), `override_name` (the name is an external override name of a declared setting, not a setting name), `invalid_value` (the value failed the setting's validation), `no_project` (a project-scoped setting was changed with no project available) or `unknown_project` (the named project does not exist). |
| `parameter` | string | The refused parameter, for a missing required parameter and for a project id naming no project. A wrongly typed parameter is refused by the common parameter rule with `invalid_params`. |

A refused request changes nothing: the stored configuration stays exactly as
it was and the engine keeps serving later requests. A secret value never
appears in any result, message, error, engine record or log of these
operations.

### `settings-list`

List every setting the engine's settings catalog declares with its catalog
facts, effective value and source.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | the session's project | The project whose project-scoped settings are reported. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |

Result: `kind` `settings`, `project` (an object with `id` and `name`, or `null`
when no project is set) and `settings`, the list of setting objects described
under [Runtime settings](#runtime-settings). Listing is read-only and never
waits behind a project's running work.

### `settings-state`

Report whether the engine is configured and, when it is not, which minimal
settings must still be set. The report needs no model call and gives the same
answer for a client on the engine's machine and one reaching it from another
machine.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | the session's project | The project whose project-scoped model name is reported. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |

Result: `kind` `configuration`; `text` states whether the engine is configured
and names any missing setting and the requirements already satisfied; the
configured-state fields `configured`, `missing` and `requirements` described
under [Runtime settings](#runtime-settings); and `project` (an object with `id`
and `name`, or `null`). A secret value never appears in the result or its text.

### `settings-get`

Read one declared setting with the same catalog facts, effective value and
source that `settings-list` reports for it.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `key` | string | required | The canonical setting name. |
| `project` | string | the session's project | The project whose project-scoped setting is read. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |

Result: `kind` `setting`, `project` (an object with `id` and `name`, or `null`)
and `setting`, one setting object as described under
[Runtime settings](#runtime-settings). Reading is read-only and never waits
behind a project's running work. A request naming a setting the catalog does
not declare is refused with `invalid_params` naming it, and no value is
returned in its place.

### `settings-set`

Store a value for one declared setting. The value is validated against the
setting's declared validation rule, persisted in the setting's store — the
engine configuration, the project's configuration for a project-scoped setting
or the engine's secret store for a secret — and applied.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `key` | string | required | The canonical setting name. |
| `value` | string | required | The value, as text, validated by the setting's rule. |
| `project` | string | the session's project | The project a project-scoped setting is stored for. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |

Result: `kind` `setting`; `text` states what happened; `changed` (`true`);
`removed` (`false`); `restart_required` (`true` when the setting applies only
after the engine restarts, `false` when the change applies at once); `setting`,
the setting object after the change carrying the new effective value and
source; and `project` (an object with `id` and `name`, or `null`).

A stored value is accepted only for a canonical setting name: an unknown name
and a name that is only an external override name of a declared setting are
refused with `invalid_params` and change nothing. A value that fails the
setting's validation is refused with `invalid_params` naming the setting and
the reason; nothing is stored, the previous configuration stays intact and the
engine keeps serving later operations. Storing a project-scoped setting when
no project is available — neither named by the request nor selected in its
session — is refused with `invalid_params`. When the setting applies at once,
the result reports the new effective value and its source; when it applies only
after a restart, `restart_required` is `true` and `text` says a restart is
needed. When an outside value is in force, the result reports that source as
the effective one and the stored value beneath it. A change is all or nothing,
is serialised with other changes to the stored configuration, and a completed
change is visible to every request that starts after it completes.

### `settings-unset`

Remove the stored value of one declared setting so the effective value falls
back to an outside value when one is in force and otherwise to the declared
default.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `key` | string | required | The canonical setting name. |
| `project` | string | the session's project | The project a project-scoped setting is stored for. |
| `session` | string | `local` | The session whose project is used when `project` is absent. |

Result: `kind` `setting`; `text` states what now applies; `changed` (`true`
when a stored value was removed, `false` when nothing was stored); `removed`
(`true` when a stored value was removed); `restart_required` (`true` when the
removed value applies only after the engine restarts); `setting`, the setting
object after the removal carrying the effective value and source that now
apply; and `project` (an object with `id` and `name`, or `null`).

Removing the stored value of a declared setting that has no stored value
succeeds with `changed` and `removed` `false` and reports the unchanged
effective value and source. Removing a stored secret removes it from the
engine's secret store and reports the secret absent unless an outside value is
in force. A request naming a setting the catalog does not declare, or a name
that is only an external override name, is refused with `invalid_params` and
changes nothing; a project-scoped setting with no project available is refused
the same way. A secret's content is never returned or echoed.

### `command`

Run one engine command line through the daemon. This operation carries the
engine's own command surface for engine operations that are not base client
operations; a client implements the base client operations above.

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `argv` | list of strings | required | The engine command line without the program name. |

Result: `kind` `command` and `exit_code`. A non-zero status is reported with
`ok` `false` and the error code `operation_failed`.

When the caller's `surface` is `"json"` and the named command is one the engine
serves in a machine-readable form, the daemon runs that command in that form on
its own engine home. The command's own structured answer envelope is written to
the output stream as a progress event carrying the answer's fields (`ok`,
`kind`, `text`, `error` and the command's own fields), so a client reports the
answer text of a successful command. On a non-zero status the error's `message`
is the command's own stated reason when it gave one, so a failing command is
reported as a failure with that reason. A forwarded command never leaves the
client with an answer it cannot read.

## Ordering and concurrency

- Client operations addressed to the same project are carried out one at a
  time, in the order they arrive, and never overlap one another: an operation
  arriving while another operation of the same project runs waits in that
  project's arrival order and starts once the running one ends.
- Client operations addressed to different projects may be carried out at the
  same time. A long-running piece of work in one project — a long command, a
  long test run or a wait for an owner decision — neither delays nor blocks an
  operation of another project.
- The relative order between operations of different projects is undefined: a
  client never relies on any ordering between different projects.
- An operation that names a project — by its `project` parameter or through the
  session it belongs to — is carried out in that project's order and against
  that project. An operation naming a project the daemon does not know fails
  with the documented failure outcome (`operation_failed`) — except a runtime
  settings operation, which is refused with `invalid_params` — and is never
  served against another project.
- An operation that addresses no project is served separately from project
  work: it is not queued behind a project's running operation and completes
  without waiting for it. The operations that address no project are:
  - proving the interface is the daemon (`GET /v1/handshake`);
  - listing the projects known to the daemon and reading the project holding
    the engine's active work (`projects`, `active`);
  - reading or selecting a session's project (`session`, `use`);
  - resolving the project of a folder (`project-for`);
  - reading a session's conversation (`history`);
  - daemon-wide pause and resume (`pause`, `resume`);
  - opening the live work-event stream (`GET /v1/events`).
- The runtime settings operations (`settings-list`, `settings-get`,
  `settings-set`, `settings-unset`, `settings-state`) are served separately
  from project work:
  listing and reading never wait behind a project's running work and report
  the configuration as it stands at the moment of the read, and a change is
  serialised with other changes to the stored configuration and is visible to
  every request that starts after it completes.
- An operation that acts across projects without a project scope acts on its
  target without being queued behind the work it acts on, whichever project
  that work belongs to: an `interrupt` is taken up while the request it names
  runs, and an `answer` or decline settles the question the agent waits on
  without waiting for that agent's work to end.
- A read reports the state as it stands at the moment of the read. A read is
  not ordered relative to a project's running operation: a client learns the
  state the daemon holds at that instant and nothing stronger.
- Every operation and owner message (`say`) submitted while work runs is
  processed: none is lost, reordered within its project or duplicated.
- An owner message taken up while background work runs suspends only the work
  of the project the message names, after the single step in progress — one
  model call, one tool call or one command — at every stage of that work, and
  that work resumes from the step it reached once the message is handled. The
  step in progress always completes and keeps its effect. Work is never
  interrupted beyond the step in progress, and no other project's work is
  suspended, ended or delayed.
- An `interrupt` operation submitted while a request runs is taken up at the
  next step boundary of that request rather than queued behind it; that request
  then ends at that boundary, and no other project's work is suspended, ended
  or delayed.
- Several clients share one question state and one set of running requests: an
  answer or interruption from one client is observed and acted on by the others
  while the daemon keeps serving them.

## Live work-event stream

The daemon exposes one live work-event stream through this contract. A
connected subscriber receives events describing the work the daemon performs
while it performs it — the actions of models and of the runtime at every work
stage, task status changes and release stage changes, the concrete stages of
the release and of its tasks, the finished and total task counts of the release
and the history of the work on the release — without asking for status and
without reading command output.

The stream is part of the versioned contract. A subscriber that names an
incompatible contract version receives the structured `version_mismatch` result
frame described under [Compatibility version](#compatibility-version) and the
response ends, and the daemon and its running work continue unaffected.

### Subscribing

A client opens the stream with `GET /v1/events`, optionally with the query
parameter `project`:

| Parameter | Type | Default | Meaning |
|---|---|---|---|
| `project` | string | absent | Stream only this project. Absent streams every project's work. A parameter naming an unknown project is rejected with `operation_failed`. |

The request carries the contract version header and the local credential or
the access token for another machine, like every other request. On acceptance the daemon replies `200` with
`Content-Type: application/x-ndjson`, sends one `subscribed` frame and then
sends `event` frames as work happens for each project in scope, in the order
the work happens for that project, until the client closes the response. A
subscription has no terminal result frame.

Every event frame carries `api_version` and `type` `"event"`. It always carries
these attribution fields:

| Field | Type | Meaning |
|---|---|---|
| `project` | string | The project the event belongs to; empty only when the event applies to no project, such as `idle` over every project. |
| `name` | string | The project's displayed name; empty when the event applies to no project. |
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
| `snapshot` | The current state of one project in scope; a subscriber receives one for each project in scope before any other event. Carries `work` (the active work kind, `task`, `release` or empty), `tasks` (each with `id`, `title`, `status`, `stage` and `release`) and `releases` (each with `id`, `title`, `status`, `stage`, `finished` and `total`). Its `task`, `release` and `stage` fields name the work the project is on right now, or are empty when nothing is running. It also carries `release_stage` (the concrete stage of the current release), `task_stage` (the concrete stage of the current task), `tasks_finished` and `tasks_total` (the finished and total task counts of the current release, `null` when no release is reported) and `history` (the ordered history of the work on the current release: its stages, its tasks and the actions taken on it, each entry in the form of a `progress` or `activity` event and marked `history`: `true`). |
| `activity` | One actual action of a model role or of the runtime: `id` marks the action, `actor` names the role or `runtime`, `action` and `target` say what was done, `state` is `running`, `completed` or `failed`, and `detail` carries the result or cause. The same `id` marks the start and the end of one action; a retried action names the failed action in `retry_of`, and a repeated attempt carries `attempt`. It carries `work` (`task` or `release`) when the recorded action names its work item, and `work_id`, `title` and `history` (`true` for an action recorded before the subscription) when they apply. Actions are reported at every stage of the work, including the release audit and finalization. |
| `activity_progress` | On-going progress for an `activity` whose `id` is still running: `id`, `actor`, `action`, `target`, `state` `running`, and `elapsed` in seconds, so work in progress is distinguishable from a stalled action. |
| `progress` | One task status or release stage the work entered: `work` is `task` or `release`, `id` names the task or release, `title` names it, `stage` is the recorded status or stage entered, `activity` says what the work does there, and `final` says whether the work stops in that state. A task report carries `task_stage`, the concrete stage the task is at; a release report carries `release_stage`, the concrete stage the release is at; both carry `tasks_finished` and `tasks_total` when the task belongs to a release or the report is about a release. A report is sent when the recorded state changes and again when the concrete stage or the task counts change while the recorded state stays the same, so a coarse state alone is never reported as the concrete stage of a task being worked. |
| `idle` | Nothing is running for the subscription's scope: `project` is empty when every project is streamed and names the project when one project is streamed. |

Concrete task stages name what the task is doing: `planning` (writing its
requirements), `execution` (implementing its change), `verification` (running
its quality checks) and `review` (its independent review). A task that is not
being worked on reports its recorded state — `pending`, `done`, `failed`,
`paused`, `blocked` or `cancelled` — and a task that returns to an earlier
stage, for example back to implementation after review, is reported at that
stage again.

Concrete release stages cover the life of the release: `planning`,
`execution` (work on its tasks), `verification` (checking its tasks' work),
`audit`, `finalization` and `released`; a release that stops reports its
recorded state (`failed`, `blocked`, `stopped` or `cancelled`). The recorded
release status remains in `stage`.

### Release history

A subscriber receives the history of the work on the current release in the
order it happened: the stages the release passed through, the tasks that went
through it, each recorded task state change, and the actions taken on it, with
the concrete stage at each of them. While the subscriber follows, the same
information arrives as `progress` and `activity` events as the work moves. A
subscriber that joins while work is already under way receives the current
release's history in the `history` list of the first `snapshot` before any
later event, so joining mid-way gives the same picture as following from the
start. The history comes from the project's own record and does not depend on
when a subscriber joined.

### Ordering, state and disconnection

- Events belonging to one project arrive in the order the work happened for
  that project: an action that started before another event of that project is
  reported first, and a transition is reported only after the work's own state
  already holds the state it names.
- Events of different projects may interleave, and their relative order is
  undefined: a client never relies on any ordering between different projects.
  Every event carries its project attribution, described above; it is what
  separates one project's events from another's.
- A subscription reports the current state and the following events of every
  project in scope independently: work in one project never withholds, delays
  or reorders another project's events. The statement that nothing is running
  is made per scope, as the `idle` event describes.
- A client that subscribes while work is already running first receives the
  `snapshot` of each project in scope's current state with the current release
  and its stage and task counts, the current task and its concrete stage and
  the release's history, then the recent recorded actions marked `history` and
  the stage running work has already reached for that project, and then the
  live events. It never receives an incomplete picture of the work already
  done.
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
- A client joins again after a disconnect or a gap by opening a new
  subscription with a new `GET /v1/events` request. It first receives the
  `snapshot` of each project in scope's current state and then the events that
  follow, so it recovers from that state and continues without a separate
  history request.
- Owner messages and commands the daemon handles, and the other client
  operations it serves, appear in the stream as runtime `activity` events: an
  owner message is reported as `handle the owner message`, a command as
  `run the command`, and another client operation as `serve the client
  operation`. An operation that addresses a project carries that project's
  attribution, and its activity events arrive in the order that project's work
  happened; activity events of different projects may interleave with an
  undefined relative order.

## Daemon life cycle

Starting the daemon, stopping the daemon and asking its status remain direct
engine operations and are not contract operations. The pure reports and the
long-lived interactive and server sessions stay direct engine operations as
well. A client does not need to run the daemon's life-cycle operations before
an operation: when a client operation is invoked while no daemon is running, a
daemon is started first and the operation completes through it, and when a
daemon is already running that daemon serves the operation without a second
daemon appearing.
