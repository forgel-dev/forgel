# Task Review: Deliver the agent question surface and the unfiltered no-project mode in the client

- Task: `20261210193515_deliver-the-agent-question-surface-and-t`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-11T14:00:47+00:00

## Summary

The attributed change delivers the pending-question surface and the unfiltered no-project mode in the Forgel Code client as one coherent change. A question the engine keeps waiting for is now read from the state the engine reports while the owner waits at the prompt, drawn with its prompt, every predefined option with label and description, a distinct free-text entry, a checkbox form for multi-answer questions and an ordered list for several pending questions; each answer is recorded against exactly the question it was given for through the engine's own answer command, so the asking agent continues with that decision. With a project set only that project's messages appear and everything the owner sends belongs to it; with no project set every daemon message appears unfiltered, in arrival order, and is now prefixed with the name of the project that reported it, so messages stay visibly attributable and the engine's current project is never adopted. The real-terminal whole-session proof was extended to leave questions waiting with no request in flight, answer them one by one, mark several entries with typed words and start the work of two projects in a no-project session, and the documented behaviour (README, CHANGELOG, docs/engine-contract.md) is updated consistently with the code. The three test removals are justified as replacements whose behaviour changed (a message naming no project is now shown only with no project set; idle reads are now restricted to what the owner waits for), the replacement scenarios are present, and the change stays a thin UI over the engine with no unrelated files.

## Requirements

- FR-1 A permitted agent's pending question is shown with every predefined option it offers.: pass — Questions read from the engine's reported state render the question text and each option with label and description (screen QUESTION_* marks, interactive question model); covered by tests/test_questions.py and the idle-session and whole-session proofs.
- FR-2 A single-answer question offers a distinct free-text entry.: pass — The question surface draws the options and a separate typed entry; documented in README and exercised in tests.
- FR-3 Choosing a predefined option delivers exactly that option.: pass — Answer recorded against the question that asked it with the engine's answer command; single-answer test asserts only that option travels.
- FR-4 Typed text to a single-answer question delivers exactly that text.: pass — Typed text replaces the option choice for single answers; covered by tests and the real-terminal session.
- FR-5 Multi-answer questions present individually selectable controls.: pass — Checkbox marks ([x]/[ ]) distinguish ticked states without colour; several may be ticked at once.
- FR-6 Multi-answer question offers free-text and one submission delivers selected options plus typed answer.: pass — Confirmed by MultipleAnswerTest, including the added test that typed text with nothing ticked is delivered alone.
- FR-7 Several pending questions are shown together as an ordered list, each leaving once answered.: pass — One ordered list that marks the question being answered and counts the rest; answered questions leave, remaining ones keep order.
- FR-8 The decision reaches the asking agent in the same session; a surface appears only for a posed question.: pass — Only engine-reported pending questions are drawn; delivery happens through the engine's own answer input/command, and approvals are not turned into agent questions.
- FR-9 With a project set only that project's messages appear.: pass — message_shown filters foreign messages in project mode; a message that names no project is now shown only without a project, matching AC-8 wording.
- FR-10 With a project set everything the owner sends belongs to it.: pass — Existing project attribution retained and exercised by test_project.
- FR-11 With no project set every daemon message appears unfiltered, in arrival order, visibly attributable.: pass — message_source prefixes each message with its project name; Composition.append_text joins only same-project text so order and per-project rows are preserved. Covered by the new MessageModeTest and MessageSurfaceTest cases.
- FR-12 The session never adopts the engine's current project.: pass — Unchanged no-inheritance behaviour kept; covered by existing resolution tests and the real-terminal session.
- FR-13 Changing the project state affects subsequent messages.: pass — Clearing the project re-shows all messages under their projects (new test test_clearing_the_project_shows_every_message_under_its_project).
- FR-14 Every behaviour observable in a real terminal session of the installed client against the engine, failing on regression.: pass — The project's real-terminal whole-session proof (installed client on a pty, driven by keystrokes, observed only through the terminal) was extended to the waiting-question list, multi-select with typed words and the two project modes; the project's recorded engine contract and its stand-in remain the only engine channel, consistent with the specification's statement that everything is achievable inside the client repository alone.
- AC-7 Output not posed as a question is never presented as a question surface.: pass — Only question-kind events and engine-reported pending questions create a question surface.
- AC-9 Starting in an attached folder or choosing the project explicitly restricts messages to that project.: pass — Folder resolution and explicit selection retained; a later foreign message does not appear.
- Constraints: thin UI over the engine, no self-decided answers, no approval gates as questions, delivered look preserved, no documentation-reading tests, no other surfaces reworked.: pass — The change only reads engine state and forwards answers; colours, logo, working-state section and framing are untouched; no test reads documentation text; paste, resize and slash work remain separate.
- Documentation states behaviour accurately and consistently.: pass — README project-mode and question sections, the CHANGELOG entries and docs/engine-contract.md are updated to describe the waiting-question state, the answer command, the project report and the per-message project name.
- Test removals carry an allowed justification and the named replacements exist.: pass — The three removals are 'replaced' because the behaviour changed (un-named messages shown only with no project; idle reads narrowed to questions and the daemon report), and the replacement scenarios are present in the attributed change.

## Blocking

- none

## Test Removals

- line:def test_a_message_naming_no_project_is_shown_in_either_mode(self) -> None:
- line:def test_a_message_that_names_no_project_is_shown_as_it_was_given(self) -> None:
- line:def test_an_idle_session_asks_the_engine_for_nothing(self) -> None:

- tests.test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_in_either_mode: replaced -> tests.test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_only_with_no_project
- tests.test_project.MessageModeTest.test_a_message_that_names_no_project_is_shown_as_it_was_given: replaced -> tests.test_project.MessageModeTest.test_a_message_that_names_no_project_shows_with_no_project_set
- tests.test_idle_session.IdleSessionTest.test_an_idle_session_asks_the_engine_for_nothing: replaced -> tests.test_idle_session.IdleSessionTest.test_an_idle_session_reads_only_what_the_owner_waits_for
