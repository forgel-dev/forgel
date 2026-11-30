# Plan: Forgel Code: interactive agent environment with Claude Code-level functionality — a terminal client over the Forgel engine that behaves like Claude Code rather than a console wrapper around line-based request/response.

- Plan: `20261130205813_forgel-code-interactive-agent-environmen`
- Project: `forgel-1d2bf685`
- Created: 2026-11-30T21:20:16+00:00
- Tasks: 8

## Notes

Both repositories already exist in the project graph (main = engine, code = client), so nothing is created; the plan keeps every change inside one repository per task and orders work so the thin client never renders state the engine does not emit. First the engine must publish a live session event stream (assistant text deltas, tool calls and results, file changes, task and release state changes); without it a Claude Code-level experience is impossible, since the current engine contract only returns one final answer. Then the client gets its real input layer (raw-mode keyboard, cursor movement, multiline editing, history, unbounded paste), then live non-linear rendering with markdown/code highlighting, then visible tool calls and actions, then diffs with in-session confirmation, then durable session context and history. Carried-over partial work lives in the code repository already (key handling, editor, screen, markup, interactive and stream modules exist) and must be extended and wired, not rewritten from scratch; the cancelled tasks of the previous plan are folded into tasks 2-6 here. The engine's environment e2e already drives the client and stays green, but a terminal application needs a real terminal, so task 7 adds a pseudo-terminal driven scenario in the engine repository that fails with a non-zero result when the interactive behaviour regresses; unit tests are not a substitute and the plan never plans around that gate. Session documentation is last and text-only: it is judged by review and carries no test, per the project rule that forbids automated checks reading documentation. The escalated uncommitted installer changes reported by earlier release audits (install script hardening and its tests) belong to a different change set and are deliberately left out of this milestone.

## Release review

Skipped: the plan has blocked tasks that need a decision.

## Repositories

- none

## Backlog

1. `20261130212016_stream-a-live-interactive-session-from-t` Stream a live interactive session from the engine
   - repo: main
   - spec: `docs/program/specs/20261130212016_stream-a-live-interactive-session-from-t.md`
   - summary: The engine can serve one live session with the agent and emit its progress as a machine-readable event stream rather than a single final reply: assistant text as it is produced, tool calls with their arguments and results, file changes, and task and release state transitions. The client depends on this stream, so it comes first; without it no terminal client can show the agent's work while it answers.

   - blocked: the release requirements review failed: the release review did not return a verdict; model objects: []; output: 

<｜｜DSML｜｜ calls>
<｜｜DSML｜｜ invoke name="context_page">
</｜｜DSML｜｜ invoke>
</｜｜DSML｜｜ calls>
2. `20261130212016_open-an-interactive-terminal-session-wit` Open an interactive terminal session with full keyboard input
   - repo: code
   - spec: `docs/program/specs/20261130212016_open-an-interactive-terminal-session-wit.md`
   - summary: Running the client without arguments opens a session that owns the terminal: arrow keys move the cursor and recall history, text is edited in place, multi-line input and large pastes are accepted without any length limit, and a running turn can be interrupted. This replaces the line-based prompt that the previous iteration shipped and is the foundation the rendering tasks build on.

   - blocked: the release requirements review failed: the release review did not return a verdict; model objects: []; output: 

<｜｜DSML｜｜ calls>
<｜｜DSML｜｜ invoke name="context_page">
</｜｜DSML｜｜ invoke>
</｜｜DSML｜｜ calls>
3. `20261130212016_render-the-conversation-live-with-markdo` Render the conversation live with markdown and code highlighting
   - repo: code
   - spec: `docs/program/specs/20261130212016_render-the-conversation-live-with-markdo.md`
   - summary: The session keeps a single non-linear screen: the conversation history, the current answer streamed as it arrives, and an input line with working state are visible at once, the user can keep typing and scrolling while the agent answers, and markdown structure is rendered as formatted text instead of raw symbols. This delivers the readable, live dialogue the goal requires.

   - blocked: the release requirements review failed: the release review did not return a verdict; model objects: []; output: 

<｜｜DSML｜｜ calls>
<｜｜DSML｜｜ invoke name="context_page">
</｜｜DSML｜｜ invoke>
</｜｜DSML｜｜ calls>
4. `20261130212016_show-the-agent-s-actions-and-tool-calls-` Show the agent's actions and tool calls in the session
   - repo: code
   - spec: `docs/program/specs/20261130212016_show-the-agent-s-actions-and-tool-calls-.md`
   - summary: While the agent works, the session lists every action and tool call it performs in order, with its state and outcome, so the user sees what is being done rather than only the final text. This makes the agent's behaviour observable inside the client.

   - blocked: the release requirements review failed: the release review did not return a verdict; model objects: []; output: 

<｜｜DSML｜｜ calls>
<｜｜DSML｜｜ invoke name="context_page">
</｜｜DSML｜｜ invoke>
</｜｜DSML｜｜ calls>
5. `20261130212016_show-file-changes-as-diffs-and-confirm-t` Show file changes as diffs and confirm them in the session
   - repo: code
   - spec: `docs/program/specs/20261130212016_show-file-changes-as-diffs-and-confirm-t.md`
   - summary: File changes the agent proposes or performs are shown in the session as diffs that make additions and removals clear, and the user can confirm or decline from inside the session without leaving the dialogue. This gives the review step the interactive form the goal requires.

   - blocked: the release requirements review failed: the release review did not return a verdict; model objects: []; output: 

<｜｜DSML｜｜ calls>
<｜｜DSML｜｜ invoke name="context_page">
</｜｜DSML｜｜ invoke>
</｜｜DSML｜｜ calls>
6. `20261130212016_keep-the-session-context-and-history-acr` Keep the session context and history across restarts
   - repo: code
   - spec: `docs/program/specs/20261130212016_keep-the-session-context-and-history-acr.md`
   - summary: A session retains its dialogue, its context and its prior turns, so a user can scroll back through the conversation, close the client and return to the same conversation and continue the work in the same context instead of starting over.

   - blocked: the release requirements review failed: the release review did not return a verdict; model objects: []; output: 

<｜｜DSML｜｜ calls>
<｜｜DSML｜｜ invoke name="context_page">
</｜｜DSML｜｜ invoke>
</｜｜DSML｜｜ calls>
7. `20261130212016_gate-the-client-experience-end-to-end-in` Gate the client experience end to end in a real terminal
   - repo: main
   - spec: `docs/program/specs/20261130212016_gate-the-client-experience-end-to-end-in.md`
   - summary: The engine repository's environment check drives the installed client through a real terminal session and fails with a non-zero result when the interactive behaviour regresses: keyboard editing and history, streaming answers with formatted markup, visible actions and tool calls, and diff confirmation. Unit tests cannot stand in for this gate.

   - blocked: the release requirements review failed: the release review did not return a verdict; model objects: []; output: 

<｜｜DSML｜｜ calls>
<｜｜DSML｜｜ invoke name="context_page">
</｜｜DSML｜｜ invoke>
</｜｜DSML｜｜ calls>
8. `20261130212016_document-the-interactive-session` Document the interactive session
   - repo: code
   - spec: `docs/program/specs/20261130212016_document-the-interactive-session.md`
   - summary: The user-facing description of the client explains the session it now provides: what the user sees on screen, how input, history, scrolling and interruption behave, and how actions and file changes are confirmed. This is text judged by review and carries no automated check.

   - blocked: the release requirements review failed: the release review did not return a verdict; model objects: []; output: 

<｜｜DSML｜｜ calls>
<｜｜DSML｜｜ invoke name="context_page">
</｜｜DSML｜｜ invoke>
</｜｜DSML｜｜ calls>
