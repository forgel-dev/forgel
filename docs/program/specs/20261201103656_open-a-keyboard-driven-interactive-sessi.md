# Task Spec: Open a keyboard-driven interactive session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Open a keyboard-driven interactive session |
| Project | — |
| Task | `20261201103656_open-a-keyboard-driven-interactive-sessi` |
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

Forgel Code still answers one request and exits: the owner gets a linear ask-answer prompt instead of a terminal application. The dialog, the current answer, what the session is doing and the line being typed have no separate places to live, the input is a single stream with no caret, no editing, no recall of earlier messages and no multiline entry, and nothing carries over to a second message. Without a real keyboard-driven session on screen, every later part of the interactive environment — answers arriving live, actions being shown, changes being confirmed as diffs, marked-up replies, a dialog that survives a restart — has nowhere to appear, and the owner again receives a console wrapper rather than a Claude Code-level terminal environment.

**Outcome:** Starting the client with no arguments opens one continuous interactive session on the terminal, made of a dialog transcript, an area for the current answer, a line stating what the session is doing, and a line being typed, and it stays open across many messages. The line being typed behaves like a real terminal input: arrows, caret movement across and within lines, word-wise movement, editing, deleting and restoring text, recall of earlier messages, multiline entry and pasted blocks with no practical length limit. The transcript scrolls independently while the agent works, typing continues to be accepted while an answer is being shown, the layout follows the size of the window, and leaving gives the terminal back exactly as it was found. The same session can be read as plain text when it is not attached to a terminal, and the operations the client already offered for scripts still run once and exit.

## Product Intent

Forgel Code must be a genuine interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — a real working slice of Claude Code behaviour, not a one-line console. It stays a thin client: the model, the sandbox, independent QA, review and release stay in the engine. In this release the engine may also be changed where the interactive environment requires it.

## User Experience

The owner launches the client in a repository and lands in one continuous session. The history of the dialog, the answer being shown, what the session is doing and the line being typed each occupy their own area and never overwrite one another. The owner types with arrows, moves the caret, edits, recalls earlier messages, writes several lines, pastes a large block, and the text is never truncated. While the agent works the owner scrolls back through the transcript and keeps typing; a message written during an answer is accepted and handled right after it. Leaving returns the shell exactly as it was.

## Roadmap

—

## Goals

- Turn starting the client with no operation named into one continuous interactive session instead of a single ask-answer prompt.
- Compose one stable screen with a dialog transcript, a current answer, a status line and a typing area that never overwrite one another.
- Provide a real terminal input with arrows, caret movement, editing, recall of earlier messages, multiline entry, paste and no practical length limit.
- Keep typing usable while an answer is being shown and the transcript scrollable while the agent works.
- Leave the terminal exactly as it was found when the session ends, and keep the operations the client already offered for scripts working.
- Make the same session readable as plain text without a terminal, so its behaviour can be judged with concrete and bounded evidence.

## Non-Goals

- Interrupting an answer in progress from inside the session
- An answer appearing piece by piece as it is produced
- Marked-up rendering and highlighting of code inside replies
- Displaying tool calls and agent actions with their target and result
- Displaying file changes as diffs and confirming them inside the session
- Keeping the dialog across restarts so a new client shows and continues the same conversation
- Changing how the engine reports a request or adding work events to the engine
- Moving model access, sandbox execution, independent QA, review or release control into the client
- Mouse support, slash commands, subagents, marketplace integrations or any Claude Code feature outside the described core loop
- A pixel-identical reproduction of another product's screen
- Theming, shell completion or other cosmetic customisation of the session

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-008 — Rework Forgel Code into a full interactive agent environment like Claude Code; the existing console utility with one input-output stream is explicitly rejected. | Owner: 'Сейчас `forgel-code` это просто консольная утилита с вводом. Это не то что планировалось изначально: должна быть полноценная интерактивная агентская среда по типу Claude Code.' |
| — | D-009 — The original 20/80 requirement means a real slice of Claude Code functionality, not the roughly one percent delivered by earlier console iterations. | Owner: 'ИСХОДНОЕ ТРЕБОВАНИЕ БЫЛО ФУНКЦИОНАЛ CLAUDE CODE ПО ПАРЕТО-ПРИНЦИПУ 20/80 - НИ РАЗУ ОНО НЕ БЫЛО УДОВЛЕТВОРЕНО...' (docs/program/decisions.md) |
| — | D-010 — The client must provide input and output that are not one linear stream, keyboard handling such as arrows, unlimited input length, and marked-up replies. | Owner: 'Нужна та же система работы с I/O (т.е. не один линейный поток), обработка клавиатуры - стрелки и т.д., без ограничений на длину ввода, подсветка markdown в ответах.' |
| — | D-011 — The agent dialog must show tool calls and actions, diffs, marked-up replies and context with history, and must not be a single-threaded input-output loop. This task delivers the session surface those later parts appear in. | Owner: 'диалог с агентом - не однопоточный I/O, отображение tool calls и действий, диффы, подсветка markdown в ответах, контекст/история и т.д.' |
| — | D-012 — Forgel Code is a thin interface client over the Forgel engine; the parameterized engine surface remains, and the chat mode is what gets replaced. | Owner: '...Forgel Code - как тонкий UI-клиент поверх основного движка харнеса. Базовый CLI-интерфейс ... оставляем на месте - клиент работает через него, заменяем именно режим чата.' |
| — | D-002 — The client does not call the model, read project files or run checks itself; model access, the sandbox, independent QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 (docs/program/decisions.md) |
| — | D-003 — The base parameterized command surface stays in the engine; the separate client replaces the interactive chat mode. | User, 2026-11-16 18:31 (docs/program/decisions.md) |
| — | D-013 — The client lives in a second public repository named code in the same organization as the engine, forgel-dev. | Owner: 'Продолжаем с разделением на два репозитория, второй публичный в той же организации что и первый' (docs/program/decisions.md) |
| — | D-016 — The blocked Forgel Code release must be replanned into ordered, independently verifiable tasks rather than left as one oversized task; this task is one such slice. | Owner repeatedly: 'Перепланируй релиз' (docs/program/decisions.md) |
| — | D-017 — The Forgel engine may be changed in this release where required to deliver the Claude Code-level environment. | Owner: 'Да можешь менять движок в этом релизе если это требуется' (docs/program/decisions.md) |
| — | D-106 — Documentation is text and is verified by review; no test, guard or automated check may read a documentation file. | FORGEL.md and AGENTS.md native rules |

## Functional Requirements

- **FR-1**: R1: Starting the client with no operation named opens one interactive session that stays open across many messages; the client no longer answers a single request and exits.
- **FR-2**: R2: The session shows the dialog transcript, the area where the current answer appears, the line stating what the session is doing, and the line being typed with its caret at the same time, and no area erases or overwrites another.
- **FR-3**: R3: The status line states what the session is doing at that moment — waiting for the owner, working on the request, or refreshing task and release state — in the owner's language.
- **FR-4**: R4: Leaving the session ends it, restores the terminal exactly as it was before the session started, and leaves nothing of the session's drawing or caret behind.
- **FR-5**: R5: The line being typed accepts ordinary typing at the caret, together with left and right arrows, line start and line end, word-wise movement, deleting the previous and the following character, and deleting and restoring words, lines and stretches of text.
- **FR-6**: R6: Up and Down move the caret between the lines of a multiline message, and recall earlier submitted messages while the message is one line; the text typed before that recall is given back when the owner leaves it.
- **FR-7**: R7: A message may have any number of lines; one key submits it and a different key inserts a line break, and a submitted message reaches the engine with its line breaks intact.
- **FR-8**: R8: A pasted block of several thousand characters, line breaks included, is accepted as one insertion and is neither truncated nor split into separate messages.
- **FR-9**: R9: There is no practical limit on the length of a composed message; a message longer than the visible typing area is kept whole and submitted whole.
- **FR-10**: R10: The dialog transcript scrolls independently of the line being typed while the agent is working, and typing puts the caret back where it belongs.
- **FR-11**: R11: While an answer is being shown the input stays usable: typing appears at the caret, and a message submitted then is accepted and handled as soon as the current answer finishes, without being lost or folded into that answer.
- **FR-12**: R12: The layout follows the current size of the window; after the window is resized the areas are laid out again for the new size, with no stale drawing left and the caret where it belongs.
- **FR-13**: R13: When the session is not attached to a terminal, the same session is written as plain text and the same keys are read from the input, so a complete exchange can be read without a terminal.
- **FR-14**: R14: The operations the client already offered for scripts remain available and behave as before: each runs once, produces its result and exits, without opening the session.

## User Stories

- As the owner, I want starting the client to open one continuous session, so that I am working with an agent environment rather than a one-shot prompt.
- As the owner, I want to type, edit, recall and paste large messages with a real keyboard, so that writing a request does not fight the tool.
- As the owner, I want the dialog, the current answer, what the session is doing and my own input to occupy their own areas, so that I can read the work while I keep typing.
- As the owner, I want to scroll back and keep composing while the agent works, so that waiting does not lock me out of the session.
- As the owner, I want the terminal restored when I leave, so that the session never leaves my shell in a broken state.
- As a maintainer of the release, I want one complete exchange to be readable as plain text without a terminal, so that the session's behaviour can be judged with concrete and bounded evidence.

## Acceptance Criteria

- **AC-1**: A1: Started with no operation named in a terminal window, the client keeps one session open through several messages instead of answering one request and exiting.
- **AC-2**: A2: The dialog transcript, the current answer, the status line and the line being typed with its caret are visible at the same time, and none of them erases or overwrites another.
- **AC-3**: A3: The status line changes its wording as the session moves between waiting for the owner, working on a request, and refreshing task and release state.
- **AC-4**: A4: Leaving the session returns to the shell with the terminal exactly as it was found: no leftover drawing, no hidden caret and no changed keyboard behaviour.
- **AC-5**: A5: Typing, left and right arrows, line start and line end, word-wise movement, deleting the previous and the following character, and deleting and restoring words and lines all take effect where the caret is.
- **AC-6**: A6: An earlier message can be recalled, edited and submitted again, and the text that was being typed before is given back when the recall is left.
- **AC-7**: A7: A message of several lines is composed and submitted as one message with its line breaks intact.
- **AC-8**: A8: A pasted block of several thousand characters appears unchanged and is submitted as one message, with nothing truncated and nothing split.
- **AC-9**: A9: While the agent is working, the earlier transcript can be scrolled and read, and typing returns the caret to where the owner writes.
- **AC-10**: A10: While an answer is being shown, typing appears at the caret and a submitted message is handled right after the current answer finishes; nothing typed during the answer is lost.
- **AC-11**: A11: After the window is enlarged or shrunk, the areas are laid out for the new size with no stale drawing and the caret where it belongs.
- **AC-12**: A12: When the session is not attached to a terminal, one complete exchange appears as readable text with nothing of the session's drawing left over.
- **AC-13**: A13: Each operation the client already offered for scripts still runs once, produces its result and exits without opening the session.
- **AC-14**: A14: The session and the scripted operations both work in an ordinary terminal window without administrator rights and without any special preparation of the machine.

## Work Packages

### 1. Opening one session and its separate areas
- R1: Starting the client with no operation named opens one interactive session that stays open across many messages; the client no longer answers a single request and exits.
- R2: The session shows the dialog transcript, the area where the current answer appears, the line stating what the session is doing, and the line being typed with its caret at the same time, and no area erases or overwrites another.
- R3: The status line states what the session is doing at that moment — waiting for the owner, working on the request, or refreshing task and release state — in the owner's language.
- R4: Leaving the session ends it, restores the terminal exactly as it was before the session started, and leaves nothing of the session's drawing or caret behind.
- A1: Started with no operation named in a terminal window, the client keeps one session open through several messages instead of answering one request and exiting.
- A2: The dialog transcript, the current answer, the status line and the line being typed with its caret are visible at the same time, and none of them erases or overwrites another.
- A3: The status line changes its wording as the session moves between waiting for the owner, working on a request, and refreshing task and release state.
- A4: Leaving the session returns to the shell with the terminal exactly as it was found: no leftover drawing, no hidden caret and no changed keyboard behaviour.

### 2. Typing with a real keyboard, history and large pasted messages
- R5: The line being typed accepts ordinary typing at the caret, together with left and right arrows, line start and line end, word-wise movement, deleting the previous and the following character, and deleting and restoring words, lines and stretches of text.
- R6: Up and Down move the caret between the lines of a multiline message, and recall earlier submitted messages while the message is one line; the text typed before that recall is given back when the owner leaves it.
- R7: A message may have any number of lines; one key submits it and a different key inserts a line break, and a submitted message reaches the engine with its line breaks intact.
- R8: A pasted block of several thousand characters, line breaks included, is accepted as one insertion and is neither truncated nor split into separate messages.
- R9: There is no practical limit on the length of a composed message; a message longer than the visible typing area is kept whole and submitted whole.
- A5: Typing, left and right arrows, line start and line end, word-wise movement, deleting the previous and the following character, and deleting and restoring words and lines all take effect where the caret is.
- A6: An earlier message can be recalled, edited and submitted again, and the text that was being typed before is given back when the recall is left.
- A7: A message of several lines is composed and submitted as one message with its line breaks intact.
- A8: A pasted block of several thousand characters appears unchanged and is submitted as one message, with nothing truncated and nothing split.

### 3. Scrolling the transcript and typing while the agent works
- R10: The dialog transcript scrolls independently of the line being typed while the agent is working, and typing puts the caret back where it belongs.
- R11: While an answer is being shown the input stays usable: typing appears at the caret, and a message submitted then is accepted and handled as soon as the current answer finishes, without being lost or folded into that answer.
- R12: The layout follows the current size of the window; after the window is resized the areas are laid out again for the new size, with no stale drawing left and the caret where it belongs.
- A9: While the agent is working, the earlier transcript can be scrolled and read, and typing returns the caret to where the owner writes.
- A10: While an answer is being shown, typing appears at the caret and a submitted message is handled right after the current answer finishes; nothing typed during the answer is lost.
- A11: After the window is enlarged or shrunk, the areas are laid out for the new size with no stale drawing and the caret where it belongs.

### 4. Reading the session without a terminal and keeping scripted use
- R13: When the session is not attached to a terminal, the same session is written as plain text and the same keys are read from the input, so a complete exchange can be read without a terminal.
- R14: The operations the client already offered for scripts remain available and behave as before: each runs once, produces its result and exits, without opening the session.
- A12: When the session is not attached to a terminal, one complete exchange appears as readable text with nothing of the session's drawing left over.
- A13: Each operation the client already offered for scripts still runs once, produces its result and exits without opening the session.
- A14: The session and the scripted operations both work in an ordinary terminal window without administrator rights and without any special preparation of the machine.

## Scope Boundaries

- Opening the interactive session when no operation is named at start
- A screen with separate dialog transcript, current answer, a line stating what the session is doing, and the line being typed, none overwriting another
- That status line naming what the session is doing, in the owner's language
- Keyboard-driven typing: arrows, caret movement across and within lines, word-wise movement, deleting and restoring text
- Multiline entry, with one key submitting and a different key breaking the line
- Recall of earlier submitted messages, with the draft given back on the way out
- Pasting a large block as one insertion with its line breaks intact
- No practical limit on the length of a composed message
- Independent transcript scrolling while the agent works
- Typing and submitting that keep working while an answer is being shown
- Re-laying out the session after the window is resized
- The same session readable as plain text when not attached to a terminal
- Leaving the session and restoring the terminal exactly as found
- The operations the client already offered for scripts keep working unchanged
- Interrupting an answer in progress from inside the session
- An answer appearing piece by piece as it is produced
- Marked-up rendering and highlighting of code inside replies
- Displaying tool calls and agent actions with their target and result
- Displaying file changes as diffs and confirming them inside the session
- Keeping the dialog across restarts so a new client shows and continues the same conversation
- Changing how the engine reports a request or adding work events to the engine
- Moving model access, sandbox execution, independent QA, review or release control into the client
- Mouse support, slash commands, subagents, marketplace integrations or any Claude Code feature outside the described core loop
- A pixel-identical reproduction of another product's screen
- Theming, shell completion or other cosmetic customisation of the session

## Risks

- The central risk is repeating the previous failure: delivering another console wrapper or a single input-output flow. Acceptance explicitly rejects a session that answers one request and exits.
- Earlier attempts at this release were blocked because planning ended without a readable result; this task must stay one small, independently verifiable slice of the session rather than a restatement of the whole environment.
- The engine answers a request with one closing result, so an answer cannot visibly arrive piece by piece yet and the answer area may look static until that is addressed elsewhere; this task does not claim more than it can show.
- Judging how a live terminal behaves is hard to automate and earlier reviews failed on how much material they had to inspect; evidence is therefore bounded through the readable plain-text form of the same session, and the remaining judgement is limited to what that text shows.
- Different terminal programs differ in how they report window size, wide characters, unusual keys and large pastes, so behaviour that is correct in one window can regress in another.
- A message submitted while an answer is being shown can be lost or folded into that answer if the order in which the session handles them is not explicit.
- Scrolling the transcript while the agent works can leave the caret or the drawing in the wrong place, which would make the session unusable even when typing itself is correct.
- Making the session the default entry can break the operations the client offered for scripts, which scripts and the release process rely on.
- Parts for such a session may already exist without the visible entry using them, so acceptance judges what the owner actually sees rather than the presence of those parts.
- The owner judges the result against Claude Code; the behaviour recorded in the feature document is the benchmark, so a smaller or different product fails acceptance even if every other check passes.

## Open Questions

- None.

## Assumptions

- One key submits the composed message and a different key breaks the line, because submitting is the session's main action and a line break must stay available.
- Up and Down move inside a multiline message first and recall earlier messages only while the message is one line, so earlier messages are reachable without a dedicated key.
- The text typed before an earlier message was recalled is given back when that recall is left, rather than discarded.
- A message submitted while an answer is being shown waits for that answer and is handled immediately afterwards, as recorded when the release was planned.
- A session opens only when no operation is named at start; naming an operation keeps the previous one-shot behaviour.
- The status line names what the session is doing in the owner's language, using the same set of wordings the session already speaks.
- The current-answer area shows whatever the engine returns for the request; making an answer arrive piece by piece belongs to another task, so this task only guarantees that the answer area and the typing area coexist.
- Where a change needs the owner's confirmation, showing and collecting that decision belongs to another task; this task covers only typing and submitting.
- The session is expected to look and behave like a terminal agent environment, not to copy another product's screen exactly.

## Related Documents

- README.md
- CHANGELOG.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — Initial specification for the task 'Open a keyboard-driven interactive session' in repository code, written from the recorded release request and the owner decisions D-002, D-003, D-008, D-009, D-010, D-011, D-012, D-013, D-016, D-017.
- 1.1.0 — Split requirements and acceptance into four cohesive work packages of at most four acceptance criteria each, and removed the remaining implementation detail from every section.
- 1.2.0 — Gave every work package a title, kept each index an integer and appearing once, and restated the document in behavioural wording only.
