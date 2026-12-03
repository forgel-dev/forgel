# Task Spec: Keep diffs and the in-session decision readable in the terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep diffs and the in-session decision readable in the terminal |
| Project | — |
| Task | `20261203111750_keep-diffs-and-the-in-session-decision-r` |
| Plan | `20261203105546_the-owner-reports-that-the-released-forg` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-03T11:17:50+00:00 |
| Source | Plan `20261203105546_the-owner-reports-that-the-released-forg` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The released Forgel Code client is unusable in a normal terminal, and the owner has singled out the display path as the defect: nearly any terminal action reprints the status message, a mouse selection immediately disappears so nothing can be copied, and typing lags. The heaviest user of the display is the path where the agent proposes file changes and waits for the owner's accept-or-reject answer: a diff has to be read before the owner decides, and a diff longer than the window is exactly the content that tempts the session to disturb earlier content in place. The proposed change and the decision must therefore stay readable and reachable in the session without the session disturbing what it already wrote.

**Outcome:** In the Forgel Code session the owner sees, before anything is applied, one named diff per file with added and removed lines distinguishable without colour and with per-file and total counts; a diff longer than the shown portion states how many lines it does not show, and a file whose change cannot be read is named instead of shown as complete. The owner can ask for the whole diff inside the session and then read every added and removed line of every file, including the withheld ones, while everything already written above stays exactly as it was: no earlier line is rewritten, duplicated, reordered or printed again and no status or informational line reappears for an unchanged state. The whole diff becomes ordinary session content that the terminal itself scrolls, selects and copies. The session visibly waits for exactly one accept-or-reject answer, takes it from the keyboard without leaving the session, applies nothing before it, states what the answer did, and continues the same conversation afterwards.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code. The owner must be able to open it, read what the agent proposes, examine the complete change, accept or reject it, and keep working — in a real terminal that behaves like any other well-behaved terminal application. Reading a diff and answering a proposal must never make the client disturb what it already wrote.

## User Experience

The owner writes a sentence; the agent works and proposes changes to files. The session shows the proposal as named diffs with counts and with added and removed lines that stay distinguishable on a black-and-white terminal. A diff that runs past the shown portion says how many lines are withheld. The owner asks for the whole diff and every line of every file appears below, in the ordinary flow of the session; the earlier answer, the earlier tool activity and the status message above are untouched, so nothing flickers, nothing is reprinted and a selection made on the earlier content stays. Scrolling up with the wheel or keys walks over the diff, and dragging over it and copying places exactly the selected text on the clipboard. The session states that it waits for a decision; the owner presses accept or reject; nothing was applied before that press, the session says what the answer did, and the next sentence can be written immediately in the same conversation.

## Roadmap

—

## Goals

- Proposed changes are readable and complete before the owner decides: named diffs per file, marked added and removed lines, counts, and an explicit statement of what is withheld.
- The whole diff is reachable inside the session and readable in full, including everything the shortened view withheld.
- Asking for and showing the whole diff disturbs nothing above it, so earlier content stays stable for the terminal's scrolling, selection and copying.
- The accept or reject decision is visible, single, taken inside the session and stated afterwards, with nothing applied before it.
- Diffs remain readable on narrow windows and on terminals without colour.

## Non-Goals

- No new product capability beyond making proposed changes and the decision readable and reachable; the delivered client feature set (say, status, tasks, accept and rework, plan, run and pause, session history) stays as it is.
- No change to the engine's proposal or answer behaviour, its answer quality or its own display of anything.
- No custom selection or clipboard mechanism inside the client: selection and copying remain the terminal's own.
- No redesign of the dialog, the input editing or the status area; this work touches the diff-and-decision path only as far as the reported behaviour requires.
- No replacement of the client or of its rendering with a rewrite from scratch.
- No check that reads a documentation file, and no documentation-text check as evidence for this task.
- No simulated or recorded terminal used as evidence of the behaviour; a path that bypasses the client's own screen handling is not part of what counts as done here.
- The release-level real-terminal verification of all scenarios is its own step and is not delivered by this task.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-011: The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies, and context/history, and must not be a single-threaded input-output loop. | Owner: 'диалог с агентом - не однопоточный I/O, отображение tool calls и действий, диффы, подсветка markdown в ответах, контекст/история и т.д.' |
| — | D-018: The reported terminal defects — a status message reprinted on almost any terminal action such as scrolling or selection, a selection that disappears so text cannot be copied, input lag of roughly half a second — must be fixed, not worked around. | Owner message, 2026-12-02: «на данный момент пользоваться невозможно… почти любое действие в терминале (прокрутка, выделение текста) приводит к повторному выводу статусного сообщения… текст не копируется — выделение сразу слетает… ввод работает с большой задержкой» |
| — | D-019: Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, including the different answer formats such as diffs and markdown. | Owner message, 2026-12-02: «нужен полноценный e2e в реальном терминале (докер или что-то такое) покрывающий основные сценарии использования (ввод текста, ввод команд, скролл, выделение, разные форматы ответа — диффы, маркдаун и т.д.)» |
| — | D-020: Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02, recorded as explicit non-acceptance of stand-in verification. |
| — | D-023: Checks that read documentation text are forbidden by the project's process rules; documentation correctness is judged by reading it. | Owner: «надо дописать пункт про удаление теста на README т.к. он нарушает текущий процесс…» |
| — | D-002: The client is a thin UI over the engine's parameterized command surface and does not call the model, read project content or run checks itself. | Owner accepted the proposal, 2026-11-16. |

## Functional Requirements

- **FR-1**: R1: When the agent proposes changes, the session shows, before anything is applied, one diff per proposed file, each identified by the file it changes, in the order the agent presented the files.
- **FR-2**: R2: Inside a diff, an added line and a removed line stay distinguishable from the text itself where the terminal shows no colour, and each line's content and its file name are shown exactly as the agent reported them.
- **FR-3**: R3: Each file's diff states how many lines it adds and how many it removes, and the proposal as a whole states how many files it touches and its total added and removed line counts.
- **FR-4**: R4: A diff with more lines than the session shows at once states, where the withheld lines would appear and for that file, how many lines are not shown; a shortened diff is never presented as the complete change.
- **FR-5**: R5: A file whose changed lines the session cannot read is named together with the reason, and is never shown as a complete change or as an empty one; a proposal that names no file shows no diff and asks nothing.
- **FR-6**: R6: The owner can ask, from the session, for the whole diff of the proposal being shown, and then every added and removed line of every file of that proposal is readable in the session, including the lines the shortened view withheld.
- **FR-7**: R7: Asking for the whole diff leaves everything already written above it unchanged: no earlier line is rewritten, reordered, duplicated or removed, no status or informational line is printed again for a state that did not change, and a selection already made on that content stays visible.
- **FR-8**: R8: The whole diff becomes part of the session's ordinary content that the terminal itself scrolls, selects and copies: every line of it is reachable by scrolling, and a selection drawn over it copies the text that was selected.
- **FR-9**: R9: The session keeps showing the whole diff until the owner collapses it or answers the proposal; collapsing shows the shortened view with the count of lines not shown again, and the whole diff can be asked for once more thereafter.
- **FR-10**: R10: On a window too narrow for a diff line, the line is wrapped and each wrapped row keeps the mark of the line it belongs to, so no content is lost and an added line stays distinguishable from a removed one; a narrow window never truncates a diff.
- **FR-11**: R11: While a proposal waits for the owner, the session states that it waits for a decision and which answers it takes, and takes the answer from the keyboard without the owner leaving the session.
- **FR-12**: R12: Nothing of a proposal is applied before the answer: accepting continues the same request with the changes applied, rejecting leaves the files unchanged, and the session states which of the two happened.
- **FR-13**: R13: Each proposal receives exactly one answer and that answer belongs to that proposal only; the session delivers no answer for a proposal whose request is no longer running, and it accepts a decision taken while the whole diff is shown exactly as one taken from the shortened view.
- **FR-14**: R14: After the decision the session continues the same conversation with the decision visible as part of it, and the next message can be written immediately with the earlier content untouched.

## User Stories

- As the owner, I want to read the complete proposed change before anything is applied, so that I can decide on facts rather than on a summary.
- As the owner, I want to ask for the whole diff and keep everything above it untouched, so that I can scroll and copy from a stable screen instead of one that reprints itself.
- As the owner, I want to accept or reject the proposal inside the session and see what my answer did, so that I can keep working in the same conversation.

## Acceptance Criteria

- **AC-1**: A1: In the session, a proposal touching several files is shown as one named diff per file in the order the agent presented them, with added and removed lines distinguishable from the text alone and with per-file and total counts that match the proposed change.
- **AC-2**: A2: A diff longer than the shown portion states the number of lines it does not show for that file, a file whose change cannot be read is named with its reason instead of appearing as a complete change, and a proposal naming no file leaves the session with no diff and no question.
- **AC-3**: A3: In a session where a proposal of several files reaches past a single window, only the shortened portion of each diff appears with the count of withheld lines, and nothing of the proposal is applied at that point.
- **AC-4**: A4: After the owner asks for the whole diff, every added and removed line of every file is readable in the session, the withheld-line statement is gone from that view, and collapsing brings the shortened view and its count back.
- **AC-5**: A5: Asking for the whole diff, and the whole diff appearing, adds no repeated status or informational line for an unchanged state, duplicates or reorders no earlier line, and leaves every line written before the request unchanged.
- **AC-6**: A6: On a window narrower than a diff line, every wrapped row carries the mark of the line it belongs to, no content is dropped, and added and removed lines remain distinguishable, including on a terminal that shows no colour.
- **AC-7**: A7: A decision taken from the keyboard while a proposal waits results in exactly one answer for that proposal: accepting continues the same request with the change applied and rejecting leaves the files unchanged, and in both cases the session states what happened.
- **AC-8**: A8: After the decision, the decision is visible in the conversation, the next message can be written at once, and no answer is delivered for a proposal whose request has already ended.
- **AC-9**: A9: Review of the change confirms the diff and decision behave as the engine reports a proposed change and a single answer to it, that the client still owns no selection or clipboard behaviour of its own, and that no documentation-text check was added as evidence.

## Work Packages

### 1. A proposal reads as marked, countable diffs
- R1: When the agent proposes changes, the session shows, before anything is applied, one diff per proposed file, each identified by the file it changes, in the order the agent presented the files.
- R2: Inside a diff, an added line and a removed line stay distinguishable from the text itself where the terminal shows no colour, and each line's content and its file name are shown exactly as the agent reported them.
- R3: Each file's diff states how many lines it adds and how many it removes, and the proposal as a whole states how many files it touches and its total added and removed line counts.
- R4: A diff with more lines than the session shows at once states, where the withheld lines would appear and for that file, how many lines are not shown; a shortened diff is never presented as the complete change.
- R5: A file whose changed lines the session cannot read is named together with the reason, and is never shown as a complete change or as an empty one; a proposal that names no file shows no diff and asks nothing.
- R10: On a window too narrow for a diff line, the line is wrapped and each wrapped row keeps the mark of the line it belongs to, so no content is lost and an added line stays distinguishable from a removed one; a narrow window never truncates a diff.
- A1: In the session, a proposal touching several files is shown as one named diff per file in the order the agent presented them, with added and removed lines distinguishable from the text alone and with per-file and total counts that match the proposed change.
- A2: A diff longer than the shown portion states the number of lines it does not show for that file, a file whose change cannot be read is named with its reason instead of appearing as a complete change, and a proposal naming no file leaves the session with no diff and no question.
- A6: On a window narrower than a diff line, every wrapped row carries the mark of the line it belongs to, no content is dropped, and added and removed lines remain distinguishable, including on a terminal that shows no colour.

### 2. The whole diff, without disturbing what is above it
- R6: The owner can ask, from the session, for the whole diff of the proposal being shown, and then every added and removed line of every file of that proposal is readable in the session, including the lines the shortened view withheld.
- R7: Asking for the whole diff leaves everything already written above it unchanged: no earlier line is rewritten, reordered, duplicated or removed, no status or informational line is printed again for a state that did not change, and a selection already made on that content stays visible.
- R8: The whole diff becomes part of the session's ordinary content that the terminal itself scrolls, selects and copies: every line of it is reachable by scrolling, and a selection drawn over it copies the text that was selected.
- R9: The session keeps showing the whole diff until the owner collapses it or answers the proposal; collapsing shows the shortened view with the count of lines not shown again, and the whole diff can be asked for once more thereafter.
- A3: In a session where a proposal of several files reaches past a single window, only the shortened portion of each diff appears with the count of withheld lines, and nothing of the proposal is applied at that point.
- A4: After the owner asks for the whole diff, every added and removed line of every file is readable in the session, the withheld-line statement is gone from that view, and collapsing brings the shortened view and its count back.
- A5: Asking for the whole diff, and the whole diff appearing, adds no repeated status or informational line for an unchanged state, duplicates or reorders no earlier line, and leaves every line written before the request unchanged.

### 3. The decision stays inside the same conversation
- R11: While a proposal waits for the owner, the session states that it waits for a decision and which answers it takes, and takes the answer from the keyboard without the owner leaving the session.
- R12: Nothing of a proposal is applied before the answer: accepting continues the same request with the changes applied, rejecting leaves the files unchanged, and the session states which of the two happened.
- R13: Each proposal receives exactly one answer and that answer belongs to that proposal only; the session delivers no answer for a proposal whose request is no longer running, and it accepts a decision taken while the whole diff is shown exactly as one taken from the shortened view.
- R14: After the decision the session continues the same conversation with the decision visible as part of it, and the next message can be written immediately with the earlier content untouched.
- A7: A decision taken from the keyboard while a proposal waits results in exactly one answer for that proposal: accepting continues the same request with the change applied and rejecting leaves the files unchanged, and in both cases the session states what happened.
- A8: After the decision, the decision is visible in the conversation, the next message can be written at once, and no answer is delivered for a proposal whose request has already ended.
- A9: Review of the change confirms the diff and decision behave as the engine reports a proposed change and a single answer to it, that the client still owns no selection or clipboard behaviour of its own, and that no documentation-text check was added as evidence.

## Scope Boundaries

- How a proposal of file changes is presented in the session before a decision: one named diff per file, marked added and removed lines, per-file and total counts.
- How a diff longer than the shown portion is presented, and how the owner obtains the whole diff inside the session.
- The requirement that asking for the whole diff, and showing it, leaves everything already written above unchanged and un-reprinted.
- That the whole diff belongs to the session's ordinary content so the terminal's own scrolling, selection and copying apply to it.
- Readability of diffs on narrow windows and on terminals without colour.
- How a file whose change cannot be read is reported.
- The in-session accept or reject decision, its single delivery for that proposal, and the visible statement of what it did and that nothing was applied before it.
- Continuation of the same conversation after the decision.
- No new product capability beyond making proposed changes and the decision readable and reachable; the delivered client feature set (say, status, tasks, accept and rework, plan, run and pause, session history) stays as it is.
- No change to the engine's proposal or answer behaviour, its answer quality or its own display of anything.
- No custom selection or clipboard mechanism inside the client: selection and copying remain the terminal's own.
- No redesign of the dialog, the input editing or the status area; this work touches the diff-and-decision path only as far as the reported behaviour requires.
- No replacement of the client or of its rendering with a rewrite from scratch.
- No check that reads a documentation file, and no documentation-text check as evidence for this task.
- No simulated or recorded terminal used as evidence of the behaviour; a path that bypasses the client's own screen handling is not part of what counts as done here.
- The release-level real-terminal verification of all scenarios is its own step and is not delivered by this task.

## Risks

- If showing the whole diff is done by disturbing content already above the input, instead of adding new lines below it, the owner's reported defects return and this task's acceptance is not met.
- The whole diff of a very large proposal can be long; showing it must not make the session unresponsive or leave the input unreachable.
- Terminals differ in how they treat wrapped lines and in how selection behaves across them, so a wrapping rule that satisfies one terminal may make selection awkward in another.
- A file's change may be reported in a form the session cannot turn into readable lines; naming it is acceptable, silently showing it as complete is not.
- Because the release-level real-terminal verification is separate, this task can be accepted on its own behavioural outcomes while the scrolling, selection and copying experience is proven only later; that gap is exactly where a silent regression could hide.
- The engine may report the same file twice or a very deep diff; the display must stay truthful to what was reported rather than merge or reorder it.
- A narrow window combined with a wide diff makes the whole diff long; wrapping with repeated marks must not be allowed to lose the added or removed distinction.

## Open Questions

- None.

## Assumptions

- The shortened view keeps indicating, per file, how many lines it withholds; the exact wording of that statement is the session's own and may change freely.
- Asking for the whole diff applies to the proposal currently shown; collapsing returns to the shortened view, and the decision can be taken in either view.
- The whole diff is written once as new content below what the session already wrote, rather than shown by disturbing earlier content, because only content written once and left alone gives the terminal stable scrollback, selection and copying.
- The allowed answers are accept and reject, matching the recorded decision vocabulary; no other answer is offered or delivered.
- Rejecting leaves the files unchanged and is stated as such; accepting continues the same request rather than starting a new one.
- A proposal is answered while the request that carried it is still running, so a request that has already ended is never answered afterwards.
- Perceptible delay and flicker are judged by a person typing and scrolling normally in a real terminal, not by a measured threshold in an automated check.

## Related Documents

- docs/engine-contract.md
- README.md

## Revision History

- 1.0.0 — initial specification for the diff-and-decision readability step of the terminal-usability release.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages within the acceptance limit; removed implementation-level wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions; removed every test command and automated-check reference.
- 1.2.0 — gave every work package a title and kept package indices as integers; kept requirements and acceptance free of implementation detail.
