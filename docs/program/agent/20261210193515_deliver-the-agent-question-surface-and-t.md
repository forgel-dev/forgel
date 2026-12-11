# Agent Run: Deliver the agent question surface and the unfiltered no-project mode in the client

- Task: `20261210193515_deliver-the-agent-question-surface-and-t`
- Status: `done`
- Repository: `code`
- Steps: 150
- Finished: 2026-12-11T05:01:31+00:00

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
- In project mode a daemon message that names no project is treated as foreign and is not displayed, so exactly two display modes remain: one set project or none.
- With no project set every message is displayed unfiltered, in arrival order, each written under the project that reported it; a message that names no project belongs to none and is shown as the engine gave it in that mode only.
- A question, an action or a proposal is not a project message, so a missing project identity never hides it; only text messages are filtered by project.
- The engine stand-ins used by the client's real-terminal and live-work sessions name the project on the messages a project-scoped request reports, so the agent's answer still appears in project mode; a message deliberately reported with no project stays unplaced and is hidden there.
- The kept conversation of a working place is restored on the next start, so a project-mode assertion starts from a session with no earlier kept turns.

## Test Removals

- tests.test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_in_either_mode: replaced -> tests.test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_only_with_no_project
- tests.test_project.MessageModeTest.test_a_message_that_names_no_project_is_shown_as_it_was_given: replaced -> tests.test_project.MessageModeTest.test_a_message_that_names_no_project_shows_with_no_project_set

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 150
- Estimated input tokens (all calls): 10353043
- Provider input/output tokens: 13258782 / 73518
- Provider cache hit/miss tokens: 13078016 / 180766
- Estimated prompt at the end: 94276 tokens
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

Reworked the client so project mode shows only messages identified as belonging to the active project, closing the reviewer's finding.

What changed in this attempt:
- `InteractiveSession.message_shown` now hides every daemon message that does not name the active project, including one that names no project at all; with no project set nothing is filtered. A question, an action or a proposal is not a project message, so a missing project identity never hides it.
- `README.md` no longer says a message naming no project is shown as given while a project is active; the no-project sentence is scoped to that mode. `docs/engine-contract.md` records that an unplaced message is delivered but is never shown while a project is set.
- `tests/test_project.py`: the test that asserted an unplaced message is shown "in either mode" now asserts it is shown only with no project set, and starts the project-mode session with a fresh kept conversation so a restored turn cannot be mistaken for what this session shows. The no-project rendering test was renamed to say which mode it covers.
- `tests/test_release_audit_session.py`: the real-terminal proof now fails when, with a project set by the owner or taken from the startup folder, a message naming no project appears on screen; its module description states the same.
- `tests/delivery_engine.py` and `tests/test_live_work.py`: the engine stand-ins now name the project on the messages a project-scoped request reports, so the agent's own answer still appears in project mode (two real-terminal and two live-work sessions failed otherwise); the daemon message that deliberately names no project keeps naming none.

Verified: `python3 -m unittest tests.test_project tests.test_questions` (111 tests, green), `python3 -m unittest tests.test_release_audit_session` (13 real-terminal proofs, green), plus `tests.test_live_work`, `tests.test_conversation`, `tests.test_session_stream`, `tests.test_interactive`, `tests.test_cli`, `tests.test_screen`, `tests.test_regions`, `tests.test_display`, `tests.test_retained_text`, `tests.test_actions`, `tests.test_proposal`, `tests.test_paste`, `tests.test_prompt_echo`, `tests.test_minimum_engine`, `tests.test_extras`, `tests.test_no_daemon`, `tests.test_idle_session`, `tests.test_input`, `tests.test_slash`, `tests.test_redraw_scope`, `tests.test_resize_redraw`, `tests.test_cli_extra`, `tests.test_engine_confirmation`, `tests.test_stub_contract`, `tests.test_work_section` — all green.

## Files Changed

- `README.md`
- `docs/engine-contract.md`
- `forgel_code/interactive.py`
- `tests/delivery_engine.py`
- `tests/test_live_work.py`
- `tests/test_project.py`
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
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_questions", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_project.MessageModeTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_conversation", "tests.test_session_stream", "tests.test_interactive", "tests.test_screen", "tests.test_regions", "tests.test_display", "tests.test_retained_text"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_questions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_questions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_stream_engine", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_actions", "tests.test_proposal", "tests.test_paste", "tests.test_prompt_echo", "tests.test_minimum_engine", "tests.test_conversation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli", "tests.test_interactive"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_extras", "tests.test_no_daemon", "tests.test_idle_session", "tests.test_input", "tests.test_slash", "tests.test_redraw_scope", "tests.test_resize_redraw", "tests.test_cli_extra", "tests.test_engine_confirmation", "tests.test_stub_contract"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_questions", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_questions"]` → exit 0

## Final Test Output

```
...............................................................................................................
----------------------------------------------------------------------
Ran 111 tests in 52.735s

OK

```

## Actions

- bash: grep -n "project" forgel_code/interactive.py | head -80 — locate the message filtering logic to change
- bash: grep -rn "as the engine gave it\|unplaced\|as given" README.md forgel_code tests | head -40 — find wording and tests asserting the rejected behaviour
- search_files: project @ forgel_code/interactive.py — locate the message filtering logic
- search_files: as the engine gave it|unplaced|as given @ . — find wording and tests asserting the rejected behaviour
- read_file: forgel_code/interactive.py — read the daemon message handling in project mode
- read_file: forgel_code/screen.py — read the message item handling in the screen
- read_file: README.md — read the README wording about unplaced messages
- read_file: docs/engine-contract.md — read the engine contract statement about unplaced messages
- search_files: message_shown|message_source|unplaced|no project|names no project|as_given|engine gave @ tests — find tests asserting the rejected project-mode behaviour
- read_file: tests/test_project.py — read the message-mode tests in project mode
- read_file: tests/test_release_audit_session.py — read the real-terminal project-mode checks
- search_files: projects|QUESTION|class Event @ forgel_code/stream.py — see how project identity is read from events
- search_files: question|project @ tests/delivery_engine.py — see whether the delivery engine places question events
- read_file: tests/delivery_engine.py — check whether question events carry a project
- read_file: docs/engine-contract.md — read the contract for questions and project identity
- search_files: def report_question|def settle_questions|question_projects|def awaiting|question.*project|project.*question @ forgel_code/interactive.py — see how waiting questions are filtered or placed
- read_file: forgel_code/interactive.py — read question reporting and its project association
- search_files: message_shown|message_source @ . — find all callers of the filter before changing it
- search_files: of no project|no project\" @ tests — list all tests involving an unplaced message
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: tests/test_project.py
- edit_file: tests/test_project.py
- read_file: tests/test_release_audit_session.py — read the surrounding project-mode assertions
- edit_file: tests/test_release_audit_session.py
- edit_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py — check the test module docstring for stale claims
- read_file: README.md — read the no-project README bullet before editing
- edit_file: README.md
- read_file: docs/engine-contract.md — prepare the engine contract wording fix
- edit_file: docs/engine-contract.md
- edit_file: tests/test_release_audit_session.py
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_questions', '-v'] — run the task test command after the filtering change
- search_files: messages @ tests/stub_engine.py — see how the stub reports daemon messages
- search_files: project_names|def _project|PROJECT @ forgel_code/stream.py — check how event projects are derived
- read_file: tests/test_project.py — read the test setup to see which engine stub emits messages
- search_files: messages|project @ tests/stream_engine.py — find the message emission in the stream stub
- read_file: tests/test_project.py — read the stub's say command and message emission
- search_files: "messages"|daemon_messages|\.messages @ forgel_code — find other paths that display daemon messages
- search_files: def project_names @ forgel_code/project.py — read how project names are derived from a payload
- read_file: forgel_code/stream.py — read event construction and project assignment
- read_file: forgel_code/interactive.py — read how daemon messages are read from state
- search_files: append_text @ forgel_code/interactive.py — find every path that appends answer text
- read_file: forgel_code/interactive.py — read the finish handler that appends the answer text
- read_file: forgel_code/interactive.py — read show_daemon_messages
- read_file: forgel_code/interactive.py — read the caller of show_daemon_messages
- read_file: forgel_code/project.py — read project_names derivation
- read_file: forgel_code/stream.py — read the text event classification
- read_file: tests/test_project.py — read run_session to see which session path the test drives
- search_files: on_event|stream.Runner|class InteractiveSession|class .*Session @ forgel_code/interactive.py — confirm which class and callbacks handle events
- read_file: forgel_code/interactive.py — verify the edited filter body
- search_files: retained|journal|restore @ forgel_code/interactive.py — check whether a session restores a previous conversation
- read_file: forgel_code/transcript.py — check whether the session restores a prior conversation into the screen
- search_files: Transcript\( @ forgel_code/interactive.py — find where the transcript directory comes from
- read_file: tests/test_project.py — read the test to add the conversation reset
- edit_file: tests/test_project.py
- run: ['python3', '-m', 'unittest', 'tests.test_project.MessageModeTest', '-v'] — verify the project-mode message filtering tests
- run: ['python3', '-m', 'unittest', 'tests.test_questions'] — verify the question surface still works after the filtering change
- run: ['python3', '-m', 'unittest', 'tests.test_conversation', 'tests.test_session_stream', 'tests.test_interactive', 'tests.test_screen', 'tests.test_regions', 'tests.test_display', 'tests.test_retained_text'] — check neighbouring presentation tests for regressions
- search_files: ^class |    def test_the_project_modes @ tests/test_release_audit_session.py — find the real-terminal test class name
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message', '-v'] — run the real-terminal project-mode proof against the real terminal and engine
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session', '-v'] — run the whole real-terminal proof suite after the filtering change
- read_file: tests/test_release_audit_session.py — read the failing resume test expectations
- read_file: tests/test_release_audit_session.py — read the failing live work test expectations
- read_file: tests/delivery_engine.py — read the delivery engine's session state and emit helper
- read_file: tests/delivery_engine.py — read the delivery engine's request dispatch and session handling
- read_file: tests/delivery_engine.py — read the resume response and how it is placed
- read_file: tests/delivery_engine.py — read the daemon message flow to keep one message unplaced
- edit_file: tests/delivery_engine.py
- edit_file: tests/delivery_engine.py
- edit_file: tests/delivery_engine.py
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message', '-v'] — verify the real-terminal sessions that place their answer text in a project
- search_files: delivery_engine|delivery-engine @ tests — find every test module using the delivery engine I changed
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — confirm the whole real-terminal proof still passes
- read_file: docs/engine-contract.md — check the neighbouring contract text for consistency
- read_file: README.md — refine the no-project wording
- search_files: no project|names no @ CHANGELOG.md — check the changelog for stale claims about unplaced messages
- edit_file: README.md
- read_file: CHANGELOG.md — read the exact changelog fragment to update
- edit_file: CHANGELOG.md
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_questions'] — run the task test command for the final state
- search_files: daemon message|message.*project|project.*message @ README.md — check remaining README statements about project messages
- read_file: tests/test_project.py — review the final test hunks
- read_file: tests/test_project.py — review the renamed no-project test
- edit_file: tests/test_project.py
- edit_file: tests/test_project.py
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_questions'] — re-run the task tests after reordering the helper
- run: ['python3', '-m', 'unittest', 'tests.test_live_work', 'tests.test_stream_engine', 'tests.test_work_section'] — check the work-section and stream modules for regressions
- search_files: PLACE_STUB|project-for|--project|attach\(|DELIVERY_FOLDER_PROJECT|select_project @ tests — find test modules that put a session in a project
- read_file: tests/test_live_work.py — read the live-work stub engine
- read_file: tests/test_live_work.py — read the live-work stub emit and say entry
- read_file: tests/test_interactive.py — read the interactive stub's project handling
- search_files: SESSION_STUB_PROJECT @ tests — find tests that set a project in the interactive stub
- search_files: "kind": "text"|project_of @ tests/stub_engine.py — check the shared stub's streamed text and project handling
- edit_file: tests/test_live_work.py
- edit_file: tests/test_live_work.py
- run: ['python3', '-m', 'unittest', 'tests.test_live_work'] — verify the live-work sessions show their answers in a project
- search_files: "kind": "text" @ tests — find every inline stub that streams text events
- search_files: stream_engine @ tests — find users of the streaming stub
- run: ['python3', '-m', 'unittest', 'tests.test_actions', 'tests.test_proposal', 'tests.test_paste', 'tests.test_prompt_echo', 'tests.test_minimum_engine', 'tests.test_conversation'] — check the streaming-stub sessions for regressions
- search_files: acme @ tests — spot every test module naming a concrete project
- run: ['python3', '-m', 'unittest', 'tests.test_cli', 'tests.test_interactive'] — check the CLI and interactive modules for regressions
- run: ['python3', '-m', 'unittest', 'tests.test_extras', 'tests.test_no_daemon', 'tests.test_idle_session', 'tests.test_input', 'tests.test_slash', 'tests.test_redraw_scope', 'tests.test_resize_redraw', 'tests.test_cli_extra', 'tests.test_engine_confirmation', 'tests.test_stub_contract'] — check the remaining interactive modules for regressions
- edit_file: CHANGELOG.md
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_questions', 'tests.test_live_work'] — final run of the task tests and the live-work sessions
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — final run of the real-terminal proof
