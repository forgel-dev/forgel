# Task Spec: Release audit: Launching the installed terminal client in a repository must, in one continuous

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: Launching the installed terminal client in a repository must, in one continuous |
| Project | — |
| Task | `20261202055601_release-audit-launching-the-installed-te` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T05:58:47+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code has been judged so far from tests of its internal parts, while the owner's requirement is a continuously running interactive terminal agent environment over the engine: a reply seen while it is produced, typing and interrupting during the run, visible actions and file-change diffs decided inside the session, marked-up replies, and a conversation that survives a restart. Without a task that establishes these behaviours from observed use of the installed client, the release can pass on test evidence while the owner still receives a console wrapper around one request and one answer.

**Outcome:** Launching the installed client inside a project repository yields one continuous session in which the reply is seen while it is produced, typing, scrolling and interrupting work during the run, each agent action appears in order with its target and result, a file change appears as a diff decided inside the session, replies appear as marked-up text, and after a restart the earlier conversation is visible and continues in the same context. Each of these is established from a short, bounded observation of the delivered client, and anything that today exists only behind tests of internal parts has been completed so that it is present in a real session.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, comparable to the reference terminal agent product at the 20/80 level: a real working slice of that product's behaviour, not the roughly one percent delivered by earlier console iterations. The client stays a thin interface: the engine keeps the model, the sandbox, independent QA, review and release control, and the script-facing command surface of the engine stays. In this release the engine may be changed where required, but this repository must deliver its own side of the environment on its own.

## User Experience

The owner starts the client in a repository and stays in a single terminal session. The answer grows on screen while it is produced; the owner reads it, scrolls, keeps typing the next message, and can interrupt or refine without waiting for the answer to finish. Conversation history, the current answer, work state and the input line occupy separate areas that do not overwrite each other. The input line behaves like a real terminal application: arrow keys and cursor movement, editing at any position, recalled history, multiline entry, and pasting large blocks without truncation. Actions appear in the order they happen with their target and result; file changes appear as readable diffs confirmed or discarded inside the session; replies show headings, lists, emphasis, code and tables as formatted text rather than raw characters. After restarting the client the earlier conversation is visible and the next message continues it. An engine that is missing, older than supported, failing, slow or unreadable does not end the session: the session says what happened and what to do next and keeps accepting input.

## Roadmap

—

## Goals

- Deliver one continuous interactive session of the installed client inside a project repository, with the reply visible while it is produced and typing, scrolling and interrupting available during the run.
- Provide a real terminal input surface with cursor movement, editing, recalled history, multiline entry and unbounded paste.
- Keep conversation history, current reply, work state and input line as separate, non-overwriting areas with usable scrolling back.
- Make every agent action visible in order with its target, state and result, and make file changes readable as diffs decided inside the session.
- Render replies as marked-up text with formatted headings, lists, emphasis, code, tables and quotes.
- Persist the conversation so a restart shows the earlier dialogue and continues it in the same context.
- Keep the session open and explanatory when the engine is missing, too old, failing, slow or unreadable.
- Establish these behaviours from bounded observation of the delivered client rather than from tests of internal parts, completing inside this repository whatever is only reachable that way today.

## Non-Goals

- A pixel-identical reproduction of the reference product's screen; the requirement is behavioural comparability at the agreed slice.
- A minimal one-line console or a single request-answer flow; that outcome is explicitly rejected and fails acceptance.
- Moving model access, sandbox execution, independent QA, review or release approval into the client.
- Removing or changing the script-facing command surface of the engine.
- Feature parity beyond the agreed slice in this release.
- Rebuilding the engine without need, or making engine work a precondition of this repository's acceptance.
- The cancelled machine-readable-failure work, which is not part of this release.
- Slash commands, subagents, external tool-protocol integration, mouse support and other advanced features of the reference product, which are deferred.
- Automated checks that read documentation text; instructions are judged by reading them.
- Assigning versions, tagging, publishing or deploying; the runtime owns release actions.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin interface over the engine's parameterised commands; it does not call the model, read project files or run checks, and model access, sandbox, independent QA, review and release approval stay in the engine. | User decision log, D-002 (user, 2026-11-16 18:31) |
| — | D-003: The script-facing parameterised command surface stays in the engine; the separate client replaces the interactive chat mode. | User decision log, D-003 (user, 2026-11-16 18:31) |
| — | D-004: The client's working name is Forgel Code, installed as a Python client following a Pareto 20/80 scope and depending on nothing from the engine's internals. | User decision log, D-004 (user accepted the proposal, 2026-11-16 18:34) |
| — | D-008: Rework Forgel Code into a full interactive agent environment of the reference product's kind; the existing console utility with one input-output stream is explicitly rejected. | User decision log, D-008 (owner statement) |
| — | D-009: The 20/80 requirement means a real slice of the reference product's functionality, not the approximately one percent delivered by prior console iterations. | User decision log, D-009 (owner statement) |
| — | D-010: The client must provide non-linear input and output, keyboard handling such as arrows, unlimited input length and markdown highlighting. | User decision log, D-010 (owner statement) |
| — | D-011: The agent dialogue must show tool calls and actions, diffs, markdown-highlighted replies and context and history, and must not be a single-threaded input-output loop. | User decision log, D-011 (owner statement) |
| — | D-012: Forgel Code is a thin interface client over the engine; the parameterised engine command line remains and the chat mode is what gets replaced. | User decision log, D-012 (owner statement) |
| — | D-013: The client lives in a second public repository named `code` in the same organisation as the engine, `forgel-dev`. | User decision log, D-013 (owner statement) |
| — | D-014: The owner agreed to the split in which the engine keeps the command surface, the client is installed as `forgel-code`, and the client does not import engine internals. | User decision log, D-014 (owner statement) |
| — | D-015: The previously invented machine-readable-failures requirement is cancelled; the owner's feature description is the source of truth. | User decision log, D-015 (owner statements) |
| — | D-016: The blocked release must be replanned, repeatedly if necessary, into ordered independently verifiable tasks rather than left as one oversized task. | User decision log, D-016 (owner statements) |
| — | D-017: The engine may be changed in this release if that is required to deliver the required environment. | User decision log, D-017 (owner statement) |

## Functional Requirements

- **FR-1**: R1. Launching the installed client inside a project repository opens one continuous session for that repository; a free-text message typed there reaches the engine with its wording unchanged, and the reply is displayed progressively so that partial content becomes visible before the reply is complete.
- **FR-2**: R2. While a reply is being produced, the session keeps accepting typing, cursor movement and scrolling, and a message submitted during that run is accepted and answered after the current reply finishes, without being dropped, merged or replaced.
- **FR-3**: R3. A run in progress can be interrupted from the session; the interrupted reply stays visible and marked as interrupted, and the session accepts the next message afterwards.
- **FR-4**: R4. The input line supports placing and moving the cursor with arrow keys, editing at any position within the line including inserting and deleting in the middle, and recalling previously submitted messages, including while the agent is working.
- **FR-5**: R5. A multiline message and a pasted block of several thousand characters reach the engine complete and unchanged, and no length limit truncates, silently shortens or rejects a message.
- **FR-6**: R6. Conversation history, the current reply, work state and the input line occupy separate areas that never overwrite one another; scrolling back through the conversation works while the agent is working, and the input line stays usable during that scroll.
- **FR-7**: R7. A reply containing headings, lists, emphasis, inline code, fenced code blocks, tables and quotes is displayed with those elements formatted and code visually distinguished from prose, with the corresponding raw markup characters not shown in their place.
- **FR-8**: R8. Every action the agent performs during a reply is shown in the session in the order it occurs, each with what it targets, its state while it runs and its result, rather than only a final summary of what was done.
- **FR-9**: R9. A file-changing action is shown as a diff whose added and removed content are distinguishable; the decision to apply or discard it is taken inside the session, and the outcome shown after the decision matches the decision taken.
- **FR-10**: R10. After the client is closed and started again in the same repository, the earlier conversation is visible and a new message continues it in the same context.
- **FR-11**: R11. When the engine is missing, older than the client supports, refusing, timing out or returning something unreadable, the session stays open, states what happened and what to do next, and continues to accept input.
- **FR-12**: R12. Each behaviour in R1 to R11 is present in the delivered, installed client during a session with an engine that is actually available; where a listed behaviour is reachable today only through tests of internal parts, the client is completed until the behaviour appears in that session rather than only in test output.
- **FR-13**: R13. A fresh session of the delivered client presents the whole core loop — live dialogue, terminal input, visible actions, in-session diff decisions, marked-up replies and persisted context — as one interactive environment at the agreed slice of the reference product's behaviour, and never falls back to a request-answer console or to a series of separate one-shot invocations.

## User Stories

- As the owner, I want to launch the installed client in a repository and hold one continuous conversation with the agent so that working with Forgel feels like a real terminal agent environment rather than a request-answer console.
- As the owner, I want the reply to grow on screen while I keep typing, scrolling and able to interrupt, so that I am not blocked waiting for the answer to finish.
- As the owner, I want to type and paste freely with real keyboard editing and multiline input, so that I never lose or truncate what I wrote.
- As the owner, I want to see which actions the agent performs and in what order, so that I can follow and judge the work while it happens.
- As the owner, I want file changes presented as diffs that I confirm or discard inside the session, so that I stay in control of what changes.
- As the owner, I want replies formatted as marked-up text with readable code and tables, so that long answers are legible.
- As the owner, I want to restart the client and continue the same conversation, so that work is not lost between sessions.
- As the owner, I want the session to stay open and explain itself when the engine is missing or failing, so that a broken dependency never leaves me at a dead prompt.

## Acceptance Criteria

- **AC-1**: A1. Starting the installed client inside a project repository and submitting a message shows the reply appearing while it is still being produced, before it is complete. Check: review of a short recorded observation of a delivered session.
- **AC-2**: A2. With a reply in progress, typed input, cursor movement and scrolling all work, and a message submitted during the run is answered afterwards with its text unchanged. Check: review of a short recorded observation of a delivered session.
- **AC-3**: A3. A run in progress can be interrupted from the session; the interrupted reply remains visible and marked as interrupted, and the next message is accepted in the same session. Check: review of a short recorded observation of a delivered session.
- **AC-4**: A4. Arrow keys move the cursor within the input line, editing works at the cursor position, and previously submitted messages can be recalled. Check: review of a short recorded observation of a delivered session.
- **AC-5**: A5. A multiline message and a pasted block of several thousand characters arrive at the engine complete and unchanged. Check: review of a short recorded observation of a delivered session.
- **AC-6**: A6. Conversation history, the current reply, work state and the input line stay in separate areas and none is overwritten by another; history can be scrolled while the agent works and the input line keeps accepting text. Check: review of a short recorded observation of a delivered session.
- **AC-7**: A7. A reply containing a heading, a list, emphasis, an inline code span, a fenced code block, a table and a quote is displayed with those elements formatted and code visually distinguished, not as raw markup characters. Check: review of a short recorded observation of a delivered session.
- **AC-8**: A8. During a reply, each action is shown in the order it happened with its target, its running state and its result. Check: review of a short recorded observation of a delivered session.
- **AC-9**: A9. A file-changing action appears as a diff with added and removed content distinguishable, the apply-or-discard decision is taken inside the session, and the reported outcome matches the decision. Check: review of a short recorded observation of a delivered session.
- **AC-10**: A10. After closing and restarting the client in the same repository, the earlier conversation is visible and a new message continues it in the same context. Check: review of a short recorded observation of a delivered session.
- **AC-11**: A11. With the engine missing, older than supported, failing, timing out or returning unreadable content, the session stays open, states what happened and what to do next, and still accepts input. Check: review of a short recorded observation of a delivered session.
- **AC-12**: A12. A fresh session of the delivered client reads and behaves as one interactive agent environment at the agreed slice, not as a request-answer console. Check: review of the delivered session behaviour.
- **AC-13**: A13. Each behaviour above is established from one bounded observation of the delivered client with an available engine, and not from test output of internal parts or from reading the whole change set. Check: review of the evidence offered for each behaviour.
- **AC-14**: A14. Nothing beyond the client and an available engine is needed for the owner to see the listed behaviours: one launch in a project repository exposes them, with no separate harness or repository-side setup. Check: review of the delivered session behaviour.

## Work Packages

### 1. Live reply in one continuous session
- R1. Launching the installed client inside a project repository opens one continuous session for that repository; a free-text message typed there reaches the engine with its wording unchanged, and the reply is displayed progressively so that partial content becomes visible before the reply is complete.
- R2. While a reply is being produced, the session keeps accepting typing, cursor movement and scrolling, and a message submitted during that run is accepted and answered after the current reply finishes, without being dropped, merged or replaced.
- R3. A run in progress can be interrupted from the session; the interrupted reply stays visible and marked as interrupted, and the session accepts the next message afterwards.
- A1. Starting the installed client inside a project repository and submitting a message shows the reply appearing while it is still being produced, before it is complete. Check: review of a short recorded observation of a delivered session.
- A2. With a reply in progress, typed input, cursor movement and scrolling all work, and a message submitted during the run is answered afterwards with its text unchanged. Check: review of a short recorded observation of a delivered session.
- A3. A run in progress can be interrupted from the session; the interrupted reply remains visible and marked as interrupted, and the next message is accepted in the same session. Check: review of a short recorded observation of a delivered session.

### 2. Terminal input surface
- R4. The input line supports placing and moving the cursor with arrow keys, editing at any position within the line including inserting and deleting in the middle, and recalling previously submitted messages, including while the agent is working.
- R5. A multiline message and a pasted block of several thousand characters reach the engine complete and unchanged, and no length limit truncates, silently shortens or rejects a message.
- A4. Arrow keys move the cursor within the input line, editing works at the cursor position, and previously submitted messages can be recalled. Check: review of a short recorded observation of a delivered session.
- A5. A multiline message and a pasted block of several thousand characters arrive at the engine complete and unchanged. Check: review of a short recorded observation of a delivered session.

### 3. Separate screen areas and scrollback
- R6. Conversation history, the current reply, work state and the input line occupy separate areas that never overwrite one another; scrolling back through the conversation works while the agent is working, and the input line stays usable during that scroll.
- A6. Conversation history, the current reply, work state and the input line stay in separate areas and none is overwritten by another; history can be scrolled while the agent works and the input line keeps accepting text. Check: review of a short recorded observation of a delivered session.

### 4. Marked-up replies
- R7. A reply containing headings, lists, emphasis, inline code, fenced code blocks, tables and quotes is displayed with those elements formatted and code visually distinguished from prose, with the corresponding raw markup characters not shown in their place.
- A7. A reply containing a heading, a list, emphasis, an inline code span, a fenced code block, a table and a quote is displayed with those elements formatted and code visually distinguished, not as raw markup characters. Check: review of a short recorded observation of a delivered session.

### 5. Visible action trail
- R8. Every action the agent performs during a reply is shown in the session in the order it occurs, each with what it targets, its state while it runs and its result, rather than only a final summary of what was done.
- A8. During a reply, each action is shown in the order it happened with its target, its running state and its result. Check: review of a short recorded observation of a delivered session.

### 6. File-change diffs decided in session
- R9. A file-changing action is shown as a diff whose added and removed content are distinguishable; the decision to apply or discard it is taken inside the session, and the outcome shown after the decision matches the decision taken.
- A9. A file-changing action appears as a diff with added and removed content distinguishable, the apply-or-discard decision is taken inside the session, and the reported outcome matches the decision. Check: review of a short recorded observation of a delivered session.

### 7. Conversation continues after restart
- R10. After the client is closed and started again in the same repository, the earlier conversation is visible and a new message continues it in the same context.
- A10. After closing and restarting the client in the same repository, the earlier conversation is visible and a new message continues it in the same context. Check: review of a short recorded observation of a delivered session.

### 8. Session survives engine trouble
- R11. When the engine is missing, older than the client supports, refusing, timing out or returning something unreadable, the session stays open, states what happened and what to do next, and continues to accept input.
- A11. With the engine missing, older than supported, failing, timing out or returning unreadable content, the session stays open, states what happened and what to do next, and still accepts input. Check: review of a short recorded observation of a delivered session.

### 9. Delivered behaviour established from bounded observation
- R12. Each behaviour in R1 to R11 is present in the delivered, installed client during a session with an engine that is actually available; where a listed behaviour is reachable today only through tests of internal parts, the client is completed until the behaviour appears in that session rather than only in test output.
- R13. A fresh session of the delivered client presents the whole core loop — live dialogue, terminal input, visible actions, in-session diff decisions, marked-up replies and persisted context — as one interactive environment at the agreed slice of the reference product's behaviour, and never falls back to a request-answer console or to a series of separate one-shot invocations.
- A12. A fresh session of the delivered client reads and behaves as one interactive agent environment at the agreed slice, not as a request-answer console. Check: review of the delivered session behaviour.
- A13. Each behaviour above is established from one bounded observation of the delivered client with an available engine, and not from test output of internal parts or from reading the whole change set. Check: review of the evidence offered for each behaviour.
- A14. Nothing beyond the client and an available engine is needed for the owner to see the listed behaviours: one launch in a project repository exposes them, with no separate harness or repository-side setup. Check: review of the delivered session behaviour.

## Scope Boundaries

- One continuous interactive session launched in a project repository, with the reply visible while it is produced.
- Typing, scrolling and interrupting during a reply, and a message submitted mid-run answered afterwards.
- A terminal input surface with cursor movement, mid-line editing, recalled history, multiline entry, large pastes and no practical length limit.
- Separate non-overwriting screen areas for conversation history, current reply, work state and input line, with scrolling back available while the agent works.
- Markup rendering of replies: headings, lists, emphasis, inline code, fenced code blocks, tables and quotes, with code visually set apart.
- Chronological display of every agent action with its target, running state and result.
- File changes shown as diffs with distinguishable added and removed content, decided inside the session.
- Persistence of the conversation so a restart shows the earlier dialogue and continues it in the same context.
- Session survival with an explanatory message when the engine is missing, too old, refusing, slow or unreadable.
- Completing, inside this repository, any listed behaviour that today is reachable only through tests of internal parts, so that it appears in an observed session.
- A pixel-identical reproduction of the reference product's screen; the requirement is behavioural comparability at the agreed slice.
- A minimal one-line console or a single request-answer flow; that outcome is explicitly rejected and fails acceptance.
- Moving model access, sandbox execution, independent QA, review or release approval into the client.
- Removing or changing the script-facing command surface of the engine.
- Feature parity beyond the agreed slice in this release.
- Rebuilding the engine without need, or making engine work a precondition of this repository's acceptance.
- The cancelled machine-readable-failure work, which is not part of this release.
- Slash commands, subagents, external tool-protocol integration, mouse support and other advanced features of the reference product, which are deferred.
- Automated checks that read documentation text; instructions are judged by reading them.
- Assigning versions, tagging, publishing or deploying; the runtime owns release actions.

## Risks

- The central risk is repeating the previous failure and delivering another console wrapper or a slightly decorated request-answer loop; acceptance explicitly rejects that outcome.
- Progressive reply display, in-order action visibility and in-session diff confirmation may require the engine to emit content and events it does not yet emit; this task cannot change the engine, so part of the loop may stay unreachable until an engine-side change exists.
- Terminal work is regression-prone: raw input mode, paste handling, character width, resize and scrolling back can behave differently across terminal emulators.
- In-session diff confirmation may collide with the engine's own confirmation step and produce an ambiguous or doubled decision.
- Very long replies, many actions in one reply and long sessions can degrade responsiveness or make the interface hard to use.
- Evidence collection is the previous failure point: an unbounded or change-set-based review of this work already exhausted reviewer limits twice, so the bounded observation requirement must be met literally.
- The client and engine form an installed pair; if the engine found at start-up is missing or older than supported, the session shows a failure instead of the environment, which could be mistaken for a product defect.
- Installation and start-up integration, already released, can regress while the interactive surface is reworked.

## Open Questions

- None.

## Assumptions

- The agreed slice is the core daily loop named by the owner and the recorded feature description: live dialogue, terminal input, visible actions, diffs, marked-up replies and persisted context; slash commands, subagents, external tool-protocol integration and mouse support are deferred.
- Progressive display means content is rendered as it is received from the engine; where the engine delivers a reply in one piece, the session still shows that work is in progress while waiting and renders the reply on arrival, and the typing, scrolling and interrupting requirements hold either way.
- An interrupted reply remains in the session marked as interrupted, and a message submitted during a run is handled immediately after the current reply finishes with nothing lost, as previously decided and stated to the owner without objection.
- The conversation is stored by the client so a restart can show and continue it.
- Where the engine already asks for confirmation of a change, the session surfaces that decision rather than creating a second, competing one.
- Behaviour is judged from one bounded observation per behaviour rather than an open-ended inspection, because earlier reviews of this work failed on inspection limits.
- The combined engine-and-client installation was already released, so installation is not a prerequisite question for this task.
- Engine changes are permitted in this release by the owner's decision, yet this repository's acceptance is satisfied by its own delivered behaviour against an available engine.

## Related Documents

- docs/engine-contract.md
- CHANGELOG.md
- README.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the release-audit task: establishes the interactive session behaviours as delivered behaviour judged from bounded observation.
- 1.1.0 — rewritten for the planner's finding: requirements and acceptance regrouped into cohesive work packages of at most four acceptance criteria each; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; acceptance checks reduced to review of bounded observed behaviour, with no test command or automated check that reads documentation.
