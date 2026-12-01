# Task Spec: Render answers as formatted markdown with highlighted code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Render answers as formatted markdown with highlighted code |
| Project | — |
| Task | `20261201000618_render-answers-as-formatted-markdown-wit` |
| Plan | `20261130234209_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:06:18+00:00 |
| Source | Plan `20261130234209_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The agent's replies are structured text, but the interactive Forgel Code session shows them as raw characters, so the owner reads punctuation instead of structure: headings look like hash marks, lists like hyphens, tables like pipe-separated noise, emphasis like stars, and code blocks like plain undifferentiated lines. Without formatted replies and colour-distinguished code the session is barely legible and code the agent wrote is hard to read or judge, which defeats the purpose of an interactive agent environment.

**Outcome:** The interactive session shows every agent answer as readable structured text: headings, bulleted and numbered lists with nesting, quoted passages, emphasis, inline code, tables with a distinguished header, and fenced code blocks with their language label and colour-distinguished code, all fitted to the terminal's current width, stable while the answer is still arriving, readable without colour, and never losing or altering the agent's words.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle, the key requirement every earlier iteration missed by shipping a linear ask-answer console. Formatted replies with distinguishable code are part of that parity: the owner reads structured answers, not raw characters.

## User Experience

The owner asks something, and while the answer arrives it already reads as a document: a heading stands out, list items line up with their nesting, a quoted passage is set apart, emphasised words and identifiers are marked, a table is a table, and code sits in its own block with its language named and its keywords, text literals, numbers and comments coloured like code. Everything fits the current window width, the answer keeps its shape while it is still arriving, scrolling back shows earlier answers in the same form, and on a terminal without colour the answer stays clean with no stray styling marks and no leftover markup symbols.

## Roadmap

—

## Goals

- The owner reads agent answers as structured text rather than raw punctuation.
- Code the agent produced is readable: blocks are labelled with their language, and keywords, text literals, numbers and comments are distinguishable.
- Every formatted form fits the terminal's current width, with nothing cut off, missing or out of view.
- Formatting survives an answer that arrives in parts: a half-arrived block keeps its text and completes instead of losing characters or leaking marks.
- The formatted answer stays legible on a terminal without colour and never interferes with the input line, the work state or the dialog history.

## Non-Goals

- Changing the engine, its commands or its output; the answer is formatted by the client only.
- Formatting the owner's own message as structured text; it is shown and forwarded as written.
- Markup editing, preview or formatting inside the input line.
- Markup beyond the named constructs, such as clickable links, embedded images and other rich media.
- A pixel-identical reproduction of another product's screen; similarity means the behaviour and legibility described here.
- Changing the client's non-interactive behaviour, or weakening behaviour that already holds.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client lives in a separate public repository in the same organization as the engine, and work is split along that boundary. | D-001, D-005, user, 2026-11-16 |
| — | The client is a thin interface over the engine's parameterized commands: it does not call the model, read project files or run checks itself. | D-002, user, 2026-11-16 |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | D-003, user, 2026-11-16 |
| — | The client is called Forgel Code: a thin client installed as a single command, following a Pareto 20/80 scope, depending on nothing from the engine's own code. | D-004, user, 2026-11-16 |
| — | The single free-text entry into the engine is the owner's free-form message; every client-facing operation is a parameterized command with an optional single machine-readable answer, and the active project is an engine-side session. | D-007, user, 2026-11-16 |
| — | Forgel Code must be an interactive agent environment with Claude Code-level functionality, including live dialog, keyboard input, visible actions and diffs, and markdown colouring in replies, not a console utility with one input-output flow. | Recorded requests 20261123193557152385 and 20261130185610451844; owner statements, 2026-11-23 and 2026-11-30 |
| — | Only the client is rebuilt; the engine stays as published and is not re-released without need. | Recorded request 20261130185610451844, Scope Boundaries |

## Functional Requirements

- **FR-1**: An agent answer containing headings, bulleted and numbered lists, a quoted passage, emphasis and inline code is shown as formatted text: headings stand out as titled lines, list items appear as items in their written order with nested items indented under their parent, a quoted passage appears as a visually distinct passage, and emphasised words and inline-code spans are visually distinguished from the surrounding words.
- **FR-2**: The markup marks that produced a formatted form, namely heading marks, list bullets and numbers, quote marks, emphasis marks and the marks around inline code, are not shown as part of the visible text of the answer.
- **FR-3**: A numbered item keeps the number the agent wrote, and the order and nesting of list items are preserved.
- **FR-4**: An emphasis mark without its closing twin, and an underscore that sits inside a word, are shown as the literal characters the agent sent, so half-arrived and deliberately literal text lose nothing.
- **FR-5**: The owner's submitted request reaches the engine unaltered and the owner's own message is shown in the dialog with its own characters; formatting is applied to the agent's replies only.
- **FR-6**: A fenced code block in an answer is shown as a block of its own: its language label, when one was written, is shown with the block, the block is visually separated from the surrounding prose, and the fence marks themselves are not shown as text.
- **FR-7**: Code inside a fenced block whose language is recognised is colour-distinguished: keywords, text literals, numbers and comments are each distinguishable from plain identifiers and from one another, and the same code looks the same while the answer is arriving and after it has finished.
- **FR-8**: A fenced block whose language is missing or not recognised is still shown as a code block with its label, without colour that presents its content as a category it is not.
- **FR-9**: No code is lost or cut off: a code line longer than the available width continues on the following lines, empty lines remain, and the whole block fits within the terminal width so it can be read without sideways movement.
- **FR-10**: A table written by the agent is shown as a table: its header row is distinguished from its body rows, cells are separated by visible column boundaries, and rows appear in the order written.
- **FR-11**: A table wider than the terminal is fitted by giving its widest columns less room and continuing their cell text within the same cells; no column disappears and no cell text is lost.
- **FR-12**: All formatted content fits the width the terminal currently has, so no visible line is longer than that width, long unbroken words are continued on the following lines with every character present, trailing whitespace is not shown, and content shown after the terminal is resized uses the new width.
- **FR-13**: While an answer is still arriving, the part already received is shown in its formatted form; an unfinished code block, table, list or emphasis run keeps its text visible and becomes its finished form once the remaining text arrives; content already shown does not disappear and no stray markup marks are left at the end of the answer.
- **FR-14**: Formatted content obeys the session's regions: it never covers the work state or the input line, the input line stays usable while an answer is being formatted, and scrolling back shows earlier answers in the same formatted form as when they arrived.
- **FR-15**: When the terminal cannot show colour, the answer is still readable: no styling marks appear as visible characters and no markup marks leak into the visible text.
- **FR-16**: Formatting never changes, adds, reorders or removes the agent's words beyond the markup marks that produced the formatted forms themselves.

## User Stories

- As the owner, I want the agent's answer to appear as structured text so that I can follow a long explanation instead of decoding punctuation.
- As the owner, I want code the agent writes to be shown with its language and with a readable distinction between keywords, text literals, numbers and comments so that I can judge it at a glance.
- As the owner, I want tables and long code lines to fit my window so that nothing is cut off and I never have to move sideways.
- As the owner, I want the answer to keep its shape while it is still arriving so that reading a live answer is not harder than reading a finished one.
- As the owner, I want earlier answers to look the same when I scroll back or reopen the session so that the dialog stays readable and trustworthy.

## Acceptance Criteria

- **AC-1**: An answer containing two heading levels, a bulleted list with a nested item, a numbered list, a quoted passage, bold, italic and inline code is displayed with each form visibly distinct from the surrounding words, and none of the marks that produced them are visible as text.
- **AC-2**: The numbered list shows the numbers the agent wrote, and the nested item appears indented under its parent in the written order.
- **AC-3**: An answer containing a name with underscores, a lone unmatched asterisk and a bare underscore set displays those characters literally, and the same answer after it has finished looks exactly as it did while arriving.
- **AC-4**: The message the owner typed appears in the dialog with its own characters, and the text that reaches the agent is that same text unaltered.
- **AC-5**: An answer with a fenced code block in a recognised language shows the block's language label, shows the block visibly separated from the prose around it, and shows no fence marks as text.
- **AC-6**: Inside such a block a keyword, a text literal, a number and a comment are each distinguishable from plain identifiers and from one another, and the block looks the same while the answer is arriving and after it completes.
- **AC-7**: A block whose language is unknown or omitted is displayed as a code block with its label and without colour that presents its content as a category it is not.
- **AC-8**: A code line longer than the terminal width, a block containing empty lines and a block whose lines reach the window edge are displayed in full: every character of the code is present and readable within the width.
- **AC-9**: A table with a header and three body rows appears with its header distinguished, one row per written row, and in the written order.
- **AC-10**: A table with cells wider than the terminal is fitted to the width: no column disappears, no cell text is lost, and no visible line exceeds the terminal width.
- **AC-11**: With a narrow terminal every line of the answer fits the width; after the terminal is widened, content shown afterwards uses the new width; a very long unbroken word is continued on the following lines with all of its characters present.
- **AC-12**: When an answer arrives in parts, the partial answer is already formatted, and the finished answer differs from the last partial state only by the newly arrived content: nothing already shown disappears and no stray markup marks remain at its end.
- **AC-13**: While an answer is being formatted the work state and the input line stay visible and usable, and after scrolling back the earlier answers are still shown in their formatted form.
- **AC-14**: On a terminal that cannot show colour, the answer shows no styling marks as visible characters and no markup marks, and the words displayed are the agent's own words.

## Work Packages

### 1. Structured text of an answer
- An agent answer containing headings, bulleted and numbered lists, a quoted passage, emphasis and inline code is shown as formatted text: headings stand out as titled lines, list items appear as items in their written order with nested items indented under their parent, a quoted passage appears as a visually distinct passage, and emphasised words and inline-code spans are visually distinguished from the surrounding words.
- The markup marks that produced a formatted form, namely heading marks, list bullets and numbers, quote marks, emphasis marks and the marks around inline code, are not shown as part of the visible text of the answer.
- A numbered item keeps the number the agent wrote, and the order and nesting of list items are preserved.
- An emphasis mark without its closing twin, and an underscore that sits inside a word, are shown as the literal characters the agent sent, so half-arrived and deliberately literal text lose nothing.
- An answer containing two heading levels, a bulleted list with a nested item, a numbered list, a quoted passage, bold, italic and inline code is displayed with each form visibly distinct from the surrounding words, and none of the marks that produced them are visible as text.
- The numbered list shows the numbers the agent wrote, and the nested item appears indented under its parent in the written order.
- An answer containing a name with underscores, a lone unmatched asterisk and a bare underscore set displays those characters literally, and the same answer after it has finished looks exactly as it did while arriving.

### 2. Owner's message that passes through, and code blocks
- The owner's submitted request reaches the engine unaltered and the owner's own message is shown in the dialog with its own characters; formatting is applied to the agent's replies only.
- A fenced code block in an answer is shown as a block of its own: its language label, when one was written, is shown with the block, the block is visually separated from the surrounding prose, and the fence marks themselves are not shown as text.
- Code inside a fenced block whose language is recognised is colour-distinguished: keywords, text literals, numbers and comments are each distinguishable from plain identifiers and from one another, and the same code looks the same while the answer is arriving and after it has finished.
- A fenced block whose language is missing or not recognised is still shown as a code block with its label, without colour that presents its content as a category it is not.
- The message the owner typed appears in the dialog with its own characters, and the text that reaches the agent is that same text unaltered.
- An answer with a fenced code block in a recognised language shows the block's language label, shows the block visibly separated from the prose around it, and shows no fence marks as text.
- Inside such a block a keyword, a text literal, a number and a comment are each distinguishable from plain identifiers and from one another, and the block looks the same while the answer is arriving and after it completes.
- A block whose language is unknown or omitted is displayed as a code block with its label and without colour that presents its content as a category it is not.

### 3. Fitting structured content to the terminal
- No code is lost or cut off: a code line longer than the available width continues on the following lines, empty lines remain, and the whole block fits within the terminal width so it can be read without sideways movement.
- A table written by the agent is shown as a table: its header row is distinguished from its body rows, cells are separated by visible column boundaries, and rows appear in the order written.
- A table wider than the terminal is fitted by giving its widest columns less room and continuing their cell text within the same cells; no column disappears and no cell text is lost.
- All formatted content fits the width the terminal currently has, so no visible line is longer than that width, long unbroken words are continued on the following lines with every character present, trailing whitespace is not shown, and content shown after the terminal is resized uses the new width.
- A code line longer than the terminal width, a block containing empty lines and a block whose lines reach the window edge are displayed in full: every character of the code is present and readable within the width.
- A table with a header and three body rows appears with its header distinguished, one row per written row, and in the written order.
- A table with cells wider than the terminal is fitted to the width: no column disappears, no cell text is lost, and no visible line exceeds the terminal width.
- With a narrow terminal every line of the answer fits the width; after the terminal is widened, content shown afterwards uses the new width; a very long unbroken word is continued on the following lines with all of its characters present.

### 4. Answers arriving in parts, screen regions and plain terminals
- While an answer is still arriving, the part already received is shown in its formatted form; an unfinished code block, table, list or emphasis run keeps its text visible and becomes its finished form once the remaining text arrives; content already shown does not disappear and no stray markup marks are left at the end of the answer.
- Formatted content obeys the session's regions: it never covers the work state or the input line, the input line stays usable while an answer is being formatted, and scrolling back shows earlier answers in the same formatted form as when they arrived.
- When the terminal cannot show colour, the answer is still readable: no styling marks appear as visible characters and no markup marks leak into the visible text.
- Formatting never changes, adds, reorders or removes the agent's words beyond the markup marks that produced the formatted forms themselves.
- When an answer arrives in parts, the partial answer is already formatted, and the finished answer differs from the last partial state only by the newly arrived content: nothing already shown disappears and no stray markup marks remain at its end.
- While an answer is being formatted the work state and the input line stay visible and usable, and after scrolling back the earlier answers are still shown in their formatted form.
- On a terminal that cannot show colour, the answer shows no styling marks as visible characters and no markup marks, and the words displayed are the agent's own words.

## Scope Boundaries

- Formatting of the agent's answers inside the interactive session: headings, bulleted and numbered lists with nesting, quoted passages, emphasis, inline code, tables and fenced code blocks.
- Colour distinction of code inside fenced blocks whose language is recognised, and honest plain display of blocks whose language is missing or unknown.
- Fitting every formatted form to the terminal's current width, including prose lines, over-long words, code lines and wide table columns.
- Stability of formatting while an answer is still arriving, including unfinished code blocks, tables, lists and emphasis runs.
- Readable fallback when the terminal cannot show colour, and non-interference with the input line, the work state and the dialog history.
- The same formatted appearance when the dialog is scrolled back or the session is restored after a restart.
- Changing the engine, its commands or its output; the answer is formatted by the client only.
- Formatting the owner's own message as structured text; it is shown and forwarded as written.
- Markup editing, preview or formatting inside the input line.
- Markup beyond the named constructs, such as clickable links, embedded images and other rich media.
- A pixel-identical reproduction of another product's screen; similarity means the behaviour and legibility described here.
- Changing the client's non-interactive behaviour, or weakening behaviour that already holds.

## Risks

- Colour accuracy: misleading or noisy colour makes code harder to read than plain text, so broad language coverage attempted quickly is a real quality risk.
- Fitting content to the width is where text can silently be lost: over-long code lines, wide tables and unbreakable words are the three places where loss is easy to introduce and hard to notice.
- Formatting again on every arriving step can be costly for very long answers or large tables and can make the input line feel sluggish, which would undermine the live session this task supports.
- A partially arrived answer is where stray marks appear at the end of the text; a change that fixes the finished case but regresses the arriving case would still fail this task.
- Judging readability is partly subjective; the acceptance criteria are phrased as observable forms so the result can be judged without guessing.
- Terminals that cannot show colour or report no reliable width are easy to leave unexamined, although the session must stay readable there.
- Colouring content whose language is unrecognised would present code as categories it does not have, which reads worse than plain text.

## Open Questions

- None.

## Assumptions

- The agent's answers already come as structured text in the common prose markup the engine returns, so no new engine field is needed for the client to know that.
- Similarity to a comparable interactive agent environment means legibility and layout as described here, not a pixel-identical copy of another product's screen.
- Colour distinction covers a small built-in set of widely used languages, chosen from what agents commonly produce, including programming, shell, markup and data-configuration styles; anything else is shown as plain code, because a misleading colour reads worse than none.
- Adding another recognised language later is a normal extension and does not change this specification.
- The available width is taken from the terminal the session is attached to, with a sensible fallback when the width cannot be determined.
- Formatted answers reuse the session's existing composition of dialog, answer, work state and input line; this task changes how answer content appears, not the composition itself.
- Answers keep their formatted appearance when the dialog is scrolled back or restored, because the same text is formatted again when shown once more.
- Constructs not named here, such as clickable links or images, are left as their visible text rather than being dropped.

## Related Documents

- README.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0, initial specification: formatted rendering of agent answers with distinguishable code, width fitting, stability while arriving, screen-region respect and a readable plain fallback.
- 1.1.0, regrouped requirements and acceptance criteria into four cohesive work packages and removed implementation detail from every behavioural field.
- 1.2.0, gave each work package an explicit title, kept indices as integers and removed implementation-specific wording from constraints and user decisions.
- 1.3.0, rephrased every behavioural field as observable appearance and outcome, removing the remaining implementation-sounding wording from goals, risks and assumptions.
