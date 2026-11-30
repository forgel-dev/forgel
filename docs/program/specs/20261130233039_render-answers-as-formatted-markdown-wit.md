# Task Spec: Render answers as formatted markdown with highlighted code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Render answers as formatted markdown with highlighted code |
| Project | — |
| Task | `20261130233039_render-answers-as-formatted-markdown-wit` |
| Plan | `20261130230805_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T23:30:39+00:00 |
| Source | Plan `20261130230805_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive client shows the agent's replies as raw characters: headings, lists, tables, emphasis and fenced code blocks arrive as their literal markers, inline code is indistinguishable from prose, and while an answer is still streaming the owner sees half-written markup instead of formatted text. The client therefore reads as a console dump rather than as an agent environment.

**Outcome:** Every answer the session shows is drawn as formatted text: headings, both kinds of list, emphasis, quotations, inline code, aligned tables and framed code blocks that name their language and in which comments, strings and numbers stand out from the rest of the code. The same answer drawn while it is still arriving keeps every character received so far and settles into its formatted form when the rest arrives, and where the output cannot carry styling the same answer is still complete and readable as plain text. The text kept in the dialogue is exactly what the agent sent, however it was drawn.

## Product Intent

Forgel Code is a terminal agent environment over the Forgel engine, comparable to Claude Code by the 20/80 principle. Claude Code renders replies as marked-up text with highlighted code blocks; a client that prints raw markup is the console wrapper the owner rejected. This task closes the reading half of that gap and nothing else: the client stays a thin front-end and no work moves out of the engine.

## User Experience

The owner reads an answer as an agent wrote it: a heading stands out, list items are items, emphasised words are emphasised, an identifier mentioned inline is visibly code rather than prose, a table reads as columns, and a code block is a distinct framed block labelled with its language in which comments, strings and numbers are easy to pick out. The owner can keep reading while the answer is still arriving, and nothing flickers away or duplicates as the rest lands. Where the output cannot carry styling — a redirected run, a capture — the owner still gets every character of the answer, laid out recognisably, with no stray style marks in the text.

## Roadmap

—

## Goals

- The owner reads answers as formatted text: headings, lists, emphasis, quotations, inline code, tables and framed code blocks instead of raw marking characters.
- Code blocks stand out from prose, name their language, and make comments, strings and numbers easy to pick out while keeping the code's characters intact.
- A partly received answer is always readable and settles into its formatted form without losing or duplicating characters.
- Where styling cannot be carried, the same answer stays complete and readable as plain text.
- The answer text kept in the dialogue is exactly what the agent sent.

## Non-Goals

- Any change to the engine, its replies or its release.
- Displaying tool calls, actions or their results; that is a separate task.
- Displaying file changes as diffs and confirming them in the session; that is a separate task.
- The keyboard input layer, the screen regions and scrolling; they are separate tasks.
- Changing what the client's existing non-interactive behaviour produces.
- Markup forms outside the agreed set — raw HTML, images, footnotes, embedded diagrams, mathematical notation.
- Language-specific parsing of every programming language; the agreed code highlighting covers comments, strings and numbers only.
- A pixel-identical reproduction of another product's screen.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin UI over the engine's parameterized commands. It does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 |
| — | D-003: The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | User, 2026-11-16 18:31 |
| — | D-004: The client's working name is Forgel Code. It is a Python client installed as `forgel-code`, follows a Pareto 20/80 scope and imports nothing from the engine. | User accepted the proposal, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: An answer containing a heading, a bulleted list, a numbered list, emphasised text, inline code and a quotation is displayed with each of these as a form of its own rather than as the characters that mark it.
- **FR-2**: The characters that mark emphasis and inline code are not shown around the text they mark, and that text is distinguishable from the prose around it.
- **FR-3**: A construct whose opening marker never closes, and an underscore inside a word such as an identifier, are displayed as the characters the agent sent, neither dropped nor altered.
- **FR-4**: A table in an answer is displayed as aligned columns with its header row distinguished and its remaining rows in the order the agent wrote them, every cell's text present.
- **FR-5**: A table wider than the space available fits that space by continuing cell text onto further lines, without dropping, truncating or reordering any cell.
- **FR-6**: A fenced code block is displayed as a block of its own, distinct from the surrounding prose, carrying the language named where its opening marker names one.
- **FR-7**: Inside a fenced code block, comment text, string literals and numbers are distinguishable from the rest of the code, while every character of the code is present and in the order the agent wrote it.
- **FR-8**: A code line longer than the space available continues onto further lines inside the block instead of being cut, and the block stays wide enough to read at any screen width.
- **FR-9**: While an answer is arriving, a construct that is only partly received — an unfinished code block, table or emphasis run — is displayed with every character received so far and becomes its formatted form once the rest arrives.
- **FR-10**: Redrawing a growing answer never duplicates, drops or reorders its characters, so the finished presentation equals the presentation of the same answer received in one piece.
- **FR-11**: Where the output cannot carry styling, the same answer is displayed as complete plain text: every character present and in order, no style marks, and headings, list items, code blocks and table cells still recognisable from the text and its layout.
- **FR-12**: How an answer is drawn never changes the answer text the session keeps and shows again when the dialogue is scrolled back or continued later.

## User Stories

- As the owner, I want an answer with headings, lists, emphasis, quotations and inline code to read as formatted text, so that I can follow the agent's reasoning instead of decoding markup characters.
- As the owner, I want a table in an answer to read as columns that fit my screen, so that I can compare values without hunting across wrapped lines.
- As the owner, I want a code block to stand apart from prose, name its language and show comments, strings and numbers clearly, so that I can judge the agent's code at a glance.
- As the owner, I want an answer that is still arriving to be readable at every moment, so that half-written markup never stands between me and the answer.
- As the owner, I want the same answer to remain complete when the output cannot carry styling, so that captures and redirected runs are still usable.
- As the owner, I want the dialogue to keep what the agent actually said, so that returning to it later shows the same conversation.

## Acceptance Criteria

- **AC-1**: An answer containing a heading, a bulleted list, a numbered list, emphasised text, inline code and a quotation appears with each as a distinct form, and no marking character is shown around it.
- **AC-2**: Emphasised text and inline code are recognisably different from the prose around them, and an identifier containing underscores together with a lone unclosed emphasis marker appear exactly as the agent wrote them.
- **AC-3**: A table with a header and three rows appears as aligned columns with the header distinguished and the rows in their original order.
- **AC-4**: At a narrow width, a table wider than the space available shows every cell's text in full.
- **AC-5**: A fenced block naming a language appears distinct from the prose, shows that language name, and its code text is unchanged and in order.
- **AC-6**: In a code block containing a comment, a string literal and a number, those three are distinguishable from the rest of the code, whose characters remain complete and ordered.
- **AC-7**: A code line longer than the width available is fully readable across the lines it continues onto, with no character lost.
- **AC-8**: An answer delivered in fragments shows, after each fragment, every character received so far, and its finished presentation equals the presentation of the complete answer.
- **AC-9**: The characters of a fragmented reply appear once and in order, and its final text equals the text the agent sent.
- **AC-10**: Without styling, the answer's characters are complete and in order, and no style marks appear in the output.
- **AC-11**: Without styling, a heading, a code block and table cells remain distinguishable by layout alone.
- **AC-12**: The dialogue keeps the agent's answer text unchanged whether it was drawn styled or plain, including after the session is restarted.
- **AC-13**: A fresh session's answers are formatted throughout, and no answer shows raw marking characters as its only form.

## Work Packages

### 1. Formatted text in answers
- An answer containing a heading, a bulleted list, a numbered list, emphasised text, inline code and a quotation is displayed with each of these as a form of its own rather than as the characters that mark it.
- The characters that mark emphasis and inline code are not shown around the text they mark, and that text is distinguishable from the prose around it.
- A construct whose opening marker never closes, and an underscore inside a word such as an identifier, are displayed as the characters the agent sent, neither dropped nor altered.
- An answer containing a heading, a bulleted list, a numbered list, emphasised text, inline code and a quotation appears with each as a distinct form, and no marking character is shown around it.
- Emphasised text and inline code are recognisably different from the prose around them, and an identifier containing underscores together with a lone unclosed emphasis marker appear exactly as the agent wrote them.
- A table with a header and three rows appears as aligned columns with the header distinguished and the rows in their original order.

### 2. Tables that fit the screen
- A table in an answer is displayed as aligned columns with its header row distinguished and its remaining rows in the order the agent wrote them, every cell's text present.
- A table wider than the space available fits that space by continuing cell text onto further lines, without dropping, truncating or reordering any cell.
- At a narrow width, a table wider than the space available shows every cell's text in full.
- A fenced block naming a language appears distinct from the prose, shows that language name, and its code text is unchanged and in order.

### 3. Code blocks and highlighting
- A fenced code block is displayed as a block of its own, distinct from the surrounding prose, carrying the language named where its opening marker names one.
- Inside a fenced code block, comment text, string literals and numbers are distinguishable from the rest of the code, while every character of the code is present and in the order the agent wrote it.
- A code line longer than the space available continues onto further lines inside the block instead of being cut, and the block stays wide enough to read at any screen width.
- In a code block containing a comment, a string literal and a number, those three are distinguishable from the rest of the code, whose characters remain complete and ordered.
- A code line longer than the width available is fully readable across the lines it continues onto, with no character lost.
- An answer delivered in fragments shows, after each fragment, every character received so far, and its finished presentation equals the presentation of the complete answer.

### 4. Answers that are still arriving
- While an answer is arriving, a construct that is only partly received — an unfinished code block, table or emphasis run — is displayed with every character received so far and becomes its formatted form once the rest arrives.
- Redrawing a growing answer never duplicates, drops or reorders its characters, so the finished presentation equals the presentation of the same answer received in one piece.
- The characters of a fragmented reply appear once and in order, and its final text equals the text the agent sent.
- Without styling, the answer's characters are complete and in order, and no style marks appear in the output.

### 5. Plain text where styling is unavailable
- Where the output cannot carry styling, the same answer is displayed as complete plain text: every character present and in order, no style marks, and headings, list items, code blocks and table cells still recognisable from the text and its layout.
- How an answer is drawn never changes the answer text the session keeps and shows again when the dialogue is scrolled back or continued later.
- Without styling, a heading, a code block and table cells remain distinguishable by layout alone.
- The dialogue keeps the agent's answer text unchanged whether it was drawn styled or plain, including after the session is restarted.

### 6. Reading a whole session
- A fresh session's answers are formatted throughout, and no answer shows raw marking characters as its only form.

## Scope Boundaries

- Formatted presentation of the agent's answers inside the interactive session.
- Headings, bulleted and numbered lists, emphasis, quotations and inline code in answers.
- Tables rendered as aligned columns that fit the width available.
- Fenced code blocks that carry their declared language and in which comments, strings and numbers stand out from the rest of the code.
- Formatted presentation of an answer that is still arriving, including unfinished constructs.
- Complete, readable plain-text presentation of the same answer where styling cannot be carried.
- Keeping the text of the dialogue exactly as the agent sent it, independent of how it was drawn.
- Any change to the engine, its replies or its release.
- Displaying tool calls, actions or their results; that is a separate task.
- Displaying file changes as diffs and confirming them in the session; that is a separate task.
- The keyboard input layer, the screen regions and scrolling; they are separate tasks.
- Changing what the client's existing non-interactive behaviour produces.
- Markup forms outside the agreed set — raw HTML, images, footnotes, embedded diagrams, mathematical notation.
- Language-specific parsing of every programming language; the agreed code highlighting covers comments, strings and numbers only.
- A pixel-identical reproduction of another product's screen.

## Risks

- Terminal colour capability has no authoritative external contract that could be exercised or stubbed here; because the specification states only the observable outcome — the answer stays complete and readable as plain text where styling cannot be carried — a reviewer may judge the styling condition as underspecified rather than unprovable.
- A styling decision leaking into redirected or captured output would put stray style marks in the text; the plain-text acceptance criteria are the guard.
- Bounded highlighting — comments, strings and numbers — may be judged as falling short of complete highlighting; the intent is that code stands out from prose and its parts are distinguishable, not per-language colouring.
- Redrawing a growing answer can duplicate or lose characters at fragment boundaries; the streaming criteria cover this.
- Formatting can quietly alter the answer text the dialogue keeps, so a later session shows something other than what the agent sent; the dialogue-text requirement covers this.
- The change can drift into the sibling tasks — action display, diffs, input layer — enlarging it beyond one task; those are explicitly out of scope.
- Tables and long code lines at very narrow widths can overflow the region they belong to; the narrow-width criteria are the guard.

## Open Questions

- None.

## Assumptions

- The agreed markup set is headings, bulleted and numbered lists, emphasis, quotations, inline code, tables and fenced code blocks; anything else in an answer is shown as the characters the agent sent.
- Code highlighting covers comments, string literals and numbers — the constructs common to most languages — and does not require per-language parsing; deeper language-specific colouring is not expected.
- Whether styling is used follows from how the session is being displayed; the outcome is specified here, and no external capability contract is being claimed or proven.
- Similarity to Claude Code means the described reading behaviour and layout, not a pixel-identical reproduction.
- Formatting is a way of showing an answer: the dialogue continues to hold the agent's own text, so a conversation continued later reads the same.
- Where an answer mixes the agent's prose with the session's own wording, only the agent's prose is formatted and the session's own wording is shown as written.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for formatted rendering of agent answers.
- 1.1.0 — respec after rejection: terminal colour capability signalling was described as an external dependency with no authoritative source and no way to exercise or stub it. That dependency is removed; the specification now states only the observable outcome — the answer stays complete and readable as plain text where styling cannot be carried — and leaves the decision to the session.
- 1.2.0 — respec after rejection: all requirements and acceptance criteria are grouped into cohesive work packages with integer indices, every remaining implementation reference is removed, and no command, file, tool or automated check appears.
- 1.3.0 — respec after rejection: every work package now carries an explicit title; package contents and the rest of the specification are unchanged.
