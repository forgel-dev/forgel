# Task Spec: Show proposed file changes as diffs and confirm them inside the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show proposed file changes as diffs and confirm them inside the session |
| Project | — |
| Task | `20261201123012_show-proposed-file-changes-as-diffs-and-` |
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

When the agent changes files, the owner has no way to see the proposed change or to decide on it inside the interactive session: the change either happens without being shown, or the review has to be done outside the session as a separate action. The session cannot be a working review loop, and the owner loses control over what is written into the repository.

**Outcome:** A proposed file change is presented inside the running session as readable per-file diffs with additions and removals distinguishable, the owner accepts or rejects the whole proposal from the keyboard without leaving the session, the decision is delivered as the answer to that proposal, the session states the outcome unambiguously and continues the same conversation; nothing is applied before the decision, and an interrupted prompt never applies anything.

## Product Intent

Forgel Code is a thin terminal client over the Forgel engine that must behave like Claude Code at the agreed 20/80 level rather than as a line-based console wrapper. A core part of that benchmark is that the owner sees what the agent intends to change as diffs and confirms or refuses the change from inside the session, while the engine keeps the model, sandbox, checks, review and release control.

## User Experience

The owner works in one continuous terminal session. When the agent proposes file changes, the conversation stops at a proposal: each affected file appears with the content to be added and the content to be removed, marked so that both are readable at a glance, together with how many files and lines are involved. The owner scrolls the earlier dialog if needed, accepts or rejects with the keyboard, and reads one clear sentence saying what was decided and over how many files. The agent then carries on in the same conversation and the history stays on screen. If the owner changes their mind and cancels the prompt, nothing is written and the session says so.

## Roadmap

—

## Goals

- Give the owner a visible, per-file view of what the agent intends to change before anything is written.
- Let the owner accept or reject the whole proposal from the keyboard inside the running session, in one step, without leaving it.
- Deliver that decision to the agent and continue the same conversation with an unambiguous statement of the outcome.
- Never apply a change the owner has not accepted, including when the prompt is cancelled or interrupted.
- Keep the rest of the interactive session — live answers, visible actions, marked-up replies, history, continuation — and the non-interactive scripted path unchanged.
- Make the session read and behave as an interactive agent environment rather than a console wrapper.

## Non-Goals

- A pixel-identical reproduction of another product's screen; the requirement is behavioural comparability at the agreed 20/80 slice
- Accepting or rejecting individual files inside one proposal; in this task the decision covers the whole proposal
- Editing the proposed content, staging selections or resolving conflicts inside the diff view
- Moving model access, sandbox execution, checks, review or release control into the client
- Removing or changing the non-interactive parameterised command surface used by scripts
- Full feature parity beyond the agreed 20/80 slice, including slash commands, permission modes, subagents, external tool integration, mouse support or session resume
- Themes, plugin panes, remote or multi-user sessions
- Rebuilding the engine without need; only the client behaviour described here is in this task

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin user interface over the engine's parameterised operations; model access, the sandbox, independent checks, review and release approval stay in the engine. | Owner, 2026-11-16 18:31 |
| — | D-004: The client's working name is Forgel Code, installed as a stable copy, following a Pareto 20/80 scope and importing nothing from the engine. | Owner accepted the proposal, 2026-11-16 18:34 |
| — | D-008: Rework Forgel Code into a full interactive agent environment like Claude Code; the console utility with one input-output stream is explicitly rejected. | Owner: 'Сейчас `forgel-code` это просто консольная утилита с вводом. Это не то что планировалось изначально: должна быть полноценная интерактивная агентская среда по типу Claude Code.' |
| — | D-009: The 20/80 requirement means a real slice of Claude Code functionality, not the roughly 1% delivered by earlier iterations. | Owner: 'ИСХОДНОЕ ТРЕБОВАНИЕ БЫЛО ФУНКЦИОНАЛ CLAUDE CODE ПО ПАРЕТО-ПРИНЦИПУ 20/80 - НИ РАЗУ ОНО НЕ БЫЛО УДОВЛЕТВОРЕНО, КАЖДЫЙ РАЗ ДЕЛАЛСЯ ПОЛНОСТЬЮ ДРУГОЙ ПРОДУКТ'. |
| — | D-010: The client provides non-linear input and output, keyboard handling such as arrows, unlimited input length and marked-up replies. | Owner: 'Нужна та же система работы с I/O (т.е. не один линейный поток), обработка клавиатуры - стрелки и т.д., без ограничений на длину ввода, подсветка markdown в ответах'. |
| — | D-011: The dialog shows tool calls and actions, diffs, marked-up replies and context/history, and is not a single-threaded input-output loop. | Owner: 'диалог с агентом - не однопоточный I/O, отображение tool calls и действий, диффы, подсветка markdown в ответах, контекст/история и т.д.' |
| — | D-012: Forgel Code is a thin user-interface client over the Forgel engine; the parameterised command surface stays for scripts, and the interactive chat mode is what gets replaced. | Owner: 'Claude Code работает напрямую с моделью, Forgel Code - как тонкий UI-клиент поверх основного движка харнеса. Базовый CLI-интерфейс с непосредственным выполнением команд через параметры оставляем на месте - клиент работает через него, заменяем именно режим чата.' |
| — | D-017: The engine may be changed in this release where required to deliver the interactive environment. | Owner: 'Да можешь менять движок в этом релизе если это требуется'. |

## Functional Requirements

- **FR-1**: When the agent proposes changes to one or more files, the session shows, before any of them is applied, one diff per affected file; each diff names the file it concerns and shows the content to be added and the content to be removed.
- **FR-2**: Added and removed content are distinguishable in a monochrome terminal, not by colour alone.
- **FR-3**: The session states how many files the proposal affects and, for each file, how many lines it adds and removes, plus the total for the proposal.
- **FR-4**: A diff taller than the visible area is not shortened silently: the session states how many lines are not shown, lets the owner reveal them and return, and keeps the already displayed conversation intact.
- **FR-5**: The session offers an acceptance and a rejection for the whole proposal, both reachable and confirmable from the keyboard inside the session, without leaving it and without any additional action outside it.
- **FR-6**: While a proposal waits for the owner's decision, the proposed change is not applied, the earlier dialog remains readable and scrollable, text typed during that time does not reach the agent and is not silently queued, and a new request is accepted only after the decision is taken.
- **FR-7**: The taken decision is delivered as the answer to that proposal, and the same session then continues with the agent's following activity, keeping the question and the earlier dialog in view.
- **FR-8**: The session states the decision in one unambiguous sentence together with the number of files it covered; acceptance and rejection produce visibly different statements, and only acceptance may lead to the change being applied.
- **FR-9**: Leaving the proposal undecided — cancelling or interrupting the prompt — never applies the change; the session states that nothing was applied and remains open for further work.
- **FR-10**: If the decision cannot be delivered, or the agent answers with an error, the session stays open, states what failed and what to do next, and the proposal is not treated as accepted.
- **FR-11**: A proposal that contains no file changes produces no diff and no decision prompt.
- **FR-12**: The displayed diff is the agent's proposal: file names and added and removed lines match it; the session never substitutes, reorders or invents content, and when part of a proposal cannot be displayed it names the part that is missing instead of showing an incomplete diff as complete.
- **FR-13**: A session that never receives a proposal behaves as before: the answer appears while it is produced, actions and their targets and results appear, replies are rendered as marked-up text, the dialog scrolls, and a restarted session shows the earlier dialog and continues the same conversation.
- **FR-14**: A run without an interactive terminal produces its result without any prompt and without waiting for input.
- **FR-15**: The session's own wording follows the owner's language, while file names and the proposed content are shown unaltered.
- **FR-16**: The session stays usable with a proposal containing many files and very large diffs: the owner reaches the decision without waiting for every line to be painted, the decision stays available, and the screen stays readable in a narrow window and in a monochrome terminal.

## User Stories

- As the owner, I want to see each file the agent intends to change and exactly what it adds and removes, so that I know what will happen to my repository before it happens.
- As the owner, I want to accept or reject that change from the keyboard inside the session, so that reviewing work does not mean leaving the terminal and doing something else.
- As the owner, I want one clear sentence about what was decided, so that I never have to guess whether a change was applied.
- As the owner, I want cancelling the prompt to apply nothing, so that a stray keystroke cannot alter my files.
- As the owner, I want the session to carry on after the decision in the same conversation, so that reviewing a change is part of the work rather than an interruption of it.

## Acceptance Criteria

- **AC-1**: Judged by review of the session's observable output: a proposal touching two files is displayed as two named diffs, with additions and removals marked distinguishably without relying on colour.
- **AC-2**: Judged by review of the session's observable output: the per-file and total counts of added and removed lines shown for a proposal match that proposal.
- **AC-3**: Judged by review of the session's observable output: a diff taller than the visible area reports the hidden line count, can be revealed, and the earlier dialog is still visible afterwards.
- **AC-4**: Judged by review of a real interactive session: an answer that is being produced and then ends in a proposal keeps the earlier answer text and history on screen while the named diffs appear, and nothing is applied before the decision.
- **AC-5**: Judged by review of a real interactive session: the owner accepts using only the keyboard, no action outside the session is needed, one sentence states the decision with the number of files it covered, and the same session then shows the agent's next activity.
- **AC-6**: Judged by review of a real interactive session: the owner rejects using only the keyboard, the statement differs visibly from the acceptance statement, nothing is applied, and the session continues.
- **AC-7**: Judged by review of a real interactive session: with a proposal pending the owner scrolls the earlier dialog, typed text does not reach the agent, and the prompt stays until a decision is taken.
- **AC-8**: Judged by review of the session's observable output: cancelling or interrupting the prompt applies nothing, produces an explicit statement that nothing was applied, and leaves the session open.
- **AC-9**: Judged by review of the session's observable output: a decision that cannot be delivered, or an error answer, leaves the session open with an explanation of what failed and what to do next, and does not mark the proposal accepted.
- **AC-10**: Judged by review of the session's observable output: a proposal with no file changes yields no diff and no prompt.
- **AC-11**: Judged by review of the session's observable output: displayed file names and added and removed lines reproduce the proposal, and a partially displayable proposal names the part that could not be shown rather than presenting it as complete.
- **AC-12**: Judged by review of a real interactive session: a session with no proposal shows the answer while it is produced, the actions and the marked-up reply with no diff and no prompt, and a restarted session shows the earlier dialog and continues the same conversation.
- **AC-13**: Judged by review of the session's observable output: a run without an interactive terminal produces its result without prompting and without waiting for input.
- **AC-14**: Judged by review of a real interactive session: with a proposal of many files and very large diffs the decision is reachable before every line has been painted and the screen stays readable in a narrow, monochrome window.
- **AC-15**: Judged by review of a real interactive session: the session's own labels and sentences appear in the owner's language while file names and the proposed content appear unaltered.

## Work Packages

### 1. Proposed file changes shown as readable per-file diffs
- When the agent proposes changes to one or more files, the session shows, before any of them is applied, one diff per affected file; each diff names the file it concerns and shows the content to be added and the content to be removed.
- Added and removed content are distinguishable in a monochrome terminal, not by colour alone.
- The session states how many files the proposal affects and, for each file, how many lines it adds and removes, plus the total for the proposal.
- A diff taller than the visible area is not shortened silently: the session states how many lines are not shown, lets the owner reveal them and return, and keeps the already displayed conversation intact.
- Judged by review of the session's observable output: a proposal touching two files is displayed as two named diffs, with additions and removals marked distinguishably without relying on colour.
- Judged by review of the session's observable output: the per-file and total counts of added and removed lines shown for a proposal match that proposal.
- Judged by review of the session's observable output: a diff taller than the visible area reports the hidden line count, can be revealed, and the earlier dialog is still visible afterwards.
- Judged by review of a real interactive session: an answer that is being produced and then ends in a proposal keeps the earlier answer text and history on screen while the named diffs appear, and nothing is applied before the decision.

### 2. Acceptance and rejection taken inside the session
- The session offers an acceptance and a rejection for the whole proposal, both reachable and confirmable from the keyboard inside the session, without leaving it and without any additional action outside it.
- While a proposal waits for the owner's decision, the proposed change is not applied, the earlier dialog remains readable and scrollable, text typed during that time does not reach the agent and is not silently queued, and a new request is accepted only after the decision is taken.
- The taken decision is delivered as the answer to that proposal, and the same session then continues with the agent's following activity, keeping the question and the earlier dialog in view.
- The session states the decision in one unambiguous sentence together with the number of files it covered; acceptance and rejection produce visibly different statements, and only acceptance may lead to the change being applied.
- Judged by review of a real interactive session: the owner accepts using only the keyboard, no action outside the session is needed, one sentence states the decision with the number of files it covered, and the same session then shows the agent's next activity.
- Judged by review of a real interactive session: the owner rejects using only the keyboard, the statement differs visibly from the acceptance statement, nothing is applied, and the session continues.
- Judged by review of a real interactive session: with a proposal pending the owner scrolls the earlier dialog, typed text does not reach the agent, and the prompt stays until a decision is taken.

### 3. Undecided prompt and failure outcomes
- Leaving the proposal undecided — cancelling or interrupting the prompt — never applies the change; the session states that nothing was applied and remains open for further work.
- If the decision cannot be delivered, or the agent answers with an error, the session stays open, states what failed and what to do next, and the proposal is not treated as accepted.
- A proposal that contains no file changes produces no diff and no decision prompt.
- Judged by review of the session's observable output: cancelling or interrupting the prompt applies nothing, produces an explicit statement that nothing was applied, and leaves the session open.
- Judged by review of the session's observable output: a decision that cannot be delivered, or an error answer, leaves the session open with an explanation of what failed and what to do next, and does not mark the proposal accepted.
- Judged by review of the session's observable output: a proposal with no file changes yields no diff and no prompt.

### 4. Fidelity of the displayed diff and non-regression of the session
- The displayed diff is the agent's proposal: file names and added and removed lines match it; the session never substitutes, reorders or invents content, and when part of a proposal cannot be displayed it names the part that is missing instead of showing an incomplete diff as complete.
- A session that never receives a proposal behaves as before: the answer appears while it is produced, actions and their targets and results appear, replies are rendered as marked-up text, the dialog scrolls, and a restarted session shows the earlier dialog and continues the same conversation.
- A run without an interactive terminal produces its result without any prompt and without waiting for input.
- Judged by review of the session's observable output: displayed file names and added and removed lines reproduce the proposal, and a partially displayable proposal names the part that could not be shown rather than presenting it as complete.
- Judged by review of a real interactive session: a session with no proposal shows the answer while it is produced, the actions and the marked-up reply with no diff and no prompt, and a restarted session shows the earlier dialog and continues the same conversation.
- Judged by review of the session's observable output: a run without an interactive terminal produces its result without prompting and without waiting for input.

### 5. Owner's language and usability with very large proposals
- The session's own wording follows the owner's language, while file names and the proposed content are shown unaltered.
- The session stays usable with a proposal containing many files and very large diffs: the owner reaches the decision without waiting for every line to be painted, the decision stays available, and the screen stays readable in a narrow window and in a monochrome terminal.
- Judged by review of a real interactive session: with a proposal of many files and very large diffs the decision is reachable before every line has been painted and the screen stays readable in a narrow, monochrome window.
- Judged by review of a real interactive session: the session's own labels and sentences appear in the owner's language while file names and the proposed content appear unaltered.

## Scope Boundaries

- Presenting a proposed file change as per-file diffs inside the interactive session, before anything is applied
- Marking additions and removals so they are distinguishable without colour
- Showing per-file and total change counts, and handling diffs taller than the visible area without silently hiding content
- An acceptance and a rejection for the whole proposal, reachable and confirmable from the keyboard inside the session
- Delivering the decision as the answer to that proposal and continuing the same conversation afterwards
- An unambiguous statement of the decision taken, with acceptance and rejection visibly different
- A defined outcome when the owner interrupts or cancels the prompt, and when the decision cannot be delivered
- Correspondence between what is displayed and what the agent proposed
- Language of the session's own wording, and usability with very large proposals and narrow monochrome screens
- Keeping live answer output, visible actions, marked-up replies, persisted history and non-interactive scripted use unchanged
- A pixel-identical reproduction of another product's screen; the requirement is behavioural comparability at the agreed 20/80 slice
- Accepting or rejecting individual files inside one proposal; in this task the decision covers the whole proposal
- Editing the proposed content, staging selections or resolving conflicts inside the diff view
- Moving model access, sandbox execution, checks, review or release control into the client
- Removing or changing the non-interactive parameterised command surface used by scripts
- Full feature parity beyond the agreed 20/80 slice, including slash commands, permission modes, subagents, external tool integration, mouse support or session resume
- Themes, plugin panes, remote or multi-user sessions
- Rebuilding the engine without need; only the client behaviour described here is in this task

## Risks

- If the engine cannot deliver a proposal with its per-file content and cannot take the owner's answer, this client task cannot meet its criteria; that gap is on the engine side of the pair and cannot be filled by the client generating the diff itself.
- Live terminal behaviour cannot be fully exercised automatically; the live criteria rest on reviewing a small, concrete demonstration of a real session, and earlier review failures came from unbounded inspection, so the evidence must stay small.
- Keyboard, paste and resize behaviour differs across terminals, so the confirmation prompt may misbehave in some of them.
- A second confirmation layer next to an engine-side confirmation could produce a double question or a dropped decision; the interaction must stay unambiguous.
- Very large proposals with many files can slow painting enough to make the session feel unresponsive, which would fail the 20/80 benchmark even if every criterion is technically present.
- The release loop that kept blocking this work may repeat if tasks are again larger than one verifiable change; each task must stay small and independently checkable.
- Installation and engine-version compatibility could remain broken, preventing the owner from running the delivered session as a stable installed copy.
- Adding the confirmation layer risks regressing existing live answer output, action display, marked-up replies or history.

## Open Questions

- None.

## Assumptions

- The proposed change and the owner's answer travel through the engine's existing session exchange; the client neither generates the diff nor decides the change.
- Per-file partial acceptance is deliberately left out of this task and is a candidate for a later increment.
- Additions and removals carry distinct leading markers in addition to any colour, so a monochrome terminal stays readable.
- Per-file counts show added and removed lines, and the proposal total sums the files.
- A diff taller than the visible area is collapsed to a stated number of hidden lines and can be expanded and collapsed again from the keyboard.
- Accepting or rejecting each take a single keystroke, offered with a visible hint, with no extra confirmation step.
- Accepting is the only path that lets the change be applied; cancelling the prompt counts as no decision and leaves the change unapplied.
- Text typed while a proposal awaits a decision is neither sent to the agent nor silently queued as a later request; the input the owner had before the prompt is preserved.
- Files are shown in the order the agent presented them; the client does not reorder or regroup them.
- The owner's language governs the session's own labels and sentences; file names and proposed content are shown exactly as received.
- Very large proposals are painted progressively, and the decision is reachable before the whole proposal has been painted.
- Where the engine already carries a confirmation of its own, the session surfaces the owner's decision as that answer rather than introducing a second, competing confirmation.

## Related Documents

- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md
- AGENTS.md
- FORGEL.md
- docs/program/requests/20261130185610451844_forgel-code-interactive-agent-environment-with-claude-code-l.md

## Revision History

- 1.0.0 — initial specification for the task that shows proposed file changes as diffs and confirms them inside the interactive session.
- 1.1.0 — regrouped requirements and acceptance into five cohesive work packages, removed implementation detail from all product statements, and removed command-based checks from the acceptance criteria.
- 1.2.0 — gave every work package an explicit title.
- 1.3.0 — re-emitted every work package with its title field so that each package is named.
