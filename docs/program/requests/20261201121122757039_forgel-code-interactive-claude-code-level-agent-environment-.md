# Feature: Forgel Code: interactive Claude Code-level agent environment (release replan)

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code: interactive Claude Code-level agent environment (release replan) |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-01T12:11:22+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner rejects the current one-stream ask-answer console and requires the blocked Forgel Code release to be replanned into ordered, independently verifiable tasks that deliver a genuine interactive terminal agent environment over the Forgel engine, comparable to Claude Code at the 20/80 level. The client remains a thin UI; the parameterized `forgel` command surface remains for scripts; engine changes are allowed where required.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle. The 20/80 requirement means a real working slice of Claude Code behavior, not a minimal one-line console; prior deliverables reached at most about 1% of the intended functionality. Forgel Code remains the thin UI/client over the Forgel engine, while the engine remains the execution harness. The non-interactive parameterized `forgel` command surface remains for scripts. In this release the engine may be modified if required to support streaming, tool/action display, session context, or other behavior needed for the client.

## User Experience

The owner launches Forgel Code in a repository and enters one continuous terminal session rather than a request-response prompt loop. The agent's answer appears as it is produced while the owner reads, scrolls, keeps typing the next message, and can interrupt or refine the answer without waiting for it to finish. The screen keeps dialog history, current answer, work state, and input line as separate regions that do not overwrite one another. The input line behaves like a real terminal application: arrow keys and cursor movement, line and word editing, input history, multiline entry, and pasting large blocks without truncation or a request-length limit. Tool calls and actions are visible in the session in the order they occur, with their target and result. File changes appear as readable diffs with distinguishable added and removed content and can be confirmed or rejected inside the interface. Markdown replies are rendered with headings, lists, emphasis, code spans, code blocks, tables, and quotes rather than raw characters. The saved dialog can be scrolled back through and continued in the same context after restarting the client. Engine failures keep the session open and explain what happened and what to do next instead of ending the input flow.

## Roadmap

- None stated.

## Goals

- Deliver a continuous, non-serial interactive session in which the agent answer streams while the owner can keep typing, scroll, and interrupt.
- Provide a real terminal input layer: arrow keys, cursor movement, editing, history, multiline entry, unlimited paste, and no request-length limit.
- Compose one stable screen with separate dialog history, current answer, work state, and input regions, with scrollback.
- Render agent replies as marked-up Markdown, including headings, lists, emphasis, code spans, fenced code blocks, tables, and quotes.
- Show every tool call and action in order, with its target, result, and status.
- Show file changes as diffs with distinguishable additions and removals, confirmed or rejected inside the session.
- Persist the dialog and context so the owner can restart the client, see earlier history, and continue the same conversation.
- Make the overall product read and behave as a Claude Code-level terminal agent environment, not a console wrapper with one ask-answer flow.
- Replan the blocked release into an ordered set of small, independently verifiable tasks rather than one oversized task.
- Allow engine changes in this release where needed, while preserving the non-interactive `forgel` command surface for scripts.
- Preserve the split in which Forgel Code is a thin client and the engine owns the model, sandbox, QA, review, and release behavior.

## Non-Goals

- A pixel-identical reproduction of Claude Code's screen; the requirement is behavioral and functional comparability by the 20/80 principle.
- A minimal one-line console or single input-output flow; this is explicitly rejected and would fail acceptance.
- Moving model access, sandbox execution, independent QA, review, or release control into the client.
- Removing the parameterized `forgel` command-line surface used by scripts.
- Full Claude Code feature parity beyond the agreed 20/80 slice in this milestone.
- Rebuilding the engine without need; engine changes are permitted only where required for the client environment.
- Inventing requirements outside the owner's feature document; the owner cancelled the previously invented machine-readable-failures work.
- Treating the cancelled machine-readable-failures work as part of this milestone.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-008 | Rework Forgel Code into a full interactive agent environment like Claude Code; the existing console utility with one input-output stream is explicitly rejected. | Owner: 'Сейчас `forgel-code` это просто консольная утилита с вводом. Это не то что планировалось изначально: должна быть полноценная интерактивная агентская среда по типу Claude Code.' |
| D-009 | The original 20/80 requirement means a real slice of Claude Code functionality, not the approximately 1% delivered by prior console iterations. | Owner: 'ИСХОДНОЕ ТРЕБОВАНИЕ БЫЛО ФУНКЦИОНАЛ CLAUDE CODE ПО ПАРЕТО-ПРИНЦИПУ 20/80 - НИ РАЗУ ОНО НЕ БЫЛО УДОВЛЕТВОРЕНО, КАЖДЫЙ РАЗ ДЕЛАЛСЯ ПОЛНОСТЬЮ ДРУГОЙ ПРОДУКТ'. |
| D-010 | The client must provide non-linear I/O, keyboard handling such as arrows, unlimited input length, and Markdown highlighting. | Owner: 'Нужна та же система работы с I/O (т.е. не один линейный поток), обработка клавиатуры - стрелки и т.д., без ограничений на длину ввода, подсветка markdown в ответах'. |
| D-011 | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies, and context/history, and must not be a single-threaded I/O loop. | Owner: 'диалог с агентом - не однопоточный I/O, отображение tool calls и действий, диффы, подсветка markdown в ответах, контекст/история и т.д.' |
| D-012 | Forgel Code is a thin UI client over the Forgel engine; the parameterized engine CLI remains, and the chat mode is what gets replaced. | Owner: 'Claude Code работает напрямую с моделью, Forgel Code - как тонкий UI-клиент поверх основного движка харнеса. Базовый CLI-интерфейс с непосредственным выполнением команд через параметры оставляем на месте - клиент работает через него, заменяем именно режим чата.' |
| D-013 | The client lives in a second public repository named `code` in the same organization as the engine, `forgel-dev`. | Owner: 'Продолжаем с разделением на два репозитория, второй публичный в той же организации что и первый'. |
| D-014 | The owner agreed to the proposed split: engine keeps the command surface, the client is installed as `forgel-code`, and the client does not import engine internals. | Owner: 'Да давай попробуем так как ты описал, начинай'. |
| D-015 | The previously invented machine-readable-failures requirement is cancelled; the existing feature document is the source of truth. | Owner: 'Отменяем текущую задачу. Я не просил выдумывать несуществующие требования там уже ЛЕЖИТ документ с новыми требованиями ... ВОТ ЕГО НАДО ВЫПОЛНИТЬ' and 'Отменяем задачу 20261123192641_machine-readable-failures-for-every-clie Продолжаем со следующей'. |
| D-016 | The blocked Forgel Code release must be replanned, repeatedly if necessary, rather than left as one oversized task. | Owner repeatedly: 'Перепланируй релиз'. |
| D-017 | The Forgel engine may be changed in this release if that is required to deliver the Claude Code-level environment. | Owner: 'Да можешь менять движок в этом релизе если это требуется'. |

## Functional Requirements

- **FR-1**: FR-1: Starting Forgel Code in a repository enters an interactive agent session by default; existing script-oriented subcommands remain available.
- **FR-2**: FR-2: The agent answer is displayed incrementally while it is produced; the owner can submit the next message, scroll, and interrupt without waiting for completion.
- **FR-3**: FR-3: The input surface supports arrow keys, cursor movement, line and word editing, input history, multiline text, paste of large blocks, and no practical length limit on a request.
- **FR-4**: FR-4: The screen has separate, non-overwriting regions for dialog history, current answer, work state, and input line; dialog scrollback remains usable while the agent works.
- **FR-5**: FR-5: Agent replies are rendered as Markdown with headings, lists, emphasis, code spans, fenced code blocks, tables, and quotes; code blocks should be visually distinguished.
- **FR-6**: FR-6: Every tool call and action is displayed in the session in chronological order with target, result, and state.
- **FR-7**: FR-7: File changes are displayed as diffs with distinguishable added and removed content and confirmed or rejected inside the session before application.
- **FR-8**: FR-8: Dialog history and context are persisted so the owner can scroll back and continue the same conversation after a client restart.
- **FR-9**: FR-9: Engine unreachability, refusal, timeout, or invalid response keeps the session open and states what happened and what to do next.
- **FR-10**: FR-10: The overall interaction, layout, and behavior meet the owner's Claude Code-level 20/80 benchmark, not merely the presence of console commands.
- **FR-11**: FR-11: The blocked release is replanned into ordered tasks with explicit requirements, acceptance criteria, and dependencies; tasks proceed through implementation, checks, review, and acceptance.
- **FR-12**: FR-12: The engine may be extended or changed in this release where required for streaming, tool/action events, session continuity, or terminal-facing behavior, with compatibility considered for the non-interactive command surface.
- **FR-13**: FR-13: The client remains thin: it does not call the model directly and does not import engine internals; it communicates through the engine's supported interface or an explicitly defined extension.
- **FR-14**: FR-14: The client remains installable as a stable copy rather than only runnable from the repository; installation and engine-version integration requirements must not regress.

## User Stories

- None stated.

## Acceptance Criteria

- **AC-1**: AC-1: In a fresh session the owner starts a request and the answer visibly appears while it is still being produced.
- **AC-2**: AC-2: With an answer in progress the owner can type and submit the next message without waiting for the answer to finish.
- **AC-3**: AC-3: An answer in progress can be interrupted from the session.
- **AC-4**: AC-4: A multiline request or a pasted block of several thousand characters reaches the engine unchanged and is not truncated.
- **AC-5**: AC-5: Arrow keys, cursor movement, editing, and input history behave as described.
- **AC-6**: AC-6: The dialog can be scrolled while the agent is working, and the input line stays usable.
- **AC-7**: AC-7: An answer containing a heading, list, fenced code block, table, and inline markup is displayed as marked-up text rather than raw characters.
- **AC-8**: AC-8: While the agent works, each action is shown with its target and result in the order it happened.
- **AC-9**: AC-9: A file-changing action appears as a diff with distinguishable added and removed content and is confirmed or rejected inside the session.
- **AC-10**: AC-10: After restarting the client, the earlier dialog is visible and a new message continues in the same context.
- **AC-11**: AC-11: When the engine is unreachable, refuses, times out, or returns an invalid response, the session stays open and explains the failure and next action.
- **AC-12**: AC-12: A fresh session reads and behaves as an interactive Claude Code-level agent environment, not as a console wrapper with one ask-answer flow; the result must satisfy the real 20/80 benchmark rather than the previously delivered minimal slice.
- **AC-13**: AC-13: The release plan contains ordered, independently verifiable tasks covering the client and any necessary engine changes, and work proceeds through them without collapsing the milestone back into one oversized task.

## Work Packages

—

## Scope Boundaries

- A pixel-identical reproduction of Claude Code's screen; the requirement is behavioral and functional comparability by the 20/80 principle.
- A minimal one-line console or single input-output flow; this is explicitly rejected and would fail acceptance.
- Moving model access, sandbox execution, independent QA, review, or release control into the client.
- Removing the parameterized `forgel` command-line surface used by scripts.
- Full Claude Code feature parity beyond the agreed 20/80 slice in this milestone.
- Rebuilding the engine without need; engine changes are permitted only where required for the client environment.
- Inventing requirements outside the owner's feature document; the owner cancelled the previously invented machine-readable-failures work.
- Treating the cancelled machine-readable-failures work as part of this milestone.
- The product runs in ordinary terminal emulators on Linux and macOS without administrator rights.
- Forgel Code and the Forgel engine remain an installed pair; the engine binary must be discoverable or its path explicitly provided.
- The non-interactive `forgel` command surface must keep working for scripts; any engine changes must account for that compatibility.
- The client is a UI over the engine and must not become a second agent implementation or call the model directly.
- Engine changes are allowed in this release only where needed to deliver the required interactive behavior.
- The result is not required to be pixel-identical to Claude Code, but it must be behaviorally comparable on the agreed core interactions.
- Markdown support covers the markup commonly produced by the agent: headings, lists, emphasis, code spans, code blocks, tables, and quotes.
- The session must remain usable with very long answers, many actions in one answer, and large pasted input.
- The session speaks the owner's language in its own wording while the owner's request reaches the engine unaltered.
- The client must remain installable as a stable copy, not only runnable from the repository.
- Acceptance evidence for terminal behavior must be concrete and bounded; it must not depend on an unbounded reviewer inspection of diffs, which previously caused review failures.
- The release must be replanned repeatedly if necessary rather than left as one oversized task.

## Risks

- The central risk is repeating the previous failure: shipping another console wrapper or minimal command surface. Acceptance must explicitly reject that outcome.
- Replanning has repeatedly ended without a readable result, leaving the release blocked; the replanned plan must be produced and executed in small verifiable tasks.
- Changing the engine expands scope and may require coordinated engine/client versions and compatibility handling.
- Streaming output, concurrent input, and tool/action visibility may require engine protocol changes; if the engine cannot expose them, the client cannot meet the core requirement.
- Terminal UI complexity, including raw mode, paste handling, Unicode width, resize, and scrollback, can create regressions across terminal emulators.
- Diff confirmation may duplicate or conflict with existing engine confirmation semantics; the interaction must be unambiguous.
- Long sessions, very long answers, and many tool calls can degrade performance or make the interface unusable.
- Acceptance of live terminal behavior is hard to automate; previous review attempts failed on inspection limits, so evidence must be bounded and concrete.
- Release-train audits and old blocked tasks can keep looping or block publication even after the product work is complete.
- Installation and engine-version integration may remain broken, preventing the owner from running the delivered client as a stable installed copy.

## Open Questions

- What exactly is the agreed 20% Claude Code feature set for this milestone: for example slash commands, file references, permission modes, subagents, MCP integration, mouse support, and session resume?
- What engine protocol changes are permitted, and what compatibility guarantees are required for existing non-interactive `forgel` commands?
- How will live terminal behavior be accepted: PTY-driven automated tests, recorded terminal transcripts, manual review, or a combination?
- Which advanced Claude Code features are explicitly deferred so that the 20/80 slice stays deliverable rather than expanding indefinitely?
- Is the combined engine-and-client installer with a minimum supported engine version a prerequisite for this milestone or a separate release dependency?

## Assumptions

- The release under discussion is the blocked Forgel Code release that is to be replanned, not a new separate product.
- Claude Code-level functionality is measured by the interaction and display behavior described here, not by visual cloning.
- The 20/80 slice includes the core daily interactions: live dialog, terminal input, tool/action visibility, diffs, Markdown, and persisted context.
- The engine can expose, or be extended to expose, streaming output, tool/action events, and session context needed by the client.
- Dialog history is stored by the client so a restart can show and continue the same conversation.
- Where the engine already requires confirmation for a change, the session surfaces that decision rather than silently duplicating it.
- The client remains installable as a stable copy; installation requirements already established by the owner are not abandoned.
- Advanced Claude Code features not needed for the described core loop may be deferred unless replanning shows they are required.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-01 — Initial request recorded.
