# Task Spec: Keep the session transcript and render replies as formatted markdown

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the session transcript and render replies as formatted markdown |
| Project | — |
| Task | `20261201103656_keep-the-session-transcript-and-render-r` |
| Plan | `20261201100841_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T10:36:56+00:00 |
| Source | Plan `20261201100841_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive client prints the agent's reply as raw characters and keeps no visible conversation, so even a session that works starts empty and reads as a console wrapper. The owner cannot see what was already discussed, cannot return to a conversation after closing the terminal, and cannot read a reply that contains structure — headings, lists, code, tables — because it arrives as plain text. Earlier attempts were rejected for exactly this console-level experience, so a restoreable conversation and a formatted presentation must exist before the later surfaces (actions, diffs, screen layout) can be judged.

**Outcome:** A session opens with the earlier turns of that same conversation already visible, keeps adding every new turn in order, and shows each agent reply as formatted markdown with visually distinguished, highlighted code while the reply is still arriving. An interrupted reply stays in the conversation marked as interrupted, text submitted during an answer is never lost and is handled right after it, and a restart shows the same conversation and continues it.

## Product Intent

The client must be a genuine interactive agent environment comparable to the reference terminal agent product on the agreed 20/80 slice, not a one-stream ask-answer console. This task delivers the two things that make a session readable as a conversation: an ordered conversation that survives restarts, and formatted markdown replies with highlighted code, both present while the reply is produced.

## User Experience

The owner opens the client in a project directory and immediately sees the earlier conversation of that session, with old replies still formatted rather than as raw markup. As the agent answers, the reply takes shape on screen as marked-up text — a heading, a list, emphasis, inline code, a highlighted code block, a table, a quote — and the owner can keep typing, scroll the history, or interrupt. If they interrupt, the partial reply stays where it is with a visible mark saying it was interrupted. Anything typed while the agent was working is kept and handled next, without retyping. After closing and reopening the client, the same conversation is on screen and a new message continues it.

## Roadmap

—

## Goals

- Open a session in context: the earlier conversation of that session is on screen before the owner types anything.
- Keep the conversation complete and ordered during a run and across a restart.
- Read agent replies as marked-up text with highlighted code while they are still arriving.
- Keep an interrupted reply in the conversation, marked as interrupted, and never lose text submitted during an answer.
- Deliver the conversation and markdown presentation with concrete, bounded evidence that is not a console wrapper.

## Non-Goals

- A pixel-identical copy of the reference product's screen; the benchmark is behavioural comparability.
- Displaying tool calls and agent actions, and displaying proposed changes as confirmable diffs; those are separate surfaces.
- The keyboard editor, multi-region screen composition and scrollback mechanics beyond what presenting the conversation requires.
- Letting the interactive client access the model, inspect the project or run checks itself; those stay with the harness that performs the work.
- Removing or changing the non-interactive, scripted way of using the product.
- Storage formats, storage location, highlighting technique or any other technical design decision.
- Full feature parity with the reference product beyond the agreed 20/80 slice.
- Rewriting, summarizing or translating reply content in the interest of presentation.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002 — The client is a thin UI over the harness; it does not access the model, inspect project files or run checks itself. | User decision log, 2026-11-16 18:31 |
| — | D-009 — The 20/80 requirement means a real slice of the reference product's functionality, not the roughly 1% delivered by earlier console iterations. | User decision log (owner statement recorded in the request) |
| — | D-010 — Non-linear input/output, keyboard handling such as arrows, no limit on input length, and markdown highlighting in replies are required. | User decision log (owner statement recorded in the request) |
| — | D-011 — The dialog must show tool calls and actions, diffs, markdown-highlighted replies and context/history, and must not be a single-threaded input-output loop. | User decision log (owner statement recorded in the request) |
| — | D-012 — The client is a thin UI client over the harness; non-interactive scripted use of the product stays, and the interactive chat mode is what the client replaces. | User decision log (owner statement recorded in the request) |
| — | D-015 — The previously invented machine-readable-failures requirement is cancelled; the owner's feature document is the source of truth. | User decision log |
| — | D-016 — The blocked release is replanned into ordered, independently verifiable tasks rather than left as one oversized task. | User decision log |
| — | D-017 — The harness may be changed in this release if required; this task needs no such change and consumes the reporting the harness already produces. | User decision log |

## Functional Requirements

- **FR-1**: Conversation continuity — starting a session where that conversation already has turns shows those turns, in their original order, before a new message is accepted.
- **FR-2**: Conversation continuity — a restored agent reply is still displayed as formatted text, with its markup interpreted and its code highlighted, not as raw markup characters.
- **FR-3**: Conversation continuity — every new exchange is added to the conversation at the position it happened, and what the owner sees during a run matches the conversation shown at the next start: no duplicated, missing or reordered turns.
- **FR-4**: Conversation continuity — a message sent after a restart continues the same conversation: exactly one new owner turn and the reply to it are added, with earlier turns unchanged.
- **FR-5**: Interruption and waiting input — when the owner interrupts an arriving reply, that reply stays in the conversation at its position, is visibly marked as interrupted, and the content received before the interruption remains readable.
- **FR-6**: Interruption and waiting input — text the owner submits while a reply is still arriving is kept whole, without loss or truncation, and is handled as the next message immediately after that reply completes or is interrupted, appearing after it in submission order.
- **FR-7**: Interruption and waiting input — the interrupted mark and any accepted waiting message survive a restart: the interrupted turn is still shown as interrupted and an accepted message is not silently dropped.
- **FR-8**: Markdown presentation — agent replies are displayed as formatted markdown: headings, bulleted and numbered lists, bold and italic emphasis, inline code, fenced code blocks, tables and block quotes appear as marked-up text rather than raw characters.
- **FR-9**: Markdown presentation — fenced code blocks are visually distinguished from surrounding prose and their content is highlighted according to the language declared for the block; a block with no declared or unknown language still appears as a clearly distinguished code block.
- **FR-10**: Markdown presentation — tables are laid out with aligned readable columns at ordinary terminal widths, and quoted passages are visibly set apart from the surrounding text.
- **FR-11**: Rendering fidelity — the reply's wording, code and data are shown as delivered: markup is interpreted, but nothing is rewritten, summarized, translated, added or dropped.
- **FR-12**: Rendering robustness — malformed or unsupported markup degrades safely: unbalanced constructs are closed at the end of the reply, emphasis and heading markers do not appear literally in the formatted output, and no reply content can break the screen or the input line.
- **FR-13**: Rendering while the reply arrives — the formatted presentation appears while the reply is still arriving, so a rendered heading, list or code block is visible before the reply is complete.
- **FR-14**: Rendering while the reply arrives — formatted lines already shown for an arriving reply keep their text while later content arrives, apart from the completion of the construct currently being received.
- **FR-15**: Rendering while the reply arrives — formatting and highlighting of arriving content do not block interaction: the input line keeps accepting text and the conversation stays scrollable while formatted content arrives.

## User Stories

- As the owner, I want a session to open with the earlier conversation of that session so that I continue where I left off instead of starting over.
- As the owner, I want each agent reply to appear as formatted markdown with highlighted code while it is written so that I read structure — headings, lists, code, tables — instead of raw characters.
- As the owner, I want to keep typing while the agent answers and to interrupt it, so that nothing I type is lost and the interrupted reply stays in the conversation marked as interrupted.
- As the owner, I want the conversation to survive closing the terminal, so that I can scroll back and continue in the same context.

## Acceptance Criteria

- **AC-1**: Conversation continuity — starting where the conversation already has several turns shows those turns, in order, before the first new message is accepted; judged by the repository test gate for restored content and by review of the visible session.
- **AC-2**: Conversation continuity — a restored reply that contained a heading, a list and a code block is displayed formatted, with no raw markup characters visible; judged by the repository test gate for the displayed text and by review of the session.
- **AC-3**: Conversation continuity — after several exchanges and a restart the conversation holds the same turns in the same order, with no duplicates and no omissions; judged by the repository test gate.
- **AC-4**: Conversation continuity — a message sent after a restart is added as the next turn and is answered, leaving earlier turns unchanged; judged by the repository test gate.
- **AC-5**: Interruption and waiting input — interrupting an arriving reply leaves that reply in the conversation with a visible interrupted mark and with the content received before the interruption still readable; judged by review of the session and by the repository test gate for the retained content.
- **AC-6**: Interruption and waiting input — a message submitted while a reply is arriving is preserved whole and appears in the conversation immediately after that reply, handled as the next message without the owner resubmitting it; judged by the repository test gate.
- **AC-7**: Interruption and waiting input — after an interruption and a restart the interrupted turn is still present and still marked as interrupted; judged by the repository test gate.
- **AC-8**: Markdown presentation — a reply containing a heading, a bulleted list, a numbered list, bold, italic, inline code, a fenced code block, a table and a block quote is displayed as marked-up text with those markup characters absent from the formatted output; judged by the repository test gate for the displayed text and by review of the appearance.
- **AC-9**: Markdown presentation — a fenced block with a declared language appears as a visually distinct block with highlighted code, and a block with no or an unknown language still appears as a distinguishable code block; judged by the repository test gate and by review.
- **AC-10**: Markdown presentation — a table appears with aligned readable columns at an ordinary terminal width, and a quoted passage appears set apart from the surrounding text; judged by review of the rendered session.
- **AC-11**: Rendering fidelity — for a reply mixing prose, inline code, code and data, the displayed text matches the delivered reply apart from markup interpretation; judged by the repository test gate.
- **AC-12**: Rendering robustness — a reply with an unclosed fence, a stray marker and a very long line is displayed without stray control artefacts and without breaking the screen or the input line; judged by the repository test gate for malformed-markup rendering and by review of the session.
- **AC-13**: Rendering while the reply arrives — with an answer arriving, formatted content is visible before the answer is complete; judged by the repository test gate for incremental presentation and by review of the session.
- **AC-14**: Rendering while the reply arrives — lines already displayed for an arriving reply keep their text as later content arrives, apart from completing what is being received; judged by the repository test gate.
- **AC-15**: Rendering while the reply arrives — while formatted content arrives, typed text is accepted and stays visible and the conversation can be scrolled; judged by the repository test gate and by review of the session.

## Work Packages

### 1. Conversation opened in context and kept across restarts
- Conversation continuity — starting a session where that conversation already has turns shows those turns, in their original order, before a new message is accepted.
- Conversation continuity — a restored agent reply is still displayed as formatted text, with its markup interpreted and its code highlighted, not as raw markup characters.
- Conversation continuity — every new exchange is added to the conversation at the position it happened, and what the owner sees during a run matches the conversation shown at the next start: no duplicated, missing or reordered turns.
- Conversation continuity — a message sent after a restart continues the same conversation: exactly one new owner turn and the reply to it are added, with earlier turns unchanged.
- Conversation continuity — starting where the conversation already has several turns shows those turns, in order, before the first new message is accepted; judged by the repository test gate for restored content and by review of the visible session.
- Conversation continuity — a restored reply that contained a heading, a list and a code block is displayed formatted, with no raw markup characters visible; judged by the repository test gate for the displayed text and by review of the session.
- Conversation continuity — after several exchanges and a restart the conversation holds the same turns in the same order, with no duplicates and no omissions; judged by the repository test gate.
- Conversation continuity — a message sent after a restart is added as the next turn and is answered, leaving earlier turns unchanged; judged by the repository test gate.

### 2. Interrupted replies and input waiting behind an answer
- Interruption and waiting input — when the owner interrupts an arriving reply, that reply stays in the conversation at its position, is visibly marked as interrupted, and the content received before the interruption remains readable.
- Interruption and waiting input — text the owner submits while a reply is still arriving is kept whole, without loss or truncation, and is handled as the next message immediately after that reply completes or is interrupted, appearing after it in submission order.
- Interruption and waiting input — the interrupted mark and any accepted waiting message survive a restart: the interrupted turn is still shown as interrupted and an accepted message is not silently dropped.
- Interruption and waiting input — interrupting an arriving reply leaves that reply in the conversation with a visible interrupted mark and with the content received before the interruption still readable; judged by review of the session and by the repository test gate for the retained content.
- Interruption and waiting input — a message submitted while a reply is arriving is preserved whole and appears in the conversation immediately after that reply, handled as the next message without the owner resubmitting it; judged by the repository test gate.
- Interruption and waiting input — after an interruption and a restart the interrupted turn is still present and still marked as interrupted; judged by the repository test gate.

### 3. Markdown constructs and code presentation
- Markdown presentation — agent replies are displayed as formatted markdown: headings, bulleted and numbered lists, bold and italic emphasis, inline code, fenced code blocks, tables and block quotes appear as marked-up text rather than raw characters.
- Markdown presentation — fenced code blocks are visually distinguished from surrounding prose and their content is highlighted according to the language declared for the block; a block with no declared or unknown language still appears as a clearly distinguished code block.
- Markdown presentation — tables are laid out with aligned readable columns at ordinary terminal widths, and quoted passages are visibly set apart from the surrounding text.
- Markdown presentation — a reply containing a heading, a bulleted list, a numbered list, bold, italic, inline code, a fenced code block, a table and a block quote is displayed as marked-up text with those markup characters absent from the formatted output; judged by the repository test gate for the displayed text and by review of the appearance.
- Markdown presentation — a fenced block with a declared language appears as a visually distinct block with highlighted code, and a block with no or an unknown language still appears as a distinguishable code block; judged by the repository test gate and by review.
- Markdown presentation — a table appears with aligned readable columns at an ordinary terminal width, and a quoted passage appears set apart from the surrounding text; judged by review of the rendered session.

### 4. Fidelity and safe degradation of the presented reply
- Rendering fidelity — the reply's wording, code and data are shown as delivered: markup is interpreted, but nothing is rewritten, summarized, translated, added or dropped.
- Rendering robustness — malformed or unsupported markup degrades safely: unbalanced constructs are closed at the end of the reply, emphasis and heading markers do not appear literally in the formatted output, and no reply content can break the screen or the input line.
- Rendering fidelity — for a reply mixing prose, inline code, code and data, the displayed text matches the delivered reply apart from markup interpretation; judged by the repository test gate.
- Rendering robustness — a reply with an unclosed fence, a stray marker and a very long line is displayed without stray control artefacts and without breaking the screen or the input line; judged by the repository test gate for malformed-markup rendering and by review of the session.

### 5. Formatted presentation while the reply is still arriving
- Rendering while the reply arrives — the formatted presentation appears while the reply is still arriving, so a rendered heading, list or code block is visible before the reply is complete.
- Rendering while the reply arrives — formatted lines already shown for an arriving reply keep their text while later content arrives, apart from the completion of the construct currently being received.
- Rendering while the reply arrives — formatting and highlighting of arriving content do not block interaction: the input line keeps accepting text and the conversation stays scrollable while formatted content arrives.
- Rendering while the reply arrives — with an answer arriving, formatted content is visible before the answer is complete; judged by the repository test gate for incremental presentation and by review of the session.
- Rendering while the reply arrives — lines already displayed for an arriving reply keep their text as later content arrives, apart from completing what is being received; judged by the repository test gate.
- Rendering while the reply arrives — while formatted content arrives, typed text is accepted and stays visible and the conversation can be scrolled; judged by the repository test gate and by review of the session.

## Scope Boundaries

- Restoring the earlier turns of the same conversation when a session starts.
- Adding each new exchange to the visible conversation in the order it happened.
- Rendering agent replies as formatted markdown: headings, lists, emphasis, inline code, fenced code, tables, quotes.
- Visually distinguishing fenced code and highlighting it by the language the block declares.
- Updating the formatted presentation while the reply is still being received.
- Keeping an interrupted reply in the conversation with a visible interrupted mark.
- Retaining text submitted while a reply was still arriving and handling it immediately afterwards.
- Preserving the delivered reply text unchanged apart from markup interpretation.
- A pixel-identical copy of the reference product's screen; the benchmark is behavioural comparability.
- Displaying tool calls and agent actions, and displaying proposed changes as confirmable diffs; those are separate surfaces.
- The keyboard editor, multi-region screen composition and scrollback mechanics beyond what presenting the conversation requires.
- Letting the interactive client access the model, inspect the project or run checks itself; those stay with the harness that performs the work.
- Removing or changing the non-interactive, scripted way of using the product.
- Storage formats, storage location, highlighting technique or any other technical design decision.
- Full feature parity with the reference product beyond the agreed 20/80 slice.
- Rewriting, summarizing or translating reply content in the interest of presentation.

## Risks

- The central risk is repeating the rejected outcome: an unformatted conversation that starts empty. Acceptance requires a restored formatted conversation and formatting during arrival, so a plain-text result fails.
- Interpreting the whole required set of markdown constructs reliably is substantial work; a partial result would leave headings, tables, quotes or code looking raw, which the acceptance rejects.
- Table syntax is not part of the base markdown specification, so a strict reading could leave tables unrendered; the requirement names tables explicitly and the dependency records the extension source.
- Reformatting an arriving reply carelessly rewrites lines already on screen and makes the conversation visibly unstable; a dedicated requirement and criterion constrain this.
- Wide characters, right-to-left text and very long lines can misalign tables and code blocks in some terminals.
- Very long conversations or replies can degrade responsiveness of formatting and scrolling.
- Showing earlier turns and continuing the same context depends on the run reporting the session's earlier turns or context; where it does not, restart continuity cannot be delivered by the client alone.
- Marking a reply as interrupted depends on the run reporting that a reply was interrupted; where it does not, the interrupted mark cannot be produced.
- Previous judgements of live terminal behaviour stalled on inspection limits rather than on defects; the evidence required here must stay small and concrete.
- Later work on actions, diffs and screen layout may invalidate presentation decisions made here.

## Open Questions

- None.

## Assumptions

- The conversation shown by the client belongs to one session in one place; the client keeps the visible turns between runs, while the conversational context itself stays with the harness that performs the work.
- The conversation shows agent replies formatted and owner messages as typed; formatting applies to replies.
- Interruption is marked by a plain textual indication in the session's own wording.
- Markdown support covers the constructs the agent commonly produces; the task does not aim at complete specification conformance.
- Table and quote layout targets ordinary terminal widths; a table wider than the terminal may wrap but must stay readable.
- Highlighting follows the language a block declares and falls back to a plain but visually distinct code presentation when it is absent or unknown.
- The harness already reports one request's work as it happens; this task adds no new reporting behaviour of its own.
- A message submitted during an answer is handled right after that reply rather than cancelling it.
- Formatted content is produced as the reply arrives rather than in one pass at the end.

## Related Documents

- docs/engine-contract.md
- README.md

## Revision History

- 1.0.0 — Initial specification for the conversation and markdown presentation task of the replanned interactive client release.
- 1.1.0 — Grouped requirements and acceptance criteria into five cohesive packages of at most four criteria each; removed technical detail.
- 1.2.0 — Titled every work package and removed remaining product and dependency names from the narrative sections.
- 1.3.0 — Rewrote the constraints that carried implementation detail into product behaviour, and removed the remaining component and interface names from scope, non-goals, risks and assumptions.
