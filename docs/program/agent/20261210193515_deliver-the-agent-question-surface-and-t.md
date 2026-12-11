# Agent Run: Deliver the agent question surface and the unfiltered no-project mode in the client

- Task: `20261210193515_deliver-the-agent-question-surface-and-t`
- Status: `done`
- Repository: `code`
- Steps: 69
- Finished: 2026-12-11T04:32:34+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- In a single-answer question, choosing a predefined option replaces a typed answer and submitting typed text replaces the option choice, so exactly one decision is delivered.
- In a question that accepts several answers, a typed answer coexists with the selected options and the submission carries both.
- The owner may answer with typed text alone, with options alone, or with both where several answers are allowed.
- Answers to several pending questions are collected one question at a time, and the asking agent continues once every pending question of that delivery has been answered.
- An answered question is no longer shown as pending, and a later question appears as a new pending question.
- The planner and the product agent are the agents permitted to ask in this release; other agents can be granted the mechanism later without a client change, so the session relies on an agent's question arriving as a pending question rather than inventing one.
- In project mode, a message not identified as belonging to the active project is treated as foreign and is not shown.
- The no-project mode is reached by starting where no project is determined by the folder and by clearing an explicitly chosen project in the session.
- In the unfiltered mode each message visibly identifies its own project so the owner can tell projects apart.
- An agent needing a decision already reaches the session as a pending question and daemon messages already identify their project; only the client's presentation, answering and filtering are in this task.
- Only text messages are attributed to their project; action entries, proposals and questions keep their existing presentation, which the requirements do not ask to label.
- In project mode no label is added, because every message shown there belongs to the active project or is unplaced.
- A message that names no project is still shown as the engine gave it, following the recorded engine contract, rather than being hidden.
- The label uses the first project name the engine gives (its key), which is how the session already names a project in its header.
- A message keeps the exact identity the engine reported; attribution adds no field to any message and is not written back to the engine.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 69
- Estimated input tokens (all calls): 5107488
- Provider input/output tokens: 6368195 / 32841
- Provider cache hit/miss tokens: 6273536 / 94659
- Estimated prompt at the end: 96336 tokens
- State: not needed

## Specification (`docs/program/specs/20261210193515_deliver-the-agent-question-surface-and-t.md`)

# Task Spec: Deliver the agent question surface and the unfiltered no-project mode in the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver the agent question surface and the unfiltered no-project mode in the client |
| Project | — |
| Task | `20261210193515_deliver-the-agent-question-surface-and-t` |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-10T19:35:15+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the Forgel Code interactive session there is no surface for a decision an agent needs: a pending question is neither shown with its options nor answerable with a distinct typed answer, a question that accepts several answers has no multiple-choice form, and several pending questions cannot be worked through as a list. At the same time the session still takes its project from the engine, so a session with no project of its own neither shows every daemon message unfiltered nor keeps a chosen project's messages strictly separated.

**Outcome:** Inside the interactive session, a question an agent needs answered appears on screen with its predefined options and a separate way to type an answer of the owner's own; choosing an option or submitting typed text delivers exactly that decision to the asking agent and the agent continues. A question that accepts several answers offers individually selectable options plus the typed form and delivers exactly what the owner selected and typed. Several pending questions appear together as an ordered list the owner works through, each leaving the list once answered. When no project is set, every daemon message from every project appears unfiltered; when a project is set, only that project's messages appear and everything sent belongs to it; the engine's current project is never inherited. Both behaviours are observable in a real terminal session of the installed client talking to the real engine, not only in unit-level helpers.

## Product Intent

Make Forgel Code a genuinely usable, Claude Code-level interactive terminal client: a first-class structured question surface for the owner's decisions, and exactly two honest project modes — one explicitly set project or everything unfiltered.

## User Experience

The owner is working in the session when an agent needs a decision: the question appears with its options and a free-text answer entry, so the owner either picks an option or types an answer of their own, and the agent carries on with exactly that decision. A question that allows several answers shows checkboxes so several can be picked at once, with a typed form beside them, and a typed answer can be added or used alone. If several questions are pending they are listed together and the owner answers them one after another, each disappearing as it is answered. In a folder inside a repository attached to a project, only that project's messages appear and whatever the owner types belongs to it; with no project set the session shows every daemon message from every project without filtering.

## Roadmap

—

## Goals

- An agent that needs a decision obtains it through a question shown with its options and a distinct typed answer.
- A question that accepts several answers delivers exactly the combination the owner selected and typed.
- Several pending questions are worked through as a list without losing any.
- Project scoping is exactly one set project or everything, with the engine's project never inherited.
- Both behaviours are proven in a real terminal session of the installed client against the real engine.

## Non-Goals

- Redesigning the client's look, colours, logo or the compact working-state section.
- Terminal resizing, pasted text and slash-command entry, which are separate items of the same request.
- Implementing engine commands inside the client instead of forwarding them.
- Building a general interview framework beyond a pending question, its options, its typed answer, several answers and a list of pending questions.
- Changing how releases are audited or published.
- Reworking the escalated unrelated changes.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A universal agent question mechanism: options plus a free-text answer, several questions as a list, access granted only to agents that need it. | D-044, docs/program/decisions.md |
| — | Forgel Code renders questions as options with choose-or-type-your-own, like Claude Code. | D-045, docs/program/decisions.md |
| — | A separate multi-select variant with a checkbox UI and a free-text form is required. | D-046, docs/program/decisions.md |
| — | Exactly two project modes: an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered. | D-047, docs/program/decisions.md |
| — | Inheriting the project from the engine's current project is removed. | D-048, docs/program/decisions.md |
| — | Project inheritance from the engine is dropped and replaces the earlier inheritance rule: when the project is set neither by the folder nor by a command, Forgel Code shows every daemon message unfiltered; items 1, 2, 3 and 5 of the same request are unchanged and go into work after this decision. | D-052, docs/program/decisions.md |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, docs/program/decisions.md |
| — | The client is a thin UI over the engine: it does not call the model, read project files or run checks itself; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, docs/program/decisions.md |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020, docs/program/decisions.md |
| — | Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023, docs/program/decisions.md |

## Functional Requirements

- **FR-1**: When an agent that is permitted to ask needs a decision, the interactive session presents the pending question on screen together with each predefined option it offers.
- **FR-2**: A question that accepts a single answer also offers a free-text answer entry distinct from its predefined options, so an answer outside the offered set can be typed.
- **FR-3**: Choosing a predefined option of a single-answer question delivers exactly that option as the owner's decision to the asking agent.
- **FR-4**: Submitting typed text to a single-answer question delivers exactly that text as the owner's decision, and not one of the predefined options.
- **FR-5**: A question that accepts several answers presents each of its options as an individually selectable control, with several of them selectable at the same time.
- **FR-6**: A question that accepts several answers also offers the free-text entry, and one submission delivers exactly the options selected together with any typed answer.
- **FR-7**: When several questions are pending at once they are shown together as an ordered list the owner works through, and each answered question leaves the list while the others stay pending until answered.
- **FR-8**: The owner's decision is delivered to the asking agent so that it continues its work in the same session, and a question surface is shown only for a question the agent actually posed for the owner's decision.
- **FR-9**: When a project is set, only that project's messages are displayed, and a message that does not belong to the active project never appears.
- **FR-10**: When a project is set, everything the owner sends from the session belongs to that project.
- **FR-11**: When no project is set by the working folder and none has been chosen in the session, every daemon message from every project is displayed unfiltered, in arrival order and visibly attributable to its own project.
- **FR-12**: The session never adopts the current project of the engine as its own, so a session started where no project is determined by folder or by explicit choice is in the no-project mode.
- **FR-13**: Changing the project state takes effect for subsequent messages: once a project is set only its messages appear, and once it is cleared all messages appear again.
- **FR-14**: Every behaviour above is also observable in a real terminal session of the installed client talking to the real engine, and that session fails when question delivery or project filtering regresses.

## User Stories

- As the owner, I want an agent's question to arrive with its options and a place to type my own answer so that I can decide quickly without writing prose about which option I mean.
- As the owner, I want checkboxes when several answers are valid so that I can pick a combination instead of describing it.
- As the owner, I want several pending questions listed together so that I can work through them without losing one.
- As the owner, I want the agent to receive exactly the decision I made so that its following work reflects my choice.
- As the owner, I want only my set project's messages on screen so that I never act on another project's message.
- As the owner, I want every daemon message when I have set no project so that I can see what is happening across the whole product.
- As the owner, I want the session never to adopt the engine's project on my behalf so that what I see matches what I chose.

## Acceptance Criteria

- **AC-1**: In a real terminal session against the real engine, a pending single-answer question appears with every predefined option it offers and with a free-text answer entry separate from them.
- **AC-2**: Choosing a predefined option delivers exactly that option to the asking agent, observable in the agent continuing on that decision.
- **AC-3**: Typing an answer that is not among the offered options delivers exactly that typed text to the asking agent.
- **AC-4**: A question that accepts several answers shows individually selectable options, and one submission delivers exactly the selected options together with any typed answer.
- **AC-5**: On a question that accepts several answers, submitting typed text with no option selected delivers only that text.
- **AC-6**: Several pending questions appear together as an ordered list; answering one removes it from the list and the others remain until each is answered.
- **AC-7**: Output that was not posed as a question for the owner's decision is never presented as a question surface.
- **AC-8**: With a project set, no message of another project appears and a message the owner sends belongs to the active project.
- **AC-9**: Starting in a folder inside an attached repository, or choosing the project explicitly, restricts the displayed messages to that project, and afterwards a message of another project does not appear.
- **AC-10**: With no project set by folder or by explicit choice, messages belonging to several different projects all appear in the session unfiltered and are visibly attributable.
- **AC-11**: A session started where no project is determined by folder or by explicit choice does not activate the engine's current project as its own.
- **AC-12**: The real-terminal session covering the question forms, the list of pending questions and both project modes completes against the real engine and fails when question delivery or project filtering is broken.

## Work Packages

### 1. A single-answer question with a typed answer
- When an agent that is permitted to ask needs a decision, the interactive session presents the pending question on screen together with each predefined option it offers.
- A question that accepts a single answer also offers a free-text answer entry distinct from its predefined options, so an answer outside the offered set can be typed.
- Choosing a predefined option of a single-answer question delivers exactly that option as the owner's decision to the asking agent.
- Submitting typed text to a single-answer question delivers exactly that text as the owner's decision, and not one of the predefined options.
- The owner's decision is delivered to the asking agent so that it continues its work in the same session, and a question surface is shown only for a question the agent actually posed for the owner's decision.
- In a real terminal session against the real engine, a pending single-answer question appears with every predefined option it offers and with a free-text answer entry separate from them.
- Choosing a predefined option delivers exactly that option to the asking agent, observable in the agent continuing on that decision.
- Typing an answer that is not among the offered options delivers exactly that typed text to the asking agent.
- Output that was not posed as a question for the owner's decision is never presented as a question surface.

### 2. A question that accepts several answers
- A question that accepts several answers presents each of its options as an individually selectable control, with several of them selectable at the same time.
- A question that accepts several answers also offers the free-text entry, and one submission delivers exactly the options selected together with any typed answer.
- A question that accepts several answers shows individually selectable options, and one submission delivers exactly the selected options together with any typed answer.
- On a question that accepts several answers, submitting typed text with no option selected delivers only that text.

### 3. Several pending questions worked through as a list
- When several questions are pending at once they are shown together as an ordered list the owner works through, and each answered question leaves the list while the others stay pending until answered.
- Several pending questions appear together as an ordered list; answering one removes it from the list and the others remain until each is answered.

### 4. Only the set project on screen
- When a project is set, only that project's messages are displayed, and a message that does not belong to the active project never appears.
- When a project is set, everything the owner sends from the session belongs to that project.
- With a project set, no message of another project appears and a message the owner sends belongs to the active project.
- Starting in a folder inside an attached repository, or choosing the project explicitly, restricts the displayed messages to that project, and afterwards a message of another project does not appear.

### 5. No project means everything unfiltered, with no inheritance
- When no project is set by the working folder and none has been chosen in the session, every daemon message from every project is displayed unfiltered, in arrival order and visibly attributable to its own project.
- The session never adopts the current project of the engine as its own, so a session started where no project is determined by folder or by explicit choice is in the no-project mode.
- Changing the project state takes effect for subsequent messages: once a project is set only its messages appear, and once it is cleared all messages appear again.
- With no project set by folder or by explicit choice, messages belonging to several different projects all appear in the session unfiltered and are visibly attributable.
- A session started where no project is determined by folder or by explicit choice does not activate the engine's current project as its own.

### 6. Both behaviours proven in a real terminal session
- Every behaviour above is also observable in a real terminal session of the installed client talking to the real engine, and that session fails when question delivery or project filtering regresses.
- The real-terminal session covering the question forms, the list of pending questions and both project modes completes against the real engine and fails when question delivery or project filtering is broken.

## End-to-end Scope

—

## Scope Boundaries

- Presenting a pending question with its predefined options and a separate free-text answer entry.
- Delivering exactly the chosen option or exactly the typed answer to the asking agent for a single-answer question.
- Presenting a question that accepts several answers with individually selectable options plus the typed form, and delivering exactly the selected options together with any typed answer.
- Presenting several pending questions together as an ordered list the owner works through, each leaving the list once answered.
- Showing only the messages of the set project, and attributing everything the owner sends to it.
- Showing every daemon message from every project unfiltered when no project is set.
- Removing project inheritance from the engine.
- Proving both behaviours in a real terminal session of the installed client against the real engine.
- Redesigning the client's look, colours, logo or the compact working-state section.
- Terminal resizing, pasted text and slash-command entry, which are separate items of the same request.
- Implementing engine commands inside the client instead of forwarding them.
- Building a general interview framework beyond a pending question, its options, its typed answer, several answers and a list of pending questions.
- Changing how releases are audited or published.
- Reworking the escalated unrelated changes.

## Risks

- An incoming question may not reliably indicate whether it accepts one answer or several, so one form could stand in for the other.
- Question handling may be confused with the engine's approval and staging gates, so a gate could be answered as if it were an agent question.
- Delivering a multiple-answer submission may become ambiguous when both options and typed text are present, or when a typed answer follows an option choice.
- A question may arrive while another is being answered, and the list of pending questions could lose or duplicate an entry.
- A daemon message may not identify its project, which would weaken strict filtering in project mode or let another project's message through.
- If a needed decision does not reach the session as a pending question, or daemon messages carry no project identity, the client alone cannot prove the behaviour and the task cannot be completed on its own.
- A single long real-terminal session covering the question forms and both project modes may become slow or flaky and hide a real regression.

## Open Questions

- None.

## Assumptions

- In a single-answer question, choosing a predefined option replaces a typed answer and submitting typed text replaces the option choice, so exactly one decision is delivered.
- In a question that accepts several answers, a typed answer coexists with the selected options and the submission carries both.
- The owner may answer with typed text alone, with options alone, or with both where several answers are allowed.
- Answers to several pending questions are collected one question at a time, and the asking agent continues once every pending question of that delivery has been answered.
- An answered question is no longer shown as pending, and a later question appears as a new pending question.
- The planner and the product agent are the agents permitted to ask in this release; other agents can be granted the mechanism later without a client change, so the session relies on an agent's question arriving as a pending question rather than inventing one.
- In project mode, a message not identified as belonging to the active project is treated as foreign and is not shown.
- The no-project mode is reached by starting where no project is determined by the folder and by clearing an explicitly chosen project in the session.
- In the unfiltered mode each message visibly identifies its own project so the owner can tell projects apart.
- An agent needing a decision already reaches the session as a pending question and daemon messages already identify their project; only the client's presentation, answering and filtering are in this task.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — First specification of the question surface and the two project modes for the Forgel Code client.
- 1.1.0 — Grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each, and removed implementation details from every requirement, acceptance criterion, constraint, goal, user story, risk and assumption.
- 1.2.0 — Gave every work package an explicit title.


## Summary

Delivered the remaining gap of this task: the unfiltered no-project mode now shows every daemon message visibly attributable to the project that reported it, and the multi-answer question form is proven to deliver typed text alone.

What the client does now:
- With no project set, every text message the daemon reports is written under the name of its own project (`[acme] …`), in arrival order, whether the message names its project as a key or as a project object. Messages of different projects never join into one row, while the pieces of one project's answer still join under a single name, so streaming stays readable.
- A message that names no project keeps being shown exactly as the engine gave it (engine contract: an unplaced message is shown as given).
- With a project set, the shown messages belong to that project, so none is labelled; messages of another project remain hidden and everything the owner sends keeps carrying the active project key.
- This is presentation only: reading a message's project still selects nothing, changes nothing and never becomes the session's project.

Already present and verified unchanged by this attempt (prior work in this release): the question surface with options, free-text entry, single-answer delivery, checkbox multi-select delivering selections plus typed text, the ordered list of pending questions, per-question delivery to the asking agent, project resolution from the folder with no inheritance from the engine, strict filtering in project mode and the unfiltered state read.

Testing:
- Added unit tests for the attribution behaviour at session level (messages of two projects, project-object form, active-project suppression, unlabelled message, attribution after clearing the project), at composition level and on the incremental terminal painter, plus a test that a multi-answer question with no option ticked delivers only the typed text.
- Ran `python3 -m unittest tests.test_project tests.test_questions` (111 tests, OK) and, for regression on the touched rendering paths, tests.test_screen, tests.test_regions, tests.test_display, tests.test_conversation, tests.test_retained_text, tests.test_session_stream, tests.test_interactive, tests.test_slash, tests.test_paste, tests.test_work_section, tests.test_live_work, tests.test_idle_session, tests.test_redraw_scope — all OK. The real-terminal end-to-end session named by the specification lives outside this repository (End-to-end Scope is empty for this task); no end-to-end command was added to the task test command.
- README's Active project section now states the visible attribution of the unfiltered mode.; reverted temporary files: .tmp_probe/ledger.sqlite3

## Files Changed

- `README.md`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/test_project.py`
- `tests/test_questions.py`
- `tests/test_release_audit_session.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_project", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project.MessageModeTest", "tests.test_questions.MultipleAnswerTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project.MessageSurfaceTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project.MessageSurfaceTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_display", "tests.test_conversation", "tests.test_retained_text"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_session_stream", "tests.test_interactive"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project.MessageModeTest", "tests.test_project.MessageSurfaceTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_slash", "tests.test_paste", "tests.test_work_section", "tests.test_live_work", "tests.test_idle_session", "tests.test_redraw_scope"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_questions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_questions"]` → exit 0

## Final Test Output

```
...............................................................................................................
----------------------------------------------------------------------
Ran 111 tests in 231.613s

OK

```

## Actions

- read_files: 3 file(s) — These are the core client modules for the session, questions and project state.
- search_files: question|Question|QUESTION @ forgel_code — Locate existing question handling in the client.
- search_files: def |^class  @ forgel_code/interactive.py — List the module's structure to find where behaviours live.
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_project', '-v'] — Check the existing question and project tests' state.
- read_file: tests/test_questions.py — Understand the expected question surface behaviour.
- search_files: project|Project @ forgel_code/stream.py — Check whether the daemon stream carries project identity and filtering.
- search_files: def test_|class .*Test @ tests/test_session_stream.py — See what streaming behaviour is already covered.
- search_files: \.projects|project_label|attribut @ forgel_code/interactive.py — Find how streamed messages are filtered and labelled by project.
- read_file: forgel_code/interactive.py — Read the event display and project filter logic.
- bash: grep -rn "attribut\|projects" tests/test_project.py | head -60 — See existing test coverage for message attribution.
- bash: grep -rn "project" forgel_code/screen.py | head -40; echo ---; grep -rn "append_text\|def add_answer\|def append" forgel_code/screen.py | head -40 — Check whether the screen layer can label a message with its project.
- search_files: attribut|projects|message_shown @ tests/test_project.py — Check existing coverage for per-project attribution of messages.
- search_files: def append_text|def add_answer|project @ forgel_code/screen.py — Check whether the screen layer can carry a per-message project label.
- read_file: tests/test_project.py — Read the message-mode tests to know the existing contract.
- search_files: messages @ forgel_code/interactive.py — Find where daemon messages are read and rendered.
- read_file: forgel_code/interactive.py — Read how daemon messages are collected and filtered.
- search_files: projects|messages @ docs/engine-contract.md — Derive the engine contract for daemon messages and project identity.
- read_file: docs/engine-contract.md — Read the project listing and message contract.
- search_files: messages|projects @ tests/stub_engine.py — See how the stub exposes daemon messages and project listings.
- read_file: tests/stub_engine.py — Read the stub engine to see the interface it emulates.
- read_file: tests/test_project.py — Read the fake engine harness of the project tests.
- search_files: class .*Test|    def test_ @ tests/test_questions.py — List all question tests to spot uncovered requirements.
- read_file: forgel_code/screen.py — Understand the composition/block model for adding project attribution.
- search_files: kind == TEXT|item_display|def block_lines|def items_lines @ forgel_code/screen.py — Learn how text items render so attribution can be added cleanly.
- read_file: forgel_code/screen.py — Read the item rendering to see where a project attribution line fits.
- search_files: daemon_seen|show_daemon_messages|message_from|project_message @ forgel_code/interactive.py — Check all display paths for daemon messages and any project label.
- read_file: forgel_code/interactive.py — Read the daemon message display and following code.
- read_file: forgel_code/interactive.py — Read the question answering/submission code to check the multi-select typed-only path.
- read_file: forgel_code/screen.py — Check the second rendering path for text items.
- read_file: forgel_code/screen.py — Read reply_lines and helpers used for text rendering.
- read_file: forgel_code/screen.py — Check line separation between consecutive text items in the terminal painter.
- search_files: LINK|link @ forgel_code/markup.py — Check whether a bracketed project label would be parsed as markdown link syntax.
- read_file: forgel_code/markup.py — Confirm what counts as a markdown link, to pick a safe label form.
- read_file: tests/test_questions.py — Read the stream test harness to write new tests consistently.
- read_file: tests/test_questions.py — Read the multi-select answer tests to add the typed-only case.
- read_file: tests/test_project.py — Read the PlaceCase harness to add new message-mode tests.
- search_files: item_lines\(|def frame|class Item|class LogPainter|def lines\( @ forgel_code/screen.py — Confirm every rendering path for text items.
- read_file: forgel_code/screen.py — Find the constants area for the new label mark.
- read_file: forgel_code/screen.py — Read the action marker constant area.
- edit_file: forgel_code/screen.py — Add the marker used to attribute a message to its project.
- edit_file: forgel_code/screen.py — Keep text of one project apart from another's and label it.
- edit_file: forgel_code/interactive.py — Attribute streamed messages to their project in the unfiltered mode.
- read_file: tests/test_project.py — Read the end of the message-mode tests to append new ones.
- edit_file: tests/test_project.py — Add tests for the visibly attributable unfiltered messages.
- edit_file: tests/test_questions.py — Cover the typed-answer-only case of a multi-select question.
- run: ['python3', '-m', 'unittest', 'tests.test_project.MessageModeTest', 'tests.test_questions.MultipleAnswerTest', '-v'] — Verify the new behaviours and the new tests.
- read_file: tests/display.py — See the terminal-display harness for a screen-level attribution check.
- search_files: Display\(|ScreenPainter\( @ tests/test_display.py — Find how a terminal screen test is set up.
- search_files: ScreenPainter\( @ tests/test_regions.py — Find a test that drives the real screen painter to reuse its pattern.
- read_file: tests/test_regions.py — Read the terminal painter test pattern to add a screen-level attribution test.
- search_files: Composition\(|def shown|def draw @ tests/test_screen.py — Find the composition test conventions.
- read_file: tests/test_screen.py — Read the composition test fixture and helpers.
- read_file: forgel_code/screen.py — Check which labels frame() requires.
- edit_file: tests/test_project.py — Add composition-level attribution tests for the two project modes.
- edit_file: tests/test_project.py — Import the screen module used by the new composition tests.
- run: ['python3', '-m', 'unittest', 'tests.test_project.MessageSurfaceTest', '-v'] — Verify the composition-level attribution tests.
- edit_file: tests/test_project.py — Prove the incremental terminal drawing shows the attribution too.
- edit_file: tests/test_project.py — Import the terminal display used by the painter test.
- run: ['python3', '-m', 'unittest', 'tests.test_project.MessageSurfaceTest', '-v'] — Check the terminal painter attribution test.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_regions', 'tests.test_display', 'tests.test_conversation', 'tests.test_retained_text'] — Check the screen/composition tests against the append_text change.
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_session_stream', 'tests.test_interactive'] — Check the question and stream tests against the change.
- run: ['python3', '-m', 'unittest', 'tests.test_project'] — Run the whole project-mode test module including the new tests.
- search_files: project @ README.md — Check whether the README describes the two project modes.
- read_file: README.md — Read the Active project section to keep the documented behaviour accurate.
- edit_file: README.md — Document the visible project attribution of the unfiltered mode.
- edit_file: README.md — Tighten the documented wording.
- read_file: README.md — Verify the edited README paragraph reads correctly.
- edit_file: tests/test_project.py — Cover the project-object form of the message identity.
- run: ['python3', '-m', 'unittest', 'tests.test_project.MessageModeTest', 'tests.test_project.MessageSurfaceTest', '-v'] — Run the full message-mode and surface tests.
- run: ["python3", "-m", "unittest", "tests.test_slash", "tests.test_paste", "tests.test_work_section", "tests.test_live_work", "tests.test_idle_session", "tests.test_redraw_scope"] — Check other modules that render agent text for regressions.
- run: ['python3', '-m', 'unittest', 'tests.test_slash', 'tests.test_paste', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_idle_session', 'tests.test_redraw_scope'] — Check other modules that render agent text for regressions.
- read_file: forgel_code/screen.py — Review the new append_text implementation.
- read_file: forgel_code/interactive.py — Review the new message_source and on_event code.
- search_files: append_text\( @ forgel_code — Confirm every caller passes the new argument deliberately.
- read_file: forgel_code/interactive.py — Check the non-streamed final answer path for project identity.
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_questions'] — Final run of the modules carrying the task's tests.
