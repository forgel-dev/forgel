# Agent Run: Show and answer agent questions, and show every daemon message when no project is set

- Task: `20261210193348_show-and-answer-agent-questions-and-show`
- Status: `done`
- Repository: `code`
- Steps: 95
- Finished: 2026-12-10T19:46:28+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Each reported question carries an identity of its own, so an answer can be attached to exactly the question that asked it without the client guessing.
- The client shows any question the engine reports; whether an agent may pose one is decided by the engine, so nothing is shown when an ungranted agent asks nothing.
- In single-answer mode a marked option and a typed answer replace one another; in multi-answer mode a typed answer coexists with marked entries and both are delivered together.
- A question offers a small number of options, each with a description available to show.
- An answered question disappears immediately while the remaining questions keep their order and the agent resumes from the decision.
- When no project is set the engine's own current project is not consulted at all; the client keeps its explicit 'no project' state and shows everything unfiltered.
- A session at rest is covered by an existing real-terminal condition; a question becoming pending while a request is already running has no separate real-terminal condition of its own, so that timing is judged by the repository's own checks and by review.
- The existing condition that a project is not inherited demonstrates that the engine's current project is not adopted.
- The repository's real-terminal verification is the installed client started by name on a pseudo-terminal with TERM=xterm-256color (the harness every earlier client behaviour is proven with); the task declares no separate end-to-end command.
- The delivered question list shows the question being answered in full and the questions still waiting by their prompt; each waiting question shows its own options and free-text form when it becomes current.
- The engine's current project is answered by the stand-in but never consulted by the client, so the no-project proof fails if a later change adopts it.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 95
- Estimated input tokens (all calls): 7863932
- Provider input/output tokens: 10376390 / 57583
- Provider cache hit/miss tokens: 10262016 / 114374
- Estimated prompt at the end: 118178 tokens
- State: not needed

## Specification (`docs/program/specs/20261210193348_show-and-answer-agent-questions-and-show.md`)

# Task Spec: Show and answer agent questions, and show every daemon message when no project is set

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show and answer agent questions, and show every daemon message when no project is set |
| Project | — |
| Task | `20261210193348_show-and-answer-agent-questions-and-show` |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-10T19:33:48+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the Forgel Code terminal client an agent question that is waiting for the owner does not reliably reach the owner's screen, and its answer does not reliably reach the question that asked it, so decisions either never become visible or land on the wrong question; at the same time the client's no-project mode does not show every daemon message unfiltered while still refusing to adopt the engine's current project.

**Outcome:** The owner sees every pending agent question in the running client with its prompt, its ready-made options with descriptions and an always-available free-text answer — whether the session is at rest, a request is being sent at that moment, or a request is already running — several pending questions appear as one ordered list, a question that accepts several answers appears with simultaneously markable entries plus a free-text form, and the owner's pick, picks or typed words are delivered to exactly the question that asked them, after which that question stops being shown and the asking agent receives the decision. With no project set the client shows every daemon message unfiltered and never adopts the engine's current project; with a project set only that project's messages appear. Both behaviours are demonstrated in the client's own interactive session in a real terminal, and that verification fails when either regresses, while no previously delivered client behaviour changes.

## Product Intent

Make Forgel Code a genuinely usable interactive terminal client of the maturity expected of a full terminal agent client: a first-class structured question surface through which the owner's decisions reach the asking agent, and two honest project modes — exactly one explicit project, or everything unfiltered — so that what the owner sees and what the owner decides are never in doubt.

## User Experience

While the client is open, an agent's question appears as a prompt with a short list of ready-made options, each with its own description, plus a line where the owner can type an answer instead. If several questions are waiting they appear together as one ordered list and each is answered in turn; a question that allows several answers shows entries that can be marked together, with the same free-text line. The owner picks or types, the answered question leaves the screen while the remaining ones keep waiting, and the agent continues with that decision. Started in a folder attached to a project, the owner sees only that project's messages and everything said belongs to that project; started with no project set, every project's messages appear unfiltered and the client plainly says no project is set instead of quietly borrowing the engine's project.

## Roadmap

—

## Goals

- A pending agent question always reaches the owner's screen with its prompt, options, descriptions and free-text answer, in every waiting condition.
- The owner's pick, picks or typed words always reach exactly the question that asked them, and the asking agent continues with that decision.
- Several pending questions appear as one ordered list, and a question that accepts several answers is shown and answered as a multiple-choice surface.
- With no project set the client shows every daemon message unfiltered and does not adopt the engine's current project; with a project set only that project's messages appear.
- Every earlier delivered client behaviour stays unchanged.
- The client's real-terminal verification proves both behaviours and fails when either regresses.

## Non-Goals

- Redesigning the client's look, colours, startup identity or working-state section
- Removing bottom-of-screen artefacts after a window resize (delivered separately)
- Pasting text with line breaks without sending it (delivered separately)
- Command entry through a suggestion list (delivered separately)
- Implementing engine commands inside the client instead of forwarding them
- Changing how releases are audited or published
- Reworking escalated unrelated changes pending outside this request
- Deciding which agent roles may pose questions; the client shows whatever question the engine reports

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A universal agent question mechanism: options plus a free-text answer, several questions as a list, access granted only to agents that need it. | D-044, owner message 'Замечания по Forgel Code', item 3 |
| — | Forgel Code renders questions as options with choose-or-type-your-own, like the reference terminal agent client. | D-045, owner message 'Замечания по Forgel Code', item 3 |
| — | A separate variant that accepts several answers with entries markable together and a free-text form is required. | D-046, owner message 'Замечания по Forgel Code', item 3 |
| — | Exactly two project modes: an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered. | D-047, owner message 'Замечания по Forgel Code', item 4 |
| — | Inheriting the project from the engine's current project is removed. | D-048, owner message 'Замечания по Forgel Code', item 4 |
| — | Project inheritance from the engine is dropped and replaces the earlier inheritance rule: when the project is set neither by the folder nor by a command, Forgel Code shows every daemon message unfiltered; items 1, 2, 3 and 5 of the same request are unchanged and go into work after this decision. | D-052, owner: «Вариант 1. Убираем старое решение D-038 и заменяем его новым…» |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, from D-019, D-020, D-041 and the owner's message |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios. | D-019 and D-020, owner message of 2026-12-02 |
| — | The client is a thin UI over the engine and does not call the model, read project files or run checks itself. | D-002 |
| — | Documentation is text judged by reading it; automated checks that read documentation files are forbidden. | D-023 |

## Functional Requirements

- **FR-1**: Whenever an agent question is awaiting the owner's decision, the client shows it with its prompt, its ready-made options together with each option's description, and an always-available free-text answer.
- **FR-2**: A pending question is shown in every waiting condition — while the session is at rest, at the moment a request is sent, and while a request is already running — so a question reported during a running request appears before that request finishes.
- **FR-3**: When several questions await a decision at the same time they are shown together as one ordered list, each with its own prompt, its own options and its own free-text answer, and the order stays stable while the owner works through it.
- **FR-4**: A question that accepts exactly one answer marks at most one option at a time, a marked option and a typed answer replace one another, and the free-text answer stays available even when ready-made options are offered.
- **FR-5**: A question that accepts several answers shows its entries as independently markable, allows more than one entry marked at once with each entry's marked state visible, and offers a free-text form usable with or without marked entries.
- **FR-6**: The owner's chosen option, chosen options or typed words are delivered to exactly the question that asked them and to no other pending question, including when several questions await an answer at the same time.
- **FR-7**: After a question is answered it stops being shown, the remaining pending questions keep their order, and the asking agent receives the decision and continues.
- **FR-8**: A question left unanswered stays visible and keeps waiting, and no answer is ever delivered on the owner's behalf without an explicit pick or an explicit typed answer.
- **FR-9**: A question appears only when an agent that is granted the mechanism poses one; an agent without it produces no question and the client shows none.
- **FR-10**: With no project set — neither from the working folder nor by an explicit selection — the client shows every message the daemon reports, including work belonging to any project, filters nothing out, and never adopts the engine's current project as its own.
- **FR-11**: With a project set, only messages belonging to that project appear and a message of any other project never appears, whether the project was set from the working folder or by an explicit selection.
- **FR-12**: Both the question surface and the unfiltered no-project mode are reached only through the client's own interactive session; no auxiliary view, shortcut or separate path produces them.
- **FR-13**: Every behaviour delivered earlier in the client — the startup identity with both versions, the visually distinct screen regions, the compact working-state section, clean redrawing after a window resize, pasted multi-line text that only fills the input, immediate typing response, scrolling and text selection — stays unchanged.
- **FR-14**: The client's real-terminal verification exercises the question surface and both project modes against the real client in a real interactive terminal session and fails when question display, answer routing or the unfiltered no-project mode regresses.

## User Stories

- As the owner, I want a waiting agent question to appear with its options, their descriptions and a place to type my own answer, so that I can decide without guessing what is being asked.
- As the owner, I want several waiting questions listed in one ordered place, so that I can work through the decisions in a predictable order.
- As the owner, I want several entries markable at once when more than one answer is valid, so that I can pick a combination instead of describing it in prose.
- As the owner, I want my pick or my typed words to reach the question that asked them, so that the agent acts on my actual decision and no other.
- As the owner, I want the answered question to leave the screen, so that only what still needs me stays visible.
- As the owner, I want every project's messages when I set no project, so that I can watch the whole daemon without picking a project first.
- As the owner, I want the engine's own project not to be adopted silently, so that what I see is exactly what I chose.

## Acceptance Criteria

- **AC-1**: In the client's real terminal, a question posed while the session is at rest appears with its prompt, its options, each option's description and a usable free-text answer. Check: the client's real-terminal end-to-end verification of the question surface.
- **AC-2**: With two questions pending at once, the real terminal shows both as one ordered list, each with its own prompt, its own options and its own free-text answer. Check: the client's real-terminal end-to-end verification of the question list.
- **AC-3**: A question that becomes pending while a request is already running appears before that request finishes, and a question reported at the moment a request is sent is not lost. Check: the repository test gate and review of how a pending question is shown.
- **AC-4**: A question that accepts several answers is shown with independently markable entries whose marked state is visible and with a usable free-text form. Check: the client's real-terminal end-to-end verification of the multi-answer question.
- **AC-5**: Picking a ready-made option delivers exactly that option to the question that asked it, the agent continues, and other pending questions are untouched. Check: the client's real-terminal end-to-end verification of picking an option.
- **AC-6**: With two questions pending, a typed free-text answer reaches exactly the question it was typed for and the other question still waits. Check: the client's real-terminal end-to-end verification of a typed answer.
- **AC-7**: A question that accepts several answers delivers exactly the marked entries plus any typed words, with no extra and no missing entry. Check: the client's real-terminal end-to-end verification of the multi-answer question.
- **AC-8**: Once answered, that question is gone from the screen while the remaining ones keep their order; a question left unanswered is still shown and still waiting, and nothing is ever delivered without an explicit pick or typed answer. Check: the repository test gate and review of how pending questions are shown.
- **AC-9**: With no project set, messages reported for two different projects both appear and the client still states that no project is set rather than naming the engine's current project. Check: the client's real-terminal end-to-end verification of the no-project state.
- **AC-10**: With a project set explicitly, only that project's messages appear and another project's message never appears. Check: the client's real-terminal end-to-end verification of an explicitly set project.
- **AC-11**: With a project set from the working folder, only that project's messages appear and another project's message never appears. Check: the client's real-terminal end-to-end verification of a project taken from the working folder.
- **AC-12**: The question surface and the unfiltered no-project mode are observed in the running client's own interactive session; a fake screen, a recorded transcript or simulated input is not used as evidence. Check: review.
- **AC-13**: The repository test gate passes with nothing removed, skipped or weakened, and the startup identity with both versions, the screen regions, the working-state section, the resize redraw, pasted text, typing response, scrolling and text selection behave as before. Check: the repository test gate and review.
- **AC-14**: The real-terminal verification fails when a pending question is not shown, when an answer reaches the wrong question, or when another project's message appears while a project is set. Check: the client's real-terminal end-to-end verification.
- **AC-15**: The real-terminal verification fails when, with no project set, a daemon message from any project is suppressed. Check: the client's real-terminal end-to-end verification of the no-project state.

## Work Packages

### 1. Questions reach the owner's screen
- Whenever an agent question is awaiting the owner's decision, the client shows it with its prompt, its ready-made options together with each option's description, and an always-available free-text answer.
- A pending question is shown in every waiting condition — while the session is at rest, at the moment a request is sent, and while a request is already running — so a question reported during a running request appears before that request finishes.
- When several questions await a decision at the same time they are shown together as one ordered list, each with its own prompt, its own options and its own free-text answer, and the order stays stable while the owner works through it.
- A question that accepts exactly one answer marks at most one option at a time, a marked option and a typed answer replace one another, and the free-text answer stays available even when ready-made options are offered.
- A question that accepts several answers shows its entries as independently markable, allows more than one entry marked at once with each entry's marked state visible, and offers a free-text form usable with or without marked entries.
- In the client's real terminal, a question posed while the session is at rest appears with its prompt, its options, each option's description and a usable free-text answer. Check: the client's real-terminal end-to-end verification of the question surface.
- With two questions pending at once, the real terminal shows both as one ordered list, each with its own prompt, its own options and its own free-text answer. Check: the client's real-terminal end-to-end verification of the question list.
- A question that becomes pending while a request is already running appears before that request finishes, and a question reported at the moment a request is sent is not lost. Check: the repository test gate and review of how a pending question is shown.
- A question that accepts several answers is shown with independently markable entries whose marked state is visible and with a usable free-text form. Check: the client's real-terminal end-to-end verification of the multi-answer question.

### 2. Answers reach the question that asked
- The owner's chosen option, chosen options or typed words are delivered to exactly the question that asked them and to no other pending question, including when several questions await an answer at the same time.
- After a question is answered it stops being shown, the remaining pending questions keep their order, and the asking agent receives the decision and continues.
- A question left unanswered stays visible and keeps waiting, and no answer is ever delivered on the owner's behalf without an explicit pick or an explicit typed answer.
- A question appears only when an agent that is granted the mechanism poses one; an agent without it produces no question and the client shows none.
- Picking a ready-made option delivers exactly that option to the question that asked it, the agent continues, and other pending questions are untouched. Check: the client's real-terminal end-to-end verification of picking an option.
- With two questions pending, a typed free-text answer reaches exactly the question it was typed for and the other question still waits. Check: the client's real-terminal end-to-end verification of a typed answer.
- A question that accepts several answers delivers exactly the marked entries plus any typed words, with no extra and no missing entry. Check: the client's real-terminal end-to-end verification of the multi-answer question.
- Once answered, that question is gone from the screen while the remaining ones keep their order; a question left unanswered is still shown and still waiting, and nothing is ever delivered without an explicit pick or typed answer. Check: the repository test gate and review of how pending questions are shown.

### 3. Exactly one project's messages, or all of them
- With no project set — neither from the working folder nor by an explicit selection — the client shows every message the daemon reports, including work belonging to any project, filters nothing out, and never adopts the engine's current project as its own.
- With a project set, only messages belonging to that project appear and a message of any other project never appears, whether the project was set from the working folder or by an explicit selection.
- With no project set, messages reported for two different projects both appear and the client still states that no project is set rather than naming the engine's current project. Check: the client's real-terminal end-to-end verification of the no-project state.
- With a project set explicitly, only that project's messages appear and another project's message never appears. Check: the client's real-terminal end-to-end verification of an explicitly set project.
- With a project set from the working folder, only that project's messages appear and another project's message never appears. Check: the client's real-terminal end-to-end verification of a project taken from the working folder.

### 4. Proof in the real terminal without regressing delivered behaviour
- Both the question surface and the unfiltered no-project mode are reached only through the client's own interactive session; no auxiliary view, shortcut or separate path produces them.
- Every behaviour delivered earlier in the client — the startup identity with both versions, the visually distinct screen regions, the compact working-state section, clean redrawing after a window resize, pasted multi-line text that only fills the input, immediate typing response, scrolling and text selection — stays unchanged.
- The client's real-terminal verification exercises the question surface and both project modes against the real client in a real interactive terminal session and fails when question display, answer routing or the unfiltered no-project mode regresses.
- The question surface and the unfiltered no-project mode are observed in the running client's own interactive session; a fake screen, a recorded transcript or simulated input is not used as evidence. Check: review.
- The repository test gate passes with nothing removed, skipped or weakened, and the startup identity with both versions, the screen regions, the working-state section, the resize redraw, pasted text, typing response, scrolling and text selection behave as before. Check: the repository test gate and review.
- The real-terminal verification fails when a pending question is not shown, when an answer reaches the wrong question, or when another project's message appears while a project is set. Check: the client's real-terminal end-to-end verification.
- The real-terminal verification fails when, with no project set, a daemon message from any project is suppressed. Check: the client's real-terminal end-to-end verification of the no-project state.

## End-to-end Scope

—

## Scope Boundaries

- Showing a pending agent question with its prompt, its ready-made options with descriptions and an always-available free-text answer
- Showing pending questions while the session is at rest, at the moment a request is sent and while a request is already running
- Showing several simultaneously pending questions as one ordered list
- Showing a question that accepts several answers with simultaneously markable entries and a free-text form
- Delivering the owner's pick, picks or typed words to exactly the question that asked them and to no other pending question
- Removing an answered question while unanswered ones keep waiting in order, and letting the asking agent continue
- Showing every daemon message unfiltered when no project is set by folder or by explicit selection, without adopting the engine's current project
- Showing only the active project's messages when a project is set by folder or by explicit selection
- Proving both behaviours through the client's own interactive session in a real terminal
- Extending the client's existing real-terminal verification so that it fails when either behaviour regresses
- Redesigning the client's look, colours, startup identity or working-state section
- Removing bottom-of-screen artefacts after a window resize (delivered separately)
- Pasting text with line breaks without sending it (delivered separately)
- Command entry through a suggestion list (delivered separately)
- Implementing engine commands inside the client instead of forwarding them
- Changing how releases are audited or published
- Reworking escalated unrelated changes pending outside this request
- Deciding which agent roles may pose questions; the client shows whatever question the engine reports

## Risks

- Reported daemon messages may not identify the project they belong to, in which case the client alone cannot honour the filtered mode and the two modes would become indistinguishable.
- The question surface may be confused with the engine's approval and staging gates, so an approval could be shown or answered as an ordinary question, or the reverse.
- An answer produced while a request is still running may be merged into the next request or dropped, leaving a question that looks answered but never reaches the agent.
- A question that is answered may linger on screen, or a second question may disappear with it if pending questions are not tracked individually.
- A multi-answer response may lose the typed words or add unmarked entries when the owner marks and types in the same answer.
- Driving several questions in one long real-terminal session may be slow or flaky, which could be mistaken for a product defect or hide a real one.
- Existing checks may encode the removed inheritance or a single-question model, and would then have to be corrected rather than weakened.
- No separate real-terminal condition exists for a question arriving while a request is running, so that timing is proven more weakly than the rest of the task.

## Open Questions

- None.

## Assumptions

- Each reported question carries an identity of its own, so an answer can be attached to exactly the question that asked it without the client guessing.
- The client shows any question the engine reports; whether an agent may pose one is decided by the engine, so nothing is shown when an ungranted agent asks nothing.
- In single-answer mode a marked option and a typed answer replace one another; in multi-answer mode a typed answer coexists with marked entries and both are delivered together.
- A question offers a small number of options, each with a description available to show.
- An answered question disappears immediately while the remaining questions keep their order and the agent resumes from the decision.
- When no project is set the engine's own current project is not consulted at all; the client keeps its explicit 'no project' state and shows everything unfiltered.
- A session at rest is covered by an existing real-terminal condition; a question becoming pending while a request is already running has no separate real-terminal condition of its own, so that timing is judged by the repository's own checks and by review.
- The existing condition that a project is not inherited demonstrates that the engine's current project is not adopted.

## Related Documents

- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification: question display and answer routing in the client plus the unfiltered no-project mode, proven by the client's real-terminal verification.
- 1.1.0 — regrouped requirements and acceptance into cohesive packages with at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — carried every requirement and acceptance criterion once, in cohesive order, without a separate package container.
- 1.3.0 — restored four titled work packages, each covering at most four acceptance criteria with every index appearing exactly once; kept requirements and acceptance consistent with the recorded decision that removed engine inheritance.


## Summary

Extended the client's real-terminal verification to the agent question surface and to both project modes; no product code needed changing because the behaviours themselves were delivered by earlier tasks in this release.

The installed-client proof (`tests/test_release_audit_session.py`) now drives the real client on a terminal session through four conditions and fails on a regression of any of them:
- one question is shown while the request that asked it is still open (the request's open marker is present), with its prompt, both ready-made answers with their descriptions, the free-text answer and the waiting state; picking an answer with the arrows delivers exactly `{"question": "q-database", "selected": ["sqlite"], "text": ""}`, the agent continues, and typing words instead replaces the marked answer and delivers exactly those words; nothing is delivered before an explicit pick or typed answer;
- two questions waiting at once appear as one ordered list (order asserted, count "1 of 2 · 1 still waiting"), a typed answer reaches only `q-port` while `q-host` keeps waiting and then shows its own options and free-text form, after which `q-host` receives its own picked answer; the answered question disappears while the other keeps its place;
- a question that accepts several answers shows unchecked entries, keeps two of them marked at once with their marked state visible, lets typed words stand beside them, and delivers exactly `["lint", "unit"]` plus `"and the audit too"`;
- with no project set, messages naming `acme`, another project and no project all appear while the screen still states `project: none (no project is set)` / `no project selected` and never adopts the engine's current project; with a project selected through the session (`use acme`) and with a project taken from the startup folder, only that project's message appears and the other project's message never reaches the output at all.

The stand-in engine (`tests/delivery_engine.py`) gained the question scenarios (single, two at once, multi-answer), the project-naming daemon messages, a `project-for` answer and an `active` answer naming the engine's own current project, all within the recorded engine contract. `CHANGELOG.md` records the extended verification.

Verification: `python3 -m unittest tests.test_release_audit_session tests.test_questions tests.test_project` — 89 tests pass; the whole real-terminal proof module (8 tests) was also run on its own and passes. No test was removed, skipped or weakened.

## Files Changed

- `CHANGELOG.md`
- `tests/delivery_engine.py`
- `tests/test_release_audit_session.py`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["git", "log", "--oneline", "--all", "--", "forgel_code/interactive.py"]` → exit 0
- `["git", "log", "--oneline", "--all", "--grep=question"]` → exit 0
- `["git", "show", "--stat", "7607e6d"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project"]` → exit 0
- `["python3", "-m", "py_compile", "tests/delivery_engine.py"]` → exit 0
- `["python3", "-m", "py_compile", "tests/test_release_audit_session.py", "tests/delivery_engine.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_project", "tests.test_stub_contract"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "tests.test_questions", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message"]` → exit 0

## Final Test Output

```
....
----------------------------------------------------------------------
Ran 4 tests in 18.919s

OK

```

## Actions

- run: ['git', 'status', '--short'] — check current working tree state
- search_files: question @ forgel_code
- run: ['git', 'log', '--oneline', '-15'] — see recent commits to know what was already delivered
- read_file: tests/test_questions.py — see existing question tests
- run: ['git', 'log', '--oneline', '--all', '--', 'forgel_code/interactive.py'] — see history of interactive client changes
- run: ['git', 'log', '--oneline', '--all', '--grep=question'] — find commits about questions
- search_files: xterm|pty\.|Xvfb|pexpect @ tests
- run: ['git', 'show', '--stat', '7607e6d'] — see what the question commit changed
- bash: grep -n "^class \|^    def test_\|pty\|openpty\|xterm" tests/test_questions.py tests/test_release_audit_session.py tests/test_paste.py | head -80 — list test classes and pty usage
- bash: wc -l forgel_code/interactive.py forgel_code/screen.py forgel_code/stream.py tests/test_questions.py tests/test_release_audit_session.py — sizes of relevant files
- search_files: ^class |^    def test_ @ tests/test_questions.py
- search_files: ^class |^    def test_ @ tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- search_files: question|project|question|multiple @ tests/delivery_engine.py
- read_file: tests/test_release_audit_session.py
- read_file: forgel_code/interactive.py
- search_files: QUESTION|report_question|question_event|poll @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: project|no project|unfiltered @ tests/test_release_audit_session.py
- search_files: def test_|unfiltered|other project @ tests/test_project.py
- read_file: tests/delivery_engine.py
- read_file: tests/delivery_engine.py
- search_files: question @ docs/engine-contract.md
- search_files: projects|project @ forgel_code/stream.py
- read_file: tests/test_project.py
- search_files: def project_names @ forgel_code/project.py
- read_file: tests/test_project.py
- read_file: forgel_code/project.py
- read_file: tests/test_release_audit_installed.py
- search_files: class InstalledCase|def installed|def terminal_environment|def setUp @ tests/test_release_audit_installed.py
- read_file: tests/test_release_audit_installed.py
- read_file: tests/test_release_audit_session.py
- search_files: question|checkbox|CHECK|MARK|description @ forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/stream.py
- search_files: def answer @ forgel_code/stream.py
- read_file: forgel_code/stream.py
- search_files: moment|sent|running|already @ tests/test_questions.py
- search_files: "active"|commands\.build\("active|resolve\(|project-for @ forgel_code/interactive.py
- search_files: def |UNKNOWN|FOLDER|SELECTION|NONE @ forgel_code/project.py
- search_files: def project_line|no_project|project_none|from the startup folder @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- search_files: active|session|project-for|current project @ docs/engine-contract.md
- read_file: docs/engine-contract.md
- read_file: releases/0.8.0/plan.md
- read_file: CHANGELOG.md
- read_file: tests/test_questions.py
- search_files: \\t|tab @ forgel_code/keys.py
- read_file: tests/test_questions.py
- search_files: question surface|real-terminal verification|no project @ CHANGELOG.md
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project'] — confirm the real-terminal harness runs in this sandbox
- search_files: def command|def run @ forgel_code/engine.py
- read_file: forgel_code/engine.py
- edit_file: tests/delivery_engine.py — state that the stand-in engine also asks questions
- edit_file: tests/delivery_engine.py — document the scenario settings the proof uses
- edit_file: tests/delivery_engine.py — add the question answer reader the scenarios use
- edit_file: tests/delivery_engine.py — add the question and project-message scenarios
- edit_file: tests/delivery_engine.py — route the new scenario messages
- edit_file: tests/delivery_engine.py — answer which project owns the startup folder
- run: ['python3', '-m', 'py_compile', 'tests/delivery_engine.py'] — check the stand-in engine compiles
- read_file: tests/delivery_engine.py
- read_file: tests/test_release_audit_session.py
- edit_file: tests/test_release_audit_session.py — state what the real-terminal proof now covers
- edit_file: tests/test_release_audit_session.py — name the key that marks a multi-answer entry
- edit_file: tests/test_release_audit_session.py — share the screen-reading helper across the new conditions
- edit_file: tests/test_release_audit_session.py — add the real-terminal question and project-mode proofs
- run: ['python3', '-m', 'py_compile', 'tests/test_release_audit_session.py', 'tests/delivery_engine.py'] — check the new tests compile
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent'] — run the new single-question real-terminal proof
- search_files: answer_with @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: for key in|keys = self.read_keys|self.dispatch\( @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: DECISION_PASSTHROUGH_KEYS @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: def as_pasted @ forgel_code/interactive.py
- search_files: as_pasted @ forgel_code
- read_file: forgel_code/keys.py
- search_files: queued|def submit|def accept|start_next|later @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: self\.speak\(|def _work|start_worker\(\) @ forgel_code/interactive.py
- search_files: speak @ forgel_code
- read_file: forgel_code/interactive.py
- search_files: composer\.insert|name == "char"|self\.composer @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/keys.py
- edit_file: tests/test_release_audit_session.py — wait for the live question surface rather than earlier scrollback
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent'] — rerun the single-question proof after fixing the wait
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn'] — run the two-question real-terminal proof
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words'] — run the multi-answer real-terminal proof
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message'] — run the project-mode real-terminal proof
- edit_file: tests/test_release_audit_session.py — wait for the working-state section before reading the opening screen
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message'] — rerun the project-mode proof
- edit_file: tests/delivery_engine.py — give the engine a current project the session must not adopt
- edit_file: tests/delivery_engine.py — answer which project holds the engine's current work
- edit_file: tests/test_release_audit_session.py — prove the engine's own project is never adopted
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message'] — rerun the project-mode proof with the current-project guard
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — run the whole real-terminal proof module I changed
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_project', 'tests.test_stub_contract'] — check the related question, project and stub-contract tests
- edit_file: CHANGELOG.md — record the extended real-terminal proof in the release notes
- read_file: tests/test_release_audit_session.py
- edit_file: tests/test_release_audit_session.py — keep the class spacing consistent
- edit_file: tests/test_release_audit_session.py — remove the extra blank line before the new test
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent', 'tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message'] — run all four new real-terminal proofs together
- search_files: real terminal|real-terminal|pseudo-terminal|terminal session @ README.md
- search_files: ## Tests|terminal @ README.md
- read_file: README.md
- read_file: tests/delivery_engine.py
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session', 'tests.test_questions', 'tests.test_project'] — final run of the changed real-terminal module and the related behaviour modules
- read_file: CHANGELOG.md
