# Agent Run: Keep a sent message visible until the work output for it appears

- Task: `20261227174240_keep-a-sent-message-visible-until-the-wo`
- Status: `done`
- Repository: `code`
- Steps: 89
- Finished: 2026-12-27T19:31:29+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Waiting messages are drawn in full in the existing live part above the input window until their request starts, then take their normal place in the conversation journal; no new screen region is added.
- The existing shortened accepted notice in the working state and the compact two-row section stay as they are, as required by the non-goals.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 89
- Estimated input tokens (all calls): 10990467
- Provider input/output tokens: 13695545 / 66404
- Provider cache hit/miss tokens: 13512192 / 183353
- Estimated prompt at the end: 195476 tokens
- State: not needed

## Specification (`docs/program/specs/20261227174240_keep-a-sent-message-visible-until-the-wo.md`)

# Task Spec: Keep a sent message visible until the work output for it appears

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep a sent message visible until the work output for it appears |
| Project | — |
| Task | `20261227174240_keep-a-sent-message-visible-until-the-wo` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T17:42:41+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In Forgel Code the owner types a message and presses Enter, and the message vanishes from the screen for a while: the input window is cleared at once, and the message does not appear anywhere until the session actually starts the request for it — which happens only after any answer already in progress has finished. For that whole interval, while the request waits its turn, is handed over and is being started, the message is not on screen, which makes the owner believe it was lost.

**Outcome:** A message sent in Forgel Code is on screen at the moment it is sent and stays on screen without interruption until the work output produced for that request appears — through waiting behind an earlier request, through the handover to the engine and through the start of work on it. Several messages sent in a row keep their order and each stays visible until its own output appears; a message is never removed because its request failed, was refused or was interrupted; the session shows one owner message per send and the text that reaches the engine is exactly what the owner typed.

## Product Intent

The owner wants Forgel Code to be a trustworthy live window into the work: what the owner types never vanishes into nothing. The sent message must be visible continuously from the moment it is sent until the work output for it appears, so the owner never has to doubt that a message was taken.

## User Experience

The owner works in Forgel Code in a real terminal. The owner types a message and presses Enter: the input window is cleared and the message appears at once in the session as the owner's own message, in full. If an agent is still answering the previous request, the sent message stays visible while it waits its turn, while it is handed to the engine and while the engine starts work on it. It stays there, unchanged, while the work state redraws, while the current-action indicator moves, while a question arrives, while the task list opens or closes, while the window is resized and while the owner types the next message. It is still there when its answer, its actions, a question, a failure statement or an interruption notice appears.

## Roadmap

—

## Goals

- The owner's sent message stays visible without any gap from the moment it is sent until the work output for it appears.
- A message waiting behind an earlier request, a handover to the engine or the start of work on it is visible the whole time.
- Every message sent before earlier requests finish stays visible in the order sent, and its message stays on screen together with a failure or interruption outcome.
- The session shows one owner message per send, sends the typed text unchanged, and keeps its instructions truthful about this behaviour.

## Non-Goals

- Changing the engine, its published contract or the order in which the engine takes owner messages; the engine already receives the request as it is sent today
- Changing the stages, gates or release policy of the work itself
- Re-opening the typing-latency, terminal-selection or redrawing requirements already delivered for the client; they stay in force and are not the subject of this task
- Adding a new screen region, a new client surface, a new repository or a new messaging channel
- Changing the compact two-row working-state section or the accepted notice the session already shows while it is busy

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-156: A message sent in Forgel Code must stay continuously visible; it must not disappear while the engine accepts it or starts work on it. | Owner message, item 1 (current request) |
| — | D-162: Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | Owner message, opening paragraph (current request) |
| — | D-002 / D-119: Forgel Code is a thin window over the engine and imports nothing from the engine; model access, sandbox, checks, review and release approval stay in the engine. | Product decisions from the owner messages on splitting the client into its own repository |
| — | D-028 / D-032: The working-state section beside the input window is at most two rows. | Owner remarks on the Forgel Code screen |
| — | D-018 / D-051 / D-122: Real-terminal end-to-end verification is mandatory, must fail on regression, uses no stub or simulated input, and every scenario has a deterministic verifiable outcome. | Owner messages on terminal usability, real-terminal verification and the binding end-to-end rules |
| — | D-070: The session shows a persistent, live-updating indicator of the current action while a request is processed. | Owner message, item 5 of the live-visibility remarks |
| — | D-123: Automated checks that read documentation are forbidden; documentation correctness is established by review of the text. | Owner messages on the rule prohibiting documentation checks |

## Functional Requirements

- **FR-1**: WP1-R0: When the owner sends a message, the message is on the session's screen at that moment, in full, and remains on screen continuously until the work output produced for that request appears; there is no interval in which the sent message is absent from the screen.
- **FR-2**: WP1-R1: That continuity holds while the request waits its turn because an earlier request is still producing its answer, while the request is handed over, and while work starts on it; the waiting message is shown in full and not merely as a shortened or abbreviated notice.
- **FR-3**: WP1-R2: The work output of a request is the first thing the session shows for that request: answer text, an entry of an action the agent took, a question the agent asks while handling it, or a statement that the request ended without an answer because it failed or was interrupted.
- **FR-4**: WP1-R3: Screen activity between sending and the output — redrawing of the working state, updates of the current-action indicator, incoming questions, opening or closing the task list or a task's detail, window resizing, periodic state reads, and characters typed in the input window — never removes, hides, shortens or replaces the visible sent message.
- **FR-5**: WP2-R0: Several messages sent before earlier requests have finished are each on screen from their own sending moment until their own work output appears, in the order in which they were sent.
- **FR-6**: WP2-R1: A request that produces no answer text — refused, failed because the engine or the model is unavailable, or interrupted before any output — leaves its message on screen together with that outcome; a message is never removed because its request ended badly.
- **FR-7**: WP2-R2: A message the session handles as a command or as a session action stays visible on the same terms from its sending moment until its output appears.
- **FR-8**: WP3-R0: Each sent message appears exactly once as the owner's own message in the conversation: it is not shown twice when the request starts, it is not duplicated, and it remains part of the conversation after its output appears.
- **FR-9**: WP3-R1: Sending clears the input window as it does today; the sent message is no longer held in the input window while it waits for its turn.
- **FR-10**: WP3-R2: The request that reaches the engine is unchanged: the typed text travels once, unaltered, and the earlier turns carried with it are exactly the turns that came before that message — a message still waiting its turn is never carried as an earlier turn of its own request or of any other request.
- **FR-11**: WP3-R3: The client's user documentation states that a sent message stays visible from the moment it is sent until its answer appears, and no part of that documentation still describes the sent message vanishing while it waits.

## User Stories

- As the owner, I want the message I just sent to stay on screen so that I know it was not lost while the session is busy with an earlier request.
- As the owner, I want my message to remain visible while it waits its turn and while work on it starts, so that no part of the wait looks like the message disappeared.
- As the owner, I want several messages I send in a row to stay visible in the order I sent them, each until its own answer appears.
- As the owner, I want my message to stay on screen with the reason when the request fails or is interrupted, so that I can see what I asked and what happened to it.
- As the owner, I want the message that reaches the engine to be exactly what I typed, so that showing it differently never changes my request.

## Acceptance Criteria

- **AC-1**: WP1-A0 (judged by the repository test gate): in a session whose request is answered only after a delay, the sent message text is on the session screen at the moment of sending and at every sampled moment until the first output of that request appears; no sample lacks it.
- **AC-2**: WP1-A1 (judged by the repository test gate): with an earlier request still producing its answer, a message sent meanwhile is on screen at its sending moment and stays there through the wait, the handover and the start of its own request until its own output appears, while the working state redraws, the current-action indicator updates, a state read runs, a question arrives, the window is resized and characters are typed into the input window.
- **AC-3**: WP1-A2 (judged by the declared real-terminal end-to-end scenario named below): in a real terminal window one Enter sends the typed message, the input window is cleared and the reply appears in the session.
- **AC-4**: WP2-A0 (judged by the repository test gate): two messages sent before the first request's answer appears are both on screen from their sending moments, in the order sent, and each stays visible until its own output appears.
- **AC-5**: WP2-A1 (judged by the repository test gate): a request that fails because the engine or the model is unavailable, one that is refused, and one that is interrupted before any output each leave their message on screen together with the failure or interruption statement.
- **AC-6**: WP2-A2 (judged by the repository test gate): a message sent as a command the session handles stays on screen from sending until its output appears.
- **AC-7**: WP3-A0 (judged by the repository test gate): one sent message produces exactly one owner message in the conversation, is not duplicated when the request starts, and remains in the conversation after the output appears.
- **AC-8**: WP3-A1 (judged by the repository test gate): the input window is empty immediately after sending, the text that reaches the engine is the typed message unaltered and once, and the earlier turns carried with it are the turns that came before it, with the existing conversation-context expectations remaining green.
- **AC-9**: WP3-A2 (judged by review of the documentation text): the client's user documentation states that a sent message stays visible from sending until its answer appears and contains no text describing the message disappearing while it waits.

## Work Packages

### 1. A sent message stays on screen from sending until its output appears
- WP1-R0: When the owner sends a message, the message is on the session's screen at that moment, in full, and remains on screen continuously until the work output produced for that request appears; there is no interval in which the sent message is absent from the screen.
- WP1-R1: That continuity holds while the request waits its turn because an earlier request is still producing its answer, while the request is handed over, and while work starts on it; the waiting message is shown in full and not merely as a shortened or abbreviated notice.
- WP1-R2: The work output of a request is the first thing the session shows for that request: answer text, an entry of an action the agent took, a question the agent asks while handling it, or a statement that the request ended without an answer because it failed or was interrupted.
- WP1-R3: Screen activity between sending and the output — redrawing of the working state, updates of the current-action indicator, incoming questions, opening or closing the task list or a task's detail, window resizing, periodic state reads, and characters typed in the input window — never removes, hides, shortens or replaces the visible sent message.
- WP1-A0 (judged by the repository test gate): in a session whose request is answered only after a delay, the sent message text is on the session screen at the moment of sending and at every sampled moment until the first output of that request appears; no sample lacks it.
- WP1-A1 (judged by the repository test gate): with an earlier request still producing its answer, a message sent meanwhile is on screen at its sending moment and stays there through the wait, the handover and the start of its own request until its own output appears, while the working state redraws, the current-action indicator updates, a state read runs, a question arrives, the window is resized and characters are typed into the input window.
- WP1-A2 (judged by the declared real-terminal end-to-end scenario named below): in a real terminal window one Enter sends the typed message, the input window is cleared and the reply appears in the session.

### 2. Queued messages, failed or interrupted requests and forwarded commands keep their message visible
- WP2-R0: Several messages sent before earlier requests have finished are each on screen from their own sending moment until their own work output appears, in the order in which they were sent.
- WP2-R1: A request that produces no answer text — refused, failed because the engine or the model is unavailable, or interrupted before any output — leaves its message on screen together with that outcome; a message is never removed because its request ended badly.
- WP2-R2: A message the session handles as a command or as a session action stays visible on the same terms from its sending moment until its output appears.
- WP2-A0 (judged by the repository test gate): two messages sent before the first request's answer appears are both on screen from their sending moments, in the order sent, and each stays visible until its own output appears.
- WP2-A1 (judged by the repository test gate): a request that fails because the engine or the model is unavailable, one that is refused, and one that is interrupted before any output each leave their message on screen together with the failure or interruption statement.
- WP2-A2 (judged by the repository test gate): a message sent as a command the session handles stays on screen from sending until its output appears.

### 3. One message per send, an unchanged request and truthful instructions
- WP3-R0: Each sent message appears exactly once as the owner's own message in the conversation: it is not shown twice when the request starts, it is not duplicated, and it remains part of the conversation after its output appears.
- WP3-R1: Sending clears the input window as it does today; the sent message is no longer held in the input window while it waits for its turn.
- WP3-R2: The request that reaches the engine is unchanged: the typed text travels once, unaltered, and the earlier turns carried with it are exactly the turns that came before that message — a message still waiting its turn is never carried as an earlier turn of its own request or of any other request.
- WP3-R3: The client's user documentation states that a sent message stays visible from the moment it is sent until its answer appears, and no part of that documentation still describes the sent message vanishing while it waits.
- WP3-A0 (judged by the repository test gate): one sent message produces exactly one owner message in the conversation, is not duplicated when the request starts, and remains in the conversation after the output appears.
- WP3-A1 (judged by the repository test gate): the input window is empty immediately after sending, the text that reaches the engine is the typed message unaltered and once, and the earlier turns carried with it are the turns that came before it, with the existing conversation-context expectations remaining green.
- WP3-A2 (judged by review of the documentation text): the client's user documentation states that a sent message stays visible from sending until its answer appears and contains no text describing the message disappearing while it waits.

## End-to-end Scope

—

## Scope Boundaries

- Continuous visibility of a sent message in the Forgel Code session, from sending until the work output for that request appears
- Visibility of the message while it waits behind an earlier request, while the request is handed over and while work on it starts
- Visibility of every message sent before earlier requests finish, in the order sent
- Visibility of the message together with the outcome when the request fails, is refused or is interrupted
- Keeping the conversation content, the request sent to the engine and the user documentation consistent with the new visibility
- Changing the engine, its published contract or the order in which the engine takes owner messages; the engine already receives the request as it is sent today
- Changing the stages, gates or release policy of the work itself
- Re-opening the typing-latency, terminal-selection or redrawing requirements already delivered for the client; they stay in force and are not the subject of this task
- Adding a new screen region, a new client surface, a new repository or a new messaging channel
- Changing the compact two-row working-state section or the accepted notice the session already shows while it is busy

## Risks

- Showing the owner's message while an earlier answer is still being written can interleave it into an answer that is still growing and break the once-and-in-order writing of session output, its scrollback, selection or copying; the existing terminal behaviour must stay intact.
- Adding the message to the conversation at send time can carry the waiting message into the earlier turns of its own request or of another queued request, duplicating it in what the engine receives and breaking the existing conversation-context expectations.
- A redraw-heavy way of showing the waiting message can reintroduce input lag or repaint artifacts that earlier owner observations rejected.
- If the release's later task does not add the real-terminal scenario for this behaviour, the continuity would be proven only by the client's own checks and could regress unnoticed in a real terminal window.

## Open Questions

- None.

## Assumptions

- Where on the screen the waiting message is drawn is a presentation choice of the work; the requirement is only that the message is visible in full without interruption, and showing only the shortened accepted notice the session already gives does not satisfy it.
- Today the owner's message becomes part of the conversation only when the session starts the request for it; the gap between sending and starting is the defect this task removes.
- This behaviour is proven here by the client's own checks; the declared real-terminal scenario that proves continuous visibility in a real terminal window is added by another task of the same release, and this task keeps the existing declared real-terminal send scenario passing.
- A request whose answer carries no text still has an output once the session shows that the request ended and with what outcome.
- A message held back because a proposal waits for the owner's decision or a question waits for the owner's answer is not sent at all and stays in the input window; that case is unchanged and outside this task.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- README.md

## Revision History

- 1.0.0 — initial specification of the task: a message sent in Forgel Code stays visible continuously until the work output for it appears.
- 1.1.0 — requirements and acceptance criteria grouped into three cohesive work packages with integer indices; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; documentation correctness left to review.
- 1.2.0 — work packages carry titles; wording of requirements, acceptance, constraints, goals, risks and assumptions kept to functional behaviour only.


## Summary

A sent message now stays continuously visible from the moment it is sent until the output for its request appears, and the request sent to the engine is unchanged.

What changed:
- The conversation model now marks a sent owner message as waiting while its request is queued. Waiting messages are written in full in the live part of the screen above the input window, in send order, and are never shortened or hidden by working-state redraws, indicator updates, questions, task-view changes, resizes or typing.
- A message sent to a free session is placed directly in the journal at send time, so it is written once and stays in the conversation; a queued message moves from the live waiting area into the journal at the moment its request starts, so there is no frame in which it is absent. Waiting messages remain a suffix of the conversation, are excluded from the transcript until their request starts, and are excluded from the earlier turns carried with any request.
- Requests keep the exact typed text and carry only the turns that came before that message; the input window is cleared as before. Failure, refusal, interruption and forwarded-command paths leave the message on screen with the outcome. The existing accepted notice and compact working-state section are unchanged.
- README now states that a sent message stays visible from sending until its answer appears, including while waiting, and no longer describes it as merely shown pending.

Tests added in `tests/test_sent_message_visible.py` cover: send-time visibility without gaps until output, continuous visibility through all listed screen activities and a resize, two queued messages in order, failure/refusal/interruption with the message retained, a forwarded command, exactly one owner message per send, empty input after send, unchanged request text, and earlier-turn inclusion/exclusion.

Tested with:
- `python3 -m unittest tests.test_sent_message_visible` (8 passed)
- Regression checks: `tests.test_screen`, `tests.test_redraw_scope`, `tests.test_conversation`, `tests.test_session_stream`, `tests.test_questions`, `tests.test_in_flight_indicator`, `tests.test_resize_redraw`, paste/send suites and `tests.test_paste.RealTerminalPasteTest` (all passed).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/test_sent_message_visible.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_session_stream", "tests.test_redraw_scope", "tests.test_conversation", "tests.test_in_flight_indicator", "tests.test_paste"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_sent_message_visible"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_sent_message_visible"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sent_message_visible", "tests.test_screen", "tests.test_redraw_scope", "tests.test_conversation", "tests.test_session_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_in_flight_indicator", "tests.test_resize_redraw"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste.PasteFillsTheInputWindowTest", "tests.test_paste.SendByTheOwnerTest", "tests.test_paste.TypingStaysAsItWasTest", "tests.test_paste.PasteWhileAReplyArrivesTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste.RealTerminalPasteTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sent_message_visible"]` → exit 0

## Final Test Output

```
running tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output", "type": "test_start"}
passed tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output (0.483s)
FORGEL_TEST_EVENT {"duration": 0.482623, "status": "passed", "test": "tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure", "type": "test_start"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure (0.075s)
FORGEL_TEST_EVENT {"duration": 0.07457, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears", "type": "test_start"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears (1.100s)
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal
FORGEL_TEST_EVENT {"duration": 1.100407, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068338, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal", "type": "test_finish"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075122, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order", "type": "test_start"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order (1.488s)
FORGEL_TEST_EVENT {"duration": 1.488387, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output", "type": "test_start"}
running tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output
passed tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output (0.875s)
FORGEL_TEST_EVENT {"duration": 0.874517, "status": "passed", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output", "type": "test_finish"}
running tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity", "type": "test_start"}
passed tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity (1.906s)
FORGEL_TEST_EVENT {"duration": 1.905861, "status": "passed", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity", "type": "test_finish"}

----------------------------------------------------------------------
Ran 8 tests in 6.071s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 8, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: submit|send_message|on_submit|pending @ forgel_code — Locate message send flow in client
- read_file: forgel_code/session.py — Read session implementation
- search_files: def submit|def _send|def send|queued|inbox|queue|owner|user_message|add_turn|conversation|history @ forgel_code/interactive.py — Locate submit/queue/transcript logic in interactive.py
- read_file: forgel_code/interactive.py — Read submit and surrounding dispatch
- read_file: forgel_code/interactive.py — Read worker start and request processing
- read_file: forgel_code/interactive.py — Read conversation/context handling
- search_files: def add_owner|class Composition|def add_answer|def add\(|def finish|def live|def details_item @ forgel_code — Locate composition class and owner block insertion
- read_file: forgel_code/interactive.py — Read session state setup
- read_file: forgel_code/screen.py — Read Composition class
- read_file: forgel_code/screen.py — Read rest of Composition
- read_file: forgel_code/screen.py — Read journal rendering
- read_file: forgel_code/screen.py — Read screen painter and live region
- read_file: forgel_code/screen.py — Read ScreenPainter live rendering
- read_file: forgel_code/screen.py — Read ScreenPainter paint and live region
- read_file: tests/test_enter_send.py — Inspect existing send tests
- read_file: tests/test_conversation.py — Inspect conversation test expectations
- search_files: vanishes|disappear|sent message|queued|waiting for the engine|accepted @ README.md — Find documentation about sent message visibility
- search_files: queued|while_the_answer|while_answer|behind|second message|two messages|accepted @ tests — Find tests exercising queued messages
- read_file: tests/test_session_stream.py — Read session streaming tests including queued message
- read_file: tests/test_in_flight_indicator.py — Read queued request tests in indicator suite
- read_file: tests/test_retained_text.py — Read retained text tests
- read_file: tests/test_session_stream.py — Read remainder of session stream tests
- read_file: forgel_code/screen.py — Read Composition frame/live_lines
- read_file: forgel_code/screen.py — Read frame and owner_lines
- search_files: def owner_lines|def answer_lines|def item_lines|dialog @ forgel_code/screen.py — Locate owner rendering helpers
- read_file: forgel_code/screen.py — Read owner_lines and conversation rendering
- search_files: def paint\(|def sync_work|def _screen_labels|def show_section|def refresh\( @ forgel_code/interactive.py — Locate paint and screen update methods
- read_file: forgel_code/interactive.py — Read paint and sync_work
- read_file: forgel_code/interactive.py — Read show_section
- search_files: accepted:|state_queued|section_accepted|accepted @ forgel_code/interactive.py — Find the accepted notice for queued messages
- read_file: forgel_code/interactive.py — Read accepted notice in work state
- read_file: forgel_code/interactive.py — Read labels including state and accepted
- read_file: tests/display.py — Inspect terminal display test helper
- read_file: tests/test_in_flight_indicator.py — Read IndicatorCase harness
- read_file: forgel_code/interactive.py — Read resolve and intent kinds
- search_files: ^def resolve|kind.*say|owner.*text @ forgel_code/interactive.py — Locate resolve function
- search_files: owner_lines|"you |you: |dialog @ tests — Find how owner messages are asserted on screen
- search_files: def draw|def _paint_echo|changed_work_rows|redraw_work @ forgel_code/screen.py — Inspect live region draw logic
- read_file: tests/test_paste.py — Read paste display test harness and assertions
- read_file: tests/test_redraw_scope.py — Read redraw scope display harness
- search_files: class Client|def read_until|self.buffer @ tests/test_paste.py — Inspect Client buffer semantics
- search_files: count\(["']you |assertEqual\([^\n]*count\([^\n]*you @ tests — Find raw count assertions on owner messages
- read_file: tests/test_paste.py — Read Client parser/decoder
- search_files: def forward_command|def settle\(|def answer\( @ forgel_code/interactive.py — Locate command forwarding and answer settling
- read_file: forgel_code/interactive.py — Read answer/settle/forward_command
- read_file: forgel_code/interactive.py — Read forward_command implementation
- search_files: \.live\(\)|answer_before\(\)|blocks\[-1\]|blocks\[-2\] @ forgel_code — Find uses of live/answer_before/blocks[-1]
- search_files: \.blocks @ forgel_code/interactive.py — Find composition.blocks uses in session
- search_files: paint_lock @ forgel_code/interactive.py — Find paint_lock usage
- read_file: forgel_code/screen.py — Read live region draw logic
- read_file: forgel_code/screen.py — Read draw redraw logic
- read_file: forgel_code/interactive.py — Read show_failure and notice
- search_files: def notice\( @ forgel_code/interactive.py — Locate notice method
- read_file: forgel_code/interactive.py — Read notice method
- read_file: README.md — Read README section on messages and queued behavior
- search_files: accepted|waits|waiting|input window|sent message|proposal|question|message is accepted|queued @ README.md — Find documentation describing sent message behavior
- search_files: accepted|waiting|queue|sent message|input window @ docs — Find user documentation about sent messages
- read_file: README.md — Read README on regions, input and sending
- search_files: Send|Enter|accepted|next message|answer is arriving @ README.md — Find README send documentation
- read_file: README.md — Read README on sending while an answer arrives
- search_files: clear|empty|pending|shown as|stays @ README.md — Find README statements about sent/pending message display
- read_file: README.md — Read README input section start
- read_file: tests/test_in_flight_indicator.py — Read IndicatorCase terminal session setup
- read_file: tests/stream_engine.py — Read scripted stream engine stub
- read_file: forgel_code/interactive.py — Read session run loop and shutdown handling
- read_file: forgel_code/transcript.py — Inspect transcript sync format
- read_file: forgel_code/screen.py — Read report_action/abandon_actions
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py
- search_files: add_answer\( @ forgel_code — Check add_answer call sites
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_session_stream', 'tests.test_redraw_scope', 'tests.test_conversation', 'tests.test_in_flight_indicator', 'tests.test_paste'] — Run targeted existing tests touching composition and session
- context_page: obs-80 page 10 — See other failures in test run
- search_files: def start_daemon|def response_handler|FORGEL_HOME|ENGINE @ tests/fake_daemon.py — Understand fake daemon harness options
- read_file: tests/test_work_section.py — Inspect another tty session harness option
- read_file: tests/fake_daemon.py — Read fake_daemon start_daemon
- search_files: class DaemonServer|def _dispatch|subprocess|FORGEL_ENGINE @ tests/fake_daemon.py — Understand DaemonServer engine invocation
- read_file: tests/fake_daemon.py — Read DaemonServer init and operations
- read_file: tests/fake_daemon.py — Read DaemonServer dispatch
- search_files: def _env_handler|def _stub_handler @ tests/fake_daemon.py — Find env handler resolution
- read_file: tests/fake_daemon.py — Read _env_handler to see engine stub env routing
- read_file: tests/fake_daemon.py — Read stream handler in fake daemon
- search_files: slash\.|COMMANDS|choice|name=name|forward @ forgel_code/interactive.py — Find typed slash command handling
- read_file: forgel_code/slash.py — Read slash command resolution
- read_file: forgel_code/interactive.py — Read dispatch slash handling
- read_file: forgel_code/commands.py — See forwarded commands
- search_files: def command\( @ forgel_code — Check daemon.command request shape
- read_file: forgel_code/daemon.py — Read daemon.command
- search_files: def _command_answer @ tests/fake_daemon.py — See command response fixture shape
- read_file: tests/fake_daemon.py — Read _command_answer
- read_file: forgel_code/daemon.py — Read rest of daemon.command
- search_files: def reply_text @ forgel_code/interactive.py — See reply_text payload fields
- read_file: forgel_code/interactive.py — Read reply_text
- search_files: def report_question|def refresh\(|def show_state|def show_question @ forgel_code/interactive.py — Locate question and refresh helpers for tests
- read_file: forgel_code/interactive.py — Read report_question behavior
- read_file: forgel_code/terminal.py — Read Terminal size/write behavior
- search_files: class _Request|def output\(|def send_frame|def result\(|def error\(|def need_input @ tests/fake_daemon.py — Check _Request fixture API for custom handler
- read_file: tests/fake_daemon.py — Read _Request methods
- search_files: def clear_questions @ forgel_code/interactive.py — Check clear_questions method signature
- read_file: forgel_code/interactive.py — Read clear_questions
- search_files: "question":|\{"id":.*"options"|question_key @ tests/test_questions.py — Find question data shape used in tests
- write_file: tests/test_sent_message_visible.py — Add tests for sent message visibility requirements
- run: ['python3', '-m', 'unittest', 'tests.test_sent_message_visible'] — Run new sent message visibility tests
- context_page: obs-110 page 2 — See failure details for two tests
- read_file: forgel_code/screen.py — Read question_lines rendering of question data
- read_file: forgel_code/interactive.py — Read show_question surface shape
- search_files: def question_surface|question_key|def question_text|"text" @ forgel_code/interactive.py — Find question normalization helper
- edit_file: tests/test_sent_message_visible.py
- edit_file: tests/test_sent_message_visible.py
- edit_file: tests/test_sent_message_visible.py
- run: ['python3', '-m', 'unittest', 'tests.test_sent_message_visible'] — Rerun new visibility tests after fixes
- edit_file: forgel_code/screen.py
- edit_file: tests/test_sent_message_visible.py
- edit_file: tests/test_sent_message_visible.py
- edit_file: README.md
- read_file: forgel_code/screen.py — Verify live_lines edited code
- read_file: forgel_code/interactive.py — Inspect add_answer call in answer or related method
- run: ['python3', '-m', 'unittest', 'tests.test_sent_message_visible', 'tests.test_screen', 'tests.test_redraw_scope', 'tests.test_conversation', 'tests.test_session_stream'] — Verify new tests and key existing composition/session tests after edits
- search_files: ^class  @ tests/test_paste.py — List paste test classes
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_in_flight_indicator', 'tests.test_resize_redraw'] — Verify live region changes keep question, indicator and resize tests green
- run: ['python3', '-m', 'unittest', 'tests.test_paste.PasteFillsTheInputWindowTest', 'tests.test_paste.SendByTheOwnerTest', 'tests.test_paste.TypingStaysAsItWasTest', 'tests.test_paste.PasteWhileAReplyArrivesTest'] — Verify paste and send behavior remains intact
- run: ['python3', '-m', 'unittest', 'tests.test_paste.RealTerminalPasteTest'] — Verify real-terminal paste/send behavior with the new display path
