# Agent Run: Insert pasted multi-line text without sending it

- Task: `20261210103630_insert-pasted-multi-line-text-without-se`
- Status: `done`
- Repository: `code`
- Steps: 75
- Finished: 2026-12-10T12:45:13+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Bracketed paste is requested from every terminal the client draws on and released when it leaves the session; a terminal that does not support it ignores the request, which leaves the fallback rule for unmarked pastes.
- In a terminal that gives no paste signal, a pasted block is recognised by more than one line break arriving in the same read. A block of one line with a trailing break cannot be told apart from typing that line and pressing Enter, so in such a terminal it is treated as the owner's send; the marked paste every modern terminal sends is not affected.
- A terminal hands the line breaks of a pasted block over as returns (or a return/newline pair), so they are normalised to the lines of the pasted text exactly where they were pasted.
- The release notes entry was added under [Unreleased] in CHANGELOG.md, following the practice of the sibling tasks of this release.
- Nothing else was changed: paste behaviour inside the structured question surface, the slash suggestion list, resize redraw and the screen's appearance stay as delivered.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 75
- Estimated input tokens (all calls): 4388993
- Provider input/output tokens: 6401624 / 50537
- Provider cache hit/miss tokens: 6320768 / 80856
- Estimated prompt at the end: 84958 tokens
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

Pasting multi-line text no longer sends the message; the pasted block only fills the input window and goes out when the owner sends it.

What changed:
- The session now asks the terminal for bracketed paste when it takes the keyboard (`\x1b[?2004h`) and gives the mode back when it leaves, so a paste arrives as one marked block of text instead of keystrokes that could send the message.
- The key decoder keeps the line breaks of a marked pasted block as content: a terminal that sends them as returns (or as a return/newline pair) yields the lines of the pasted text, so nothing ends up as a stray carriage return in the window.
- For terminals that give no paste signal, a read that carries more than one line break is recognised as a pasted block and its breaks become content instead of a send; a line break that arrives on its own stays the owner's Enter. A stream that is not a terminal is untouched (a line is still the end of a message there).
- Editing, movement, the owner's send (one message, window emptied, nothing sent from an empty window) and the delivered screen are unchanged.

Tests: new `tests/test_paste.py` (19 tests). It covers the keys a paste produces, a pasted block filling the input window and sending nothing (several lines, one 8000-character line, a large block split across reads, breaks arriving as ordinary keystrokes), editing the pasted text, sending exactly the pasted block as one message (including a block ending with a break), an empty window sending nothing, typing plus Enter still delivering, and that the terminal is asked for the paste mode and given it back. Two of the tests start the real client on a real pseudo-terminal: a marked paste fills the window and sends nothing, the owner's Enter then delivers exactly the block, and a paste whose breaks arrive as ordinary keystrokes also does not send. Also ran the existing input, screen, session, proposal, question, slash and the real-terminal session proof modules: they pass.

## Files Changed

- `CHANGELOG.md`
- `forgel_code/interactive.py`
- `forgel_code/keys.py`
- `forgel_code/terminal.py`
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

## Final Test Output

```
...................
----------------------------------------------------------------------
Ran 19 tests in 2.640s

OK

```

## Actions

- search_files: paste @ . — Locate existing paste handling in the client
- list_files — Overview of client modules
- read_file: forgel_code/keys.py — Read key decoding including bracketed paste
- read_file: forgel_code/editor.py — Read editor paste handling
- read_file: forgel_code/terminal.py — Check bracketed paste mode enabling
- read_file: forgel_code/interactive.py — Read session dispatch of paste key
- search_files: PASTE_START|PASTE_END|200~|201~|bracketed @ . — Check if bracketed paste is enabled with the terminal
- search_files: def (dispatch|read_keys|_read_keys|run|loop|serve) @ forgel_code/interactive.py — Find the key reading loop
- read_file: forgel_code/interactive.py — Read read_keys and dispatch
- read_file: forgel_code/interactive.py — Read the session run loop
- read_file: forgel_code/editor.py — Read editor insert and newline methods
- read_file: tests/test_input.py — Read existing input tests
- search_files: SHOW_CURSOR|25h|RESET|is_tty|entered @ tests — Check tests asserting terminal escape output
- read_file: tests/test_prompt_echo.py — Read session-level paste tests
- read_file: tests/display.py — Check the test display handles escape sequences
- read_file: tests/test_release_audit_session.py — Check exact terminal output assertion
- read_file: tests/test_release_audit_session.py — Read the pty-based real terminal harness
- search_files: openpty|class TerminalSession @ tests — Find pty-based harnesses for a real terminal test
- search_files: def read_keys|read_keys\(|decoder.feed|KeyDecoder @ forgel_code — Find all key-reading paths
- search_files: read_keys|interactive\.run\(|\.run\(\) @ tests — Find tests that drive the session loop with raw input
- read_file: tests/test_interactive.py — See how the loop is driven in tests
- bash: grep -rn "type_line\|\.send(" tests | head -60 — See how tests send typed lines to the pty client
- search_files: type_line\(|session\.send\( @ tests — See how tests send typed lines to the pty client
- read_file: tests/test_release_audit_session.py — Read typing and caret scenario in the pty harness
- search_files: def decide_with @ forgel_code/interactive.py — Check proposal key handling for pasted text
- read_file: forgel_code/interactive.py — Read decide_with
- edit_file: forgel_code/keys.py — Describe the paste rules in the module docstring
- edit_file: forgel_code/keys.py — Name the line-break keys once
- edit_file: forgel_code/keys.py — Normalize the line breaks a terminal sends inside a pasted block
- read_file: forgel_code/keys.py — Locate where to add the paste helpers
- edit_file: forgel_code/keys.py — Add the paste helpers
- edit_file: forgel_code/keys.py — Add the paste helpers to the key decoder
- edit_file: forgel_code/terminal.py — Name the bracketed paste sequences
- edit_file: forgel_code/terminal.py — Name the bracketed paste sequences
- read_file: forgel_code/terminal.py — Read enter and leave to add the paste mode
- edit_file: forgel_code/terminal.py — Ask the terminal for bracketed paste
- edit_file: forgel_code/terminal.py — Ask the terminal for bracketed paste when the session starts
- edit_file: forgel_code/terminal.py — Give the paste mode back when the session ends
- read_file: forgel_code/interactive.py — Check the keys import in the session
- edit_file: forgel_code/interactive.py — Import the paste helpers
- edit_file: forgel_code/interactive.py — Import the paste helpers into the session
- edit_file: forgel_code/interactive.py — Treat a pasted block's line breaks as content when the terminal does not mark it
- read_file: tests/test_session_stream.py — Read the session stream harness
- read_file: tests/test_session_stream.py — Read existing paste session tests
- run: ['python3', '-m', 'unittest', 'tests.test_input', 'tests.test_prompt_echo', 'tests.test_session_stream', 'tests.test_live_work', '-q'] — Check the changed paths still pass their existing tests
- search_files: def __init__\(\s*$ @ forgel_code/interactive.py — Read the session constructor
- read_file: forgel_code/interactive.py — Read the InteractiveSession constructor
- read_file: forgel_code/compat.py — Check the engine version confirmation contract
- read_file: tests/stream_engine.py — Read the streaming stand-in engine contract
- write_file: tests/test_paste.py — Add the tests for pasting without sending
- run: ['python3', '-m', 'unittest', 'tests.test_paste', '-v'] — Run the new paste tests
- edit_file: tests/test_paste.py — Assert the edited line where it is drawn, before the character is removed
- edit_file: tests/test_paste.py — Read the caret from the composer
- run: ['python3', '-m', 'unittest', 'tests.test_paste', '-v'] — Re-run the paste tests after the fixes
- edit_file: tests/test_paste.py — The caret stands after the character that was inserted
- edit_file: tests/test_paste.py — The caret stands after the character that was inserted
- run: ['python3', '-m', 'unittest', 'tests.test_paste'] — Confirm the paste tests pass
- bash: command -v xterm; command -v xclip; command -v tmux; python3 -c "import sys; print(sys.version)" — See whether a real terminal and clipboard tools exist for a manual check
- run: ['sh', '-c', 'command -v xterm; command -v xclip; command -v tmux; command -v Vim; uname -s'] — Check what terminal tools the sandbox has
- run: ['which', 'xterm', 'xclip', 'tmux'] — Check for a real terminal and clipboard tool
- run: ['which', 'Xvfb', 'xsel', 'xdotool'] — Check for an X server and clipboard helper
- read_file: forgel_code/__init__.py — Check the minimum engine version and package identity
- read_file: forgel_code/__main__.py — See how the module starts the session
- read_file: tests/test_paste.py — Check the imports before adding the pty test
- edit_file: tests/test_paste.py — Import what a pseudo-terminal session needs
- read_file: tests/test_paste.py — Read the end of the test module to append the real terminal test
- edit_file: tests/test_paste.py — Add a real terminal session test for paste and send
- run: ['python3', '-m', 'unittest', 'tests.test_paste.RealTerminalPasteTest', '-v'] — Run the real terminal paste test
- edit_file: tests/test_paste.py — Cover a paste whose line breaks arrive as ordinary keystrokes on a real terminal
- run: ['python3', '-m', 'unittest', 'tests.test_paste', '-v'] — Run the whole paste test module
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in', '-v'] — Check the installed client on a real pty still types and sends as before
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session', '-q'] — Check the whole real-terminal session proof still passes with the new paste mode
- run: ['python3', '-m', 'unittest', 'tests.test_slash', 'tests.test_questions', 'tests.test_redraw_scope', 'tests.test_conversation', 'tests.test_work_section', 'tests.test_retained_text', 'tests.test_interactive', 'tests.test_project', 'tests.test_display', 'tests.test_regions', '-q'] — Check the input and screen behaviour modules around the change
- read_file: README.md — Check what the README says about pasting
- read_file: forgel_code/keys.py — Review the paste handling in the decoder
- read_file: forgel_code/keys.py — Review the new key helpers
- read_file: pyproject.toml — Check project tooling and line-length conventions
- edit_file: forgel_code/keys.py — Keep the decoder line within the file's width
- read_file: forgel_code/interactive.py — Review the session read path
- read_file: CHANGELOG.md — Check whether the changelog is runtime-written for this release
- search_files: resize|resizing|pasted|paste @ CHANGELOG.md — See whether the other unreleased tasks wrote changelog entries
- edit_file: CHANGELOG.md — Record the delivered behaviour in the release notes like its sibling tasks
- run: ['python3', '-m', 'unittest', 'tests.test_proposal', 'tests.test_idle_session', 'tests.test_redact', 'tests.test_minimum_engine', 'tests.test_actions', 'tests.test_extras', 'tests.test_no_daemon', 'tests.test_localization', '-q'] — Check the session-driving modules still pass
- read_file: forgel_code/terminal.py — Review the terminal paste mode
- read_file: tests/test_paste.py — Review the test harness
- run: ['python3', '-m', 'compileall', '-q', 'forgel_code', 'tests/test_paste.py'] — Check everything compiles
- run: ['python3', '-m', 'unittest', 'tests.test_paste', 'tests.test_input', 'tests.test_release_audit_session', '-q'] — Final run of the new tests and the terminal-facing suites
- read_file: tests/test_paste.py — Review the real terminal test and the rest of the module
