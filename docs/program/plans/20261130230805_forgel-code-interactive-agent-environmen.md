# Plan: Forgel Code: interactive agent environment with Claude Code-level functionality — a terminal client over the Forgel engine that behaves like Claude Code rather than a console wrapper around line-based request/response.

- Plan: `20261130230805_forgel-code-interactive-agent-environmen`
- Project: `forgel-1d2bf685`
- Created: 2026-11-30T23:30:39+00:00
- Tasks: 8

## Notes

The blocked replan stalled on a missing owner decision about two behaviours. The conversation records it: an interrupted answer is kept and marked as interrupted in the session, and a message typed while the agent is working is accepted and processed as soon as the current answer ends, so nothing is lost. That decision is carried into this backlog. Reference-product behaviour was researched rather than assumed: Claude Code renders answers as a live streaming region while finished turns are written once into scrollback, shows every tool call inline with its parameters and result (expandable transcript, collapsed repeats), shows file edits as coloured diffs with an in-session diff panel, renders markdown with syntax-highlighted code blocks, and drives everything from the keyboard (cursor movement, history, reverse search, multi-line entry, interrupt). Sources: code.claude.com/docs/en/interactive-mode, claude-wiki fullscreen rendering notes, claudcod.com Claude Code interface description, docs.qcode.cc cheatsheet. The core complaint in the conversation is that the client is a line-based request/response wrapper, so every client task is written as observable interactive behaviour and none of them is 'print the envelope'. Ordering: the engine must first emit a turn as ordered events, otherwise nothing can stream; turn lifecycle (interrupt, held message) lands next so the client has a real contract to drive; then the client rebuilds around one live screen, a real composer, visible tool calls, in-session diffs and markdown, and finally the interrupt/queue interaction. The engine keeps the model, sandbox, QA and releases; the client stays a thin terminal front-end over the engine, so no task moves execution into the client. No new repositories are needed: both main (engine) and code (client) exist. This backlog supersedes the cancelled and blocked backlogs of the earlier interactive-client releases; partly built client modules remain in place and are extended by these tasks rather than replaced.

## Release review

The release review found defects in the set:
- task -1 [coverage]: The recorded request requires the dialog to be saved and continued after a restart (FR-10: "The dialog is saved and can be scrolled back to and continued later in the same context, including after the client is restarted"; roadmap: "Context and history: the dialog is saved, visible when scrolled back, and continued later in the same context, including after a restart of the client"), but no task in the backlog delivers it. Task 3 explicitly pushes it away to a non-existent owner: "Persisting the dialog so that it survives a restart of the client — owned by the context and history task". No task among 0-7 owns persisted dialog/history across a client restart, so the set can pass with this required outcome unmet. The request's roadmap item "Final review of the whole client against the acceptance criteria: a fresh session must read as an interactive agent environment, not as a console wrapper" likewise has no owning task.
- task -1 [contradiction]: The recorded request states in Overview and Product Intent: "The engine stays as published; only the client is rebuilt" and "The engine Forgel and the client stay one installed pair; only the client is rebuilt." Tasks 0 and 1 require new engine behaviour in repository main: task 0 "The engine runs one conversation turn in a mode where it reports what happens while it happens" and task 1 "The engine owns a defined turn lifecycle for a session: a running turn can be stopped on request... A message delivered while a turn is running is accepted... and processed after the turn ends." A plan cannot both leave the engine as published and change the engine's turn reporting and turn lifecycle.
- task 0 [defect]: R14 in task 0 prescribes an implementation/interface choice rather than observable behaviour: "Progress reporting works over the same live model channel the engine already uses for its answers, so a turn in progress is reported incrementally there and not only when the model call is stood in for." This names an internal interface the work must use and forbids a stand-in, which the requirement rules exclude from a requirement (technical detail, interface, implementation step).

## Repositories

- none

## Backlog

1. `20261130233039_emit-one-conversation-turn-as-an-ordered` Emit one conversation turn as an ordered stream of events
   - repo: main
   - spec: `docs/program/specs/20261130233039_emit-one-conversation-turn-as-an-ordered.md`
   - summary: The engine can run a single turn of a conversation and report what happens while it happens: answer text arriving in pieces, each action the agent starts with the parameters it acts on, each action's outcome, and the end of the turn, all delivered in the order they occur and readable by another program as they arrive. Without this the client has only a finished answer to print and can never show progress or actions live.

   - blocked: needs the owner: 3 open question(s)
2. `20261130233039_interrupt-a-running-turn-and-hold-a-mess` Interrupt a running turn and hold a message delivered meanwhile
   - repo: main
   - spec: `docs/program/specs/20261130233039_interrupt-a-running-turn-and-hold-a-mess.md`
   - summary: The engine can stop a turn on request without discarding what the turn already produced: the partial answer stays in the session and is marked as interrupted, and the turn reports that it ended early rather than as complete. A message delivered while a turn is still running is accepted and not lost — it is processed once the current turn ends. This gives the client a defined behaviour for the two moments the previous replan could not decide.

   - blocked: needs the owner: 3 open question(s)
3. `20261130233039_run-one-live-session-screen-with-a-strea` Run one live session screen with a streaming answer
   - repo: code
   - spec: `docs/program/specs/20261130233039_run-one-live-session-screen-with-a-strea.md`
   - summary: Starting the client opens a single session view instead of a prompt loop: finished conversation is written once and stays readable in the terminal scrollback, the answer currently being produced appears progressively in a live area above the composer, and a status line shows whether the agent is working, finished or waiting for the user. The client never waits for a whole turn before showing anything.

   - blocked: needs the owner: 3 open question(s)
4. `20261130233039_provide-a-keyboard-composer-with-multili` Provide a keyboard composer with multiline input, cursor control and history
   - repo: code
   - spec: `docs/program/specs/20261130233039_provide-a-keyboard-composer-with-multili.md`
   - summary: The composer behaves like a real terminal editor: arrow keys move the cursor inside the text, multi-line messages are entered and sent deliberately, previously sent messages are recalled and searched, and a pasted or typed message of any length is accepted whole and never truncated or lost. This replaces the single line of input the product was criticised for.

   - blocked: needs the owner: 3 open question(s)
5. `20261130233039_show-the-agent-s-actions-and-tool-calls-` Show the agent's actions and tool calls in the session as they run
   - repo: code
   - spec: `docs/program/specs/20261130233039_show-the-agent-s-actions-and-tool-calls-.md`
   - summary: Every action the agent performs appears in the session when it starts, as a readable line naming what it acts on, and its outcome appears when it finishes, including failures. Repeated or bulky output collapses to a one-line summary and expands on demand, so the user can follow what the agent is doing and in which order without losing the conversation.

   - blocked: needs the owner: 3 open question(s)
6. `20261130233039_show-file-changes-as-diffs-and-let-the-u` Show file changes as diffs and let the user confirm them in the session
   - repo: code
   - spec: `docs/program/specs/20261130233039_show-file-changes-as-diffs-and-let-the-u.md`
   - summary: When the agent proposes a change to a file, the session shows it as a diff with added and removed lines distinguished, and the user accepts or rejects it from the keyboard without leaving the session. Rejected changes are reported back as rejected, and the pending change is always visible while the user decides.

   - blocked: needs the owner: 3 open question(s)
7. `20261130233039_render-answers-as-formatted-markdown-wit` Render answers as formatted markdown with highlighted code
   - repo: code
   - spec: `docs/program/specs/20261130233039_render-answers-as-formatted-markdown-wit.md`
   - summary: Answers are shown as formatted text rather than raw markup: headings, lists, tables, emphasis and fenced code blocks with syntax highlighting, and inline code distinguished from prose. Partially received blocks render sensibly while streaming, and on a terminal without colour support the same text stays complete and readable as plain text.

   - blocked: needs the owner: 3 open question(s)
8. `20261130233039_interrupt-the-agent-and-continue-the-con` Interrupt the agent and continue the conversation from the keyboard
   - repo: code
   - spec: `docs/program/specs/20261130233039_interrupt-the-agent-and-continue-the-con.md`
   - summary: The user can stop a running answer from the keyboard, keep what was already shown as an interrupted turn in the session history, and carry on typing; a message sent while the agent is working is held, visibly queued, and delivered when the current turn ends without being dropped. The session never blocks input for the duration of a turn.

   - blocked: needs the owner: 3 open question(s)
