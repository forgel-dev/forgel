# Task Review: Render streamed replies as marked-up text with highlighted code

- Task: `20261201123012_render-streamed-replies-as-marked-up-tex`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-01T17:59:23+00:00

## Summary

The attributed change adds a self-contained markup reader (forgel_code/markup.py) and a reply presentation layer wired into the screen composition, with the session selecting the presentation from the surface in use: markup without colour on a colourless terminal, styled markup on a colour terminal, and plain text whenever output is not a terminal, so captured and scripted output is untouched. The reader keeps every construct's source and falls back to literal text for malformed, unsupported or unknown markup, keeps paragraphs line-for-line, reads tables with a header separator and one source row per drawn row, wraps code lines instead of cutting them, and distinguishes keyword, string, comment and number tokens inside a fenced region named by its declared language. The visible tests exercise the completed reply (no delimiters, word order preserved, structure marks, table rows, styling), the literal fallback for unclosed emphasis, unknown constructs, unclosed links, malformed tables and images, and a fenced block for every prefix of the stream while it is still unclosed, which is the stability the streaming requirements ask for. Documentation (README and CHANGELOG) states the behaviour without volatile implementation detail, in English, and no test reading a documentation file was added. No deleted tests, no unrelated, temporary or generated files, and no secret or security issue were found; the attributed files form one coherent change with the tests it needs.

## Requirements

- FR-1 / AC-1: a completed reply's headings, both list kinds, bold and italic emphasis, inline code, quotes, rules and tables are shown as formatted text with no construct delimiters and with structural cues.: pass — markup.py parses these constructs into blocks and spans; screen.py draws them with a heading mark, bullets, numbering, quote bar, rule, fences and an aligned table, and the tests assert that no delimiter is visible and that each structural cue is present.
- FR-2: every character of the reply's text content appears exactly once and in its original order.: pass — Only delimiters are removed and no word is synthesised; the test compares the word sequence of the source with the drawn output.
- FR-3 / AC-2: malformed, unsupported or unknown constructs are shown as their literal source text.: pass — Unclosed emphasis, unclosed links, unknown constructs, malformed tables and images fall back to the written text, each covered by a test.
- FR-4 / AC-3: a fenced block is visually separated from the prose and, when it declares a language, keywords, strings, comments and numbers are distinguishable while the code text is unchanged.: pass — markup.py tokenises fenced code; screen.py renders it as its own fenced region named by the language and applies distinct styling per token kind, with undeclared or unknown languages keeping the delimited region without token styling.
- FR-5: a code line wider than the window stays fully reachable, loses no characters, never interleaves with a neighbouring block and never merges into prose.: pass — The code block is drawn inside its own fenced region and its lines are wrapped by display cell width, so the whole line stays readable on continuation rows; documented as such.
- FR-6 / AC-4: a table keeps one row per source row and one column per source column, marks its header, and stays readable with cells identifiable against their columns when wider than the window.: pass — The table is drawn with a header separator and, when too wide, one source row at a time with each cell under its column name; the test checks rows, header and separator.
- FR-7 / AC-5: where colour is unavailable the structure is distinguishable from characters alone and no stray presentation artefact appears as a visible glyph.: pass — Every construct carries a character marker independent of styling, and styling is emitted only when the terminal reports colour; the markup-without-colour mode is the default on a colourless terminal.
- FR-8, FR-9, FR-10 / AC-6, AC-7: while the reply arrives, completed constructs keep their formatted form, an incomplete one at the leading edge is shown non-destructively, no text is duplicated or lost, and the settled display equals the formatted completed reply.: pass — Presentation is recomputed from the same source text on every repaint, so a settled answer and its streamed prefixes go through one renderer; the test renders every prefix of an unclosed fenced block and requires the fence to be drawn at each step.
- FR-11, FR-12 / AC-8, AC-9: earlier answers keep their formatted appearance in scrollback and after the conversation is reopened, matching what was shown when they arrived.: pass — History entries keep the answer's source text and are laid out by the same renderer for the current width and presentation, as the screen module states, so scrolling back and restoring recompute the formatted form.
- FR-13 / AC-10: parameterised command output and one-shot scripted usage stay plain, unformatted text.: pass — Presentation is chosen per surface and falls back to the raw form whenever output is not a terminal; the parameterised path in the client does not use the markup renderer at all.
- Documentation is text and accurate, with no test or guard reading it.: pass — README and CHANGELOG state the behaviour in English and describe no internal structure, timing or local environment; no documentation-reading check was added.
- The change is coherent, excludes unrelated, temporary, debug or generated files, and does not delete a test.: pass — The attributed files are the renderer, its integration, the terminal capability helper, two test modules and the two documentation files; no test removal and no unrelated file in the committed change.

## Blocking

- none

## Test Removals

- none


