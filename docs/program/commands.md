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
| `kind` | `answer`, `action`, `plan`, `status`, `tasks`, `task`, `projects`, `session`, `use`, `history`, `control`, `daemon`, `version`, `active`, `project_for` |
| `text` | the reply text a human would see |
| `error` | empty on success, a description otherwise |
| payload | one of `actions` (with `request` for a plan), `task` (+ `task_id`), `tasks`, `plan`, `project`, `projects`, `history`, `paused`, `cycles`, `version`, `folder`, `release` |

A `status` answer also carries `release`: the release the engine is working on
for that project, with its identity, its title and the stage its own record
holds, or `null` when no release is running. A finished release is never
reported as the current one.

A failed call exits non-zero and still writes one JSON object with
`"ok": false` and the reason in `error`; the same reason goes to stderr. The
payload never carries secrets.

## Commands

```text
forgel version [--json]
forgel say --project <id> --text "..." [--session <key>] [--json]
forgel say "add a health endpoint" [--json]
forgel live [<project>] [--progress] [--session <key>]
forgel projects [--json]
forgel active [--json]
forgel project-for <folder> [--json]
forgel session [<project>] [--release] [--session <key>] [--json]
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

`forgel live [<project>] [--progress] [--session <key>]` opens one long-lived
session and keeps it open across requests. Naming a project opens the stream for
exactly that project and gives the session a conversation there. Naming none
opens the stream for every project: it carries the work reports of all of them
and has no conversation of its own. A project that does not exist is reported as
an error and no event is written; another project's messages are never served in
its place, and the stream is never narrowed from every project to one. The scope
is the caller's choice alone: the engine's current or active project never fills
it in.

A live session is an event stream, so every line it writes to stdout is one
JSON object, with or without `--json`. Every event states the project it belongs
to in `project`. The caller writes its own side to stdin, one JSON object per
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
| `request` | `project`, `request`, `text` | the message was accepted as its own request |
| `text` | `project`, `request`, `text` | a piece of the assistant's answer |
| `step` | `project`, `request`, `step`, `action`, `target`, `state`, `ok`, `detail` | one action of the agent: `state` is `running` when it begins and `completed` or `failed` when it finishes; `ok` and `detail` follow the finish |
| `proposal` | `project`, `proposal`, `request`, `files`, `status` | one file change the request intends to make: the file, its nature, and its added and removed lines; an answer that changes several files raises one proposal per file, in the order it named them |
| `decision` | `project`, `proposal`, `request`, `decision`, `ok`, `text`, `files` | what one decision did, with the file of that proposal and its state as it actually is |
| `outcome` | `project`, `request`, `outcome`, `kind`, `reason`, `proposal`, `proposals`, `changes` | the request's own event: `awaiting_confirmation` while one of its changes is undecided, then `completed` or `failed` with `changes` naming each change's decision and state; `failed` or `interrupted` for a request with no change to decide |
| `progress` | `project`, `work`, `id`, `title`, `stage`, `activity`, `final` | work the engine is doing for a project: `work` is `task` or `release`, `stage` is the state the work itself recorded, `activity` says what it is doing there and `final` says it has stopped in that state |
| `idle` | `project`, `text` | nothing runs: for the session's project when the caller named one, and for every project when it named none; the statement for every project carries an empty `project` |

Every event of a session opened for one project states that project. A stream
opened for every project states the project of each work, so the messages of
different projects stay distinguishable in the order they arrive. A session
opened for one project follows its work with `--progress`; a session opened for
every project always follows the work of all of them. Reading a stream starts,
advances and delays no work and changes no project's or session's choice.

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

The project a session reports is the one recorded for it. While that choice
stands the session keeps reporting it, even where the startup folder or the
engine's active work would name another project, and an automatic determination
never replaces it: only an explicit choice — `forgel session <project>`,
`forgel use <project>`, or any command given a project — changes it.
`forgel session --release` releases the choice, after which the session reports
plainly that it has no project and the asking program's own resolution applies
again.

While the session has a project, its report also carries the questions that
project's agents wait on, as a `questions` list in the order they were asked and
with the same fields `forgel questions` returns; the list is empty once none
waits or the session has no project. A question raised while the
session is open is part of the next report, so a program that reads the session
state learns of it without sending anything.

## Project questions

Two independent questions report the project facts a program needs in order to
choose its own active project. The engine applies no precedence between them: a
program asks both and decides which answer wins. Each question receives exactly
one answer, which is a success carrying its result or a failure carrying its
reason, never both.

`forgel active` reports the project that holds the engine's active work: the
project whose task is being worked on or is under review, or whose release the
engine is advancing, preparing for publication or finalizing, and, when no work
is in progress anywhere, the project whose queued work the engine would advance
next. The answer is read when it is asked, so work that starts or finishes
between two questions changes what the next question reports, with nothing else
required of the asker. When no project holds active work the command succeeds
and states plainly that no project is active: that is an absence rather than a
failure, and it names no project.

`forgel project-for <folder>` reports the project whose attached repository
contains that folder, whether the folder is a repository's root or lies any
number of levels below it. Where several attached repositories contain the same
folder, the innermost one decides, exactly one project is named, and asking
again with nothing changed gives the same answer. A folder inside no attached
repository is a successful answer that states plainly that there is no match
and names no project. A folder that does not exist or cannot be read is a
failure that says so; the success flag and the stated reason keep it apart from
the successful no-match.

An answer names a project by the identity and name the engine already accepts
elsewhere, or carries no project at all. Asking either question changes nothing:
it starts, stops and advances no work, alters no session's project, and writes
nothing into a project.

The two questions report two different facts — what the engine is working on and
what owns a folder. Neither replaces a project chosen for a session, and a
recorded choice is what that session reports until it is changed or released.
