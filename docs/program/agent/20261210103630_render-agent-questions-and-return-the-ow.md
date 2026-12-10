# Agent Run: Render agent questions and return the owner's answer in the client

- Task: `20261210103630_render-agent-questions-and-return-the-ow`
- Status: `done`
- Repository: `code`
- Steps: 29
- Finished: 2026-12-10T11:26:33+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The engine's question and answer shape is read from the documented contract in docs/engine-contract.md, which this change also records; the client reads only what that contract names.
- Questions are scoped to the request that asked them: the record of answered questions is cleared when a request's questions end, so a later request that reuses an identity is asked again.
- The multi-select checkbox is toggled with Tab (arrows move the highlight, Enter confirms, Esc leaves the question unanswered), which keeps the same keys behaving as before whenever no question is open.
- The question surface is drawn in the colour of the current-work region and in the session's own language, without introducing a new style.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 29
- Estimated input tokens (all calls): 1238450
- Provider input/output tokens: 1471264 / 14826
- Provider cache hit/miss tokens: 1428352 / 42912
- Estimated prompt at the end: 57847 tokens
- State: not needed

## Specification (`docs/program/specs/20261210103630_render-agent-questions-and-return-the-ow.md`)

# Task Spec: Render agent questions and return the owner's answer in the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Render agent questions and return the owner's answer in the client |
| Project | — |
| Task | `20261210103630_render-agent-questions-and-return-the-ow` |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-10T10:36:30+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

An agent in the Forgel engine currently has no way to put a decision to the owner through Forgel Code: the client presents agent text, agent actions and file-change proposals, but no question with ready-made options, no set of several pending questions and no question that accepts more than one answer. Without that surface the owner must answer in prose or in another channel, and the asking agent cannot rely on the decision it needs.

**Outcome:** In Forgel Code a pending question from an agent appears with its ready-made options and an always-available free-text answer; several pending questions appear together as a list and are answered in turn; a multi-select question appears with a checkbox control per option and its own free-text form. Each answer is delivered to the engine as the answer to the question that asked it, the owner sees whether it was taken, and the question leaves the screen once it is no longer pending. Ordinary typing, arrow movement and Enter keep working exactly as before whenever no question is open.

## Product Intent

Make Forgel Code a genuinely usable, Claude Code-level interactive terminal client: a first-class structured question surface so that an agent which needs a decision obtains it from the owner as a pick or in the owner's own words, without leaving the session.

## User Experience

When an agent needs a decision, the client shows the question with a short list of ready-made options, each with its label and short description, plus a way to type their own answer. Several pending questions appear together as a list, and each is answered in turn before the agent continues. A multi-select question appears with checkboxes and a free-text form, so the owner ticks the answers that apply and may add their own words. The owner's answer reaches the agent that asked, the client shows that the answer was taken, and the question leaves the screen. Everywhere else the terminal behaves as before: arrows move in the input, Enter sends ordinary text and hand-typing is untouched.

## Roadmap

—

## Goals

- An agent that needs a decision obtains it from the owner as one predefined option or in the owner's own words.
- An agent that needs several answers at once obtains exactly the checked options plus any typed answer.
- Several pending questions are presented and answered inside one session.
- Every answer reaches the asking agent and the owner sees whether it was taken.
- Ordinary terminal input is unaffected whenever no question is open.

## Non-Goals

- Redesigning the client's look, colours, logo or the two-row working-state section already delivered.
- Implementing the question mechanism, its store or its access grants inside the client; the client only renders questions the engine reports and returns answers.
- Changing how commands are entered, how projects are chosen, how resize or paste behave, or how releases are audited and published.
- Reworking the escalated unrelated pending changes.
- Replacing the client's existing presentation of agent text, agent actions and file-change proposals.
- Adding question authoring, editing or saved question sets inside the client.
- Proving the behaviour in a real terminal as part of this change alone; that proof belongs to the dedicated real-terminal verification of the same work.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A universal agent question mechanism: options plus a free-text answer, several questions as a list, with access granted only to agents that need it. | D-044, owner message item 3 |
| — | Forgel Code renders questions as options with choose-or-type-your-own, like Claude Code. | D-045, owner message item 3 |
| — | A separate multi-select variant with a checkbox interface and a free-text form is required. | D-046, owner message item 3 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stubs or simulated input does not count. | D-019, D-020 |
| — | The client is a thin UI over the engine's parameterized commands; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, D-012 |
| — | The agent dialog must show tool calls and actions, diffs, markdown-highlighted replies and context and history, and must not be a single-threaded input-output loop. | D-011 |
| — | The previously delivered screen, colour, logo and two-row working-state requirements stay in force. | D-041, D-028 to D-035 |

## Functional Requirements

- **FR-1**: When the engine reports a pending question that accepts one answer, the client displays the question's own text and each ready-made option with its label and, when the question supplies one, its short description.
- **FR-2**: A single-answer question always offers a free-text form, so the owner may type an answer instead of picking an option.
- **FR-3**: In a single-answer question the arrow keys move the highlight between options and confirming takes the highlighted option, while typing an answer replaces the picked option, so exactly one of the two is delivered.
- **FR-4**: The answer confirmed for a single-answer question is delivered to the engine as the answer to that question, and a refusal is stated as a failure rather than reported as an accepted answer.
- **FR-5**: A question that accepts several answers is shown differently from a single-answer one: each option carries a checkbox control whose checked and unchecked states are visibly distinct, and several options can be checked at the same time.
- **FR-6**: The multi-select question offers its own free-text form at the same time as the checkboxes, and a typed answer coexists with the checked options instead of replacing them.
- **FR-7**: Confirming a multi-select question delivers exactly the options checked at that moment together with the typed answer, if any, so an option unchecked before confirming is not part of the answer.
- **FR-8**: Confirming a multi-select question with nothing checked and no typed answer delivers no answer and states that a choice or a typed answer is required.
- **FR-9**: When more than one question is pending, the client presents them together as a list, marks which one is being answered, states how many remain after it, and lets the owner answer them one after another without leaving the session.
- **FR-10**: Every answer is attributed to the question that asked it — never reported against another question and never delivered twice — and the complete set of answers reaches the agent that asked.
- **FR-11**: The client displays a question only when the engine reports one as pending; a request that poses no question renders as it does today, with agent text, agent actions and file-change proposals unchanged and no question surface present.
- **FR-12**: While a question is open the keyboard acts inside the question and ordinary message sending waits, whereas with no question open the arrows still move the caret through the composed text including across the wrapped rows of a long line, Enter still sends the message and typing is unchanged.
- **FR-13**: The owner sees whether the answer was taken, stated for the question it belongs to, and a question the engine no longer reports as pending stops being displayed while the rest of the session continues normally.
- **FR-14**: The question surface works while the rest of the delivered client behaviour stays in force: the transcript, agent actions, file-change proposals, the working-state section and the live progress of the running request keep working, and a pending question never freezes them.
- **FR-15**: The questions, options, checkbox states and free-text forms are legible, unambiguous and consistent with the session's delivered look and language.

## User Stories

- As the owner, I want an agent's question shown as a short list of ready-made options so that I can decide with one pick instead of writing prose.
- As the owner, I want to type my own answer to a question so that I am not limited to the options offered.
- As the owner, I want checkboxes when several answers are valid so that I need not describe the combination in words.
- As the owner, I want several pending questions listed together and answered in turn so that I know what is still waiting on me.
- As the owner, I want to see that my answer was taken so that I know the agent continues with it.
- As the owner, I want arrows and Enter to work exactly as before when no question is open so that the client never surprises me.

## Acceptance Criteria

- **AC-1**: A single-answer question shows its text, every option label with its description and a free-text form; arrows move the highlight; confirming a highlighted option delivers exactly that option, typing and confirming delivers exactly the typed text and no option, and a refused answer is stated as a failure — judged by the repository's test gate.
- **AC-2**: A multi-select question shows a visibly distinct checked and unchecked control per option, several options can be checked at once, the typed answer coexists with them, confirming delivers exactly the checked options plus any typed answer with unchecked options absent, and confirming with nothing chosen delivers no answer and states what is missing — judged by the repository's test gate.
- **AC-3**: With three questions pending they appear together as a list with the current one marked and the remaining count stated, each is answered in turn, exactly one answer per question is delivered and attributed to that question, and the asking agent receives the whole answer set — judged by the repository's test gate.
- **AC-4**: A request that poses no question renders with agent text, agent actions and file-change proposals unchanged and no question surface, with arrows and Enter behaving as before; with a question open the same keys act inside the question and the composed text is untouched; after answering, the session states that the answer was taken and the question stops being displayed once it is no longer pending — judged by the repository's test gate.
- **AC-5**: The question surface is legible and unambiguous, and its questions, options, checkbox states, free-text forms and stated outcomes read consistently with the session's delivered look and language — judged by review.

## Work Packages

### 1. Single-answer question with ready-made options and a free-text answer
- When the engine reports a pending question that accepts one answer, the client displays the question's own text and each ready-made option with its label and, when the question supplies one, its short description.
- A single-answer question always offers a free-text form, so the owner may type an answer instead of picking an option.
- In a single-answer question the arrow keys move the highlight between options and confirming takes the highlighted option, while typing an answer replaces the picked option, so exactly one of the two is delivered.
- The answer confirmed for a single-answer question is delivered to the engine as the answer to that question, and a refusal is stated as a failure rather than reported as an accepted answer.
- A single-answer question shows its text, every option label with its description and a free-text form; arrows move the highlight; confirming a highlighted option delivers exactly that option, typing and confirming delivers exactly the typed text and no option, and a refused answer is stated as a failure — judged by the repository's test gate.

### 2. Multi-select question with checkboxes and its own free-text form
- A question that accepts several answers is shown differently from a single-answer one: each option carries a checkbox control whose checked and unchecked states are visibly distinct, and several options can be checked at the same time.
- The multi-select question offers its own free-text form at the same time as the checkboxes, and a typed answer coexists with the checked options instead of replacing them.
- Confirming a multi-select question delivers exactly the options checked at that moment together with the typed answer, if any, so an option unchecked before confirming is not part of the answer.
- Confirming a multi-select question with nothing checked and no typed answer delivers no answer and states that a choice or a typed answer is required.
- A multi-select question shows a visibly distinct checked and unchecked control per option, several options can be checked at once, the typed answer coexists with them, confirming delivers exactly the checked options plus any typed answer with unchecked options absent, and confirming with nothing chosen delivers no answer and states what is missing — judged by the repository's test gate.

### 3. Several pending questions as a list with each answer delivered to its own question
- When more than one question is pending, the client presents them together as a list, marks which one is being answered, states how many remain after it, and lets the owner answer them one after another without leaving the session.
- Every answer is attributed to the question that asked it — never reported against another question and never delivered twice — and the complete set of answers reaches the agent that asked.
- With three questions pending they appear together as a list with the current one marked and the remaining count stated, each is answered in turn, exactly one answer per question is delivered and attributed to that question, and the asking agent receives the whole answer set — judged by the repository's test gate.

### 4. Reach of the question surface, undisturbed ordinary input, visible outcome and legibility
- The client displays a question only when the engine reports one as pending; a request that poses no question renders as it does today, with agent text, agent actions and file-change proposals unchanged and no question surface present.
- While a question is open the keyboard acts inside the question and ordinary message sending waits, whereas with no question open the arrows still move the caret through the composed text including across the wrapped rows of a long line, Enter still sends the message and typing is unchanged.
- The owner sees whether the answer was taken, stated for the question it belongs to, and a question the engine no longer reports as pending stops being displayed while the rest of the session continues normally.
- The question surface works while the rest of the delivered client behaviour stays in force: the transcript, agent actions, file-change proposals, the working-state section and the live progress of the running request keep working, and a pending question never freezes them.
- The questions, options, checkbox states and free-text forms are legible, unambiguous and consistent with the session's delivered look and language.
- A request that poses no question renders with agent text, agent actions and file-change proposals unchanged and no question surface, with arrows and Enter behaving as before; with a question open the same keys act inside the question and the composed text is untouched; after answering, the session states that the answer was taken and the question stops being displayed once it is no longer pending — judged by the repository's test gate.
- The question surface is legible and unambiguous, and its questions, options, checkbox states, free-text forms and stated outcomes read consistently with the session's delivered look and language — judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Displaying one pending single-answer question with its ready-made options, their labels and descriptions, and an always-available free-text answer.
- Moving the highlight over the options and confirming one, or typing a custom answer and confirming that instead.
- A separate multi-select variant with a checkbox control per option and its own free-text form.
- Presenting several pending questions together as a list, showing which one is being answered and how many remain, and collecting one answer per question.
- Delivering each answer to the engine as the answer to the question that asked it and showing whether it was taken.
- Removing a question from the screen once it is no longer pending.
- Keeping ordinary input behaviour intact whenever no question is open.
- Proof that the question surface behaves as specified.
- Redesigning the client's look, colours, logo or the two-row working-state section already delivered.
- Implementing the question mechanism, its store or its access grants inside the client; the client only renders questions the engine reports and returns answers.
- Changing how commands are entered, how projects are chosen, how resize or paste behave, or how releases are audited and published.
- Reworking the escalated unrelated pending changes.
- Replacing the client's existing presentation of agent text, agent actions and file-change proposals.
- Adding question authoring, editing or saved question sets inside the client.
- Proving the behaviour in a real terminal as part of this change alone; that proof belongs to the dedicated real-terminal verification of the same work.

## Risks

- The engine's structured question mechanism arrives with a separate change on the engine side; if that contract moves while this change is built, the client may render a shape that never arrives.
- Question routing may be confused with the engine's approval and confirmation gates, so an approval could be shown or answered as if it were an agent question.
- The keyboard handling of the question surface can collide with the already delicate caret and wrapped-line arrow behaviour, re-breaking movement at the ends of long lines.
- The mandatory real-terminal proof of these behaviours arrives only with the dedicated real-terminal verification of this work; until then the evidence is limited to the repository's own tests.
- A multi-select answer can silently drop a typed answer or an unchecked option; the delivered set must be exactly what the owner sees.
- A pending question may freeze the working-state section or the live progress of the running request.
- The question surface may grow into a general interview framework and delay the remaining client behaviours.

## Open Questions

- None.

## Assumptions

- A ready-made option carries a label and, when the question supplies one, a short description; both are shown to the owner.
- In a single-answer question the typed answer replaces the highlighted option once the owner types, and the owner can return to a predefined option with the arrow keys, so exactly one of the two is delivered.
- In a multi-select question the typed answer coexists with the checked options and both travel together as the one answer to that question.
- An empty multi-select answer is not delivered; the client states that a choice or a typed answer is required.
- Several pending questions are answered in order, one at a time, and the answers reach the engine together so the asking agent continues once the set is complete.
- While a question is open, ordinary message sending waits and the input serves the question; sending ordinary text returns as soon as no question is open.
- The rule that decides which agents may pose a question is enforced on the engine side; the client's share of it is that it never displays a question the engine did not report.
- The engine reports a question as pending, answered or withdrawn, and the client removes it as soon as it is no longer pending.
- The question surface follows the session's established language and look rather than introducing a separate style.

## Related Documents

- docs/engine-contract.md
- releases/0.7.0/plan.md
- releases/0.7.0/release.md

## Revision History

- 1.0.0 — Initial specification: render pending agent questions in the client as single-select options with a free-text answer, a multi-select variant with checkboxes and free text, and several pending questions as a list, returning the owner's answers to the engine without disturbing ordinary input.
- 1.1.0 — Requirements and acceptance regrouped into cohesive work packages, with plain behaviour wording and no implementation detail.
- 1.2.0 — Every work package carries its title, indices are integers appearing exactly once, and no package exceeds four acceptance criteria.


## Summary

Forgel Code now renders the agent's pending questions and returns the owner's answers to the engine.

What the change delivers:
- The request stream reads a question event from the engine: its own text, its ready-made options with label and description, whether several answers are accepted, and whether it is pending, answered or withdrawn (forgel_code/stream.py).
- The session keeps the pending questions in the order asked, shows the current one with its options and an always-available free-text answer, moves the highlight with the arrows, takes the highlighted option on Enter, lets typed words replace the picked option in a single-answer question, and shows and checks one checkbox per option in a multi-select question whose typed answer stands beside the checkboxes (forgel_code/screen.py, forgel_code/interactive.py).
- Confirming delivers exactly one option or exactly the typed text for a single-answer question, and exactly the options checked at that moment plus any typed answer for a multi-select one; an empty multi-select answer sends nothing and says a choice or a typed answer is required; a refused delivery is stated as a failure rather than as a taken answer.
- Several pending questions are one list that marks the question being answered and states which one it is and how many wait after it; each is answered in turn, attributed to the question that asked it and delivered once, and the whole set reaches the agent.
- While a question is open the keyboard acts inside it and the composed message is kept; with no question open the arrows, Enter and typing behave as before. A question the engine no longer reports as pending leaves the screen, and the session states that an answer was taken, naming its question. The wording follows the owner's language in all four supported languages.
- The engine contract documents the question event the client reads and the answer object it writes; the README describes the behaviour for the owner; the changelog records it.
- The stand-in engine reports questions and records the answers they were given.

Corrections made in this session over the earlier state: the count now names the question actually being answered (position and total of the pending set) instead of always "1 of N", and the identities of answered questions are cleared with the set they belong to, so a later request that names a question the way an earlier one did is asked and answered again instead of being silently swallowed. Two new tests cover both; the earlier edit of the changelog and README is unchanged.

## Files Changed

- `CHANGELOG.md`
- `README.md`
- `docs/engine-contract.md`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `forgel_code/stream.py`
- `tests/stream_engine.py`
- `tests/test_questions.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_questions", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_actions", "tests.test_conversation", "tests.test_session_stream", "tests.test_live_work"]` → exit 0
- `["grep", "-n", "QUESTION", "forgel_code/interactive.py", "forgel_code/screen.py", "forgel_code/stream.py"]` → exit 0
- `["grep", "-n", "-i", "question", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "-i", "-B", "4", "-A", "20", "question", "docs/engine-contract.md"]` → exit 0
- `["grep", "-n", "-A", "30", "def answer", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "-i", "-B", "3", "-A", "12", "question", "README.md"]` → exit 0
- `["grep", "-n", "def answer\\|def interrupt\\|def running", "forgel_code/stream.py"]` → exit 0
- `["grep", "-n", "-A", "25", "def set_question", "forgel_code/screen.py"]` → exit 0
- `["grep", "-n", "-B", "5", "-A", "25", "question_count\\|they_are_one_list_with_the_current_one_marked", "tests/test_questions.py"]` → exit 0
- `["grep", "-n", "answered_questions", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "-B", "6", "-A", "30", "def set_question\\|question_lines", "forgel_code/screen.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposal", "tests.test_screen", "tests.test_regions", "tests.test_input", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_localization", "tests.test_interactive", "tests.test_retained_text", "tests.test_session_stream", "tests.test_actions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_stub_contract", "tests.test_conversation", "tests.test_live_work", "tests.test_display"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions"]` → exit 0

## Final Test Output

```
..................................
----------------------------------------------------------------------
Ran 34 tests in 7.185s

OK

```

## Actions

- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-v'] — Check the current state of the question tests after the prior edits.
- read_file: CHANGELOG.md — Confirm the changelog entry shape after the last edit.
- run: ['python3', '-m', 'unittest', 'tests.test_interactive', 'tests.test_actions', 'tests.test_conversation', 'tests.test_session_stream', 'tests.test_live_work'] — Re-run the client modules affected by the later interactive edits.
- read_file: forgel_code/interactive.py — Review the final interactive session code for coherence.
- bash: grep -n "QUESTION\|question" forgel_code/interactive.py | head -120 — Locate the question handling code to review it as a whole.
- bash: grep -n "QUESTION\|question\|Question" forgel_code/screen.py | head -80 — Locate the question drawing code in the screen painter.
- run: ['grep', '-n', 'QUESTION', 'forgel_code/interactive.py', 'forgel_code/screen.py', 'forgel_code/stream.py'] — Locate question symbols across the changed modules.
- run: ['grep', '-n', '-i', 'question', 'forgel_code/interactive.py'] — Find question handling in the session loop.
- read_file: forgel_code/interactive.py — Review how a confirmed answer is delivered and stated to the owner.
- run: ['grep', '-n', '-i', '-B', '4', '-A', '20', 'question', 'docs/engine-contract.md'] — Review the engine contract documentation added for questions.
- run: ['grep', '-n', '-A', '30', 'def answer', 'forgel_code/interactive.py'] — Verify the answer delivery method writes the documented object.
- run: ['grep', '-n', '-i', '-B', '3', '-A', '12', 'question', 'README.md'] — Review the user documentation added for questions.
- run: ['grep', '-n', 'def answer\\|def interrupt\\|def running', 'forgel_code/stream.py'] — Confirm the runner exposes the answer method used by the session.
- read_file: forgel_code/screen.py — Review the drawn question surface for legibility and correctness.
- read_file: forgel_code/interactive.py — Check the question wording entries match their placeholders.
- run: ['grep', '-n', '-A', '25', 'def set_question', 'forgel_code/screen.py'] — Check what the composition stores for the question surface.
- run: ['grep', '-n', '-B', '5', '-A', '25', 'question_count\\|they_are_one_list_with_the_current_one_marked', 'tests/test_questions.py'] — Review the several-questions test expectations for the count wording.
- run: ['grep', '-n', 'answered_questions', 'forgel_code/interactive.py'] — Check the lifetime and clearing of the answered-question set.
- run: ['grep', '-n', '-B', '6', '-A', '30', 'def set_question\\|question_lines', 'forgel_code/screen.py'] — Inspect how the painter obtains the question surface.
- read_file: forgel_code/interactive.py — See where questions are cleared at the start or end of a request.
- read_file: forgel_code/interactive.py — See the request end path and its question cleanup.
- read_file: tests/test_questions.py — Review the several-questions session tests before adjusting the count wording.
- read_file: forgel_code/interactive.py — Read show_question to add the position of the current question.
- read_file: tests/test_questions.py — Read the test harness to add the two tests consistently.
- read_file: tests/test_questions.py — Read the drawing test helpers and the StreamCase harness.
- read_file: tests/test_questions.py — Read the StreamCase harness used by session-level question tests.
- read_file: forgel_code/interactive.py — Read the state fields to extend them.
- read_file: forgel_code/interactive.py — Read clear_questions to reset the answered state with the request.
- edit_file: forgel_code/interactive.py — Track how many questions of the pending set are answered.
- edit_file: forgel_code/interactive.py — A later request may name a question the earlier one named; it must be asked again.
- edit_file: forgel_code/interactive.py — Pass which question of the set is being answered to the surface.
- edit_file: forgel_code/interactive.py — Count each answer delivered so the surface's position stays accurate.
- edit_file: forgel_code/screen.py — State which question of the set is being answered, not always the first.
- edit_file: forgel_code/screen.py — Keep the painter's description in step with the count it draws.
- read_file: tests/stream_engine.py — Check how the stand-in engine reads its script and logs answers.
- read_file: forgel_code/interactive.py — Confirm the initial highlight of a question.
- read_file: tests/test_questions.py — Read the exact surface helper text to extend it.
- edit_file: tests/test_questions.py — Let a drawing test state which question of the set is being answered.
- edit_file: tests/test_questions.py — Prove the count names the question being answered rather than always the first.
- edit_file: tests/test_questions.py — Prove the live count follows the question being answered.
- read_file: tests/test_questions.py — Find the end of QuestionScopeTest to add the reused-question test.
- edit_file: tests/test_questions.py — Prove a later request that reuses a question identity is asked again rather than swallowed.
- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-v'] — Run the question tests with the two new cases and the corrected count.
- run: ['python3', '-m', 'unittest', 'tests.test_proposal', 'tests.test_screen', 'tests.test_regions', 'tests.test_input', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_localization', 'tests.test_interactive', 'tests.test_retained_text', 'tests.test_session_stream', 'tests.test_actions'] — Confirm the client modules touched by the count and cleanup changes still pass.
- run: ['python3', '-m', 'unittest', 'tests.test_stub_contract', 'tests.test_conversation', 'tests.test_live_work', 'tests.test_display'] — Cover the remaining modules that read the request stream and the composition.
- read_file: forgel_code/interactive.py — Verify the delivered-answer bookkeeping reads cleanly.
- read_file: forgel_code/interactive.py — Verify the surface composition carries the position and total.
