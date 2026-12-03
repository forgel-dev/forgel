# Agent Run: Draw answers as the constructs they are written with

- Task: `20261203120319_draw-answers-as-the-constructs-they-are-`
- Status: `done`
- Repository: `code`
- Steps: 93
- Finished: 2026-12-03T19:16:00+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A file change in an answer is the one the answer writes itself — a fenced block that declares a change, or a unified diff written line by line; the engine's separate proposal of a file change and its confirmation were left exactly as they were, per the non-goal that only the way a diff is drawn is in scope.
- A drawn diff names each file once, from the name the change writes with the diff's own a/ and b/ prefixes and any header date removed, drops the change's own file and hunk notation, and keeps the content of every added, removed and kept line unchanged under its marker — the convention the session already uses for a proposed change.
- The real-terminal run that drives the installed client is the separate closing task of this release, so the drawing is verified here through the client's own renderer and composition, and no stand-in surface was used as evidence.
- A wrapped line of a change continues under the block indent, as a wrapped line of a fenced code block already does in this client.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 93
- Estimated input tokens (all calls): 6747989
- Provider input/output tokens: 10495513 / 73157
- Provider cache hit/miss tokens: 10400256 / 95257
- Estimated prompt at the end: 102120 tokens
- State: not needed

## Specification (`docs/program/specs/20261203120319_draw-answers-as-the-constructs-they-are-.md`)

# Task Spec: Draw answers as the constructs they are written with

## Document Information

| Field | Value |
|-------|-------|
| Feature | Draw answers as the constructs they are written with |
| Project | — |
| Task | `20261203120319_draw-answers-as-the-constructs-they-are-` |
| Plan | `20261203114106_the-owner-reports-that-the-released-forg` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-03T12:03:19+00:00 |
| Source | Plan `20261203114106_the-owner-reports-that-the-released-forg` |
| Author | Forgel requirements writer |

## Research

—

## Overview

An answer in the client's terminal surface reaches the reader as its raw markup: headings, lists, quotes, rules, emphasis, inline code, links, tables, fenced code and file changes are not shown as the constructs they are written with. The owner cannot read a released answer as structure, and nothing ties the drawn answer to the current window width, to the answer while it is still arriving, or to a conversation picked up again later.

**Outcome:** A reader of the client sees an answer as the constructs it is written with — headings, lists with nested entries, quotes, rules, emphasis, inline code, links, tables, fenced code with its declared language, and file changes as diffs with added, removed and kept lines — drawn at the current window width, while the answer arrives, after it settles and when the conversation is continued. Delimiting marks never reach the reader, no word is lost, duplicated or reordered, malformed or unsupported constructs stay as written, and the same structure still reads on a surface without colour.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of the reference agent client; the owner asked for markdown highlighting in answers, visible diffs, and a client that behaves like a normal terminal application (D-008, D-010, D-011, D-018). This task serves the part of that intent that makes an answer readable as what it is instead of as its markup.

## User Experience

The owner reads an answer in the terminal and sees a title as a title, a list as a list with nested entries placed under their parent, a quoted passage set off, a rule as a rule, a bold or emphasised word standing out, inline code set apart, a link with the place it points at, a table laid out in columns — or, when wider than the window, with every cell labelled by its column — a code block opened with its language and its code intact, and a file change laid out as a diff whose added and removed lines are distinguishable at a glance and without colour. The same answer keeps that shape while it is still arriving, code appearing as code from the moment its block opens rather than first as prose, and keeps it after it settles and when the owner comes back to the conversation later. Widening or narrowing the window re-lays the answer to the new width without losing anything.

## Roadmap

—

## Goals

- A reader of the client sees an answer as the constructs it is written with instead of as its raw markup.
- Every construct in an answer — heading, list, quote, rule, emphasis, inline code, link, table, fenced code, file change — is drawn as that construct at the current window width.
- An answer reads the same while it arrives, after it settles and when the conversation is continued.
- Malformed, unsupported and excessively nested constructs stay readable as the text they were written as.
- The structure still reads on a surface without colour.
- No offered capability and no existing check is harmed by the new drawing.

## Non-Goals

- The reported typing lag, the re-printed status message and the lost selection are the subject of other tasks of this release and are not fixed here.
- The real-terminal end-to-end run that drives the installed client in a real terminal session is a separate task of this release and is not declared or replaced here.
- No new capability of the client is added: the offered feature set (say, status, tasks, accept/rework, plan, run/pause, session history) stays as it is.
- The engine's answers, its chat mode and its messaging gateway are not redesigned; the engine is touched only if the agreed drawing cannot be reached inside the client, and every such change is justified in the task report.
- The confirmation step for a diff is not redesigned; only the way a diff is drawn is in scope.
- Display of the agent's activity, multi-line input, paging of long output and the mechanics of session continuation are not rebuilt; only the way an answer's constructs are drawn within them is in scope.
- No automated check that reads a documentation file is added; documentation correctness is judged by reading it (D-023).
- No stand-in, simulated surface or recorded output is accepted as evidence of the drawing.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Rework Forgel Code into a full interactive agent environment like the reference agent client, not a console utility with one input-output stream. | D-008 |
| — | The client must provide non-linear I/O, keyboard handling such as arrows, unlimited input length, and Markdown highlighting. | D-010 |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies, and context/history, and must not be a single-threaded I/O loop. | D-011 |
| — | The current Forgel Code client is unusable in a real terminal and the reported defects must be fixed rather than worked around. | D-018 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, including the different answer formats such as diffs and markdown. | D-019 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020 |
| — | Tests that read documentation text are forbidden; documentation correctness is judged by reading it. | D-023 |
| — | The engine may be changed in this release when required, with the change justified in the task report. | D-026 |
| — | The client remains a thin client over the engine, obtaining answers without calling a model, reading project files or running checks itself. | D-002, D-007 |

## Functional Requirements

- **FR-1**: An answer shown in the client's session presents its headings as headings, its bulleted and numbered lists as lists with nested entries placed under their parent, its quoted regions as quotes, its rules as rules, its emphasis and inline code as emphasis and inline code, and a link together with the place it points at.
- **FR-2**: No construct's own delimiting marks reach the reader as visible text of that construct: a heading, list entry, quote, rule, table, code block or emphasis is never shown with the marks it was written with.
- **FR-3**: Every word of an answer appears exactly once and in the order it was written; reading an answer as structure neither drops, duplicates nor reorders content.
- **FR-4**: Constructs nested in one another, such as a list inside a quote, a quote inside a list or emphasis inside a heading, are shown nested, and nesting deeper than the drawing supports still draws instead of failing.
- **FR-5**: A table that fits the window is drawn as a grid with a marked header, a separator and its rows aligned by column.
- **FR-6**: A table wider than the current width is drawn so that every cell is labelled with its column and stays readable; no cell is omitted.
- **FR-7**: Cell widths are measured as the terminal measures them, so a character occupying two cells keeps a table aligned around it.
- **FR-8**: A fenced block is drawn as a delimited code block with the language it declares shown at the block.
- **FR-9**: The code of a fenced block is shown unchanged, line for line; none of its characters is read as markup.
- **FR-10**: In a language the client understands, keywords, strings, comments and numbers are told apart by styling; a surface without styling is not required to make that distinction and the block must still read as code there.
- **FR-11**: A block with no declared language, or with a language the client does not understand, is still drawn as a delimited code block and never as prose.
- **FR-12**: A code line wider than the window stays fully reachable, and a code block is visibly separated from the prose before and after it.
- **FR-13**: A file change in an answer is drawn as a diff showing the files it touches and, in the order written, the lines it adds, the lines it removes and the unchanged lines it keeps as context.
- **FR-14**: Added lines and removed lines each carry their own visible marker so they are told apart without colour, and unchanged context lines are told apart from both.
- **FR-15**: The content of every added, removed and kept line is shown unchanged; only the marker and position of the line are added to what the answer wrote.
- **FR-16**: A diff can be read in full before the reader confirms it, and the confirmation keeps working as it did before the drawing changed.
- **FR-17**: A construct that is malformed, unclosed or unsupported — an emphasis with no closing mark, a link with no closing bracket, a table with no separator, an image, any construct the client does not read — is shown as the text it was written as, with nothing dropped.
- **FR-18**: An answer that nests constructs past the depth the drawing supports still draws, with the excess nesting kept as text and no content lost.
- **FR-19**: Every drawn answer respects the current window width: no drawn line exceeds it and content wider than it is wrapped so it can be read in full; when the width changes the answer is laid out again for the new width without losing content.
- **FR-20**: On a surface without colour the structure is still carried by characters — heading marker, bullets, quote marker, rule, block delimiters, table bars — and the answer reads without relying on styling.
- **FR-21**: An answer is drawn as its construct as soon as the construct is recognisable while the answer arrives, not only once the answer has finished; a fenced block whose closing fence has not arrived is drawn as code from its opening fence.
- **FR-22**: Content is never shown twice: text is not displayed as plain text and then drawn again as the construct once recognised, no partially arrived line is repeated, and finishing an answer changes no content and reorders nothing.
- **FR-23**: After an answer settles, its constructs remain readable in the conversation exactly as they were drawn while arriving — headings, lists, quotes, rules, tables, code and diffs.
- **FR-24**: Continuing an earlier conversation draws its earlier answers with the same constructs and the same content, so the continued session reads like the session it continues.
- **FR-25**: The way an answer is drawn changes nothing else about the client, and no existing check of the client is deleted, weakened or bypassed.

## User Stories

- As the owner reading an answer, I want headings, lists, quotes, rules, emphasis, inline code and links drawn as what they are, so that I read a structured answer instead of its markup.
- As the owner reading a code answer, I want the block to open with its language, its code intact and its tokens told apart, so that I can read and reuse the code.
- As the owner reviewing a change, I want a diff drawn with its added, removed and kept lines distinguishable without colour, so that I can judge the change before confirming it.
- As the owner reading a wide table, I want every cell labelled with its column rather than a broken line, so that I lose nothing.
- As the owner watching a long answer arrive, I want its constructs drawn as they appear rather than re-drawn a moment later, so that I can read while it streams.
- As the owner returning to a conversation, I want its earlier answers to read the same way they did live, so that I can pick up where I stopped.
- As the owner using a terminal without colour, I want the structure carried by characters so that the answer is still readable.

## Acceptance Criteria

- **AC-1**: An answer containing a heading, a bulleted and a numbered list with a nested entry, a quote, a rule, emphasis, inline code and a link is shown in the session with each of those as its construct at the current width.
- **AC-2**: None of the delimiting marks of those constructs appears in what the reader sees.
- **AC-3**: Every word of that answer appears exactly once, in the order it was written.
- **AC-4**: Constructs nested in one another are shown nested, and an answer nesting far deeper than the drawing supports still draws with its content intact.
- **AC-5**: A table that fits shows a marked header, a separator row and rows aligned by column.
- **AC-6**: A table wider than the window labels every cell with its column and omits no cell.
- **AC-7**: A character occupying two cells leaves the table aligned around it.
- **AC-8**: A fenced block shows the language it declares, is delimited as a block, and shows its code unchanged.
- **AC-9**: In a language the client understands, token kinds are told apart; an unknown language is still drawn as a delimited block; on a surface without styling the block still reads as code.
- **AC-10**: A code line wider than the window can be reconstructed in full from what is drawn.
- **AC-11**: A code block is visibly separated from the prose before it and after it.
- **AC-12**: A diff shows the files it touches and its added, removed and kept context lines in the written order.
- **AC-13**: On a surface without colour, added lines and removed lines are distinguishable from each other and from unchanged context lines.
- **AC-14**: The content of every added, removed and kept line equals what the answer wrote.
- **AC-15**: The whole diff is readable before its confirmation step, and the confirmation still completes.
- **AC-16**: A malformed emphasis, a broken link, a table without its separator and an unsupported construct each appear as written with no text lost.
- **AC-17**: An answer nesting constructs beyond the supported depth still draws, with no error and no text lost.
- **AC-18**: At a narrow window width no drawn line exceeds the width and no content is lost, and after the width changes the answer reads in full at the new width.
- **AC-19**: On a surface without colour, structure markers are present, no styling reaches the reader, and the answer reads.
- **AC-20**: For every prefix of an arriving fenced block, from its opening fence onwards, the block is drawn as code, and the code that arrived reads the same as when the block is complete.
- **AC-21**: A construct that arrives is never shown as plain text before being drawn as its construct, no line appears twice, and finishing the answer changes no content.
- **AC-22**: After it settles, an answer reads in the conversation exactly as it was drawn while arriving.
- **AC-23**: A continued conversation draws its earlier answers with the same constructs and the same content.
- **AC-24**: Every existing check of the client still passes, and none was deleted, weakened or replaced with a weaker one.
- **AC-25**: Review confirms that every construct named in this specification was exercised by the drawing, and that no offered capability was demonstrated only through a simulated surface.

## Work Packages

### 1. An answer read as its prose constructs
- An answer shown in the client's session presents its headings as headings, its bulleted and numbered lists as lists with nested entries placed under their parent, its quoted regions as quotes, its rules as rules, its emphasis and inline code as emphasis and inline code, and a link together with the place it points at.
- No construct's own delimiting marks reach the reader as visible text of that construct: a heading, list entry, quote, rule, table, code block or emphasis is never shown with the marks it was written with.
- Every word of an answer appears exactly once and in the order it was written; reading an answer as structure neither drops, duplicates nor reorders content.
- Constructs nested in one another, such as a list inside a quote, a quote inside a list or emphasis inside a heading, are shown nested, and nesting deeper than the drawing supports still draws instead of failing.
- An answer containing a heading, a bulleted and a numbered list with a nested entry, a quote, a rule, emphasis, inline code and a link is shown in the session with each of those as its construct at the current width.
- None of the delimiting marks of those constructs appears in what the reader sees.
- Every word of that answer appears exactly once, in the order it was written.
- Constructs nested in one another are shown nested, and an answer nesting far deeper than the drawing supports still draws with its content intact.

### 2. Tables laid out for the window
- A table that fits the window is drawn as a grid with a marked header, a separator and its rows aligned by column.
- A table wider than the current width is drawn so that every cell is labelled with its column and stays readable; no cell is omitted.
- Cell widths are measured as the terminal measures them, so a character occupying two cells keeps a table aligned around it.
- A table that fits shows a marked header, a separator row and rows aligned by column.
- A table wider than the window labels every cell with its column and omits no cell.
- A character occupying two cells leaves the table aligned around it.

### 3. Fenced code drawn as code
- A fenced block is drawn as a delimited code block with the language it declares shown at the block.
- The code of a fenced block is shown unchanged, line for line; none of its characters is read as markup.
- In a language the client understands, keywords, strings, comments and numbers are told apart by styling; a surface without styling is not required to make that distinction and the block must still read as code there.
- A block with no declared language, or with a language the client does not understand, is still drawn as a delimited code block and never as prose.
- A fenced block shows the language it declares, is delimited as a block, and shows its code unchanged.
- In a language the client understands, token kinds are told apart; an unknown language is still drawn as a delimited block; on a surface without styling the block still reads as code.

### 4. Code that does not fit the window
- A code line wider than the window stays fully reachable, and a code block is visibly separated from the prose before and after it.
- A code line wider than the window can be reconstructed in full from what is drawn.
- A code block is visibly separated from the prose before it and after it.

### 5. File changes drawn as diffs
- A file change in an answer is drawn as a diff showing the files it touches and, in the order written, the lines it adds, the lines it removes and the unchanged lines it keeps as context.
- Added lines and removed lines each carry their own visible marker so they are told apart without colour, and unchanged context lines are told apart from both.
- The content of every added, removed and kept line is shown unchanged; only the marker and position of the line are added to what the answer wrote.
- A diff can be read in full before the reader confirms it, and the confirmation keeps working as it did before the drawing changed.
- A diff shows the files it touches and its added, removed and kept context lines in the written order.
- On a surface without colour, added lines and removed lines are distinguishable from each other and from unchanged context lines.
- The content of every added, removed and kept line equals what the answer wrote.
- The whole diff is readable before its confirmation step, and the confirmation still completes.

### 6. Malformed and unsupported constructs kept as written
- A construct that is malformed, unclosed or unsupported — an emphasis with no closing mark, a link with no closing bracket, a table with no separator, an image, any construct the client does not read — is shown as the text it was written as, with nothing dropped.
- An answer that nests constructs past the depth the drawing supports still draws, with the excess nesting kept as text and no content lost.
- A malformed emphasis, a broken link, a table without its separator and an unsupported construct each appear as written with no text lost.
- An answer nesting constructs beyond the supported depth still draws, with no error and no text lost.

### 7. The width of the window and surfaces without colour
- Every drawn answer respects the current window width: no drawn line exceeds it and content wider than it is wrapped so it can be read in full; when the width changes the answer is laid out again for the new width without losing content.
- On a surface without colour the structure is still carried by characters — heading marker, bullets, quote marker, rule, block delimiters, table bars — and the answer reads without relying on styling.
- At a narrow window width no drawn line exceeds the width and no content is lost, and after the width changes the answer reads in full at the new width.
- On a surface without colour, structure markers are present, no styling reaches the reader, and the answer reads.

### 8. An answer drawn while it is still arriving
- An answer is drawn as its construct as soon as the construct is recognisable while the answer arrives, not only once the answer has finished; a fenced block whose closing fence has not arrived is drawn as code from its opening fence.
- Content is never shown twice: text is not displayed as plain text and then drawn again as the construct once recognised, no partially arrived line is repeated, and finishing an answer changes no content and reorders nothing.
- For every prefix of an arriving fenced block, from its opening fence onwards, the block is drawn as code, and the code that arrived reads the same as when the block is complete.
- A construct that arrives is never shown as plain text before being drawn as its construct, no line appears twice, and finishing the answer changes no content.

### 9. Settled answers and a continued conversation
- After an answer settles, its constructs remain readable in the conversation exactly as they were drawn while arriving — headings, lists, quotes, rules, tables, code and diffs.
- Continuing an earlier conversation draws its earlier answers with the same constructs and the same content, so the continued session reads like the session it continues.
- After it settles, an answer reads in the conversation exactly as it was drawn while arriving.
- A continued conversation draws its earlier answers with the same constructs and the same content.

### 10. Nothing else about the client changes
- The way an answer is drawn changes nothing else about the client, and no existing check of the client is deleted, weakened or bypassed.
- Every existing check of the client still passes, and none was deleted, weakened or replaced with a weaker one.
- Review confirms that every construct named in this specification was exercised by the drawing, and that no offered capability was demonstrated only through a simulated surface.

## Scope Boundaries

- Reading an answer as the constructs it is written with: headings, bulleted and numbered lists including nested entries, quoted regions, horizontal rules, emphasis, inline code and links.
- Tables: a fitting table drawn in columns with a marked header, a table wider than the window drawn with every cell labelled by its column, and cell widths measured as the terminal measures them.
- Fenced code: the declared language shown at the block, the code shown unchanged and delimited, token kinds told apart where the client understands the language, and undeclared or unknown languages still drawn as delimited blocks.
- File changes drawn as diffs: the files touched, and the added, removed and unchanged context lines in the written order, distinguishable without colour.
- Behaviour at the current window width, including wrapping of content wider than the window and re-laying when the width changes.
- Behaviour of the drawing while an answer arrives, after it settles, and when an earlier conversation is continued.
- Fallback for malformed, unclosed, unsupported or excessively nested constructs: they stay the text they were written as.
- Reading structure on a surface without colour, where the structure is carried by characters instead of styling.
- The reported typing lag, the re-printed status message and the lost selection are the subject of other tasks of this release and are not fixed here.
- The real-terminal end-to-end run that drives the installed client in a real terminal session is a separate task of this release and is not declared or replaced here.
- No new capability of the client is added: the offered feature set (say, status, tasks, accept/rework, plan, run/pause, session history) stays as it is.
- The engine's answers, its chat mode and its messaging gateway are not redesigned; the engine is touched only if the agreed drawing cannot be reached inside the client, and every such change is justified in the task report.
- The confirmation step for a diff is not redesigned; only the way a diff is drawn is in scope.
- Display of the agent's activity, multi-line input, paging of long output and the mechanics of session continuation are not rebuilt; only the way an answer's constructs are drawn within them is in scope.
- No automated check that reads a documentation file is added; documentation correctness is judged by reading it (D-023).
- No stand-in, simulated surface or recorded output is accepted as evidence of the drawing.

## Risks

- Drawing a still-arriving answer again on every piece may add the very lag the owner reported; a drawing that is not cheap enough would make the release worse even while the constructs look right.
- A file change may be drawn as a diff only by judging its content; a wrong judgement would turn ordinary code into a diff, or a real file change into plain code.
- Terminal differences in width measurement, two-cell characters and the absence of styling can make a layout that reads well in one terminal misalign in another.
- Distinguishing added and removed lines by styling alone would satisfy a styled terminal and fail on an unstyled one, which is exactly the owner's situation.
- Streaming is where a construct can appear twice — once as text and once as structure — and a careless reading of partially arrived content can duplicate or reorder words, which the acceptance forbids.
- Tables wider than the window, and tables nested inside quotes, are the cases most likely to lose a cell or break alignment.
- The whole surface is proven only by the release's real-terminal run; if that run is not reached, this task's reading can regress unnoticed despite passing here.
- Weakening or removing an existing check to make the new drawing pass is a real temptation and is explicitly forbidden.

## Open Questions

- None.

## Assumptions

- The cost of drawing a still-arriving answer again on every piece is a property of the fix, not a decision of this specification; it must stay low enough that a long answer remains pleasant to read.
- A surface without colour must still convey the structure by characters, because the owner's terminals and any captured run may carry no styling.
- Characters that occupy two cells in a terminal are measured as two cells when a line is laid out.
- A file change is written in an answer either as a marked block that declares itself a change or as a line-by-line change description, and the client reads both as a diff; anything it cannot read as one stays the text it was written as.
- Where a language is declared, the client understands a small set of common languages; every other language is drawn as a delimited block without styling.
- The status line, the selection behaviour and the typing latency are handled by other tasks of this release; this task neither fixes nor knowingly worsens them.
- The whole-surface proof in a real terminal is the closing task of the release; this task is judged on its own drawing behaviour and does not stand in for that run.
- The correct width for a drawn answer is the width of the window at the moment it is drawn.

## Related Documents

- README.md
- docs/engine-contract.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for the task 'Draw answers as the constructs they are written with'.
- 1.1.0 — regrouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each, and removed implementation detail from every rule-carrying field.
- 1.2.0 — gave every work package an explicit title and split the code package so no package exceeds four acceptance criteria.


## Summary

A file change written in an answer is now drawn as a diff, which was the one construct of the specification that reached the reader as raw markup.

What changed:
- `forgel_code/markup.py` reads a file change as its own block kind. A fenced block that declares itself a change (`diff`, `patch`, `udiff`, git spellings) is read line by line, so it is drawn as a change from the fence that opens it while the answer arrives; a block that does not declare itself one, and a change written bare in the reply, is read as a change only from the headers a change opens with (`--- `/`+++ ` pair, `diff --git`), so prose and code are never turned into one. The reader keeps, per file, the name the change writes (the `a/`/`b/` prefix and any date dropped, `/dev/null` skipped, one header alone not a change), and in written order every added, removed and kept line with its own marker. Unreadable content is not lost: an undeclared block that is not a change stays a code block, a bare header with no change stays the text it was written, and a declared change keeps a line a diff never writes as written.
- `forgel_code/screen.py` draws that block as a delimited region, visibly separated from the prose around it, naming each file it touches above its lines and drawing every line under its marker (`+`, `-`, blank for context) so added, removed and kept lines stay apart without colour; rows are wrapped by terminal cell width so no drawn line exceeds the window and no character is lost, and styling is added only where the surface shows colour.
- `tests/test_markup.py` gained `FileChangeTest` and `ArrivingChangeTest`: a change drawn as its diff, its files named, its lines in written order, markers distinguishable without colour, line content equal to what was written, a declared change read as a diff, a header without a change kept as written, wide lines reconstructable and within the width, separation from surrounding prose, a change inside a quote, several files, a new file, a settled change in the conversation, re-layout at a new width, and, while arriving, the change drawn from the fence that opens it with its arrived lines and file name never changing once drawn.
- `README.md` documents the behaviour and `CHANGELOG.md` records it under Unreleased.

Testing: `python3 -m unittest discover -s tests` — 658 tests, all passing (639 before this change; 19 added, none deleted, weakened or replaced).

## Files Changed

- `CHANGELOG.md`
- `README.md`
- `forgel_code/markup.py`
- `forgel_code/screen.py`
- `tests/test_markup.py`

## Commands

- `["ls", "-la", "forgel_code"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'.');\nfrom forgel_code import screen, markup\ntext='''Here is the change:\n\n--- a/src/app.py\n+++ b/src/app.py\n@@ -1,3 +1,4 @@\n import os\n-print('goodbye')\n+print('hello')\n+print('world')\n the end\n\nDone.'''\nprint('\\n'.join(screen.reply_lines(text, 60, markup.MARKUP)))\nprint('---- COLOUR ----')\nprint('\\n'.join(screen.reply_lines(text, 60, markup.COLOUR)))\nprint('---- FENCED ----')\nprint('\\n'.join(screen.reply_lines('```diff\\n--- a/x.py\\n+++ b/x.py\\n@@ -1 +1 @@\\n-old\\n+new\\n```', 40, markup.MARKUP)))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_markup", "-v"]` → exit 1
- `["python3", "tests/_probe_paint.py"]` → exit 0
- `["python3", "tests/_probe_paint.py"]` → exit 0
- `["python3", "tests/_probe_paint.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_markup"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_markup"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_markup"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_markup"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "mypy", "--version"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_markup"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'.');\nfrom forgel_code import screen, markup\ntext = '~~~diff\\ndiff --git a/src/x.py b/src/x.py\\nindex abc..def 100644\\n--- a/src/x.py\\n+++ b/src/x.py\\n@@ -1 +1,2 @@\\n keep me\\n-old line\\n+new line\\n+another line\\n~~~\\n'\nprint('\\n'.join(screen.reply_lines(text, 60, markup.MARKUP)))\nprint('--- narrow ---')\nprint('\\n'.join(screen.reply_lines(text, 20, markup.MARKUP)))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_markup"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_markup", "tests.test_proposal", "tests.test_screen"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
..................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 658 tests in 432.860s

OK

```

## Actions

- run: ['ls', '-la', 'forgel_code'] — List the client package files
- read_file: forgel_code/markup.py
- search_files: markup|parse\(|highlight\( @ forgel_code
- read_file: tests/test_markup.py
- bash: cd /Users/okalistratov/Documents/sites/code && python3 -m unittest discover -s tests 2>&1 | tail -40 — Check current test state
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate
- search_files: diff @ forgel_code
- search_files: diff @ tests
- read_file: forgel_code/screen.py
- bash: cd /Users/okalistratov/Documents/sites/code && ls docs/program 2>/dev/null; ls docs; git status --porcelain 2>&1 | head -30 — Check for prior program artifacts and working tree state
- list_files — Check docs contents for the spec and prior work
- read_file: forgel_code/stream.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: tests/test_proposal.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/render.py
- read_file: tests/test_release_audit_session.py
- read_file: tests/display.py
- read_file: tests/test_release_audit_session.py
- search_files: the title|"rows"\]|\brows == @ tests
- search_files: ADDED_MARKER|REMOVED_MARKER @ tests
- search_files: \+\+\+|```diff @ tests
- search_files: markdown|Markdown|diff|code block|table @ README.md
- read_file: README.md
- edit_file: forgel_code/markup.py
- edit_file: forgel_code/markup.py
- read_file: forgel_code/markup.py
- edit_file: forgel_code/markup.py
- edit_file: forgel_code/markup.py
- read_file: forgel_code/markup.py
- edit_file: forgel_code/markup.py
- edit_file: forgel_code/markup.py
- read_file: forgel_code/markup.py
- edit_file: forgel_code/markup.py
- edit_file: forgel_code/markup.py
- edit_file: forgel_code/markup.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- run: ['python3', '-c', "import sys; sys.path.insert(0,'.');\nfrom forgel_code import screen, markup\ntext='''Here is the change:\n\n--- a/src/app.py\n+++ b/src/app.py\n@@ -1,3 +1,4 @@\n import os\n-print('goodbye')\n+print('hello')\n+print('world')\n the end\n\nDone.'''\nprint('\\n'.join(screen.reply_lines(text, 60, markup.MARKUP)))\nprint('---- COLOUR ----')\nprint('\\n'.join(screen.reply_lines(text, 60, markup.COLOUR)))\nprint('---- FENCED ----')\nprint('\\n'.join(screen.reply_lines('```diff\\n--- a/x.py\\n+++ b/x.py\\n@@ -1 +1 @@\\n-old\\n+new\\n```', 40, markup.MARKUP)))"] — Check the diff drawing by hand before writing tests
- run: ["python3", "-c", "import sys; sys.path.insert(0,'.');\nfrom forgel_code import screen, markup\ntext='''```diff\\n--- a/x.py\\n+++ b/x.py\\n@@ -1 +1 @@\\n-old long line here\\n+new long line here\\n```\\n'''\nfor end in range(len('```diff\\n'), len(text)+1):\n    print(repr(text[:end][-20:]))\n    print('\\n'.join(screen.reply_lines(text[:end], 30, markup.MARKUP)))\n    print('-----')"] — Check streaming prefixes of a fenced diff
- edit_file: tests/test_markup.py
- run: ['python3', '-m', 'unittest', 'tests.test_markup', '-v'] — Run the drawing tests
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- search_files: grow|partial|twice|duplicat @ tests/test_redraw_scope.py
- read_file: tests/test_redraw_scope.py
- search_files: append_text @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- write_file: tests/_probe_paint.py — Probe how the painter handles rows that change shape while streaming
- run: ['python3', 'tests/_probe_paint.py'] — See what the painter leaves on screen for changing rows
- write_file: tests/_probe_paint.py — Probe again with contiguous chunks
- run: ['python3', 'tests/_probe_paint.py'] — See what the painter leaves on screen for changing rows
- write_file: tests/_probe_paint.py — Compare the painted rows of a streamed fence with the settled drawing
- run: ['python3', 'tests/_probe_paint.py'] — Check whether streamed fences already duplicate their bottom border
- edit_file: tests/test_markup.py
- edit_file: tests/test_markup.py
- run: ['python3', '-m', 'unittest', 'tests.test_markup'] — Re-run the drawing tests
- edit_file: tests/test_markup.py
- run: ['python3', '-m', 'unittest', 'tests.test_markup'] — Re-run the drawing tests
- delete_file: tests/_probe_paint.py — The temporary probe is no longer needed
- edit_file: tests/test_markup.py
- edit_file: tests/test_markup.py
- run: ['python3', '-m', 'unittest', 'tests.test_markup'] — Run the drawing tests with the new cases
- edit_file: README.md
- read_file: README.md
- read_file: CHANGELOG.md
- edit_file: forgel_code/markup.py
- run: ['python3', '-m', 'unittest', 'tests.test_markup'] — Re-run after tightening the change opener
- edit_file: CHANGELOG.md
- edit_file: CHANGELOG.md
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate
- search_files: markup\.(FENCE|TABLE|PARAGRAPH|HEADING) @ .
- run: ['python3', '-m', 'mypy', '--version'] — Check whether a type checker is available
- read_file: forgel_code/markup.py
- edit_file: forgel_code/markup.py
- edit_file: tests/test_markup.py
- run: ['python3', '-m', 'unittest', 'tests.test_markup'] — Re-run the drawing tests after the lenient declared-change reading
- run: ['python3', '-c', "import sys; sys.path.insert(0,'.');\nfrom forgel_code import screen, markup\ntext = '~~~diff\\ndiff --git a/src/x.py b/src/x.py\\nindex abc..def 100644\\n--- a/src/x.py\\n+++ b/src/x.py\\n@@ -1 +1,2 @@\\n keep me\\n-old line\\n+new line\\n+another line\\n~~~\\n'\nprint('\\n'.join(screen.reply_lines(text, 60, markup.MARKUP)))\nprint('--- narrow ---')\nprint('\\n'.join(screen.reply_lines(text, 20, markup.MARKUP)))"] — Check a git-style change at two widths
- run: ['python3', '-c', "import sys\nfor path in ('forgel_code/markup.py','forgel_code/screen.py','tests/test_markup.py'):\n    for number, line in enumerate(open(path, encoding='utf-8'), 1):\n        if len(line.rstrip('\\n')) > 88:\n            print(path, number, len(line.rstrip()), line.rstrip()[:100])"] — Check line lengths of the changed files
- read_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- read_file: tests/test_markup.py
- edit_file: tests/test_markup.py
- read_file: tests/test_markup.py
- edit_file: tests/test_markup.py
- edit_file: tests/test_markup.py
- edit_file: tests/test_markup.py
- run: ['python3', '-m', 'unittest', 'tests.test_markup'] — Re-run the drawing tests after formatting the test file
- read_file: tests/test_release_audit_session.py
- search_files: delivery_engine @ .
- search_files: Release notes|``` @ tests/delivery_engine.py
- read_file: tests/delivery_engine.py
- read_file: tests/test_release_audit_session.py
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate after the final edits
- read_file: forgel_code/markup.py
- read_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- run: ['python3', '-m', 'unittest', 'tests.test_markup', 'tests.test_proposal', 'tests.test_screen'] — Verify the drawing and proposal tests after the constant change
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Final repository test gate run
