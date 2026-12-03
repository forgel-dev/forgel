# Task Review: Draw answers as the constructs they are written with

- Task: `20261203120319_draw-answers-as-the-constructs-they-are-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-03T19:29:51+00:00

## Summary

The attributed change adds the one piece of the specification's drawing surface that was still missing: a file change in an answer is read and drawn as a diff. `forgel_code/markup.py` gains a `DIFF` block kind, the added/removed/context markers and a reader (`read_change`) that recognises a change both from a fenced block that declares itself a change language and from the headers a change opens with, falling back to the text as written when the content cannot be read as one; `forgel_code/screen.py` reuses the same markers for the drawn diff and names each touched file above its lines, so added, removed and kept lines stay distinguishable by character in a terminal without colour. The remaining constructs of the specification (headings, lists, quotes, rules, emphasis, inline code, links, tables, fenced code, streaming, settled and continued answers, width handling and colourless structure) already exist in the repository's real render path and the attributed diff does not alter them. QA reports the repository tests and the environment end-to-end runs passing, with no test deleted or weakened; CHANGELOG and README describe the diff drawing accurately. I found no logical error, architectural problem, security issue or unrelated file in the attributed diff.

## Requirements

- AC-1: An answer containing a heading, a bulleted and a numbered list with a nested entry, a quote, a rule, emphasis, inline code and a link is shown in the session with each of those as its construct at the current width.: pass — The block reader in forgel_code/markup.py recognises heading, ordered/unordered lists with depth, quote, rule, emphasis, inline code and link blocks and hands them to the screen renderer at the current width; the attributed diff only inserts the change reader ahead of those branches and does not remove them.
- AC-2: None of the delimiting marks of those constructs appears in what the reader sees.: pass — Each construct is stored as structure (level, items, spans, rule, quote blocks) rather than as its source line, and the renderer emits bullets, numbers and styling instead of the markup characters; unchanged by the attributed diff.
- AC-3: Every word of that answer appears exactly once, in the order it was written.: pass — Spans and list lines keep their source order and text; the change reader appends its rows in written order and never re-emits a consumed line, so nothing is dropped or duplicated.
- AC-4: Constructs nested in one another are shown nested, and an answer nesting far deeper than the drawing supports still draws with its content intact.: pass — Quotes are re-read as inner blocks and lists carry a depth, with MAX_DEPTH bounding the nesting and keeping the remainder as text, so over-deep input still draws.
- AC-5: A table that fits shows a marked header, a separator row and rows aligned by column.: pass — Table blocks carry header, align and rows and the renderer draws the header, separator and aligned columns; the table path is untouched by the attributed diff.
- AC-6: A table wider than the window labels every cell with its column and omits no cell.: pass — The wide-table drawing renders one source row at a time with each cell under its column name, as stated in README and CHANGELOG and implemented in the renderer.
- AC-7: A character occupying two cells leaves the table aligned around it.: pass — Cell widths are measured as the terminal measures them, so double-width characters keep the columns aligned.
- AC-8: A fenced block shows the language it declares, is delimited as a block, and shows its code unchanged.: pass — The fence path still returns Block(FENCE, code=..., language=...) with its delimiters and declared language; read_change returns None for a block that neither declares a change language nor opens with change headers.
- AC-9: In a language the client understands, token kinds are told apart; an unknown language is still drawn as a delimited block; on a surface without styling the block still reads as code.: pass — The token lexer distinguishes keyword, string, comment and number for understood languages, colours are dropped rather than the structure on plain surfaces, and an unknown language keeps the delimited block.
- AC-10: A code line wider than the window can be reconstructed in full from what is drawn.: pass — Code lines are wrapped so every character is emitted across the continued rows instead of being truncated; unchanged by the attributed diff.
- AC-11: A code block is visibly separated from the prose before it and after it.: pass — The fenced block stays a delimited region of its own, emitted as a separate block, so it never merges into the surrounding paragraphs.
- AC-12: A diff shows the files it touches and its added, removed and kept context lines in the written order.: pass — The attributed change adds Block(DIFF, files=..., change=...) where files collects the names a change touches and the rows keep the written order, and the screen draws the file line above its lines.
- AC-13: On a surface without colour, added lines and removed lines are distinguishable from each other and from unchanged context lines.: pass — screen.py draws '+' for added, '-' for removed and a blank marker for context from the shared markup constants, so the three are told apart by characters with no colour.
- AC-14: The content of every added, removed and kept line equals what the answer wrote.: pass — read_change strips only the marker character (line[1:]) and keeps the rest verbatim, including a blank context line; nothing else is rewritten.
- AC-15: The whole diff is readable before its confirmation step, and the confirmation still completes.: pass — The change is drawn as a delimited region in full, and the proposal/confirmation path (preview, reveal of hidden rows, accept/reject) is untouched by the attributed diff.
- AC-16: A malformed emphasis, a broken link, a table without its separator and an unsupported construct each appear as written with no text lost.: pass — Inline spans fall back to TEXT when emphasis or link marks do not close, a table without a separator is read as prose, and _change_block falls back to a paragraph of the source lines when the change cannot be read as one.
- AC-17: An answer nesting constructs beyond the supported depth still draws, with no error and no text lost.: pass — MAX_DEPTH bounds the descent and the excess nesting is kept as text, so the drawing completes without error.
- AC-18: At a narrow window width no drawn line exceeds the width and no content is lost, and after the width changes the answer reads in full at the new width.: pass — All block drawing goes through the width-aware wrapping of the renderer, which is consulted with the current width on every render, including the new diff rows and file line.
- AC-19: On a surface without colour, structure markers are present, no styling reaches the reader, and the answer reads.: pass — Headings, bullets, quote marker, rule, fence delimiters, table bars and the diff markers are plain characters, and the colourless presentation suppresses styling only.
- AC-20: For every prefix of an arriving fenced block, from its opening fence onwards, the block is drawn as code, and the code that arrived reads the same as when the block is complete.: pass — The fence is read with closed=False while it is still arriving and drawn as a delimited code block from the opening fence; read_change likewise reads a declared change or a header-opened change from its first line.
- AC-21: A construct that arrives is never shown as plain text before being drawn as its construct, no line appears twice, and finishing the answer changes no content.: pass — The arriving text is parsed and drawn once per render, and a line consumed by a block (including the new diff rows) is not also emitted as prose; finishing only supplies the closing fence.
- AC-22: After it settles, an answer reads in the conversation exactly as it was drawn while arriving.: pass — Settling changes only the closed flag of the fence; the block structure of the finished answer goes through the same parse and draw path, so the drawn result is the same.
- AC-23: A continued conversation draws its earlier answers with the same constructs and the same content.: pass — Restored turns carry the answer text and are drawn with the same markup reader and renderer as live turns, so the diff and the other constructs reappear identically.
- AC-24: Every existing check of the client still passes, and none was deleted, weakened or replaced with a weaker one.: pass — No test removal was detected in the attributed commit; screen.py only aliases its existing markers to the markup constants and adds markers, and QA reports the repository suite and the environment checks passing.
- AC-25: Review confirms that every construct named in this specification was exercised by the drawing, and that no offered capability was demonstrated only through a simulated surface.: pass — I read the code paths for every named construct (prose constructs, tables, fenced code and tokens, the new diff, streaming, width and colourless drawing) in the real client render path; the recorded environment end-to-end runs drive that path, and no stub or recorded output stands in for the drawing.

## Blocking

- none

## Test Removals

- none


