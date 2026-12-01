# User Decisions

Product decisions explicitly stated by the user. They are binding requirements:
a requirements or specification document must carry the relevant decisions and
must not re-open them. A later decision overrides an earlier one.

| ID | Decision | Source |
|----|----------|--------|
| D-001 | The interactive client moves to a separate public repository in the same organization as the engine. | User, 2026-11-16 21:14 |
| D-002 | The client is a thin UI over the engine's parameterized commands. It does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 |
| D-003 | The base parameterized command line (`forgel <command>`) stays in the engine. The separate client replaces the interactive chat mode. | User, 2026-11-16 18:31 |
| D-004 | The client's working name is Forgel Code. It is a Python client installed as `forgel-code`, follows a Pareto 20/80 scope and imports nothing from the engine. | User accepted the proposal, 2026-11-16 18:34 |
| D-005 | The second repository is public and lives in the same organization as the first (`forgel-dev`). | User, 2026-11-16 21:14 |
| D-006 | The work happens in order: machine-readable engine commands first, then the client repository and the console move, then removal of the replaced chat mode from the engine. | User accepted the proposal, 2026-11-16 18:34 |
| D-007 | The single free-text engine entry point is `forgel say`. Every client-facing operation is a parameterized command with an optional single JSON object on stdout; the active project is an engine-side session with the default key `local`. | User accepted the proposal, 2026-11-16 18:34 |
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
