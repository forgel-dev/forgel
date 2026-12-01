# Plan: Forgel Code: interactive agent environment with Claude Code-level functionality — a terminal client over the Forgel engine that behaves like Claude Code rather than a console wrapper around line-based request/response.

- Plan: `20261201121303_forgel-code-interactive-agent-environmen`
- Project: `forgel-1d2bf685`
- Created: 2026-12-01T12:30:12+00:00
- Tasks: 7

## Notes

Both repositories are already in the project graph (main = engine, code = client), so none is created or added. The owner's latest decision allows the engine to change in this release when the client cannot deliver the behaviour alone; that resolves the open question that blocked the release, and it is why two engine tasks come first. Ordering: a thin client cannot invent streaming, interruption or a confirmation gate, and the engine owns the model, sandbox, QA and commit, so the live session and the change proposal land in main before client work; the client then grows in cohesive layers — interactive session core, visible actions, in-session diff confirmation, marked-up replies, durable transcript. Partial work from the cancelled attempts in code stays in that repository and belongs to the client tasks that own it: each client task starts from the current tree and completes or reconciles it rather than adding a second implementation. The pending tasks of the blocked release are superseded by this set; every behaviour they named (streaming session, actions, diffs, markdown) is covered here. Since a terminal UI has no standard test harness, each client task's specification carries its real-interface check in a real terminal session, the project e2e stays as declared and the scripted one-shot path must keep working. Documentation (README, CHANGELOG) is review-only inside the task that changes behaviour; no task adds or accepts a test that reads a document. Acceptance anchor: a result where the dialogue is single-threaded, input is single-line, or actions, diffs and markup are not rendered is not the requested product. Pareto scope is live dialogue, keyboard editing, tool calls, diffs, markdown and history; themes, plugin panes, remote or multi-user sessions are out of scope. Versions and tags are assigned by the runtime, never promised by a task.

## Release review

The release review found the set sufficient. Covered requirements: 12.

## Repositories

- none

## Backlog

1. `20261201123012_stream-one-interactive-session-s-work-fr` Stream one interactive session's work from the engine as ordered events
   - repo: main
   - spec: `docs/program/specs/20261201123012_stream-one-interactive-session-s-work-fr.md`
   - summary: The engine serves a long-lived interactive session for one repository: a caller opens the session, sends a user message, and receives the request's work as it happens — assistant text arriving incrementally, every action the agent takes with what it acted on and whether it succeeded, and a final completion or failure — and the caller can interrupt a running request and receive an unambiguous interrupted outcome. This is the foundation of the terminal client: without a live session the client can only show one completed reply and cannot be an agent environment.

2. `20261201123012_propose-a-session-request-s-file-changes` Propose a session request's file changes and apply them only after confirmation
   - repo: main
   - spec: `docs/program/specs/20261201123012_propose-a-session-request-s-file-changes.md`
   - summary: The engine presents the file changes a session request intends to make as a reviewable proposal, keeps the session open while the owner decides, applies the changes only on an explicit confirmation, and reports a rejection as a normal outcome with the session continuing. The client needs this to show and confirm diffs inside the session while the engine keeps ownership of the sandbox and the commit.

3. `20261201123012_open-a-keyboard-driven-interactive-termi` Open a keyboard-driven interactive terminal session with independent input and output
   - repo: code
   - spec: `docs/program/specs/20261201123012_open-a-keyboard-driven-interactive-termi.md`
   - summary: Launching the client opens an interactive terminal session instead of the one-shot command wrapper: the prompt responds to arrow keys, cursor movement, editing, input history, multi-line entry and pasted blocks without a length limit, while the agent's replies stream into a scrollback area that does not block the prompt, the current state stays visible, a running request can be interrupted, and a message typed during a run is queued and sent when the current reply ends. This is the core of the Claude Code-level environment the owner asked for.

4. `20261201123012_show-the-agent-s-actions-and-tool-calls-` Show the agent's actions and tool calls with their results in the session
   - repo: code
   - spec: `docs/program/specs/20261201123012_show-the-agent-s-actions-and-tool-calls-.md`
   - summary: Every action the agent performs during a request appears in the session in the order it happens, with what it acted on and whether it succeeded, updated as the run proceeds and kept in the scrollback, so the owner sees the agent's work rather than only the final answer.

5. `20261201123012_show-proposed-file-changes-as-diffs-and-` Show proposed file changes as diffs and confirm them inside the session
   - repo: code
   - spec: `docs/program/specs/20261201123012_show-proposed-file-changes-as-diffs-and-.md`
   - summary: When the agent proposes file changes, the session shows them as per-file diffs with the additions and removals, and the owner accepts or rejects the proposal from inside the session; the decision is reported to the engine and the session continues with an unambiguous outcome. This keeps the review loop in the terminal client instead of a separate command.

6. `20261201123012_render-streamed-replies-as-marked-up-tex` Render streamed replies as marked-up text with highlighted code
   - repo: code
   - spec: `docs/program/specs/20261201123012_render-streamed-replies-as-marked-up-tex.md`
   - summary: Replies streamed into the session read as formatted text: headings, lists, tables, emphasis and inline code display as markup, fenced code blocks are highlighted, and the formatting holds while the reply streams in and in the scrollback. This is the reading experience expected from a Claude Code-level client rather than raw text.

7. `20261201123012_keep-a-durable-session-transcript-and-co` Keep a durable session transcript and continue the dialogue in the same context
   - repo: code
   - spec: `docs/program/specs/20261201123012_keep-a-durable-session-transcript-and-co.md`
   - summary: The session keeps a transcript that survives a client restart and can be scrolled back and continued in the same context; a reply interrupted by the owner stays in the transcript marked as interrupted, and returning to the session restores the conversation rather than starting over. Without this the client is again a stream of one-off requests.

