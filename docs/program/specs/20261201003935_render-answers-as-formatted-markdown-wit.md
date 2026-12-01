# Task Spec: Render answers as formatted markdown with highlighted code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Render answers as formatted markdown with highlighted code |
| Project | — |
| Task | `20261201003935_render-answers-as-formatted-markdown-wit` |
| Plan | `20261201001510_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:39:35+00:00 |
| Source | Plan `20261201001510_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Agent answers in a Forgel Code session arrive as the agent's own marked-up text, so the owner reads headings, list markers, table pipes, emphasis delimiters and code fences as raw characters, and code inside a fence is drawn flat with no language-aware distinction. That is the part of the expected coding-agent look the release request still names as missing: replies must read as formatted text and code must read as highlighted code, not as markup characters.

**Outcome:** An agent reply displayed in a session reads as formatted text: headings, lists, quotes, emphasis, inline code, tables and fenced code blocks each have a form of their own instead of their source characters, code inside a fence is highlighted according to its declared language, the form survives an answer that is still arriving, a destination that cannot show styling and a change of visible width, and the same form appears for the live answer, the finished answer and the dialog restored after a restart.

## Product Intent

Forgel Code must be an interactive agent environment comparable to Claude Code by the 20/80 principle rather than a console wrapper. Reading the agent's answer as marked-up text — headings, lists, emphasis, code spans, code blocks, tables and quotes distinguishable from plain characters — is the part of that experience this task delivers. The client stays a thin surface over the engine (D-002) and shares nothing with it beyond its answers (D-004).

## User Experience

The owner asks something and reads the answer as a document: a heading stands out from the body, list entries carry their bullets or numbers and nest by indentation, a quoted passage is set off, emphasised words and inline code differ from their surroundings, a table is an aligned grid with a distinguishable header, and a code block is a frame with its language named at the top whose keywords, strings, comments and numbers are told apart. No markup delimiters appear as characters. The same readable form is there while the answer is still arriving, after it is complete, when the session output is captured into a file or a pipe, when the window is resized, and when the conversation is reopened after a restart.

## Roadmap

—

## Goals

- Agent replies read as formatted documents in the session: headings, lists, quotes, emphasis, inline code, tables and fenced code blocks each have a form of their own and their source delimiters are not shown as characters.
- Code inside a fenced block with a declared, supported language is highlighted so keywords, strings, comments and numbers are told apart; undeclared or unsupported languages are shown complete and framed without highlighting.
- The shown form stays faithful while the answer is still arriving, where styling cannot be displayed, across a change of width and in any script, without losing a single character of the agent's text.
- The same shown form appears for the live answer, the finished answer and the dialog restored after a restart.

## Non-Goals

- Changing the session layout, its regions, its keyboard handling or the way the answer streams in; those are other tasks of the same release.
- Rendering the owner's own typed message as markdown beyond its present treatment.
- A complete highlighter for every language that exists: the highlighted set is chosen and everything else renders framed and complete without highlighting.
- Constructs outside the agent reply such as images, embedded markup, mathematics or diagrams.
- Changing what the engine answers or how it composes its reply.
- Changing the client's non-interactive command output.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin surface over the engine's own operations. It does not call the model, read project files or run checks itself; model access, the sandbox, independent QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 (docs/program/decisions.md) |
| — | D-004: The client's working name is Forgel Code, it follows a Pareto 20/80 scope and it shares no code with the engine. | User accepted the proposal, 2026-11-16 18:34 (docs/program/decisions.md) |
| — | D-107: A rewritten requirement set is binding — the writer decides the remaining details and never leaves an open alternative, and requirements and acceptance stay consistent with each other. | Project instructions (D-107) |

## Functional Requirements

- **FR-1**: Block structure — R1: A line that opens with one to six heading markers followed by a space is shown as a heading whose text is visually set apart from body text and whose level is distinguishable from other heading levels, and the heading markers are not shown as characters.
- **FR-2**: Block structure — R2: Consecutive lines that open with a list marker, a bullet or a number followed by a delimiter, are shown as list entries, each carrying its own text with a bullet or its own number, deeper indentation of the source producing visibly deeper nesting, and the source marker characters are not shown as characters.
- **FR-3**: Block structure — R3: Lines that open with a quote marker are shown as quoted content visually set apart from surrounding body text, and the quote markers are not shown as characters.
- **FR-4**: Inline markup — R4: Bold, italic, strikethrough and inline code spans in the reply each get a visual treatment distinct from the surrounding text and from one another, and their delimiting characters are not shown as characters.
- **FR-5**: Inline markup — R5: A marker that sits inside a word, such as an underscore in an identifier, never becomes emphasis; the identifier is shown character for character as the agent wrote it.
- **FR-6**: Inline markup — R6: A marker without its closing partner, as happens while an answer is still arriving, is shown as the literal characters written, and no part of the surrounding text is dropped or reordered.
- **FR-7**: Tables — R7: A header line, a separator line and body lines forming a table are shown as an aligned grid whose columns are visually separated and whose header row is distinguishable from body rows, and the pipe and separator characters of the source are not shown as characters.
- **FR-8**: Tables — R8: A table whose natural width exceeds the visible width is still shown entirely inside the visible width, by narrowing and continuing its cells, with no cell text lost.
- **FR-9**: Code blocks and highlighting — R9: A fenced block is shown as a frame set apart from body text, carrying the language its fence declares as a label when one is declared, with the code inside the frame and the fence characters not shown as characters.
- **FR-10**: Code blocks and highlighting — R10: Code inside a fence whose declared language is one of the highlighted languages is shown with its keywords, string literals, comments and numeric literals each visually distinguishable from plain identifiers and from one another, and the same code body declared under two different highlighted languages is shown with a different distribution of highlighting.
- **FR-11**: Code blocks and highlighting — R11: Code inside a fence with no declared language, or with a language outside the highlighted set, is shown framed, indented and complete but unhighlighted, and no character of it is lost even when a code line is longer than the visible width.
- **FR-12**: Code blocks and highlighting — R12: Highlighting stays inside a fenced block; prose outside a fence that happens to contain words or characters resembling a keyword, a string or a comment is shown unhighlighted.
- **FR-13**: Fidelity — R13: Where the destination cannot show visual styling, the same reply is shown as plain characters in which the structure is still readable from characters alone: heading text set apart on its own line, list bullets and numbers present, table grid lines present, and a code frame with its language label present.
- **FR-14**: Fidelity — R14: While an answer is still arriving, rendering it again after more has arrived produces the same form for the part that had already arrived, and an unfinished construct — a fence without its closing line, a table without its separator, an unfinished emphasis run — keeps its text and completes once the rest arrives.
- **FR-15**: Fidelity — R15: At any visible width, narrow or wide, the shown reply contains every character of the agent's text apart from the markup delimiters the shown form replaces, and wrapping never drops, duplicates or reorders text.
- **FR-16**: Fidelity — R16: Text in any script and any language is shown the same way as Latin text: headings, lists, quotes, tables and code blocks are recognised in it and its characters are shown intact.
- **FR-17**: One rendering across the session — R17: The rendering is used wherever an agent reply appears in the session: the answer while it is still arriving, the same answer once finished, and the dialog restored from saved history after a restart.
- **FR-18**: One rendering across the session — R18: When the visible width changes, the answer on screen is shown again in the new width with no text lost or duplicated, and the input area and the work state stay usable.

## User Stories

- As the owner, I want the agent's answer to read as a formatted document in my terminal, so that I read structure and code instead of markup characters.
- As the owner, I want code inside a fenced block to be highlighted, so that I can tell a keyword from a string or a comment at a glance without opening the file.
- As the owner, I want the formatting to hold while the answer is still arriving and after I scroll back to it later, so that I never re-read a half-rendered or re-flowed answer.
- As the owner, I want the text I see to still be what the agent wrote, so that a long table or a long code line is never silently cut.

## Acceptance Criteria

- **AC-1**: Block structure — AC1: In a session, an answer containing a top-level heading, a second-level heading and body text shows the two headings set apart from the body and from each other, with no heading markers visible as characters.
- **AC-2**: Block structure — AC2: In a session, an answer containing a bulleted list with a nested entry and a numbered list shows each entry with its bullet or its own number, the nested entry visibly deeper than its parent, and no list markers visible as characters.
- **AC-3**: Block structure — AC3: In a session, an answer containing a quoted passage shows that passage set apart from the surrounding body, with no quote markers visible as characters.
- **AC-4**: Inline markup — AC4: In a session, an answer containing a bold run, an italic run, a struck-through run and an inline code span shows four visually different treatments, and none of their delimiting characters is visible.
- **AC-5**: Inline markup — AC5: An answer whose text contains an identifier with underscores inside a word, next to ordinary emphasis, shows the identifier with every underscore intact and applies emphasis only where the agent marked it.
- **AC-6**: Inline markup — AC6: An answer that ends in the middle of an emphasis run shows the opening characters as text together with everything that had arrived, losing nothing.
- **AC-7**: Tables — AC7: In a session, an answer containing a three-column table shows an aligned grid with visibly separated columns and a header row distinguishable from the body, with no pipe or separator characters visible.
- **AC-8**: Tables — AC8: A table whose columns do not fit the visible width is shown entirely inside the width, with every cell's text readable and no character dropped.
- **AC-9**: Code blocks and highlighting — AC9: In a session, an answer containing a fenced block that declares a language shows a frame, the declared language as a label, and the code inside, with no fence characters visible.
- **AC-10**: Code blocks and highlighting — AC10: The same short code body declared first under one highlighted language and then under another is shown with visibly different highlighting, and within one highlighted block a keyword, a string literal, a comment and a number are each told apart from plain identifiers.
- **AC-11**: Code blocks and highlighting — AC11: A fenced block with no declared language and a fenced block declaring an unknown language are both shown framed and complete without highlighting, including a code line longer than the visible width whose characters all remain present.
- **AC-12**: Code blocks and highlighting — AC12: An answer whose prose mentions a word resembling a language keyword or carries a quotation mark shows no highlighting outside its fenced block.
- **AC-13**: Fidelity — AC13: A reply shown where visual styling cannot be displayed appears as plain characters in which headings, list bullets and numbers, table grid lines and the code frame with its language label are still recognisable, with no invisible styling characters in that output.
- **AC-14**: Fidelity — AC14: Showing a growing answer at successive moments gives identical output for the part that had already arrived, and a fence or table that was unfinished at one moment is completed when the rest arrives.
- **AC-15**: Fidelity — AC15: Showing a reply containing a heading, a list, a table, a code block and a long paragraph at a narrow, a medium and a wide visible width gives, in every case, an output containing every character of the reply text apart from the replaced markup delimiters.
- **AC-16**: Fidelity — AC16: An answer written in a non-Latin script and an answer written in a Latin script are each shown with their headings, lists and code blocks recognised and their characters intact.
- **AC-17**: One rendering across the session — AC17: The answer to one request reads as formatted text while it is arriving, reads identically once it is finished, and reads identically again in the dialog shown after the client is restarted.
- **AC-18**: One rendering across the session — AC18: After the visible width changes, the answer on screen is shown again for the new width with all of its text present exactly once, and the input area and the work state stay usable.
- **AC-19**: Overall result — AC19: A person looking at a session in which the agent answered with headings, a list, a table, inline markup and a code block sees a formatted document rather than markup characters; judged by review.

## Work Packages

### 1. Reply block structure: headings, lists and quotes
- Block structure — R1: A line that opens with one to six heading markers followed by a space is shown as a heading whose text is visually set apart from body text and whose level is distinguishable from other heading levels, and the heading markers are not shown as characters.
- Block structure — R2: Consecutive lines that open with a list marker, a bullet or a number followed by a delimiter, are shown as list entries, each carrying its own text with a bullet or its own number, deeper indentation of the source producing visibly deeper nesting, and the source marker characters are not shown as characters.
- Block structure — R3: Lines that open with a quote marker are shown as quoted content visually set apart from surrounding body text, and the quote markers are not shown as characters.
- Block structure — AC1: In a session, an answer containing a top-level heading, a second-level heading and body text shows the two headings set apart from the body and from each other, with no heading markers visible as characters.
- Block structure — AC2: In a session, an answer containing a bulleted list with a nested entry and a numbered list shows each entry with its bullet or its own number, the nested entry visibly deeper than its parent, and no list markers visible as characters.
- Block structure — AC3: In a session, an answer containing a quoted passage shows that passage set apart from the surrounding body, with no quote markers visible as characters.

### 2. Inline markup inside the reply
- Inline markup — R4: Bold, italic, strikethrough and inline code spans in the reply each get a visual treatment distinct from the surrounding text and from one another, and their delimiting characters are not shown as characters.
- Inline markup — R5: A marker that sits inside a word, such as an underscore in an identifier, never becomes emphasis; the identifier is shown character for character as the agent wrote it.
- Inline markup — R6: A marker without its closing partner, as happens while an answer is still arriving, is shown as the literal characters written, and no part of the surrounding text is dropped or reordered.
- Inline markup — AC4: In a session, an answer containing a bold run, an italic run, a struck-through run and an inline code span shows four visually different treatments, and none of their delimiting characters is visible.
- Inline markup — AC5: An answer whose text contains an identifier with underscores inside a word, next to ordinary emphasis, shows the identifier with every underscore intact and applies emphasis only where the agent marked it.
- Inline markup — AC6: An answer that ends in the middle of an emphasis run shows the opening characters as text together with everything that had arrived, losing nothing.

### 3. Tables keep their shape and fit the width
- Tables — R7: A header line, a separator line and body lines forming a table are shown as an aligned grid whose columns are visually separated and whose header row is distinguishable from body rows, and the pipe and separator characters of the source are not shown as characters.
- Tables — R8: A table whose natural width exceeds the visible width is still shown entirely inside the visible width, by narrowing and continuing its cells, with no cell text lost.
- Tables — AC7: In a session, an answer containing a three-column table shows an aligned grid with visibly separated columns and a header row distinguishable from the body, with no pipe or separator characters visible.
- Tables — AC8: A table whose columns do not fit the visible width is shown entirely inside the width, with every cell's text readable and no character dropped.

### 4. Fenced code is framed and highlighted
- Code blocks and highlighting — R9: A fenced block is shown as a frame set apart from body text, carrying the language its fence declares as a label when one is declared, with the code inside the frame and the fence characters not shown as characters.
- Code blocks and highlighting — R10: Code inside a fence whose declared language is one of the highlighted languages is shown with its keywords, string literals, comments and numeric literals each visually distinguishable from plain identifiers and from one another, and the same code body declared under two different highlighted languages is shown with a different distribution of highlighting.
- Code blocks and highlighting — R11: Code inside a fence with no declared language, or with a language outside the highlighted set, is shown framed, indented and complete but unhighlighted, and no character of it is lost even when a code line is longer than the visible width.
- Code blocks and highlighting — R12: Highlighting stays inside a fenced block; prose outside a fence that happens to contain words or characters resembling a keyword, a string or a comment is shown unhighlighted.
- Code blocks and highlighting — AC9: In a session, an answer containing a fenced block that declares a language shows a frame, the declared language as a label, and the code inside, with no fence characters visible.
- Code blocks and highlighting — AC10: The same short code body declared first under one highlighted language and then under another is shown with visibly different highlighting, and within one highlighted block a keyword, a string literal, a comment and a number are each told apart from plain identifiers.
- Code blocks and highlighting — AC11: A fenced block with no declared language and a fenced block declaring an unknown language are both shown framed and complete without highlighting, including a code line longer than the visible width whose characters all remain present.
- Code blocks and highlighting — AC12: An answer whose prose mentions a word resembling a language keyword or carries a quotation mark shows no highlighting outside its fenced block.

### 5. Faithful rendering while arriving, without styling, at any width and in any script
- Fidelity — R13: Where the destination cannot show visual styling, the same reply is shown as plain characters in which the structure is still readable from characters alone: heading text set apart on its own line, list bullets and numbers present, table grid lines present, and a code frame with its language label present.
- Fidelity — R14: While an answer is still arriving, rendering it again after more has arrived produces the same form for the part that had already arrived, and an unfinished construct — a fence without its closing line, a table without its separator, an unfinished emphasis run — keeps its text and completes once the rest arrives.
- Fidelity — R15: At any visible width, narrow or wide, the shown reply contains every character of the agent's text apart from the markup delimiters the shown form replaces, and wrapping never drops, duplicates or reorders text.
- Fidelity — R16: Text in any script and any language is shown the same way as Latin text: headings, lists, quotes, tables and code blocks are recognised in it and its characters are shown intact.
- Fidelity — AC13: A reply shown where visual styling cannot be displayed appears as plain characters in which headings, list bullets and numbers, table grid lines and the code frame with its language label are still recognisable, with no invisible styling characters in that output.
- Fidelity — AC14: Showing a growing answer at successive moments gives identical output for the part that had already arrived, and a fence or table that was unfinished at one moment is completed when the rest arrives.
- Fidelity — AC15: Showing a reply containing a heading, a list, a table, a code block and a long paragraph at a narrow, a medium and a wide visible width gives, in every case, an output containing every character of the reply text apart from the replaced markup delimiters.
- Fidelity — AC16: An answer written in a non-Latin script and an answer written in a Latin script are each shown with their headings, lists and code blocks recognised and their characters intact.

### 6. One rendering everywhere in the session, including after a restart and a width change
- One rendering across the session — R17: The rendering is used wherever an agent reply appears in the session: the answer while it is still arriving, the same answer once finished, and the dialog restored from saved history after a restart.
- One rendering across the session — R18: When the visible width changes, the answer on screen is shown again in the new width with no text lost or duplicated, and the input area and the work state stay usable.
- One rendering across the session — AC17: The answer to one request reads as formatted text while it is arriving, reads identically once it is finished, and reads identically again in the dialog shown after the client is restarted.
- One rendering across the session — AC18: After the visible width changes, the answer on screen is shown again for the new width with all of its text present exactly once, and the input area and the work state stay usable.
- Overall result — AC19: A person looking at a session in which the agent answered with headings, a list, a table, inline markup and a code block sees a formatted document rather than markup characters; judged by review.

## Scope Boundaries

- Recognising and rendering the agent's own reply text into the session: headings, unordered and ordered lists with nesting, blockquotes, emphasis, strikethrough, inline code spans, tables and fenced code blocks.
- Highlighting the code inside a fenced block according to the language the fence declares.
- Keeping the rendered form faithful while the answer is still arriving, where styling cannot be shown, and across a change of visible width.
- Using the same rendering wherever an agent reply appears in the session: the live answer, the finished answer and the dialog restored from saved history.
- Changing the session layout, its regions, its keyboard handling or the way the answer streams in; those are other tasks of the same release.
- Rendering the owner's own typed message as markdown beyond its present treatment.
- A complete highlighter for every language that exists: the highlighted set is chosen and everything else renders framed and complete without highlighting.
- Constructs outside the agent reply such as images, embedded markup, mathematics or diagrams.
- Changing what the engine answers or how it composes its reply.
- Changing the client's non-interactive command output.

## Risks

- The reference product's exact appearance was neither described by the owner nor researchable during this run, so the required behaviour is decided from the release request's own list of constructs. An audit comparing the result against a particular screen of another product could report differences in shades or glyphs as gaps; the intent recorded here is parity of constructs, not a copy of a palette.
- Highlighting invites scope creep: covering many languages or complete grammars can make the task unfinishable and slow the session. The bounded highlighted set and the unhighlighted fallback exist to prevent that.
- Over-eager recognition is a real hazard in this product: identifiers with underscores and engine messages quoting paths and codes have repeatedly been mangled by markup handling. R5, R6, AC5 and AC12 exist because of it, and a highlighting pass that painted prose would be a regression.
- Showing a reply again on every arriving step multiplies work; a heavy highlighting pass could make a long answer crawl while the owner is still typing. The requirement that the already-arrived part stay identical bounds this.
- A wide table or a long code line is the likeliest place to lose agent-written text, and losing it would be a silent data defect; AC8, AC11 and AC15 exist to catch it.
- Existing expectations about the shape of a shown reply may need to change together with the behaviour; the behaviour and its premise change together, and nothing is weakened merely to pass.

## Open Questions

- None.

## Assumptions

- The highlighted set of languages is chosen by the developer from what coding work commonly puts in a fence — at least one general-purpose programming language, one data or configuration format, one shell language and one markup or style language — and anything outside that set is shown framed and complete without highlighting.
- Highlighting applies to fenced blocks only; indented code without a fence stays ordinary text, because the agent's replies use fences.
- The visual treatments — colours, weights, frame characters — are chosen for distinctness, not copied from another product's palette, so a different shade than another tool uses is not a defect.
- Visual styling is emitted only where the destination can show it; a captured or piped run stays plain, as the client already behaves.
- Long code lines and wide tables are continued inside the visible width rather than cut, because losing agent-written text was never acceptable in this client.
- A fence that has not arrived in full is shown as a frame in progress, so the owner sees the code take shape instead of a placeholder.
- The owner's own message keeps its present treatment; this task changes the agent's side only.

## Related Documents

- README.md
- CHANGELOG.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — Initial specification for showing agent replies as formatted text with highlighted code in the Forgel Code client.
- 1.1.0 — Grouped requirements and acceptance into six cohesive work packages within the four-criterion limit, removed implementation-facing wording from requirements, acceptance, constraints, goals, stories, risks and assumptions, and made the overall-look criterion review-only.
