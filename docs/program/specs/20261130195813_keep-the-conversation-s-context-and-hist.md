# Task Spec: Keep the conversation's context and history

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the conversation's context and history |
| Project | — |
| Task | `20261130195813_keep-the-conversation-s-context-and-hist` |
| Plan | `20261130194202_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T19:58:13+00:00 |
| Source | Plan `20261130194202_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive client keeps the conversation only while it runs: closing it loses the dialogue, so every start feels like a first conversation, the owner cannot look back at what was said and done, cannot bring an earlier message back to edit and resend, and a session in one project can show a conversation that belongs to another. The session therefore works as a disposable exchange rather than as the owner's ongoing work with one project.

**Outcome:** The project's conversation is kept by the client and survives the client being closed: starting the client again in the same project shows the earlier exchanges in their original order, the next message continues that same conversation, the owner can read back through the earlier exchanges and return to the newest, earlier messages can be recalled into the input and sent again, and a dialogue of one project never appears in another project's session.

## Product Intent

Forgel Code is an interactive agent environment over the Forgel engine, comparable to the owner's named reference agent environment by the 20/80 principle, in which the owner works in one continuous session over a repository: the dialogue keeps its context, is saved, is visible when scrolled back, and continues later in the same context, including after a restart of the client. The engine stays as published; only the client is rebuilt.

## User Experience

The owner runs the client in a project, talks with the agent, closes the client and comes back later: the earlier exchange is on screen, the newest position is where reading continues, and the next sentence carries on the same conversation instead of starting over. The owner can move back through what was said and done earlier — questions, answers, the actions the agent performed with their results and the file changes — read it as it happened, come back to the newest content, bring an earlier message back into the input, edit it and send it again. Working in a different project shows a different conversation, and coming back to the first project shows its own dialogue as it was left.

## Roadmap

—

## Goals

- The dialogue of a project outlives the client process and is shown again on the next start.
- After a restart the next message continues the same conversation instead of opening a new one.
- The owner can read back through earlier exchanges, as they happened, and return to the newest content.
- Earlier messages can be recalled into the input, edited and sent again without losing the text being composed.
- Each project keeps its own conversation and never shows another project's exchanges.
- The whole conversation is retained, and neither its length nor a damaged last entry hides what came before.

## Non-Goals

- The live drawing of an answer while it is produced, the composed screen regions, the work state, markdown rendering, the on-screen display of actions during a live answer and the in-session diff confirmation belong to the other tasks of this milestone; this task changes how the conversation is kept and read back, not how a running answer is drawn.
- The multi-line keyboard input with cursor movement and input history belongs to another task of this milestone; this task only adds that earlier messages of the conversation can be brought back into that input.
- The engine is not changed and no new engine behaviour or engine release is required or depended on.
- The client's non-interactive command surface keeps its current behaviour.
- Searching across the conversation, exporting it, editing or deleting earlier exchanges, and sharing it beyond the owner's own machine are not included.
- Answering, planning, review, release and deployment stay where they are; the client keeps being a thin client and never composes or interprets the conversation itself.
- The comparison environment the owner named as a behavioural benchmark is a reference for the experience only and is not a runtime dependency: nothing in this task needs that product, its services or its installation, and it is not a blocking external dependency of this work.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client lives in its own public repository, in the same organization as the engine. | User decision log D-001 and D-005, User 2026-11-16 21:14 |
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log D-002, User 2026-11-16 18:31 |
| — | The engine keeps its base parameterized command line; the separate client replaces the interactive chat mode. | User decision log D-003, User 2026-11-16 18:31 |
| — | The client is a Python client installed as its own command, follows a Pareto 20/80 scope and imports nothing from the engine. | User decision log D-004, User accepted the proposal 2026-11-16 18:34 |
| — | Every client-facing operation is a parameterized engine command; the single free-text entry point is the engine's own free-text command, and the active project is an engine-side session. | User decision log D-007, User accepted the proposal 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: Dialogue persistence: the conversation the owner has with the agent in a project is kept beyond the life of the client process, and starting the client again in the same project shows the earlier exchanges in the order they happened, before the input line, so a restart does not open an empty conversation.
- **FR-2**: Survival of an abnormal end: a session that ends without a normal exit still leaves the exchanges that had already been shown; starting again shows them up to the point they were shown, and an unfinished or damaged last entry never hides the exchanges before it.
- **FR-3**: Continuation: a message sent after a restart is added after the earlier exchanges and is sent as a continuation of that same project conversation, so the agent answers in the context of that conversation rather than as the first message of a new one.
- **FR-4**: Reading back: the owner can move back through earlier exchanges of the conversation and read them, and while doing so the input stays present and usable for composing the next message.
- **FR-5**: Returning to the newest: from any earlier position the owner can return to the newest content, which shows everything that happened meanwhile, including exchanges and results that arrived while the owner was reading back.
- **FR-6**: Faithfulness of what is read back: the earlier exchanges are shown as they were shown when they happened and in the same order — the owner's messages, the agent's replies, the actions performed with their results, and the file changes — kept as shown, including any masking the session applied before showing them, and never summarised, shortened or rewritten.
- **FR-7**: Recall into the input: a message the owner sent earlier can be brought back into the input, including a message sent before the client was last closed; a recalled message can be edited and sent again, and moving past the newest recalled message restores the text the owner was already composing.
- **FR-8**: Per-project conversation: the conversation is kept for the project the owner works in, and a session in a different project shows that project's own conversation.
- **FR-9**: No mixing between projects: exchanges made in one project never appear in another project's conversation, and returning to a project — including after a restart — shows its conversation as it was left.
- **FR-10**: Extent of the conversation: every exchange of a project's conversation is retained for as long as that conversation exists, the earliest exchange stays reachable after the conversation grows long, and the size of the conversation never stops the session from working.

## User Stories

- As the owner, I want the conversation with my project to be there when I open the client again, so that I can continue yesterday's work instead of explaining it over.
- As the owner, I want to read back through what was said and done earlier in the conversation, so that I can see what the agent did and why before I decide what comes next.
- As the owner, I want to come back from reading earlier exchanges to the newest content, so that I never lose what the agent produced while I was looking away.
- As the owner, I want to bring back a message I sent earlier, edit it and send it again, so that a small correction does not mean retyping the whole request.
- As the owner, I want each project to keep its own conversation, so that work on one project never reads as if it belonged to another.
- As the owner, I want a crashed session to leave the conversation I already saw, so that an unexpected end does not cost me the record of what happened.

## Acceptance Criteria

- **AC-1**: Closing the client and starting it again in the same project shows, on screen, the exchanges made before the restart, in their original order and before the input line.
- **AC-2**: A session stopped without a normal exit leaves the exchanges already shown readable on the next start, and an unfinished or damaged last entry does not hide the exchanges before it.
- **AC-3**: A message sent after a restart is placed after the earlier exchanges and reaches the agent in the same project conversation the earlier exchanges belong to.
- **AC-4**: The reply that follows a restart reads as a continuation of that conversation rather than as the first answer of a new one.
- **AC-5**: The owner can move back through earlier exchanges of a conversation, those exchanges are displayed, and the input remains available for composing the next message.
- **AC-6**: Returning from an earlier position to the newest shows the newest content, including content that arrived while the owner was reading back.
- **AC-7**: After a restart the earlier exchanges show the owner's messages, the agent's replies, the actions with their results and the file changes in the order they happened, unchanged from what was shown while they happened.
- **AC-8**: An older exchange reads the same as it did when it was produced; it is not summarised, shortened or rewritten.
- **AC-9**: A message sent earlier, including one sent before the last restart, can be brought back into the input, edited and sent again.
- **AC-10**: Moving past the newest recalled message restores the text the owner was composing before recalling it.
- **AC-11**: In a second project the conversation shown contains only exchanges made in that project.
- **AC-12**: Returning to the first project, including after a restart, shows its conversation as it was left and none of the second project's exchanges.
- **AC-13**: After a long conversation the earliest exchange is still reachable and the session keeps working.
- **AC-14**: A restarted client reads as one continuing conversation with that project, not as a fresh conversation that happens to repeat earlier text.

## Work Packages

### 1. The conversation survives and continues
- Dialogue persistence: the conversation the owner has with the agent in a project is kept beyond the life of the client process, and starting the client again in the same project shows the earlier exchanges in the order they happened, before the input line, so a restart does not open an empty conversation.
- Survival of an abnormal end: a session that ends without a normal exit still leaves the exchanges that had already been shown; starting again shows them up to the point they were shown, and an unfinished or damaged last entry never hides the exchanges before it.
- Continuation: a message sent after a restart is added after the earlier exchanges and is sent as a continuation of that same project conversation, so the agent answers in the context of that conversation rather than as the first message of a new one.
- Closing the client and starting it again in the same project shows, on screen, the exchanges made before the restart, in their original order and before the input line.
- A session stopped without a normal exit leaves the exchanges already shown readable on the next start, and an unfinished or damaged last entry does not hide the exchanges before it.
- A message sent after a restart is placed after the earlier exchanges and reaches the agent in the same project conversation the earlier exchanges belong to.
- The reply that follows a restart reads as a continuation of that conversation rather than as the first answer of a new one.

### 2. Reading back through the conversation
- Reading back: the owner can move back through earlier exchanges of the conversation and read them, and while doing so the input stays present and usable for composing the next message.
- Returning to the newest: from any earlier position the owner can return to the newest content, which shows everything that happened meanwhile, including exchanges and results that arrived while the owner was reading back.
- Faithfulness of what is read back: the earlier exchanges are shown as they were shown when they happened and in the same order — the owner's messages, the agent's replies, the actions performed with their results, and the file changes — kept as shown, including any masking the session applied before showing them, and never summarised, shortened or rewritten.
- The owner can move back through earlier exchanges of a conversation, those exchanges are displayed, and the input remains available for composing the next message.
- Returning from an earlier position to the newest shows the newest content, including content that arrived while the owner was reading back.
- After a restart the earlier exchanges show the owner's messages, the agent's replies, the actions with their results and the file changes in the order they happened, unchanged from what was shown while they happened.
- An older exchange reads the same as it did when it was produced; it is not summarised, shortened or rewritten.

### 3. Bringing earlier messages back into the input
- Recall into the input: a message the owner sent earlier can be brought back into the input, including a message sent before the client was last closed; a recalled message can be edited and sent again, and moving past the newest recalled message restores the text the owner was already composing.
- A message sent earlier, including one sent before the last restart, can be brought back into the input, edited and sent again.
- Moving past the newest recalled message restores the text the owner was composing before recalling it.

### 4. One conversation per project
- Per-project conversation: the conversation is kept for the project the owner works in, and a session in a different project shows that project's own conversation.
- No mixing between projects: exchanges made in one project never appear in another project's conversation, and returning to a project — including after a restart — shows its conversation as it was left.
- In a second project the conversation shown contains only exchanges made in that project.
- Returning to the first project, including after a restart, shows its conversation as it was left and none of the second project's exchanges.

### 5. The whole conversation is kept
- Extent of the conversation: every exchange of a project's conversation is retained for as long as that conversation exists, the earliest exchange stays reachable after the conversation grows long, and the size of the conversation never stops the session from working.
- After a long conversation the earliest exchange is still reachable and the session keeps working.
- A restarted client reads as one continuing conversation with that project, not as a fresh conversation that happens to repeat earlier text.

## Scope Boundaries

- Keeping the dialogue of the project the owner works in, so it outlives the client process.
- Showing the earlier exchanges of that project when the client starts again, in the order they happened.
- Continuing the same conversation after a restart rather than opening a new one.
- Reading back through earlier exchanges of the dialogue and returning to the newest content, while the input stays usable.
- Recalling earlier messages of the conversation into the input, editing and sending them again, without losing the text already being composed.
- Keeping each project's dialogue separate, so switching projects switches the conversation.
- Retaining the whole conversation — nothing dropped or summarised as it grows.
- Surviving an abnormal end of the client and a damaged or unfinished last entry.
- The live drawing of an answer while it is produced, the composed screen regions, the work state, markdown rendering, the on-screen display of actions during a live answer and the in-session diff confirmation belong to the other tasks of this milestone; this task changes how the conversation is kept and read back, not how a running answer is drawn.
- The multi-line keyboard input with cursor movement and input history belongs to another task of this milestone; this task only adds that earlier messages of the conversation can be brought back into that input.
- The engine is not changed and no new engine behaviour or engine release is required or depended on.
- The client's non-interactive command surface keeps its current behaviour.
- Searching across the conversation, exporting it, editing or deleting earlier exchanges, and sharing it beyond the owner's own machine are not included.
- Answering, planning, review, release and deployment stay where they are; the client keeps being a thin client and never composes or interprets the conversation itself.
- The comparison environment the owner named as a behavioural benchmark is a reference for the experience only and is not a runtime dependency: nothing in this task needs that product, its services or its installation, and it is not a blocking external dependency of this work.

## Risks

- A conversation that grows without limit may make a long session slow to start or slow to read back; the owner must still reach the earliest exchange and keep working.
- Keying the conversation by project leaves the no-project case ambiguous: a wrong choice would show one working location's conversation in another, or mix two locations into one.
- Recall from the kept conversation and the input history of the current run may disagree and confuse the owner if they are allowed to hold different sets of messages.
- Content the owner would not want kept can land in the saved conversation once it has been shown, and the engine may resend the same exchange, so a kept conversation can grow with duplicates.
- The other capabilities of this milestone are delivered by sibling tasks; if one of them changes how exchanges are produced, the kept conversation must still read them faithfully.
- The reference environment the owner named is described only in general terms by the owner's own list of expected behaviour; if that list later proves narrower or wider than intended, the readback and continuation behaviour specified here may need to be revisited.

## Open Questions

- None.

## Assumptions

- The conversation belongs to the project the session works in. While no project has been selected, the conversation belongs to the owner's current working location, so two unrelated locations do not share one conversation, and a later selection of a project gives that project its own conversation.
- A restart means the client process ends and a new one starts; the terminal window itself is not preserved, so everything the owner must see again comes from the kept conversation.
- Recall reaches the whole kept conversation of that project, not only the messages of the current run, and it stays consistent with the input history the owner already uses within one run.
- What is kept is what the session showed, so content the session masked before showing stays masked when it is read back.
- The owner's existing non-interactive commands keep their current behaviour and their output is not added to the conversation unless it is part of the dialogue.
- The conversation is kept without an upper size limit in this task; if a very long conversation ever slows the session, that is a defect to fix, not a reason to shorten the owner's history.
- The reference environment the owner named is a behavioural benchmark for the experience this milestone delivers; the criteria here are observable against the client's own session and the engine's own reports, so nothing in this task requires that product to be present.

## Related Documents

- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for this task: the project's conversation is kept and continued across restarts, readable back and forward, with earlier messages recallable, separate per project and retained whole.
- 1.1.0 — Grouped the requirements and acceptance criteria into five cohesive work packages of at most four acceptance criteria each; removed the reference environment's product name from risks and assumptions and stated explicitly that the named benchmark is not a blocking external dependency of this task.
- 1.2.0 — Gave every work package an explicit title, removed the automated-check annotations from the acceptance criteria so they state observable outcomes only, and kept each package within the four-criterion limit.
- 1.3.0 — Removed the artifact-language constraint that carried a process term; the remaining constraints state product behaviour only.
