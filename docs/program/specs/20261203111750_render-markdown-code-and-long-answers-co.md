# Task Spec: Render markdown, code and long answers correctly in the terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Render markdown, code and long answers correctly in the terminal |
| Project | — |
| Task | `20261203111750_render-markdown-code-and-long-answers-co` |
| Plan | `20261203105546_the-owner-reports-that-the-released-forg` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-03T11:17:50+00:00 |
| Source | Plan `20261203105546_the-owner-reports-that-the-released-forg` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Agent answers containing markdown structure, fenced code, diffs, non-ASCII text or content larger than the terminal are not presented as readable formatted text in the terminal client: markup characters and block delimiters reach the reader, and content exceeding the window width or height risks being clipped, lost or scrambled. This task closes the answer-format part of the owner's unusability report so that the real-terminal gate can then assert the same formats end to end.

**Outcome:** Every answer the client presents is readable as formatted text: headings, lists, emphasis, inline code, tables, quotations and separators appear without their markup source; code appears as code with exact characters; diffs show additions, removals, context and hunk boundaries distinguishably and completely; answers taller than the window and wider than the terminal keep every line and character exactly once in the order produced; Cyrillic, CJK and emoji text stays intact and table columns stay aligned; answers arriving in pieces finish identically to answers received whole; malformed markup loses nothing and prints no raw markup characters; plain answers stay unchanged character for character.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code. A terminal client is only usable if what the agent says reads as text a person can follow — formatted, complete and never truncated by the terminal's dimensions — because diffs, markdown answers and long outputs are the normal shape of an agent's reply.

## User Experience

The owner asks a question, watches the answer appear and reads it in the terminal: titles look like titles, list items are indented under their parent, emphasis and inline code read naturally with no stray asterisks or backticks, tables line up, quoted material and separators are visibly separate blocks, code appears as code with its exact characters, and a diff is immediately recognisable as additions and removals with nothing missing. A long answer can be read to its end with the window's own scrolling, and a wide line continues onto the next row instead of being cut off. Russian, CJK and emoji text appears exactly as written. If the answer is still arriving, the finished view looks exactly as it would have if it arrived at once.

## Roadmap

—

## Goals

- Every markdown construct the client promises in its answers — headings, lists, emphasis, inline code, tables, quotations and separators — is presented as readable formatted text with no markup source shown.
- Fenced code is presented as code with its exact characters preserved and never reinterpreted as markup.
- Diffs are presented so a reader can tell additions, removals, context and hunk boundaries apart, with no line lost or repeated.
- Answers longer than the window and wider than the terminal are presented complete, in order, with no character dropped or duplicated.
- Non-ASCII answers, including table content, are presented intact and aligned.
- Formatting is stable for answers arriving in pieces and for answers containing malformed or unknown markup, and plain answers stay unchanged.

## Non-Goals

- No new answer formats or new agent capabilities are introduced; only the presentation of answers the client already receives changes.
- Input latency, repeated status output, selection loss and visible redraws of the current view are not the subject of this task; they belong to the other steps of this release and are asserted by the real-terminal gate that follows.
- Text selection and clipboard behaviour are not asserted here.
- Syntax colouring of code beyond distinguishing it as code is not required.
- The engine's answer content, its streaming behaviour and its answer quality are not redesigned; no engine change is expected for this task.
- The client is not rewritten; its existing presentation path is made correct and its existing checks are extended, never weakened.
- No automated check that reads a documentation file is added as evidence.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-010: The client must provide non-linear I/O, keyboard handling such as arrows, unlimited input length, and Markdown highlighting. | Owner: 'Нужна та же система работы с I/O (т.е. не один линейный поток), обработка клавиатуры - стрелки и т.д., без ограничений на длину ввода, подсветка markdown в ответах' |
| — | D-011: The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies, and context/history, and must not be a single-threaded I/O loop. | Owner: 'диалог с агентом - не однопоточный I/O, отображение tool calls и действий, диффы, подсветка markdown в ответах, контекст/история и т.д.' |
| — | D-002: The client is a thin UI over the engine's parameterized commands; model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, accepted proposal of 2026-11-16 |
| — | D-019: Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, including the different answer formats such as diffs and markdown. | Owner message, 2026-12-02: 'нужен полноценный e2e в реальном терминале ... разные форматы ответа - диффы, маркдаун и т.д.' |
| — | D-020: Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02, recorded as explicit non-acceptance of stand-in verification |
| — | D-023: Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | Owner: 'надо дописать пункт про удаление теста на README т.к. он нарушает текущий процесс' |
| — | D-022: Changing the engine is permitted in this line of work when required to reach the agreed experience, and must be justified. | Owner: 'Да можешь менять движок в этом релизе если это требуется' |

## Functional Requirements

- **FR-1**: A heading in an agent answer is presented as a heading: its text shown with no leading markup characters and visually distinguished as a title when the terminal can show styling, otherwise standing on its own line as plain text.
- **FR-2**: Bullet and numbered list items are presented with their marker shown once and their nesting shown by indentation; the list's source syntax is never printed as content.
- **FR-3**: Emphasis and inline code inside an answer are presented with their meaning — visually distinct when the terminal can show styling and, when it cannot, as the plain text without the surrounding delimiter characters; those delimiters are never printed as part of the text.
- **FR-4**: A table in an answer is presented as aligned columns whose cell text is readable without the column delimiter syntax being printed, and every cell value present in the answer is present in the presented table.
- **FR-5**: Quoted material and horizontal separators in an answer are presented as a visibly separate quoted block and as a separator line, without their markup source being printed.
- **FR-6**: A fenced code block is presented as code: the fence lines and any language tag are not printed as content, the code lines appear verbatim, and the block is visually separated from the surrounding prose.
- **FR-7**: A code line longer than the visible width keeps all of its characters: it continues onto following rows with a visible continuation and is never clipped, dropped or silently truncated.
- **FR-8**: Characters inside a code block that would otherwise be markup are shown literally, so code content is never altered by formatting.
- **FR-9**: A diff answer shows every hunk boundary, added line, removed line and context line, with added and removed lines distinguishable from context lines and from each other, and every line of the diff present in the answer appears exactly once.
- **FR-10**: An answer longer than the terminal window is presented in full: reading the presented output from beginning to end yields every line of the answer exactly once, with nothing lost and nothing duplicated.
- **FR-11**: Content wider than the terminal is presented without dropping any character: text exceeding the visible width continues on the next row and never overwrites text already presented.
- **FR-12**: Non-ASCII text — Cyrillic, CJK, accented Latin and emoji — is presented with every character intact, and when such text appears in a table the columns still align.
- **FR-13**: Answer content is presented in the order it was produced; no block is reordered, repeated or interleaved with an unrelated block.
- **FR-14**: When an answer arrives in pieces, its finished presentation applies the same formatting as the same answer received in one piece, and no markup source remains printed in the finished view.
- **FR-15**: Malformed or unknown markup neither swallows the content that follows it nor prints raw markup characters: the affected text is presented as ordinary text and the remainder of the answer is presented normally.
- **FR-16**: Answer text containing no markup is presented unchanged, character for character.

## User Stories

- As the owner working in a repository, I want an agent's markdown answer to read as formatted text so that I can follow a plan or explanation without decoding markup syntax.
- As the owner reviewing a change, I want a diff in an answer to show additions and removals distinguishably and completely so that I can judge the change in the terminal.
- As the owner reading a long or wide answer, I want every line and character to be present in order so that nothing the agent said is lost to the terminal's dimensions.
- As the owner writing in Russian or quoting non-ASCII content, I want that text to appear intact and aligned so that the answer looks as it was written.

## Acceptance Criteria

- **AC-1**: An answer containing headings, bullet and numbered lists with nesting is presented with heading and item text shown without their source markup characters and with indentation reflecting the nesting.
- **AC-2**: An answer containing emphasis, inline code, a quotation and a table is presented with each element's text shown without its delimiters, the quoted material visibly separate, and the table's cell values readable in aligned columns.
- **AC-3**: Every cell value present in a table in the answer is present in the presented table and the column delimiter syntax is not printed, judged on the same presented answer as the other formatted elements.
- **AC-4**: An answer containing a fenced code block is presented with the code lines verbatim, with no fence line and no language tag printed as content, and with markup-looking characters inside the block shown literally.
- **AC-5**: A code line longer than the visible width is fully readable across rows with no character missing, and the presented code contains no character that was not in the code.
- **AC-6**: A diff answer is presented with every line exactly once and with added and removed lines distinguishable from context lines and from each other.
- **AC-7**: An answer longer than the window and containing content wider than the terminal, read from beginning to end of the presented output, contains every line and every character exactly once and in the order produced.
- **AC-8**: An answer containing Cyrillic, CJK text and emoji is presented with every character intact, and a table whose cells contain such text keeps its columns aligned.
- **AC-9**: The finished presentation of an answer delivered in pieces is identical to the finished presentation of the same answer delivered whole, with no markup source printed.
- **AC-10**: An answer containing malformed or unknown markup leaves no raw markup characters and loses none of the following content, and an answer containing no markup is presented unchanged character for character.
- **AC-11**: Review confirms that the promised answer formats are demonstrated on answer content the client itself presents rather than on a hand-written expectation, and that no pre-existing behaviour check was removed or weakened.

## Work Packages

### 1. Formatted markdown structure in answers
- A heading in an agent answer is presented as a heading: its text shown with no leading markup characters and visually distinguished as a title when the terminal can show styling, otherwise standing on its own line as plain text.
- Bullet and numbered list items are presented with their marker shown once and their nesting shown by indentation; the list's source syntax is never printed as content.
- Emphasis and inline code inside an answer are presented with their meaning — visually distinct when the terminal can show styling and, when it cannot, as the plain text without the surrounding delimiter characters; those delimiters are never printed as part of the text.
- A table in an answer is presented as aligned columns whose cell text is readable without the column delimiter syntax being printed, and every cell value present in the answer is present in the presented table.
- Quoted material and horizontal separators in an answer are presented as a visibly separate quoted block and as a separator line, without their markup source being printed.
- An answer containing headings, bullet and numbered lists with nesting is presented with heading and item text shown without their source markup characters and with indentation reflecting the nesting.
- An answer containing emphasis, inline code, a quotation and a table is presented with each element's text shown without its delimiters, the quoted material visibly separate, and the table's cell values readable in aligned columns.
- Every cell value present in a table in the answer is present in the presented table and the column delimiter syntax is not printed, judged on the same presented answer as the other formatted elements.

### 2. Code blocks and diffs presented as code and as a diff
- A fenced code block is presented as code: the fence lines and any language tag are not printed as content, the code lines appear verbatim, and the block is visually separated from the surrounding prose.
- A code line longer than the visible width keeps all of its characters: it continues onto following rows with a visible continuation and is never clipped, dropped or silently truncated.
- Characters inside a code block that would otherwise be markup are shown literally, so code content is never altered by formatting.
- A diff answer shows every hunk boundary, added line, removed line and context line, with added and removed lines distinguishable from context lines and from each other, and every line of the diff present in the answer appears exactly once.
- An answer containing a fenced code block is presented with the code lines verbatim, with no fence line and no language tag printed as content, and with markup-looking characters inside the block shown literally.
- A code line longer than the visible width is fully readable across rows with no character missing, and the presented code contains no character that was not in the code.
- A diff answer is presented with every line exactly once and with added and removed lines distinguishable from context lines and from each other.

### 3. Complete presentation of long, wide and non-ASCII answers
- An answer longer than the terminal window is presented in full: reading the presented output from beginning to end yields every line of the answer exactly once, with nothing lost and nothing duplicated.
- Content wider than the terminal is presented without dropping any character: text exceeding the visible width continues on the next row and never overwrites text already presented.
- Non-ASCII text — Cyrillic, CJK, accented Latin and emoji — is presented with every character intact, and when such text appears in a table the columns still align.
- Answer content is presented in the order it was produced; no block is reordered, repeated or interleaved with an unrelated block.
- An answer longer than the window and containing content wider than the terminal, read from beginning to end of the presented output, contains every line and every character exactly once and in the order produced.
- An answer containing Cyrillic, CJK text and emoji is presented with every character intact, and a table whose cells contain such text keeps its columns aligned.

### 4. Stable formatting for answers arriving in pieces, malformed markup and plain text
- When an answer arrives in pieces, its finished presentation applies the same formatting as the same answer received in one piece, and no markup source remains printed in the finished view.
- Malformed or unknown markup neither swallows the content that follows it nor prints raw markup characters: the affected text is presented as ordinary text and the remainder of the answer is presented normally.
- Answer text containing no markup is presented unchanged, character for character.
- The finished presentation of an answer delivered in pieces is identical to the finished presentation of the same answer delivered whole, with no markup source printed.
- An answer containing malformed or unknown markup leaves no raw markup characters and loses none of the following content, and an answer containing no markup is presented unchanged character for character.
- Review confirms that the promised answer formats are demonstrated on answer content the client itself presents rather than on a hand-written expectation, and that no pre-existing behaviour check was removed or weakened.

## Scope Boundaries

- Presentation of markdown structure in agent answers: headings, bullet and numbered lists with nesting, emphasis, inline code, tables, quotations and separators.
- Presentation of fenced code blocks, including code content that must never be reinterpreted as markup.
- Presentation of diff answers: hunk boundaries, added lines, removed lines and context lines, all distinguishable and complete.
- Presentation of content exceeding the terminal's width or height: full retention, continuation of wide lines, reading order preserved.
- Correct handling of non-ASCII text, including column alignment in tables containing such text.
- Formatting stability when an answer arrives in pieces, and behaviour for malformed or unknown markup and for answers with no markup at all.
- Formatting behaviour on terminals that cannot show styling: the same text must remain readable without raw markup characters.
- No new answer formats or new agent capabilities are introduced; only the presentation of answers the client already receives changes.
- Input latency, repeated status output, selection loss and visible redraws of the current view are not the subject of this task; they belong to the other steps of this release and are asserted by the real-terminal gate that follows.
- Text selection and clipboard behaviour are not asserted here.
- Syntax colouring of code beyond distinguishing it as code is not required.
- The engine's answer content, its streaming behaviour and its answer quality are not redesigned; no engine change is expected for this task.
- The client is not rewritten; its existing presentation path is made correct and its existing checks are extended, never weakened.
- No automated check that reads a documentation file is added as evidence.

## Risks

- Correct formatting may coexist with the client re-showing earlier lines of the current view; that conflict is caught by the real-terminal gate and must not be assumed away here.
- An answer arriving in pieces may show partial markup source while it is still coming; judging only the unfinished view would hide the defect.
- Character-width behaviour for CJK and emoji differs between terminals, so an alignment that holds in one may misalign in another.
- Presenting wide content may insert characters that alter code or text a reader would copy from the answer.
- Formatting may leak into plain answers and change text the agent produced verbatim.
- Evidence produced from hand-made expectations rather than from answers the client actually presents does not prove the reader's experience.
- Answer-format defects and terminal-session defects are reported together by the owner; fixing formats alone leaves the reported unusability unproven until the real-terminal gate passes.
- Very large answers may be cut short inside the presentation path in a way only a long-answer check reveals.

## Open Questions

- None.

## Assumptions

- Markdown structure and diff content arrive inside the answer body, so they can be recognised and presented without an engine change.
- Content wider than the terminal is continued onto the next row because that keeps every character and the reading order; clipping with an indicator is not used because it loses content.
- Vertical scrolling is the terminal's own mechanism, so an answer taller than the window is complete once every line has been shown and nothing re-shows or removes it.
- Character widths for non-ASCII text follow the rule the terminal itself applies, so the alignment the client produces matches what is displayed.
- While an answer arrives in pieces the unfinished view may show partial content, but the finished view must equal the whole-answer view.
- The real-terminal gate of this release asserts the same answer formats end to end; a regression of the behaviour specified here must make that gate fail.
- Markdown constructs not present in agent answers are not required; the constructs listed here are the ones the client promises in its answers.

## Related Documents

- README.md
- CHANGELOG.md
- docs/engine-contract.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification of the answer-format rendering task of release 0.5.0 for the client repository.
- 1.1.0 — regrouped requirements and acceptance into four cohesive work packages with integer indices of at most four acceptance criteria each, and removed implementation detail from requirements, acceptance, constraints, goals, risks and assumptions.
- 1.2.0 — gave every work package an explicit title and kept the package grouping consistent.
