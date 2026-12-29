# Agent Run: Keep a sent message visible until the work output for it appears

- Task: `20261227174240_keep-a-sent-message-visible-until-the-wo`
- Status: `done`
- Repository: `code`
- Steps: 129
- Finished: 2026-12-29T19:37:34+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- When waiting messages exceed the room above the input window, the visible rows keep the suffix nearest the input window (the newest waiting lines) in send order, matching how the frame view trims its head.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 129
- Estimated input tokens (all calls): 13048438
- Provider input/output tokens: 16022967 / 85402
- Provider cache hit/miss tokens: 15736448 / 286519
- Estimated prompt at the end: 76327 tokens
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

Addressed the remaining review defect in the live-region layout. In `forgel_code/screen.py` `_build_region`, waiting owner-message rows are now bounded to the room left above the input window and the two-row block (`limit - INPUT_MIN_ROWS`, keeping the newest rows nearest the input window). This guarantees a queued message longer than the display or several queued messages never make the region taller than the window, never push the input row count negative, and keep the two-row block as exactly two rows directly below the input frame. Added regression tests in `tests/test_sent_message_visible.py` (`BoundedWaitingRowsTest`) covering a single queued message longer than the window and several queued messages, asserting the region stays within the window height, the input frame is whole with the caret inside it, the two-line block stays directly below the input frame, and the display does not scroll.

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
- `["python3", "-m", "unittest", "tests.test_sent_message_visible"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_conversation", "tests.test_session_stream", "tests.test_redraw_scope", "tests.test_in_flight_indicator", "tests.test_questions", "tests.test_resize_redraw", "tests.test_live_work", "tests.test_live_order"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sent_message_visible"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sent_message_visible"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_sent_message_visible"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_sent_message_visible"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_work_block", "tests.test_redraw_scope", "tests.test_resize_redraw", "tests.test_session_stream", "tests.test_conversation", "tests.test_questions", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sent_message_visible"]` → exit 0

## Final Test Output

```
running tests.test_sent_message_visible.BoundedWaitingRowsTest.test_a_queued_message_longer_than_the_window_keeps_the_frame_and_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.BoundedWaitingRowsTest.test_a_queued_message_longer_than_the_window_keeps_the_frame_and_block", "type": "test_start"}
passed tests.test_sent_message_visible.BoundedWaitingRowsTest.test_a_queued_message_longer_than_the_window_keeps_the_frame_and_block (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002358, "status": "passed", "test": "tests.test_sent_message_visible.BoundedWaitingRowsTest.test_a_queued_message_longer_than_the_window_keeps_the_frame_and_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.BoundedWaitingRowsTest.test_several_queued_messages_longer_than_the_window_keep_the_frame_and_block", "type": "test_start"}
running tests.test_sent_message_visible.BoundedWaitingRowsTest.test_several_queued_messages_longer_than_the_window_keep_the_frame_and_block
passed tests.test_sent_message_visible.BoundedWaitingRowsTest.test_several_queued_messages_longer_than_the_window_keep_the_frame_and_block (0.002s)
running tests.test_sent_message_visible.InterleavedEntryTest.test_a_waiting_message_keeps_its_answer_after_interleaved_entries
FORGEL_TEST_EVENT {"duration": 0.0018, "status": "passed", "test": "tests.test_sent_message_visible.BoundedWaitingRowsTest.test_several_queued_messages_longer_than_the_window_keep_the_frame_and_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_a_waiting_message_keeps_its_answer_after_interleaved_entries", "type": "test_start"}
passed tests.test_sent_message_visible.InterleavedEntryTest.test_a_waiting_message_keeps_its_answer_after_interleaved_entries (0.064s)
running tests.test_sent_message_visible.InterleavedEntryTest.test_an_entry_written_before_the_request_starts_keeps_the_session_live
FORGEL_TEST_EVENT {"duration": 0.06429, "status": "passed", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_a_waiting_message_keeps_its_answer_after_interleaved_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_an_entry_written_before_the_request_starts_keeps_the_session_live", "type": "test_start"}
passed tests.test_sent_message_visible.InterleavedEntryTest.test_an_entry_written_before_the_request_starts_keeps_the_session_live (0.378s)
FORGEL_TEST_EVENT {"duration": 0.378073, "status": "passed", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_an_entry_written_before_the_request_starts_keeps_the_session_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_the_placed_answer_survives_an_entry_written_after_the_message", "type": "test_start"}
running tests.test_sent_message_visible.InterleavedEntryTest.test_the_placed_answer_survives_an_entry_written_after_the_message
passed tests.test_sent_message_visible.InterleavedEntryTest.test_the_placed_answer_survives_an_entry_written_after_the_message (0.063s)
running tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output
FORGEL_TEST_EVENT {"duration": 0.063383, "status": "passed", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_the_placed_answer_survives_an_entry_written_after_the_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output", "type": "test_start"}
passed tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output (0.477s)
FORGEL_TEST_EVENT {"duration": 0.477386, "status": "passed", "test": "tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure", "type": "test_start"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure (0.068s)
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears
FORGEL_TEST_EVENT {"duration": 0.067998, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears (1.077s)
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal
FORGEL_TEST_EVENT {"duration": 1.077043, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal (0.068s)
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption
FORGEL_TEST_EVENT {"duration": 0.068439, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06481, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order", "type": "test_start"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order (1.495s)
running tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output
FORGEL_TEST_EVENT {"duration": 1.494914, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output", "type": "test_start"}
passed tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output (0.875s)
FORGEL_TEST_EVENT {"duration": 0.874666, "status": "passed", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity", "type": "test_start"}
running tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity
passed tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity (2.912s)
FORGEL_TEST_EVENT {"duration": 2.911757, "status": "passed", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity", "type": "test_finish"}

----------------------------------------------------------------------
Ran 13 tests in 7.548s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 13, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: def _build_region|waiting|owner_rows|input_rows|height @ forgel_code/screen.py — Locate the region builder and waiting-row handling
- read_file: forgel_code/screen.py — Read Composition waiting-lines implementation
- read_file: forgel_code/screen.py — Read the live lines/region layout helpers
- read_file: forgel_code/screen.py — Read _build_region and surrounding paint logic
- read_file: forgel_code/screen.py — Read _build_region in full
- read_file: tests/test_sent_message_visible.py — Read existing tests for sent message visibility
- read_file: tests/test_sent_message_visible.py — Read rest of test file
- read_file: tests/test_sent_message_visible.py — Read rest of test file
- read_file: tests/test_sent_message_visible.py — Read the tail of the test file
- search_files: def block_lines|BLOCK_ROWS =|INPUT_MIN_ROWS|MAX_INPUT_ROWS @ forgel_code/screen.py — Check block_lines and constants
- search_files: def _paint_full|_build_region|_paint_echo @ forgel_code/screen.py — See callers of _build_region
- read_file: forgel_code/screen.py — Read echo/full paint to see region bounds
- read_file: forgel_code/screen.py — Read Composition.block_lines
- read_file: forgel_code/screen.py — Read draw to understand region/height relationship
- search_files: height=1|height=2|lines=1|lines=2|size=\([^,]+, [12]\)|Screen\([^,]+, [12]\) @ tests — Check tests for very short windows
- read_file: tests/test_work_block.py — Read existing block placement tests
- read_file: tests/test_redraw_scope.py — See how tests build composition and painter
- read_file: tests/test_in_flight_indicator.py — Inspect Screen helper used by tests
- read_file: tests/test_work_block.py — Inspect composition helper and imports in work block tests
- search_files: class Screen|def text\( @ tests/test_in_flight_indicator.py — Locate Screen helper methods
- read_file: tests/test_in_flight_indicator.py — Read Screen helper
- edit_file: forgel_code/screen.py — Bound waiting rows so the live region fits the display
- search_files: class ScreenPainter|def __init__\( @ forgel_code/screen.py — Check ScreenPainter constructor signature
- read_file: forgel_code/screen.py — Read ScreenPainter constructor and start
- read_file: tests/display.py — Read Display helper API
- edit_file: tests/test_sent_message_visible.py — Import screen, markup and Display for bounded waiting-row tests
- edit_file: tests/test_sent_message_visible.py — Add regression tests for bounded waiting rows
- run: ['python3', '-m', 'unittest', 'tests.test_sent_message_visible'] — Run the sent-message visibility tests including the new bounded-row cases
- edit_file: tests/test_sent_message_visible.py — Locate the input frame on the display instead of assuming the screen bottom
- run: ['python3', '-m', 'unittest', 'tests.test_sent_message_visible'] — Rerun visibility tests after test fix
- edit_file: tests/test_sent_message_visible.py — Check the newest queued message text across wrapped rows
- run: ['python3', '-m', 'unittest', 'tests.test_sent_message_visible'] — Rerun visibility tests after fixing the assertion
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_work_block', 'tests.test_redraw_scope', 'tests.test_resize_redraw', 'tests.test_session_stream', 'tests.test_conversation', 'tests.test_questions', 'tests.test_live_work'] — Verify the bounded waiting-row change does not regress screen layout tests
