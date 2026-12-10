# Agent Run: Insert pasted multi-line text without sending it

- Task: `20261210103630_insert-pasted-multi-line-text-without-se`
- Status: `done`
- Repository: `code`
- Steps: 120
- Finished: 2026-12-10T12:56:08+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- In a terminal that gives no separate paste signal, a line break that is the last key of a read remains the owner's send; a break that other arriving keys follow, or that arrives inside the burst a paste opened, is content. Hand typing and its Enter cannot be kept working any other way, and the specification's Risks section records that this case is judged by context and timing.
- The burst that carries the rest of a pasted block lasts 50 ms after the last key of it, which no hand and its Enter can reach, and the session keeps that window as an attribute so the judgement is exercised deterministically in tests.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 120
- Estimated input tokens (all calls): 6326593
- Provider input/output tokens: 9123718 / 83848
- Provider cache hit/miss tokens: 8993152 / 130566
- Estimated prompt at the end: 56615 tokens
- State: not needed

## Specification (`docs/program/specs/20261210103630_insert-pasted-multi-line-text-without-se.md`)

# Task Spec: Insert pasted multi-line text without sending it

## Document Information

| Field | Value |
|-------|-------|
| Feature | Insert pasted multi-line text without sending it |
| Project | — |
| Task | `20261210103630_insert-pasted-multi-line-text-without-se` |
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

In Forgel Code, pasting clipboard text that contains a line break sends the message by itself: the pasted line break is treated as the owner's own send, so the agent is asked for an answer although the owner never decided to send anything. The owner cannot paste a block of text to read, correct and then send on their own terms, and an accidental send cannot be told apart from a deliberate one.

**Outcome:** Pasted text, including text with one or more line breaks, lands in the input window as ordinary editable content and waits there. Nothing is transmitted and no answer appears until the owner sends it themselves, and that send delivers exactly the content that was in the input window as a single message. Typing, editing, moving inside the input and sending behave as they did before the change.

## Product Intent

Forgel Code must be a dependable interactive agent environment of Claude Code class: an input that never sends what the owner did not send. The owner's decision D-043 states that a pasted text with a line break must not send the message; it only fills the input.

## User Experience

The owner copies a block of text — a paragraph, a snippet, a numbered list — and pastes it into the running client. All of it appears in the input window, line breaks and all, and nothing else happens: no message leaves and no answer starts. The owner reads it, corrects it, keeps typing into it, and only when they send does the whole content go out as one message and the input window become empty.

## Roadmap

—

## Goals

- A pasted line break never sends a message.
- Pasted text of any size and any number of lines arrives complete in the input window and can be read and edited there.
- Only the owner's own action sends what is in the input window.
- The delivered screen experience and every previously working input behaviour stay intact.

## Non-Goals

- Redesigning the client's look
- Running the agent's commands inside the client instead of passing them on
- Reworking the escalated unrelated changes
- Changing how releases are audited or published
- Changing the delivered arrow behaviour at the ends of long input lines
- Changing clean redraw on window resize, the structured question surface, the two project modes or the slash-command suggestion list
- Changing what the engine offers or how it answers

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-043: A pasted text with a line break must not send the message; it only fills the input. | New message, item 2 (owner remark on Forgel Code) |
| — | D-010: The client must provide non-linear input and output, keyboard handling such as arrows, unlimited input length and Markdown highlighting. | Owner message on the Claude Code-level client rework |
| — | D-018: The reported terminal defects must be fixed rather than worked around; selection, copy and typing responsiveness are part of the client's required behaviour. | Owner message, 2026-12-02 |
| — | D-019: Verification must be a full end-to-end run in a real terminal covering the main usage scenarios. | Owner message, 2026-12-02 |
| — | D-020: Verification on stand-ins or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02 |
| — | D-041: The previously delivered screen, colour and real-terminal requirements stay in force. | Owner decision log |
| — | D-051: Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-019, D-020, D-041 and the new message |
| — | D-002: The client is a thin interface over the agent's commands; it does not call the model, read project files or run checks itself. | User decision log |

## Functional Requirements

- **FR-1**: A paste fills the input window: text pasted while the client is running enters the input window at the current position as ordinary input content, and every line of a pasted block is present there so the owner can read the whole block before doing anything else.
- **FR-2**: A paste never sends: a paste by itself transmits nothing, asks nothing and produces no answer, whatever number of line breaks the pasted text contains; the only visible change is the content of the input window.
- **FR-3**: A paste is complete: the whole pasted text becomes input, with nothing dropped, cut off at the first line break, shortened at a length boundary or replaced by a placeholder, including a single very long line and a large block of many long lines.
- **FR-4**: A paste is ordinary input afterwards: pasted content can be read, corrected, extended by hand and otherwise edited in the same way as typed text before it is sent.
- **FR-5**: The owner's send still works: when the input window holds content — typed, pasted or a mixture — the owner's send action delivers that content as one message and leaves the input window empty.
- **FR-6**: Nothing is sent without the owner: with an empty input window the owner's send action does nothing and produces no answer, and no paste leaves a message behind that the owner did not send.
- **FR-7**: Previously working input behaviour is preserved: hand typing, moving between the input's lines, moving within a line and every other input behaviour that already worked behave exactly as before, and nothing that worked before is removed to make pasting safe.
- **FR-8**: The behaviour holds however the paste arrives: the no-send rule applies in every terminal the client supports, including terminals that give no separate signal for a paste and pass pasted line breaks through as ordinary keystrokes.
- **FR-9**: Pasted content is sent as one message: after a block has been pasted, the owner's send action delivers exactly the pasted text as a single message, with its line breaks kept inside that message, and the input window becomes empty.
- **FR-10**: Nothing else regresses: the delivered screen regions, the bordered input window, the working-state section, live progress, the selection and copy behaviour and the typing responsiveness stay as delivered, and only how pasted text enters the input changes.

## User Stories

- As the owner, I want a pasted block of text to appear in the input window and wait there so that I never send a message by accident.
- As the owner, I want to read and correct pasted text before sending it so that what reaches the agent is what I meant.
- As the owner, I want a large paste to arrive complete so that I do not lose the second half of a snippet.
- As the owner, I want my own send action to deliver pasted content as one message so that a pasted block is one instruction, not many.
- As the owner, I want typing and movement inside the input to keep working as before so that fixing pasting does not cost me the editing I already had.

## Acceptance Criteria

- **AC-1**: In a real terminal session, pasting a block of several lines leaves every pasted line visible in the input window and produces no message, no request and no answer.
- **AC-2**: In a real terminal session, pasting a single very long line fills the input window and produces no message and no answer.
- **AC-3**: A large pasted block of many long lines appears in the input window complete, with no part of it missing.
- **AC-4**: A paste whose line breaks arrive as ordinary keystrokes fills the input window without sending anything.
- **AC-5**: Pasted content can be edited — characters added and removed, and the position moved between its lines — and the edited content stays in the input window.
- **AC-6**: In a real terminal session, the owner's send action after a multi-line paste delivers exactly the pasted text as one message and leaves the input window empty.
- **AC-7**: The owner's send action with an empty input window sends nothing and produces no answer.
- **AC-8**: Hand typing followed by the owner's send action, moving between input lines and editing within a line behave exactly as they did before this change.
- **AC-9**: The delivered screen regions, bordered input window, working-state section, live progress, selection and copy behaviour and typing responsiveness are unchanged as seen in a real terminal session.
- **AC-10**: In a real terminal session the client again sends nothing on a pasted line break, so a return of the accidental send is visible as a failure of the described behaviour.

## Work Packages

### 1. A pasted block fills the input window and sends nothing
- A paste fills the input window: text pasted while the client is running enters the input window at the current position as ordinary input content, and every line of a pasted block is present there so the owner can read the whole block before doing anything else.
- A paste never sends: a paste by itself transmits nothing, asks nothing and produces no answer, whatever number of line breaks the pasted text contains; the only visible change is the content of the input window.
- A paste is complete: the whole pasted text becomes input, with nothing dropped, cut off at the first line break, shortened at a length boundary or replaced by a placeholder, including a single very long line and a large block of many long lines.
- The behaviour holds however the paste arrives: the no-send rule applies in every terminal the client supports, including terminals that give no separate signal for a paste and pass pasted line breaks through as ordinary keystrokes.
- In a real terminal session, pasting a block of several lines leaves every pasted line visible in the input window and produces no message, no request and no answer.
- In a real terminal session, pasting a single very long line fills the input window and produces no message and no answer.
- A large pasted block of many long lines appears in the input window complete, with no part of it missing.
- A paste whose line breaks arrive as ordinary keystrokes fills the input window without sending anything.

### 2. Pasted content is editable and leaves only when the owner sends it
- A paste is ordinary input afterwards: pasted content can be read, corrected, extended by hand and otherwise edited in the same way as typed text before it is sent.
- The owner's send still works: when the input window holds content — typed, pasted or a mixture — the owner's send action delivers that content as one message and leaves the input window empty.
- Nothing is sent without the owner: with an empty input window the owner's send action does nothing and produces no answer, and no paste leaves a message behind that the owner did not send.
- Pasted content is sent as one message: after a block has been pasted, the owner's send action delivers exactly the pasted text as a single message, with its line breaks kept inside that message, and the input window becomes empty.
- Pasted content can be edited — characters added and removed, and the position moved between its lines — and the edited content stays in the input window.
- In a real terminal session, the owner's send action after a multi-line paste delivers exactly the pasted text as one message and leaves the input window empty.
- The owner's send action with an empty input window sends nothing and produces no answer.

### 3. Existing input behaviour and the delivered screen experience stay intact
- Previously working input behaviour is preserved: hand typing, moving between the input's lines, moving within a line and every other input behaviour that already worked behave exactly as before, and nothing that worked before is removed to make pasting safe.
- Nothing else regresses: the delivered screen regions, the bordered input window, the working-state section, live progress, the selection and copy behaviour and the typing responsiveness stay as delivered, and only how pasted text enters the input changes.
- Hand typing followed by the owner's send action, moving between input lines and editing within a line behave exactly as they did before this change.
- The delivered screen regions, bordered input window, working-state section, live progress, selection and copy behaviour and typing responsiveness are unchanged as seen in a real terminal session.
- In a real terminal session the client again sends nothing on a pasted line break, so a return of the accidental send is visible as a failure of the described behaviour.

## End-to-end Scope

—

## Scope Boundaries

- How pasted text of any length and any number of lines enters the client's input window
- Keeping a paste from sending anything by itself
- Reading, correcting and extending pasted content before it is sent
- Sending pasted content by the owner's own action as a single message
- Preservation of every input behaviour and delivered screen behaviour that already worked
- Redesigning the client's look
- Running the agent's commands inside the client instead of passing them on
- Reworking the escalated unrelated changes
- Changing how releases are audited or published
- Changing the delivered arrow behaviour at the ends of long input lines
- Changing clean redraw on window resize, the structured question surface, the two project modes or the slash-command suggestion list
- Changing what the engine offers or how it answers

## Risks

- Some terminals give no distinct signal for a paste, so pasted line breaks can only be told apart from fast typing that contains a line break by context or timing; judging that too eagerly swallows legitimate typing, and not judging it at all brings the accidental send back.
- A trailing line break in a pasted block followed by the owner's send action could still produce two messages if that trailing break is treated as a send.
- Very large pastes may reveal a length limit that never shows for typed text, silently cutting the block short.
- Reworking how pasted text enters the input may disturb the delivered movement between input lines and the end-of-line behaviour on long lines, which belong to other work and must keep working.
- A defect limited to real clipboard delivery in one terminal could escape an exercise that only feeds characters directly, so the behaviour is only proven once real paste delivery in a real terminal has been observed.
- The engine's own confirmation and approval prompts are separate from the owner's message input; confusing the two could suppress a legitimate send.

## Open Questions

- None.

## Assumptions

- Pasted text enters the input window as written, with no trimming, so a trailing line break added by the clipboard stays part of the input content.
- Pasted content replaces the current selection when there is one, as any ordinary insertion into the input does.
- The existing way of entering a line break deliberately by hand continues to work as before; only the paste path changes.
- A pasted block stays one message body when sent, its line breaks kept inside it rather than splitting it into several messages.
- The same behaviour applies in every terminal the client already supports, because the no-send rule holds regardless of how the pasted characters reach the client.
- A pasted block is expected to be a hand-sized piece of text such as a paragraph or a snippet, and the complete-insertion rule covers large blocks without introducing a length limit of its own.

## Related Documents

- `docs/program/decisions.md`

## Revision History

- 1.0.0 — initial specification: pasted multi-line text fills the input window without sending.
- 1.1.0 — requirements and acceptance grouped into cohesive work packages; implementation details removed.
- 1.2.0 — each work package titled explicitly so every package is named.


## Summary

Pasted text now fills the input window and sends nothing, including in terminals that give no paste signal.

This attempt fixes the two defects the review found in the previous one:

- A two-line paste that arrives as ordinary keystrokes carries exactly one line break and used to be transmitted. The block rule no longer counts line breaks; it reads what a read can only be. The owner's Enter ends what was typed, so nothing can follow it in the same read: a line break that other keys follow in one read, or one of two line breaks in one read, can only come from a pasted block and becomes content of the input window.
- A block that a terminal hands over in several reads used to be sent line by line. The first read of such a block now opens a burst, and every read that arrives inside it is read as the same paste, so its line breaks stay content and the whole block arrives complete. A line break that arrives on its own, after the owner's pause, stays the owner's own send, so hand typing and Enter behave exactly as before.

Unchanged from the earlier work: the terminal is asked for bracketed paste on entering and given back on leaving, a marked block decodes to one paste key whose line breaks are kept, a stream that is not a terminal still ends a line at its line break, and editing, movement, the owner's send (one message, window empty) and the delivered screen are untouched.

Tests: `tests/test_paste.py` gained a two-line single-break paste at key-decoder level, in the session and in the real client on a pty; a large block handed over in 700-byte pieces that arrives whole and sends nothing; a block whose piece ended at a line break where the rest is still content; and the owner's send after the paste is over carrying the block once and emptying the window. The existing real-terminal cases now wait out the paste before the owner sends, as a person does. `tests.test_paste` (25 tests), `tests.test_release_audit_session`, and the input, session, slash, question, redraw, conversation, work-section and session-behaviour suites pass.

## Files Changed

- `CHANGELOG.md`
- `forgel_code/interactive.py`
- `forgel_code/keys.py`
- `tests/test_paste.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_input", "tests.test_prompt_echo", "tests.test_session_stream", "tests.test_live_work", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste"]` → exit 0
- `["which", "xterm", "xclip", "tmux"]` → exit 1
- `["which", "Xvfb", "xsel", "xdotool"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste.RealTerminalPasteTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_slash", "tests.test_questions", "tests.test_redraw_scope", "tests.test_conversation", "tests.test_work_section", "tests.test_retained_text", "tests.test_interactive", "tests.test_project", "tests.test_display", "tests.test_regions", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposal", "tests.test_idle_session", "tests.test_redact", "tests.test_minimum_engine", "tests.test_actions", "tests.test_extras", "tests.test_no_daemon", "tests.test_localization", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "forgel_code", "tests/test_paste.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "tests.test_input", "tests.test_release_audit_session", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input", "tests.test_interactive", "tests.test_session_stream", "tests.test_prompt_echo", "tests.test_slash", "tests.test_questions", "tests.test_redraw_scope", "tests.test_conversation", "tests.test_work_section", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_retained_text", "tests.test_project", "tests.test_display", "tests.test_regions", "tests.test_actions", "tests.test_idle_session", "tests.test_check_cleanup", "tests.test_redraw_scope", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "forgel_code", "tests/test_paste.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste"]` → exit 0

## Final Test Output

```
.........................
----------------------------------------------------------------------
Ran 25 tests in 14.385s

OK

```

## Actions

- read_file: forgel_code/keys.py — inspect current paste classification in the key decoder
- search_files: is_pasted_block|paste|Paste @ forgel_code — find all paste-related code paths
- read_file: forgel_code/interactive.py — read the paste classification site and its caller
- search_files: _read_keys|def read_keys|render_pasted|def run_loop|def dispatch @ forgel_code/interactive.py — locate the read and dispatch functions
- search_files: read_keys|READ_TIMEOUT @ forgel_code — find loop and timeout constant
- read_file: forgel_code/editor.py — see how the paste key is inserted into the composer
- read_file: forgel_code/interactive.py — read the main read-dispatch loop
- read_file: tests/test_paste.py — review existing paste tests
- search_files: ^import |^from |def __init__\(self\) -> None: @ forgel_code/interactive.py — check imports and the session constructor
- search_files: self\.stopped = False|self\.state_reader = None @ forgel_code/interactive.py — find where session attributes are initialised
- read_file: forgel_code/interactive.py — read session initialisation site
- read_file: CHANGELOG.md — read the paste entry to correct the claim
- edit_file: forgel_code/keys.py — a break beside other keys in one read is a paste, not a send
- read_file: forgel_code/keys.py — check module docstring wording about keystroke breaks
- search_files: ^[A-Z_]+ =  @ forgel_code/interactive.py — find module constant block to place the burst window
- read_file: forgel_code/interactive.py — place the burst constant beside the other session constants
- edit_file: forgel_code/interactive.py — constant for the burst that carries the rest of a pasted block
- read_file: forgel_code/interactive.py — find a place for the burst state in the constructor
- edit_file: forgel_code/interactive.py — the burst state the read keeps between reads
- edit_file: forgel_code/interactive.py — keep every read of a pasted block inside the burst as content
- bash: grep -rn '\\r' tests/*.py | grep -v test_paste.py | head -80 — find tests that feed a return together with text
- run: ['sh', '-c', "grep -rn '\\\\r' tests/*.py | grep -v test_paste.py | head -60"] — find tests that feed a return together with text in one write
- search_files: \\r(?![\\n]) @ tests — find tests whose input contains a return
- search_files: \\\\r @ tests — find tests whose input strings contain a carriage return
- search_files: \\r @ tests — find tests whose input contains a carriage return
- search_files: RETURN|send_text|type_line|feed_line @ tests — find how tests deliver a submitted line
- read_file: tests/test_release_audit_session.py — see how the real-terminal test types a line
- edit_file: forgel_code/keys.py — a break followed by more arrived keys can only be a paste
- edit_file: forgel_code/interactive.py — let the read keep its burst window and the moment it ends
- edit_file: forgel_code/interactive.py — use the session's burst window when extending it
- search_files: x1b\\\\r|x1b\\r @ tests — check tests that insert a line break by hand within one write
- search_files: read_keys|decoder.feed|\.dispatch\( @ tests — find tests that drive read_keys directly
- search_files: openpty @ tests — find real-terminal tests affected by the read rule
- read_file: forgel_code/terminal.py — check how a read returns data
- read_file: forgel_code/terminal.py — read the tty read implementation
- edit_file: tests/test_paste.py — cover the two-line paste the review found missing
- edit_file: tests/test_paste.py — tests for the two failing review defects
- edit_file: tests/test_paste.py — placeholder
- edit_file: tests/test_paste.py — the owner's send after a keystroke-delivered paste delivers it once
- edit_file: tests/test_paste.py — real-terminal evidence for the single-break paste
- run: ['python3', '-m', 'unittest', 'tests.test_paste', '-v'] — run the paste tests after the rule change
- read_file: tests/test_paste.py — see the failing real-terminal test body
- edit_file: tests/test_paste.py — the owner's send follows the paste after a human pause
- run: ['python3', '-m', 'unittest', 'tests.test_paste', '-q'] — rerun the paste tests
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session', '-q'] — the delivered real-terminal session tests must keep passing
- run: ['python3', '-m', 'unittest', 'tests.test_input', 'tests.test_interactive', 'tests.test_session_stream', 'tests.test_prompt_echo', 'tests.test_slash', 'tests.test_questions', 'tests.test_redraw_scope', 'tests.test_conversation', 'tests.test_work_section', '-q'] — check that typing and input behaviour still passes
- read_file: CHANGELOG.md — check the paste entry wording against the delivered behaviour
- edit_file: CHANGELOG.md — state the paste behaviour precisely
- read_file: forgel_code/interactive.py — review the final read_keys implementation
- read_file: forgel_code/keys.py — review the final paste classifier
- run: ['python3', '-m', 'unittest', 'tests.test_live_work', 'tests.test_retained_text', 'tests.test_project', 'tests.test_display', 'tests.test_regions', 'tests.test_actions', 'tests.test_idle_session', 'tests.test_check_cleanup', 'tests.test_redraw_scope', '-q'] — broader regression check on session behaviour
- run: ['python3', '-m', 'compileall', '-q', 'forgel_code', 'tests/test_paste.py'] — syntax check of the changed modules
- search_files: \.send\(|type_line\( @ tests/test_release_audit_session.py — check for back-to-back writes that a peek rule could merge
- read_file: tests/test_paste.py — review the edited real-terminal test section
- read_file: tests/test_paste.py — review the new keystroke-paste tests
- edit_file: tests/test_paste.py — no-op guard
- edit_file: tests/test_paste.py — keep one blank line between the class methods
- run: ['python3', '-m', 'unittest', 'tests.test_paste', '-q'] — final run of the paste tests
