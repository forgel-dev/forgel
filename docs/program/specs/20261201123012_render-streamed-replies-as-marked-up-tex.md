# Task Spec: Render streamed replies as marked-up text with highlighted code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Render streamed replies as marked-up text with highlighted code |
| Project | — |
| Task | `20261201123012_render-streamed-replies-as-marked-up-tex` |
| Plan | `20261201121303_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T12:30:12+00:00 |
| Source | Plan `20261201121303_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Replies in the interactive Forgel Code session arrive as raw text: markup delimiters stay visible, code blocks are not distinguished or highlighted, and headings, lists and tables cannot be read as structure. A client that aims to be a Claude Code-level terminal environment must present answers as formatted text while they stream and when the owner scrolls back or reopens the conversation, instead of asking the reader to parse punctuation.

**Outcome:** Answers inside the interactive session read as formatted text: headings, lists, emphasis, inline code, quotes and tables show their structure, fenced code appears as a separately delimited, highlighted region, the presentation holds while the answer streams in, in scrollback and after the conversation is reopened at a different window width, and no content is dropped, duplicated or shown as raw markup for the constructs in scope.

## Product Intent

Forgel Code must be a genuine interactive agent environment comparable to Claude Code at the 20/80 level, not a console wrapper around one ask-answer flow. Markdown highlighting of replies is a named element of that slice, so the owner must read answers as marked-up text with highlighted code.

## User Experience

The owner watches an answer form on screen and reads headings, bullets, numbered steps, emphasised terms, inline code, quotes and tables as structure rather than punctuation. Code arrives as a visually separate block with keywords, strings, comments and numbers distinguishable, and long lines stay readable instead of bleeding into the prose. Scrolling back to an earlier answer, or reopening the same conversation later, shows it as it looked when it arrived.

## Roadmap

—

## Goals

- Make agent answers in the interactive session readable as marked-up text with structural cues instead of raw markup.
- Give fenced code a distinct, language-aware presentation so code can be scanned.
- Keep that presentation stable while the answer streams in, in scrollback and after the conversation is reopened.
- Leave the parameterised and scripted output plain, and keep the client thin.

## Non-Goals

- Delivering or transporting the streamed text; bringing the live answer into the session belongs to the interactive session work.
- Changing the engine, its commands, its reply format or model access.
- Markup in the parameterised command output and in one-shot scripted usage: that output stays plain text.
- Pixel-identical reproduction of Claude Code's screen or its exact colour scheme.
- Rich constructs beyond the agreed slice: embedded document-language markup, images, diagrams, mathematical notation, clickable links or hover interaction.
- Syntax distinction for every language in existence; commonly used languages plus a plainly delimited block for undeclared or unknown ones is sufficient.
- User-configurable themes, palettes or markup extensions.
- Mouse support, and any editing, input or keyboard behaviour, which belong to the input and session work.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Rework Forgel Code into a full interactive agent environment like Claude Code; a console utility with a single input-output stream is explicitly rejected. | D-008, docs/program/decisions.md |
| — | The 20/80 requirement means a real slice of Claude Code functionality, not the roughly one percent delivered by earlier console iterations. | D-009, docs/program/decisions.md |
| — | The client must provide non-linear input and output, keyboard handling, no limit on input length, and Markdown highlighting of replies. | D-010, docs/program/decisions.md |
| — | The agent dialogue must show tool calls and actions, diffs, Markdown-highlighted replies and context/history, and must not be a single-threaded input-output loop. | D-011, docs/program/decisions.md |
| — | Forgel Code is a thin user interface over the engine; the parameterised command surface stays and only the interactive chat mode is replaced. | D-002, D-003, D-012, docs/program/decisions.md |
| — | The blocked release must be replanned into ordered, independently verifiable tasks rather than left as one oversized task. | D-016, docs/program/decisions.md |

## Functional Requirements

- **FR-1**: Completed-reply rendering (P1-1): a reply containing a heading, an unordered list, an ordered list, bold and italic emphasis, inline code, a block quote, a horizontal rule and a table is presented as formatted text with none of those constructs' delimiters shown to the reader, and with structural cues such as indentation, bullets, numbering, visual emphasis, a delimited quote region and an aligned table.
- **FR-2**: Completed-reply rendering (P1-2): every character of the reply's text content appears exactly once and in its original order; no word is dropped, repeated, reordered or replaced by a placeholder.
- **FR-3**: Completed-reply rendering (P1-3): a construct that is malformed, unsupported or unknown is shown as its literal source text instead of vanishing or collapsing into empty space.
- **FR-4**: Code blocks and wide content (P2-1): a fenced code block is visually separated from the prose around it and, when it declares a language, its keywords, strings, comments and numbers are distinguishable from one another while the alphanumeric content of the code is unchanged.
- **FR-5**: Code blocks and wide content (P2-2): a code line wider than the window is fully reachable by the reader, never loses characters, never interleaves with a neighbouring block and never merges into surrounding prose.
- **FR-6**: Code blocks and wide content (P2-3): a table keeps one row per source row and one column per source column, marks its header row apart from its body, and remains readable with every cell identifiable against its column when the table is wider than the window.
- **FR-7**: Code blocks and wide content (P2-4): where colour is unavailable, the structure of a formatted reply is still distinguishable from characters alone, and no stray presentation artefacts appear to the reader as visible glyphs.
- **FR-8**: Streaming presentation (P3-1): while a reply arrives, each completed construct is presented in its formatted form and keeps that form for the rest of the stream, and something still incomplete at the leading edge is shown in a non-destructive form.
- **FR-9**: Streaming presentation (P3-2): during the stream no text is shown twice or lost when an incomplete construct is replaced by its formatted form, and the settled display equals the formatted completed reply.
- **FR-10**: Streaming presentation (P3-3): presentation does not oscillate between raw and formatted appearances as text arrives, and the reader's position in the answer is not lost except where a later part legitimately re-lays out an earlier line.
- **FR-11**: Scrollback and restored history (P4-1): answers seen earlier keep their formatted appearance in scrollback, and scrolling away and back does not degrade them to raw markup.
- **FR-12**: Scrollback and restored history (P4-2): after the client is restarted and the same conversation is reopened, earlier answers are presented formatted, matching what was shown when they arrived.
- **FR-13**: Scrollback and restored history (P4-3): output of the parameterised commands and of one-shot scripted usage stays plain, unformatted text exactly as before this change.

## User Stories

- As the owner working in a repository, I want the agent's answers shown as marked-up text so that I can grasp an answer's structure quickly instead of parsing punctuation.
- As the owner reading code the agent produced, I want fenced code shown as a separate, highlighted block so that I can scan it without losing characters on long lines.
- As the owner revisiting an earlier answer, I want it to look the same in scrollback and after a restart so that the conversation stays trustworthy as a record.

## Acceptance Criteria

- **AC-1**: Completed-reply rendering (P1): an answer containing a heading, both list kinds, emphasis, inline code, a quote, a rule and a table is shown with no construct delimiters visible and with every source character present exactly once — judged by review of the running session in a real terminal.
- **AC-2**: Completed-reply rendering (P1): an answer whose markup is malformed or of an unknown construct shows that text literally instead of dropping it — judged by review of the running session in a real terminal.
- **AC-3**: Code blocks and wide content (P2): a declared-language fenced block shows distinguishable keyword, string, comment and number styling while its literal code text stays unchanged — judged by review of the running session in a real terminal.
- **AC-4**: Code blocks and wide content (P2): a code line wider than the window and a table wider than the window both remain fully readable, with no character loss, no interleaving with surrounding prose and every cell identifiable against its column — judged by review of the running session in a real terminal.
- **AC-5**: Code blocks and wide content (P2): where colour is unavailable the structure of the answer is still distinguishable and no stray presentation artefacts show as visible glyphs — judged by review of the running session in a real terminal.
- **AC-6**: Streaming presentation (P3): while an answer arrives, completed parts appear formatted, no text appears twice at any instant, and the settled result matches the formatted completed answer — judged by review of the running session in a real terminal.
- **AC-7**: Streaming presentation (P3): as further text arrives, already displayed portions do not fall back to raw markup and the reader's position is not lost — judged by review of the running session in a real terminal.
- **AC-8**: Scrollback and restored history (P4): scrolling back to earlier answers shows them formatted, and returning to them shows the same — judged by review of the running session in a real terminal.
- **AC-9**: Scrollback and restored history (P4): after restarting the client and reopening the conversation, earlier answers are formatted as they were and a newly sent message continues the same conversation — judged by review of the running session in a real terminal.
- **AC-10**: Scrollback and restored history (P4): parameterised command output and one-shot scripted output remain plain text with no formatting applied — judged by review of the output as shown to the reader.

## Work Packages

### 1. Formatted reading of a completed reply
- Completed-reply rendering (P1-1): a reply containing a heading, an unordered list, an ordered list, bold and italic emphasis, inline code, a block quote, a horizontal rule and a table is presented as formatted text with none of those constructs' delimiters shown to the reader, and with structural cues such as indentation, bullets, numbering, visual emphasis, a delimited quote region and an aligned table.
- Completed-reply rendering (P1-2): every character of the reply's text content appears exactly once and in its original order; no word is dropped, repeated, reordered or replaced by a placeholder.
- Completed-reply rendering (P1-3): a construct that is malformed, unsupported or unknown is shown as its literal source text instead of vanishing or collapsing into empty space.
- Completed-reply rendering (P1): an answer containing a heading, both list kinds, emphasis, inline code, a quote, a rule and a table is shown with no construct delimiters visible and with every source character present exactly once — judged by review of the running session in a real terminal.
- Completed-reply rendering (P1): an answer whose markup is malformed or of an unknown construct shows that text literally instead of dropping it — judged by review of the running session in a real terminal.

### 2. Code blocks and content wider than the window
- Code blocks and wide content (P2-1): a fenced code block is visually separated from the prose around it and, when it declares a language, its keywords, strings, comments and numbers are distinguishable from one another while the alphanumeric content of the code is unchanged.
- Code blocks and wide content (P2-2): a code line wider than the window is fully reachable by the reader, never loses characters, never interleaves with a neighbouring block and never merges into surrounding prose.
- Code blocks and wide content (P2-3): a table keeps one row per source row and one column per source column, marks its header row apart from its body, and remains readable with every cell identifiable against its column when the table is wider than the window.
- Code blocks and wide content (P2-4): where colour is unavailable, the structure of a formatted reply is still distinguishable from characters alone, and no stray presentation artefacts appear to the reader as visible glyphs.
- Code blocks and wide content (P2): a declared-language fenced block shows distinguishable keyword, string, comment and number styling while its literal code text stays unchanged — judged by review of the running session in a real terminal.
- Code blocks and wide content (P2): a code line wider than the window and a table wider than the window both remain fully readable, with no character loss, no interleaving with surrounding prose and every cell identifiable against its column — judged by review of the running session in a real terminal.
- Code blocks and wide content (P2): where colour is unavailable the structure of the answer is still distinguishable and no stray presentation artefacts show as visible glyphs — judged by review of the running session in a real terminal.

### 3. Stable presentation while the answer streams in
- Streaming presentation (P3-1): while a reply arrives, each completed construct is presented in its formatted form and keeps that form for the rest of the stream, and something still incomplete at the leading edge is shown in a non-destructive form.
- Streaming presentation (P3-2): during the stream no text is shown twice or lost when an incomplete construct is replaced by its formatted form, and the settled display equals the formatted completed reply.
- Streaming presentation (P3-3): presentation does not oscillate between raw and formatted appearances as text arrives, and the reader's position in the answer is not lost except where a later part legitimately re-lays out an earlier line.
- Streaming presentation (P3): while an answer arrives, completed parts appear formatted, no text appears twice at any instant, and the settled result matches the formatted completed answer — judged by review of the running session in a real terminal.
- Streaming presentation (P3): as further text arrives, already displayed portions do not fall back to raw markup and the reader's position is not lost — judged by review of the running session in a real terminal.

### 4. Scrollback, restored conversation and unchanged scripted output
- Scrollback and restored history (P4-1): answers seen earlier keep their formatted appearance in scrollback, and scrolling away and back does not degrade them to raw markup.
- Scrollback and restored history (P4-2): after the client is restarted and the same conversation is reopened, earlier answers are presented formatted, matching what was shown when they arrived.
- Scrollback and restored history (P4-3): output of the parameterised commands and of one-shot scripted usage stays plain, unformatted text exactly as before this change.
- Scrollback and restored history (P4): scrolling back to earlier answers shows them formatted, and returning to them shows the same — judged by review of the running session in a real terminal.
- Scrollback and restored history (P4): after restarting the client and reopening the conversation, earlier answers are formatted as they were and a newly sent message continues the same conversation — judged by review of the running session in a real terminal.
- Scrollback and restored history (P4): parameterised command output and one-shot scripted output remain plain text with no formatting applied — judged by review of the output as shown to the reader.

## Scope Boundaries

- Presentation of agent replies inside the interactive session as marked-up text.
- Constructs covered: headings, unordered and ordered lists including nesting, bold and italic emphasis, inline code, block quotes, horizontal rules, links, tables and fenced code blocks.
- Language-aware visual distinction of code inside fenced blocks that declare a language.
- Stable presentation while a reply is still arriving, including constructs that are incomplete at the leading edge of the stream.
- The same presentation in scrollback and in a conversation restored after a restart.
- Behaviour for content wider than the window: wrapping or reachability of long code lines and readability of wide tables.
- Readability of marked-up replies where colour is unavailable.
- Delivering or transporting the streamed text; bringing the live answer into the session belongs to the interactive session work.
- Changing the engine, its commands, its reply format or model access.
- Markup in the parameterised command output and in one-shot scripted usage: that output stays plain text.
- Pixel-identical reproduction of Claude Code's screen or its exact colour scheme.
- Rich constructs beyond the agreed slice: embedded document-language markup, images, diagrams, mathematical notation, clickable links or hover interaction.
- Syntax distinction for every language in existence; commonly used languages plus a plainly delimited block for undeclared or unknown ones is sufficient.
- User-configurable themes, palettes or markup extensions.
- Mouse support, and any editing, input or keyboard behaviour, which belong to the input and session work.

## Risks

- Repeating the recorded failure by delivering a technically coloured but still unreadable answer; that outcome is explicitly rejected and would fail acceptance.
- Streaming re-presentation can flicker, duplicate text or lose a fragment when an incomplete construct completes, which is exactly where the owner notices defects.
- Wide, combining and pictographic characters can break column alignment if their display width is measured naively.
- Very long answers with many blocks, and frequent window resizes, can make the session sluggish or make the reading position jump.
- Terminals differ in colour capability; without care, presentation artefacts become visible glyphs or the structure disappears where colour is absent.
- Judging live session behaviour needs concrete, bounded evidence; a large change has previously produced no verdict at all.
- If formatting leaks into the scripted path by accident, script consumers break, which the scope and non-goals forbid.
- Publication of the surrounding release can be delayed independently of the quality of this result, so the result must be judgeable on its own.

## Open Questions

- None.

## Assumptions

- Assistant text already reaches the interactive session incrementally as part of the interactive session work in this release; this task presents arriving text and does not build the transport.
- The markup understood is the common plain-text markup that agents emit, covering the constructs named in scope; anything outside it falls back to literal text.
- An undeclared or unrecognised code language is shown in a delimited block without token colouring, and that does not fail the task.
- The window width is known while a reply is presented, and a change of width re-lays out the visible content for the new width.
- Persisted conversation content remains the source for restoring history; presentation is recomputed from it, so a restored answer is laid out for the width in effect.
- Highlighting relies on capabilities already present where the client runs; no new external service or network access is needed.
- Reply text is never altered in content; only its presentation is derived from it.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/engine-contract.md
- CHANGELOG.md
- releases/0.3.0/release.md

## Revision History

- 1.0.0 — initial specification: marked-up presentation of streamed replies with highlighted code in the interactive session.
- 1.1.0 — split requirements and acceptance into four cohesive work packages with integer indices; removed implementation detail from all behavioural sections.
- 1.2.0 — gave every work package an explicit title and restated acceptance judgements without naming any automated check.
- 1.3.0 — removed the remaining process wording from the constraints and replaced it with a purely behavioural statement.
