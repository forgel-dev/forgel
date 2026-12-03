# Machine-readable client commands

Every operation of the local client is also a parameterized `forgel` subcommand
that needs no interactive prompt. With `--json` a command writes exactly one
JSON object to stdout and nothing else; without the flag the human-readable
text is unchanged, so `forgel`, `forgel chat`, `forgel telegram` and their
interactive commands keep working as before.

## Envelope

```json
{"ok": true, "kind": "status", "text": "project-1a2b: task review (...)",
 "error": "", "project": {"id": "project-1a2b", "state": "task review"}}
```

Flat top level:

| field | meaning |
|---|---|
| `ok` | success flag |
| `kind` | `answer`, `action`, `plan`, `status`, `tasks`, `task`, `projects`, `session`, `use`, `history`, `control`, `daemon`, `version` |
| `text` | the reply text a human would see |
| `error` | empty on success, a description otherwise |
| payload | one of `actions` (with `request` for a plan), `task` (+ `task_id`), `tasks`, `plan`, `project`, `projects`, `history`, `paused`, `cycles`, `version` |

A failed call exits non-zero and still writes one JSON object with
`"ok": false` and the reason in `error`; the same reason goes to stderr. The
payload never carries secrets.

## Commands

```text
forgel version [--json]
forgel say --project <id> --text "..." [--session <key>] [--json]
forgel say "add a health endpoint" [--json]
forgel live [<project>] [--session <key>]
forgel projects [--json]
forgel session [<project>] [--session <key>] [--json]
forgel use <project> [--session <key>] [--json]
forgel history [--session <key>] [--limit N] [--json]
forgel tasks [<project>] [--json]
forgel status <project> --json
forgel task accept|reject|retry|cancel|add --project <id> [--task <id>] [--json]
forgel plan <project> --goal "..." [--dry-run] [--json]
forgel plan <project> --status --json
forgel e2e <project> on|off
forgel daemon [--once|--loop] [--interval S] [--max-cycles N] --json
forgel pause [--json]
forgel resume [--json]
```

`version` reports the engine's own version as `major.minor.patch`, taken from the
version the release declares. It needs no project, no stored configuration and no
model access, so a caller can read it before anything is set up.

`say` is the single free-text entry point. It calls the same `CommandRouter`
as the console and Telegram and reports what the message became: an answer, a
`plan` (with the `plan` action the planner ran), or a control `action`. Every
product request is a plan; the planner decides whether it takes one task or
several. The CLI never reimplements routing.

`forgel e2e <project> on|off` sets the project's real end-to-end verification.
It is on by default for every project. Only an explicit owner command or an
explicit owner decision in chat turns it off; when it is off, the e2e step is
skipped and the process works without it.

## Live session

`forgel live [<project>] [--session <key>]` opens one long-lived session bound
to a single project and keeps it open across requests. A live session is an
event stream, so every line it writes to stdout is one JSON object, with or
without `--json`. The caller writes its own side to stdin, one JSON object per
line:

| line | meaning |
|---|---|
| `{"action": "send", "text": "..."}` | a message; it becomes a request of its own |
| `{"action": "interrupt"}` | stop the running request |
| `{"action": "close"}` | end the session after the work already accepted |

A line that is not a JSON object is a message. A message is kept exactly as it
was sent — line breaks, formatting and length included — and has no size limit.

The events of one request arrive in the order the work happened:

| event | fields | meaning |
|---|---|---|
| `request` | `request`, `text` | the message was accepted as its own request |
| `text` | `request`, `text` | a piece of the assistant's answer |
| `step` | `request`, `step`, `action`, `target`, `state`, `ok`, `detail` | one action of the agent: `state` is `running` when it begins and `completed` or `failed` when it finishes; `ok` and `detail` follow the finish |
| `proposal` | `proposal`, `request`, `files`, `status` | one file change the request intends to make: the file, its nature, and its added and removed lines; an answer that changes several files raises one proposal per file, in the order it named them |
| `decision` | `proposal`, `request`, `decision`, `ok`, `text`, `files` | what one decision did, with the file of that proposal and its state as it actually is |
| `outcome` | `request`, `outcome`, `kind`, `reason`, `proposal`, `proposals`, `changes` | the request's own event: `awaiting_confirmation` while one of its changes is undecided, then `completed` or `failed` with `changes` naming each change's decision and state; `failed` or `interrupted` for a request with no change to decide |

A caller sees the answer in pieces while the request runs and every action as it
begins and as it ends, and each request ends with exactly one final outcome,
which is the last thing that request produces. A request whose answer proposes
changes first reports `awaiting_confirmation` and its final outcome once every
change of it is decided. The pieces of one answer, in arrival order, reproduce
that answer exactly.

`interrupt` stops the running request: the work it already produced stays in
the stream, its outcome is `interrupted` rather than `completed` or `failed`,
and nothing else arrives for it. A message sent while a request runs is
accepted at once and starts after that request's outcome; a message sent while
a change decision is outstanding is accepted and starts once the decisions of
the request that raised it are taken. A request that cannot continue ends as
`failed`, its `reason` says what happened and the next step, and the session
stays open. Every request is answered with the earlier messages of the session
as context, including those from before a failure or an interruption.

## Sessions

The active project is a durable engine-side session, so the client keeps no
state between calls. The session key defaults to `local` (the console chat id
0) and is switched with `--session`. `forgel session <project>` and
`forgel use <project>` set it, `forgel session` reads it back,
`forgel projects` marks the selected one, and `forgel history` returns the
recent conversation of the session in order: the person's messages, the
answers, the actions reported while an answer was produced with their outcome,
and the outcomes of the decisions taken on proposed changes. An answer that was
interrupted carries `"interrupted": true`.
