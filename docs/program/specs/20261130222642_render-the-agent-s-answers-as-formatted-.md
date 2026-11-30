# Task Spec: Render the agent's answers as formatted markdown with highlighted code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Render the agent's answers as formatted markdown with highlighted code |
| Project | — |
| Task | `20261130222642_render-the-agent-s-answers-as-formatted-` |
| Plan | `20261130220006_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T22:26:42+00:00 |
| Source | Plan `20261130220006_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code currently shows the agent's answer as raw characters: a heading, a list, a table, a code block and inline emphasis all arrive looking like plain text, and code arrives as undifferentiated lines. The milestone is judged on the reading experience of the session, so answers must read as formatted text — headings, lists, quotes, tables, inline emphasis and code shown as its own labelled block with its content told apart by kind — while the answer is still arriving and after it is scrolled back to.

**Outcome:** An answer produced by the agent is displayed in the session as formatted text: headings stand out from body text, list items keep their markers and nesting, quotes and tables are laid out as such, inline emphasis and inline code are marked, and code appears as a separate labelled block in which keywords, strings, comments and numbers are visually distinguishable. Formatting is a property of the text, so an unfinished answer is displayed formatted as far as it has arrived and completes without a character being lost, duplicated or reordered; the same words appear with no styling when the session produces plain output; nothing is dropped at any width.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to the reference terminal agent by the 20/80 principle — that product formats the agent's replies for the terminal instead of printing raw markup. This task delivers the reading half of that experience. The client stays a thin display of the agent's own words and only the client is rebuilt.

## User Experience

The owner reads the agent's answer in the session and it looks like a document rather than source text: a heading is visibly a heading, a list is a list, a quote is set apart, a table lines up in columns, bold and inline code are visibly emphasised, and a code block appears as its own labelled block with the code inside coloured so keywords, strings, comments and numbers stand apart. While the answer is still arriving the owner already sees it formatted, and the formatting completes as the rest arrives without text jumping away or being lost. Scrolling back to an earlier answer shows the same formatted appearance. On a narrow window nothing is cut off: prose wraps, tables narrow their columns and code keeps every character. When output is captured without styling, the owner sees the same words with the markers gone and no stray styling characters.

## Roadmap

—

## Goals

- The owner reads the agent's answers in the session as formatted text with headings, lists, quotes, tables, inline emphasis and code displayed as such.
- Code appears as its own labelled block, with its content told apart by kind of token and preserved character for character.
- Formatting holds while the answer is still arriving and after it completes, with no text lost or duplicated between steps.
- The displayed content fits any available width without dropping characters, and appears as the same plain words when styling is absent.

## Non-Goals

- Changing the engine, its answer text or its contract; the client displays what the engine sent
- Live streaming mechanics, interrupt, input handling, screen regions and scrolling controls — other tasks of this milestone; this task covers the formatted appearance of the answer content itself
- File-change diffs and in-session confirmation of changes — a separate task of this milestone
- Action and tool-call listing — a separate task of this milestone
- A pixel-identical reproduction of another product's colours or layout
- Rewriting, translating, summarising or truncating the agent's text to make it fit
- Written documentation of the formatting rules
- Any automated check that reads a documentation file

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client lives in its own public repository in the same organisation as the engine. | D-001, D-005 (user, 2026-11-16 21:14) |
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself. Model access, the sandbox, QA, review and release approval stay in the engine. | D-002 (user, 2026-11-16 18:31) |
| — | The client is a Python client named Forgel Code with the Pareto 20/80 scope, and imports nothing from the engine. | D-004 (user accepted, 2026-11-16 18:34) |
| — | The engine keeps its parameterized command line as the single entry point for the client; the client replaces the interactive chat mode. | D-003 (user, 2026-11-16 18:31) |
| — | Forgel Code must have reference-agent-level functionality by the 20/80 principle; a console utility with one input-output flow is explicitly not the product the owner asked for. | Owner, recorded request 20261130185610451844 and owner statements of 2026-11-30 |

## Functional Requirements

- **FR-1**: Headings of every level the format defines are displayed as headings, visually distinct from body text, with a higher level at least as prominent as a deeper one.
- **FR-2**: Unordered and ordered list items are displayed with their own marker, keep their nesting through indentation, and their text wraps within the available width.
- **FR-3**: Quoted text is displayed as quoted content visibly set apart from body text and keeps its words.
- **FR-4**: A table is displayed with aligned columns and a header row distinguishable from body rows; a table wider than the available width narrows and wraps its columns instead of losing cells.
- **FR-5**: Bold, italic, struck-through and inline-code spans are displayed with a distinct appearance, and once a span's closing marker has arrived the marker characters themselves are not shown.
- **FR-6**: A word containing an underscore inside it is displayed as written and is never treated as emphasis.
- **FR-7**: An inline marker whose closing twin has not arrived keeps its characters on screen exactly as written, and takes its formatted appearance when the closing marker arrives.
- **FR-8**: A block of code is displayed set apart from the surrounding prose and shows with it the language label the agent wrote, and shows no label when the agent wrote none.
- **FR-9**: Code content gains or loses no non-whitespace character and no line: its indentation, blank lines and line breaks survive, and a code line longer than the available width is displayed in full rather than shortened.
- **FR-10**: Code whose language the session recognises is displayed with its keywords, string literals, comments and numeric literals visually distinguishable from one another and from other names, and that differentiation touches only the code text, not the label or the prose around it.
- **FR-11**: Code with no label, or with a language the session does not recognise, is displayed plainly with its full text and with no error, placeholder or lost text.
- **FR-12**: Displaying depends only on the text received so far: every arriving step of an answer is displayed formatted as far as it has arrived, and an unfinished block, table or emphasis keeps its text visible until the remainder completes it.
- **FR-13**: No text is lost or duplicated between steps: an answer displayed step by step shows the same complete formatted content as the same answer displayed at once.
- **FR-14**: Displayed lines fit the width available to the answer at display time: prose wraps at word boundaries, a word longer than that width is split across lines, no visible character is dropped at any width, and a change of width re-fits the answer.
- **FR-15**: When the session produces plain output with styling absent, the visible words are identical to the styled display, no styling information appears in it, and completed markup shows no marker characters.
- **FR-16**: An answer that contains no markup is displayed as its own text, unchanged, with no decoration added.
- **FR-17**: An answer scrolled back to is displayed in the same formatted appearance as when it arrived.

## User Stories

- As the owner, I want the agent's answer to read as a formatted document in my terminal, so that I understand it without mentally parsing markup characters.
- As the owner, I want code from the agent shown as a labelled block with keywords, strings and comments told apart, so that I can read code quickly inside a dense answer.
- As the owner, I want the answer to look formatted while it is still being written and when I scroll back to it later, so that the session feels like an environment rather than a printout.
- As the owner, I want tables and long lines to fit my window without losing content, so that I can read the whole answer at any size.

## Acceptance Criteria

- **AC-1**: An answer carrying a top-level and a second-level heading, an unordered list with a nested item, an ordered list, a quote and a table with a header and body rows is displayed with each of these visually distinguished from body text and from the others. Judged by the repository test gate.
- **AC-2**: A table whose columns exceed the available width is displayed with every cell's text present, its columns wrapped inside the width, and its header row distinguishable from body rows. Judged by the repository test gate.
- **AC-3**: A line mixing bold, italic, struck-through text, an inline code span and a word with inner underscores is displayed with the emphasis applied, the code span marked, the markers gone once complete, and the underscored word unchanged character for character. Judged by the repository test gate.
- **AC-4**: A line whose emphasis is not yet closed keeps its marker characters and its words on screen, and is displayed as emphasis once the closing marker is present in the following step. Judged by the repository test gate.
- **AC-5**: Code labelled with a language the session recognises carries distinguishable appearance for keywords, string literals, comments and numeric literals, while the label and the surrounding prose carry none. Judged by the repository test gate.
- **AC-6**: Code with no label and code with an unrecognised label are displayed plainly with their full text and no error indication. Judged by the repository test gate.
- **AC-7**: Code containing mixed indentation, a blank line, trailing spaces and a line longer than the available width is displayed with no non-whitespace character added, removed or reordered and with every original line still separable. Judged by the repository test gate.
- **AC-8**: An answer delivered in several consecutive pieces is displayed formatted after each piece, keeps every piece's text visible, and its final appearance is identical to displaying the whole answer at once. Judged by the repository test gate.
- **AC-9**: In a live session, an unfinished answer arriving in pieces already reads as formatted while it is being written, and no visible text disappears or repeats as it completes. Judged by review.
- **AC-10**: Displaying the same answer at a very narrow width and at a wide width yields the same visible characters, wrapped in the narrow case and not truncated in the wide one. Judged by the repository test gate.
- **AC-11**: Displaying the same answer with styling absent yields exactly the visible words of the styled display, with no styling information and no markup markers in it. Judged by the repository test gate.
- **AC-12**: An answer of plain prose and punctuation, including characters that resemble markup but are not, is displayed exactly as written. Judged by the repository test gate.
- **AC-13**: In a live session, an answer containing a heading, a list, a table and labelled code reads as a formatted document rather than source text. Judged by review.
- **AC-14**: In a live session, an answer scrolled back to still reads as formatted text rather than raw markup. Judged by review.

## Work Packages

### 1. Block structure of an answer
- Headings of every level the format defines are displayed as headings, visually distinct from body text, with a higher level at least as prominent as a deeper one.
- Unordered and ordered list items are displayed with their own marker, keep their nesting through indentation, and their text wraps within the available width.
- Quoted text is displayed as quoted content visibly set apart from body text and keeps its words.
- A table is displayed with aligned columns and a header row distinguishable from body rows; a table wider than the available width narrows and wraps its columns instead of losing cells.
- An answer carrying a top-level and a second-level heading, an unordered list with a nested item, an ordered list, a quote and a table with a header and body rows is displayed with each of these visually distinguished from body text and from the others. Judged by the repository test gate.
- A table whose columns exceed the available width is displayed with every cell's text present, its columns wrapped inside the width, and its header row distinguishable from body rows. Judged by the repository test gate.

### 2. Inline emphasis and inline code
- Bold, italic, struck-through and inline-code spans are displayed with a distinct appearance, and once a span's closing marker has arrived the marker characters themselves are not shown.
- A word containing an underscore inside it is displayed as written and is never treated as emphasis.
- An inline marker whose closing twin has not arrived keeps its characters on screen exactly as written, and takes its formatted appearance when the closing marker arrives.
- A line mixing bold, italic, struck-through text, an inline code span and a word with inner underscores is displayed with the emphasis applied, the code span marked, the markers gone once complete, and the underscored word unchanged character for character. Judged by the repository test gate.
- A line whose emphasis is not yet closed keeps its marker characters and its words on screen, and is displayed as emphasis once the closing marker is present in the following step. Judged by the repository test gate.

### 3. Code blocks and telling code apart by kind
- A block of code is displayed set apart from the surrounding prose and shows with it the language label the agent wrote, and shows no label when the agent wrote none.
- Code content gains or loses no non-whitespace character and no line: its indentation, blank lines and line breaks survive, and a code line longer than the available width is displayed in full rather than shortened.
- Code whose language the session recognises is displayed with its keywords, string literals, comments and numeric literals visually distinguishable from one another and from other names, and that differentiation touches only the code text, not the label or the prose around it.
- Code with no label, or with a language the session does not recognise, is displayed plainly with its full text and with no error, placeholder or lost text.
- Code labelled with a language the session recognises carries distinguishable appearance for keywords, string literals, comments and numeric literals, while the label and the surrounding prose carry none. Judged by the repository test gate.
- Code with no label and code with an unrecognised label are displayed plainly with their full text and no error indication. Judged by the repository test gate.
- Code containing mixed indentation, a blank line, trailing spaces and a line longer than the available width is displayed with no non-whitespace character added, removed or reordered and with every original line still separable. Judged by the repository test gate.

### 4. Formatted while the answer arrives
- Displaying depends only on the text received so far: every arriving step of an answer is displayed formatted as far as it has arrived, and an unfinished block, table or emphasis keeps its text visible until the remainder completes it.
- No text is lost or duplicated between steps: an answer displayed step by step shows the same complete formatted content as the same answer displayed at once.
- An answer delivered in several consecutive pieces is displayed formatted after each piece, keeps every piece's text visible, and its final appearance is identical to displaying the whole answer at once. Judged by the repository test gate.
- In a live session, an unfinished answer arriving in pieces already reads as formatted while it is being written, and no visible text disappears or repeats as it completes. Judged by review.

### 5. Fitting the available width and plain output
- Displayed lines fit the width available to the answer at display time: prose wraps at word boundaries, a word longer than that width is split across lines, no visible character is dropped at any width, and a change of width re-fits the answer.
- When the session produces plain output with styling absent, the visible words are identical to the styled display, no styling information appears in it, and completed markup shows no marker characters.
- Displaying the same answer at a very narrow width and at a wide width yields the same visible characters, wrapped in the narrow case and not truncated in the wide one. Judged by the repository test gate.
- Displaying the same answer with styling absent yields exactly the visible words of the styled display, with no styling information and no markup markers in it. Judged by the repository test gate.

### 6. Plain answers and re-reading earlier answers
- An answer that contains no markup is displayed as its own text, unchanged, with no decoration added.
- An answer scrolled back to is displayed in the same formatted appearance as when it arrived.
- An answer of plain prose and punctuation, including characters that resemble markup but are not, is displayed exactly as written. Judged by the repository test gate.
- In a live session, an answer containing a heading, a list, a table and labelled code reads as a formatted document rather than source text. Judged by review.
- In a live session, an answer scrolled back to still reads as formatted text rather than raw markup. Judged by review.

## Scope Boundaries

- Headings, unordered and ordered lists, nesting, quotes and tables in the agent's replies
- Inline emphasis, struck-through text and inline code, including words with inner underscores that are not emphasis
- Code blocks: their separation from prose, the language label the agent wrote, preserved content, and differentiation of code by kind of token for languages the session recognises
- Displaying an answer that is still arriving, step after step, without loss or duplication of text
- Fitting the displayed answer to the width available at display time without dropping content
- Plain output in which styling is absent but the visible words are identical
- Answers that contain no markup at all
- Formatted appearance retained when an earlier answer is scrolled back to
- Changing the engine, its answer text or its contract; the client displays what the engine sent
- Live streaming mechanics, interrupt, input handling, screen regions and scrolling controls — other tasks of this milestone; this task covers the formatted appearance of the answer content itself
- File-change diffs and in-session confirmation of changes — a separate task of this milestone
- Action and tool-call listing — a separate task of this milestone
- A pixel-identical reproduction of another product's colours or layout
- Rewriting, translating, summarising or truncating the agent's text to make it fit
- Written documentation of the formatting rules
- Any automated check that reads a documentation file

## Risks

- The reference product's own token vocabulary, appearance and code-block decoration could not be read from authoritative pages — only summary descriptions were reachable — so a richer or differently organised reading experience may still fall short of what the owner expects from parity; the minimum set fixed here may need a follow-up change.
- Deep or exotic markup in a reply — nested tables, footnotes, reference-style links, embedded raw markup — is not covered here, so an owner reading such an answer may see it less formatted than expected.
- Width handling for non-Latin scripts and combined glyphs can break table alignment and wrapping; misaligned tables would read as a regression of the reading experience.
- Displaying an answer afresh on every arriving step can become visibly slow on very long answers with many blocks, which would undermine the experience of reading a formatted answer while it is written.
- Unfinished markup arrives constantly while an answer is being written; a display that required complete markup would show raw markers for most of the answer, so tolerance of incomplete markup is a real failure point.
- The session's treatment of concealed or protected content interacts with formatted display; careless formatting could expose content the session currently hides.
- Telling code apart by kind must never add, remove or reorder characters; a display that does would corrupt the code the owner is reading.
- A terminal font that lacks the box-drawing characters would show fallback glyphs and broken borders, which a reviewer could read as a formatting failure.

## Open Questions

- The reference product's exact token vocabulary, colours and code-block decoration were not available from authoritative sources during research — only summary descriptions were reachable. This specification fixes a minimum set (keywords, strings, comments, numbers, with the rest as extension); the review should say whether that reads as parity or needs a follow-up change.

## Assumptions

- Similarity to the reference product means the behaviour and reading quality described here, not identical colours, glyphs or block decoration.
- Differentiation by token kind covers at least keywords, string literals, comments and numeric literals, with function, type and attribute names a welcome extension, for the languages the agent commonly writes; any other language falls back to plain display.
- A language is recognised by the label the agent wrote with the code; alternative spellings of the same language count as that language, and an absent or unknown label means plain display.
- A tab inside a block of code is displayed as an equivalent run of spaces so columns stay aligned; apart from that equivalence code whitespace is preserved as sent.
- Incomplete markup is tolerated rather than rejected, because the answer is displayed while it is produced.
- The width used for fitting is the width available to the answer at display time, so a resized window re-fits the answer.
- The client keeps the dialog text, so an earlier answer can be re-displayed already formatted from the text that was kept.
- The visible words mean the characters a reader sees with styling left out; two displays differing only in styling have identical visible words.
- Where the engine already requires its own confirmation for a change, this task inherits that decision and neither displays nor duplicates it.
- Width handling for non-Latin scripts and combined glyphs follows what the client already does for dialog text.

## Related Documents

- docs/engine-contract.md
- README.md
- CHANGELOG.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification for formatted markdown rendering with highlighted code in the Forgel Code client.
- 1.1.0 — 2026-11-30 — Rewritten after the release requirements review: titled work packages with integer indices and at most four acceptance criteria each, every index used exactly once, implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions.
