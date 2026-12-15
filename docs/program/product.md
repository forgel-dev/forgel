# Product

## Goal

Forgel is an autonomous software studio: a daemon turns the owner's product requests — sized by volume into a living roadmap of releases, with only the first release planned at a time — into reviewed, audited and published releases across the project's repositories, while the chat agent answers about and acts on the running work in real time; Forgel Code is its real interactive terminal client.

## Stacks

- Python 3.11+: engine, client, tests
- Git and GitHub: repositories, releases
- Docker: isolated e2e and QA environments
- Real terminal (Xvfb + xterm): Forgel Code end-to-end verification

## Repositories

- **main** (application): Forgel engine, runtime, control state and program artifacts.
- **code** (application): Forgel Code, the interactive terminal client over the engine commands.

## Product decisions

| ID | Decision | Source |
|---|---|---|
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
| D-012 | Forgel Code is a thin UI client over the Forgel engine; the parameterized engine CLI remains, and the chat mode is what gets replaced. | Owner: 'Claude Code работает напрямую с моделью, Forgel Code - как тонкий UI-клиент поверх основного движка харнесса. Базовый CLI-интерфейс с непосредственным выполнением команд через параметры оставляем на месте - клиент работает через него, заменяем именно режим чата.' |
| D-013 | The client lives in a second public repository named `code` in the same organization as the engine, `forgel-dev`. | Owner: 'Продолжаем с разделением на два репозитория, второй публичный в той же организации что и первый'. |
| D-014 | The owner agreed to the proposed split: engine keeps the command surface, the client is installed as `forgel-code`, and the client does not import engine internals. | Owner: 'Да давай попробуем так как ты описал, начинай'. |
| D-015 | The previously invented machine-readable-failures requirement is cancelled; the existing feature document is the source of truth. | Owner: 'Отменяем текущую задачу. Я не просил выдумывать несуществующие требования там уже ЛЕЖИТ документ с новыми требованиями ... ВОТ ЕГО НАДО ВЫПОЛНИТЬ' and 'Отменяем задачу 20261123192641_machine-readable-failures-for-every-clie Продолжаем со следующей'. |
| D-016 | The blocked Forgel Code release must be replanned, repeatedly if necessary, rather than left as one oversized task. | Owner repeatedly: 'Перепланируй релиз'. |
| D-017 | The Forgel engine may be changed in this release if that is required to deliver the Claude Code-level environment. | Owner: 'Да можешь менять движок в этом релизе если это требуется'. |
| D-018 | The current Forgel Code client is unusable in a real terminal; the reported defects (status message reprinted on almost any terminal action such as scrolling or selection, selection immediately disappearing so text cannot be copied, input lag of roughly half a second) must be fixed rather than worked around. | Owner message, 2026-12-02: «на данный момент пользоваться невозможно… почти любое действие в терминале (прокрутка, выделение текста) приводит к повторному выводу статусного сообщения… текст не копируется — выделение сразу слетает… ввод работает с большой задержкой» |
| D-019 | Verification must be a full end-to-end run in a real terminal (container-based or equivalent) covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, different answer formats such as diffs and markdown, and everything else in the requirements. | Owner message, 2026-12-02: «нужен полноценный e2e в реальном терминале (докер или что-то такое) покрывающий основные сценарии использования (ввод текста, ввод команд, скролл, выделение, разные форматы ответа — диффы, маркдаун и т.д., всё что есть в требованиях)» |
| D-020 | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02: «Скорее всего e2e тестирование не проводилось либо проводилось на каких-то заглушках» — recorded as an explicit non-acceptance of stand-in verification |
| D-021 | Replan the release: the already-started client work is carried into the new plan, work then proceeds by the new order of steps, followed by verification and publication. | Owner: «Перепланируй релиз»; assistant response confirming the replan preserves the started client work and that work proceeds by the new step order, then verification and publication |
| D-022 | Changing the engine itself is permitted in this line of work when it is required to reach the agreed experience. | Owner: «Да можешь менять движок в этом релизе если это требуется» (given while planning the client rework release, carried forward as standing permission) |
| D-023 | Tests that read documentation text are forbidden by the project's process rules, because such tests were written before those rules and make the process loop; correctness of documentation is judged by reading it. | Owner: «надо дописать пункт про удаление теста на README т.к. он нарушает текущий процесс — был написан до введения правил запрещающих тесты на документацию из-за чего процесс теперь ходит по кругу» |
| D-024 | The owner will not hand-edit configuration (e.g. PATH) or otherwise repair a misbehaving installer by hand; the delivered installation must work as shipped. | Owner: «Я НЕ БУДУ НИЧЕГО ДОПИСЫВАТЬ ЭТО НЕПРАВИЛЬНО СРАБОТАВШИЙ УСТАНОВЩИК — НУЖНО ЕГО ЧИНИТЬ» |
| D-025 | Replan the release: the already-started client work is carried into the new plan rather than discarded, the remaining work is re-cut into a new ordered step list, and work proceeds by that order, followed by verification, audit and publication of 0.5.0. | Owner: «Перепланируй релиз» (repeated); the replan superseded one task, created the new ordered task list, and carried the in-flight typing-responsiveness work and its files into the new plan |
| D-026 | Changing the engine itself is permitted in this release when it is required to reach the agreed terminal experience; such changes must be justified in the task report. | Owner: «Да можешь менять движок в этом релизе если это требуется» |
| D-027 | The owner will not hand-edit configuration (e.g. PATH) or otherwise repair a misbehaving installer by hand; the delivered installation must work as shipped, including from a new terminal after install. | Owner: «Я НЕ БУДУ НИЧЕГО ДОПИСЫВАТЬ ЭТО НЕПРАВИЛЬНО СРАБОТАВШИЙ УСТАНОВЩИК — НУЖНО ЕГО ЧИНИТЬ»; and earlier: a stable installed copy is required rather than running from a repository checkout |
| D-028 | Startup must not print the entire history of completed tasks as one continuous list; instead there is a dedicated section of the screen of at most two rows showing the current task, the last completed task (with a count of completed tasks when there are any) and the next task in the queue (with a count of the remaining queued tasks when there are any) | Owner's message, remark 1 |
| D-029 | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects | Owner's message, remark 1 |
| D-030 | On start the client shows an ASCII logo together with the engine version and the Forgel Code version | Owner's message, remark 2 |
| D-031 | The screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border | Owner's message, remark 3 |
| D-032 | Startup must not print the entire history of completed tasks as one continuous list; instead there is a dedicated section of the screen of at most two rows showing the current task, the last completed task with a completed count when there are any, and the next task in the queue with a remaining-queued count when there are any. | Owner message 'Замечания по Forgel Code', item 1 |
| D-033 | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | Owner message 'Замечания по Forgel Code', item 1 |
| D-034 | On start the client shows an ASCII logo together with the engine version and the Forgel Code version. | Owner message 'Замечания по Forgel Code', item 2 |
| D-035 | The screen's regions — current project, task list, input window, and current work — are made visibly distinct with different colors, and the input window has a border. | Owner message 'Замечания по Forgel Code', item 3 |
| D-036 | Replan the release before continuing execution. | Owner's latest message: 'Перепланируй релиз' |
| D-037 | The active project is determined automatically from the current folder: when the folder lies inside a repository that is attached to a project, that project is set active at start. | message 1 of the new remarks |
| D-038 | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | message 2 of the new remarks (superseded by D-052) |
| D-039 | The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | message 3 of the new remarks |
| D-040 | Up/Down work when moving between lines but on long lines do not reach the start or the end; Down on a long last line must move to the end of the line, which today does nothing and shows only the part of the line before the wrap. | message 4 of the new remarks |
| D-041 | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | the conversation about the client screen, plus this message |
| D-042 | Bottom-of-screen artefacts on resize must be removed. | New message, item 1 |
| D-043 | A pasted text with a line break must not send the message; it only fills the input. | New message, item 2 |
| D-044 | A universal agent question mechanism: options plus a free-text answer, several questions as a list, access granted only to agents that need it. | New message, item 3 |
| D-045 | Forgel Code renders questions as options with choose-or-type-your-own, like Claude Code. | New message, item 3 |
| D-046 | A separate multi-select variant with a checkbox UI and a free-text form is required. | New message, item 3 |
| D-047 | Exactly two project modes: an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered. | New message, item 4 |
| D-048 | Inheriting the project from the engine's current project is removed. | New message, item 4 |
| D-049 | The engine's commands are entered through `/` with a suggestion list navigable by arrows and accepted with Enter, and hand-typing must also work without breaking normal arrow and Enter behaviour. | New message, item 5 |
| D-050 | The free-text entry point may be excluded from the slash commands. | New message, item 5 |
| D-051 | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-019, D-020, D-041 and the new message |
| D-052 | Project inheritance from the engine is dropped and replaces the earlier inheritance rule: when the project is set neither by the folder nor by a command, Forgel Code shows every daemon message unfiltered; items 1, 2, 3 and 5 of the same request are unchanged and go into work after this decision. | Owner: «Вариант 1. Убираем старое решение D-038 и заменяем его новым: если проект не задан ни папкой, ни командой, Forgel Code показывает все сообщения демона без фильтрации; наследование проекта от движка убираем.» (supersedes D-038) |
| D-053 | Before planning, the product agent estimates the volume of work and decides whether the request goes to the planner as one release or is split into several. | Owner message, item 1 |
| D-054 | The product agent has access to the full repository-reading toolset and to web search and web fetch so it can research when the volume estimate needs it. | Owner message, item 1 |
| D-055 | The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | Owner message, item 1 |
| D-056 | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | Owner message, item 1 |
| D-057 | The agents that work with the owner's decisions, the planner and the auditor, must know the new behaviour and account for the bounded volume of one release, instead of working from the owner's full request. | Owner message, item 1 |
| D-058 | The roadmap is living: the owner can later add to it, remove from it, change items and move them from one release to another. | Owner message, item 1 |
| D-059 | The chat agent has access to the roadmap as an operative working tool. | Owner message, item 1 |
| D-060 | At any moment during a release the owner can ask for the current status and request any changes. | Owner message, item 2 |
| D-061 | An owner message is handled in the main loop on the nearest iteration, and the iteration in progress is not interrupted. | Owner message, item 2 |
| D-062 | The chat agent has access to the roadmap, the current release and its current stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | Owner message, item 2 |
| D-063 | The chat agent determines the action a request needs and can call it directly or hand control to another agent. | Owner message, item 2 |
| D-064 | The owner may ask, while work runs, for actions related or unrelated to the current release: add or remove functionality, cancel or change a specific task, add to or correct their own requirements, stop the work on a release, and add to or change the plans for later releases. | Owner message, item 2 |
| D-065 | The chat agent needs the ability to cancel a task, to change a task's requirements, to replan a release with the new requirements, to stop the work on a release and to update the roadmap; some of this already works and the rest must be added. | Owner message, item 2 |
| D-066 | The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | Current message, item 1 |
| D-067 | Window resize must leave no frame artifacts; the input border must redraw cleanly. | Current message, item 2 |
| D-068 | On start the displayed history must be limited and must not fill the terminal. | Current message, item 3 |
| D-069 | The task list view must show a structured colour-coded list of the current release's tasks with the active task marked, and detailed information only for a selected task in a structured view. | Current message, item 4 |
| D-070 | The client must show a persistent, live-updating indicator of the current action while a request is processed so it never looks frozen. | Current message, item 5 |
| D-071 | Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | Earlier decisions D-019, D-020, D-051 |
| D-072 | All five items of the current message are new work for Forgel and Forgel Code. | Owner's current message 'Новые замечания в работу' |
| D-073 | In Forgel Code, pressing Enter in the input window must send the typed message; the current failure to send is a defect to fix. | Owner's current message, item 1 |
| D-074 | After the auditor model gives its verdict, if any unit or end-to-end test exited with a non-zero code while the verdict was PASS, the runtime must call the auditor again and point out that failure. | Owner's current message, item 2 |
| D-075 | The three named no-project terminal end-to-end scenarios that failed in the audit of release 20261214184720470682 must be fixed. | Owner's current message, item 3 |
| D-076 | The old interactive Forgel client invoked by launching the engine without arguments must be removed. | Owner's current message, item 4 |
| D-077 | On control extraction, the end-to-end launch declaration must follow the scenarios into the acceptance repository; end-to-end commands must run from there against an installed engine version rather than the working repository's engine sources; the QA stage logic stays in the engine; the current code must be checked before the change. | Owner's current message, item 5a |
| D-078 | The auditor must measure the diff against the model context limit and, when it does not fit, split it among reviewer subagents that receive the same task and rules limited to their chunk; chunks may overlap and no once-only rule applies; each chunk's scope is stated in the subagent's prompt; the auditor aggregates findings and re-verifies each concrete finding against the full diff before returning the audit result; subagent output is evidence, not an accepted verdict; the audit prompt rules and audit result format are preserved; the current code must be checked before the change. | Owner's current message, item 5b |
| D-079 | The planning gate and the release audit must verify that every ambiguity in the owner's request was resolved by a question to the owner and the recorded owner answer, not by a planner assumption; all recorded questions and answers must be in their context; a planner question must pause the plan and continue it from the recorded answer instead of ending in an error; plan notes must cite the recorded owner answer for each ambiguity; the current code must be checked before the change. | Owner's current message, item 5c |
| D-080 | Tail truncation of failure contexts (QA output, failed test output, respec issue) must be removed so full text reaches prompts, and long-context tests must verify the tail reaches the prompt. | Owner's current message, item 5d |
| D-081 | The four items under item 5 are follow-ups deferred after the release and are now handed to work as recorded. | Owner's current message, item 5 |
| D-082 | Pressing Enter in the Forgel Code input window must send the typed message; the current failure to send is a defect to fix. | Owner's message, item 1 of the earlier request (D-073) |
| D-083 | The Enter failure appears after the task list command: without it messages are sent, while the empty output of the command stays on the screen and intercepts the input, so this situation must be fixed. | Owner's current message |
| D-084 | Support native tools for all agents by analogy with the coder: declare tools to the model through the native tool-calling API and execute structured tool calls instead of text markup. | Owner's current message: «Новая задача: поддержка native tools для всех агентов по аналогии с кодером» |
| D-085 | No hard limits or retry counters that interrupt the development loop may be introduced. | Owner's current message: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» |

## Release sizing

Sizing: this request is several releases.
- Release 1 (planned now): Fix immediate Forgel Code and release-audit defects and remove the legacy client — Make Enter send the typed client message; re-invoke the auditor when any unit or end-to-end test exits non-zero despite a PASS verdict; repair the three failing no-project terminal scenarios from the 20261214184720470682 release audit; and remove the old interactive engine client launched with no arguments.
- Release 2 (later): Harden audit and failure-context handling — Split oversized audit diffs among reviewer subagents with stated chunk scopes, aggregate their findings and re-verify each concrete finding against the full diff; remove tail truncation from QA, test and respec failure contexts so complete text reaches prompts and long-context tests prove the tail arrives; and enforce resolution of request ambiguities through recorded owner questions and answers in planning and release audit.
- Release 3 (later): Move the end-to-end launch contract into the acceptance repository — On control extraction, carry the e2e launch declaration and scenarios into the acceptance repository, run end-to-end commands from there against an installed engine version instead of working-repository sources, and keep QA stage logic in the engine.
Only the first release is planned now.
The later releases are recorded on the roadmap and are not planned until the owner brings one forward.

## Roadmap

- **Harden audit and failure-context handling**: Split oversized audit diffs among reviewer subagents with stated chunk scopes, aggregate their findings and re-verify each concrete finding against the full diff; remove tail truncation from QA, test and respec failure contexts so complete text reaches prompts and long-context tests prove the tail arrives; and enforce resolution of request ambiguities through recorded owner questions and answers in planning and release audit. — recorded later release
- **Move the end-to-end launch contract into the acceptance repository**: On control extraction, carry the e2e launch declaration and scenarios into the acceptance repository, run end-to-end commands from there against an installed engine version instead of working-repository sources, and keep QA stage logic in the engine. — recorded later release
