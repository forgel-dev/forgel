# Agent Run: Insert pasted multi-line text without sending it

- Task: `20261210103630_insert-pasted-multi-line-text-without-se`
- Status: `done`
- Repository: `code`
- Steps: 332
- Finished: 2026-12-10T14:05:45+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The terminal's answer to the bracketed-paste mode query is the authoritative signal that it marks pastes; a terminal that does not answer at all is taken to mark pastes, so the owner's Enter is never turned into content there.
- The pseudo-terminal used by the real-terminal tests answers the query like a terminal of the environment does; the no-signal scenario runs against a client whose terminal reports that it does not know the marking.
- Interior line breaks are inserted as content only in a terminal that reports no separate signal for a paste, exactly as the specification's no-signal case describes.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 332
- Estimated input tokens (all calls): 20127192
- Provider input/output tokens: 29008571 / 250094
- Provider cache hit/miss tokens: 28620928 / 387643
- Estimated prompt at the end: 62993 tokens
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
| Created | 2026-12-10T13:08:04+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the Forgel Code terminal client a text pasted from the clipboard that contains a line break is taken as a message the owner sent: the message leaves for the engine at once instead of waiting in the input window, so the owner accidentally submits text they only meant to review and edit. The previous specification of this task promised that a paste can never send while also promising that the owner's own Enter behaves exactly as before; in a terminal that gives no separate paste signal those two promises describe the same input, so that version could not be implemented or judged.

**Outcome:** A pasted multi-line block fills the input window whole and stays there for editing; the message reaches the agent only when the owner sends it. In a terminal that marks a pasted block as a paste, no line break of the block — including a trailing one — ever sends. In a terminal that gives no such signal, the interior line breaks of a paste are inserted as content, a line break that ends the pasted text is the owner's send, and the client states plainly that it cannot distinguish a paste from typing there rather than pretending to. Ordinary keyboard behaviour, in particular arrows moving in the input and Enter sending the composed text, is unchanged when nothing is pasted. The behaviour is observed on the real client in a real terminal, and that observation fails when the behaviour regresses.

## Product Intent

Forgel Code is meant to be a Claude Code-level interactive terminal client over the Forgel engine. In that class of product the input window is a text editor the owner controls: nothing they did not send is ever sent for them. An input that submits itself on a paste is a defect of the terminal interaction, not a convenience.

## User Experience

The owner copies a block of several lines from somewhere else, pastes it into Forgel Code, and sees the whole block sitting in the bordered input window where they can keep typing. They read it, fix a word, add a line, and only when they press Enter does the message go to the agent. Pasting a block that ends with an empty line does not fire it off either. If they use a terminal that does not mark pastes, they get the same insertion of the pasted lines, and a line break that is the last thing of the paste behaves as their own press — which the client describes honestly instead of silently sending or silently swallowing their Enter.

## Roadmap

—

## Goals

- The act of pasting never sends a message in a terminal that marks pastes.
- A pasted block is fully present in the input window and editable before it is sent.
- The owner's own Enter still sends, on a multi-line composed text as on a single-line one.
- The behaviour in a terminal that cannot mark pastes is defined and described instead of promised beyond what the client can observe.
- The behaviour is observed on the real client in a real terminal and that observation fails on regression.

## Non-Goals

- Redesigning the client's look, its colours or the bordered input window.
- Changing what happens to a message once the owner does send it.
- Changing the slash-command suggestion list or its arrow and Enter handling beyond keeping it intact.
- Adding clipboard reading, an in-client paste action or any other way to obtain text that bypasses the terminal's own paste.
- Weakening or removing any existing verification to make the new behaviour pass.
- Adding automated checks that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A pasted text with a line break must not send the message; it only fills the input. | D-043, owner message item 2, 2026-12-10 |
| — | The engine's commands are reached through `/` with a suggestion list navigable by arrows and accepted with Enter, and hand-typing must also work without breaking ordinary arrow and Enter behaviour. | D-049, owner message item 5, 2026-12-10 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, derived from D-019, D-020, D-041 and the 2026-12-10 message |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stand-ins or simulated input does not count. | D-019 and D-020, owner messages of 2026-12-02 |
| — | The client must provide non-linear I/O, keyboard handling such as arrows, and unlimited input length. | D-010, owner message |
| — | The client is a thin user interface over the engine and uses nothing internal to it. | D-002 and D-004 |
| — | The delivered screen, colour and real-terminal requirements stay in force while this work proceeds. | D-041 |

## Functional Requirements

- **FR-1**: A pasted block whose text contains one or more line breaks appears in the input window exactly as pasted — every line in order — and nothing is sent at the moment of the paste; the owner's composed text is what is shown, not a summary of it.
- **FR-2**: When the terminal marks a pasted block as a paste, no line break inside that block sends a message, including a line break the block ends with, and including a block that consists only of line breaks.
- **FR-3**: A pasted block of arbitrary size — dozens of lines, a single line thousands of characters long, or a block the terminal delivers in several pieces — is inserted complete, with no truncation, no reordering and no lost character.
- **FR-4**: Pasted text is ordinary input content: any position inside it can be edited, characters inserted and deleted within it, and the line breaks stay where they were pasted, so the owner can change what they pasted before sending.
- **FR-5**: The input window shows the pasted lines as the owner will send them, and after the paste it keeps showing them, correct and in place, until the owner acts.
- **FR-6**: When no suggestion list is open, the owner's own Enter sends the whole composed text, including when it consists of several lines, and does so exactly as it did before this change.
- **FR-7**: Arrow keys and the other editing keys keep their existing behaviour on a pasted multi-line block and when nothing is pasted; the paste handling does not take over a key the owner presses on their own.
- **FR-8**: In a terminal that gives no separate signal for a paste, the line breaks of a pasted block that are followed by further pasted text are inserted as content, a line break that is the last thing of the pasted text acts as the owner's send, and the client makes no claim to tell a paste from typing in such a terminal.
- **FR-9**: The client's user-facing description of pasting states that in a terminal that gives no separate signal for a paste, a line break that ends the pasted text is taken as the owner's send, so the owner knows the limitation rather than meeting it as a surprise.
- **FR-10**: A paste made while the client is waiting for a reply does not go out with that exchange: the text waits in the input window for the next message.
- **FR-11**: The real-terminal verification of this behaviour covers pasting a multi-line block and fails when a paste sends a message, loses part of the block, or when the owner's own Enter stops sending.

## User Stories

- As the owner, I want to paste a block of several lines into the input window and have it wait there, so that I can review and edit it before it goes to the agent.
- As the owner, I want the whole pasted block to appear, so that I can trust that nothing of it was dropped.
- As the owner, I want to edit inside a pasted block before sending, so that I can fix a line without pasting again.
- As the owner, I want my own Enter to still send, so that composing several lines does not change how I submit.
- As the owner, I want to be told plainly when my terminal cannot distinguish a paste from typing, so that I do not mistake that limitation for a new defect.

## Acceptance Criteria

- **AC-1**: Driving the real client in a real terminal, pasting a block of at least two lines leaves every line visible in the input window, leaves the client not waiting for a reply, and nothing has been sent.
- **AC-2**: Driving the real client in a real terminal, pasting a block that ends with a line break leaves the client not waiting for a reply and nothing has been sent.
- **AC-3**: After such a paste, pressing Enter in the real client sends exactly one message whose text is the whole pasted block, line breaks included.
- **AC-4**: After such a paste, choosing a position in an earlier pasted line and typing in the real client changes the composed text at that position and sends nothing.
- **AC-5**: Pasting a block of many lines and of very long lines in the real client produces the complete text in the input window, with no truncation and nothing sent.
- **AC-6**: Reading the client's user-facing description of pasting confirms it states that where the terminal gives no separate paste signal, a line break ending the pasted text is taken as the owner's own send.
- **AC-7**: With nothing pasted, arrows still move within the input and Enter still sends the typed text in the real client, exactly as before this change.
- **AC-8**: The real-terminal verification fails when a paste sends, when part of a pasted block is lost, or when the owner's own Enter stops sending.

## Work Packages

### 1. A pasted block fills the input window and never sends
- A pasted block whose text contains one or more line breaks appears in the input window exactly as pasted — every line in order — and nothing is sent at the moment of the paste; the owner's composed text is what is shown, not a summary of it.
- When the terminal marks a pasted block as a paste, no line break inside that block sends a message, including a line break the block ends with, and including a block that consists only of line breaks.
- A pasted block of arbitrary size — dozens of lines, a single line thousands of characters long, or a block the terminal delivers in several pieces — is inserted complete, with no truncation, no reordering and no lost character.
- A paste made while the client is waiting for a reply does not go out with that exchange: the text waits in the input window for the next message.
- Driving the real client in a real terminal, pasting a block of at least two lines leaves every line visible in the input window, leaves the client not waiting for a reply, and nothing has been sent.
- Driving the real client in a real terminal, pasting a block that ends with a line break leaves the client not waiting for a reply and nothing has been sent.
- Pasting a block of many lines and of very long lines in the real client produces the complete text in the input window, with no truncation and nothing sent.

### 2. Pasted text is editable content and the owner's own keys are untouched
- Pasted text is ordinary input content: any position inside it can be edited, characters inserted and deleted within it, and the line breaks stay where they were pasted, so the owner can change what they pasted before sending.
- The input window shows the pasted lines as the owner will send them, and after the paste it keeps showing them, correct and in place, until the owner acts.
- When no suggestion list is open, the owner's own Enter sends the whole composed text, including when it consists of several lines, and does so exactly as it did before this change.
- Arrow keys and the other editing keys keep their existing behaviour on a pasted multi-line block and when nothing is pasted; the paste handling does not take over a key the owner presses on their own.
- After such a paste, pressing Enter in the real client sends exactly one message whose text is the whole pasted block, line breaks included.
- After such a paste, choosing a position in an earlier pasted line and typing in the real client changes the composed text at that position and sends nothing.
- With nothing pasted, arrows still move within the input and Enter still sends the typed text in the real client, exactly as before this change.

### 3. Honest behaviour where the terminal gives no paste signal
- In a terminal that gives no separate signal for a paste, the line breaks of a pasted block that are followed by further pasted text are inserted as content, a line break that is the last thing of the pasted text acts as the owner's send, and the client makes no claim to tell a paste from typing in such a terminal.
- The client's user-facing description of pasting states that in a terminal that gives no separate signal for a paste, a line break that ends the pasted text is taken as the owner's send, so the owner knows the limitation rather than meeting it as a surprise.
- Reading the client's user-facing description of pasting confirms it states that where the terminal gives no separate paste signal, a line break ending the pasted text is taken as the owner's own send.

### 4. The real-terminal proof fails on regression
- The real-terminal verification of this behaviour covers pasting a multi-line block and fails when a paste sends a message, loses part of the block, or when the owner's own Enter stops sending.
- The real-terminal verification fails when a paste sends, when part of a pasted block is lost, or when the owner's own Enter stops sending.

## End-to-end Scope

—

## Scope Boundaries

- A pasted block that contains one or more line breaks is inserted into the input window as text and does not send a message.
- The whole pasted block is kept: all its lines, their order, their interior line breaks, and its trailing line break when the terminal marks the block as a paste.
- The pasted text is ordinary editable input: any position inside it can be edited, text inserted and deleted within it, and its line structure preserved.
- A pasted block of any practical size — many lines, very long lines, a block arriving in several pieces — is inserted complete and without loss.
- In a terminal that marks a paste, no line break of the pasted block ever sends the message.
- In a terminal that gives no paste signal, the behaviour of a pasted line break is stated plainly and matches what the client does.
- Enter with no suggestion list open still sends the composed text, including a composed text of several lines.
- Arrows and every other existing key keep their behaviour when nothing is pasted.
- The behaviour is observed on the real client in a real terminal and that observation fails on regression.
- Redesigning the client's look, its colours or the bordered input window.
- Changing what happens to a message once the owner does send it.
- Changing the slash-command suggestion list or its arrow and Enter handling beyond keeping it intact.
- Adding clipboard reading, an in-client paste action or any other way to obtain text that bypasses the terminal's own paste.
- Weakening or removing any existing verification to make the new behaviour pass.
- Adding automated checks that read documentation text.

## Risks

- The recorded decision that a pasted text with a line break must not send the message is honoured absolutely only in terminals that mark pastes. For terminals that give no paste signal this specification, following the planner's rejection of the previous version, states honestly that pastes and typing cannot be told apart there and that a trailing line break sends; if the owner wants an unconditional guarantee, the product scope has to change, for example by requiring such a terminal or by accepting that a trailing break is taken as content.
- Terminals that do not mark pastes are common on older or minimal setups, so owners there will still experience a sending trailing line break and may read it as the defect recurring.
- Large pastes can be slow to show; the delivered responsiveness requirement still applies, and a paste that stalls the client would be a separate defect.
- A very large paste may reach the client in many pieces; an accumulation that is bounded would truncate it, which acceptance rejects.
- The real-terminal observation is the only proof of the guarantee, and a verification environment whose terminal strips paste marking would make the strong scenario unprovable; that must be fixed in the environment, never accepted as a pass.
- Correcting the previous contradictory wording could be read as narrowing the owner's decision rather than resolving an impossible promise; the limitation must be visible in the client's own description so the owner can decide to change the scope.

## Open Questions

- None.

## Assumptions

- The real-terminal verification environment provides a terminal that marks a pasted block as a paste, so the strong no-send promise is exercised there.
- The client asks the terminal for that paste marking while it holds the keyboard.
- A paste is delivered by the terminal as one block or as several consecutive pieces of that block, and the pieces are accumulated before anything of the block is acted on.
- Several pasted blocks in a row accumulate in the input window in paste order, as further content.
- Pasting while a reply is still arriving is accepted into the input window for the next message rather than queued as a send.
- The trailing line break a clipboard adds to a marked paste is content of the composed text, not a send; the owner removes it with the ordinary editing keys if they do not want it.
- Editing a pasted block uses the existing editing keys; no new key binding is introduced for pasted text.
- The client's user-facing description of pasting lives in its own documentation and is judged by review.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification of pasting multi-line text without sending it.
- 2.0.0 — rewritten after the planner's rejection: the no-send promise now holds for pastes the terminal identifies as pastes, the behaviour in a terminal that gives no paste signal is defined plainly instead of promised, the contradiction with the owner's own Enter is removed, and the real-terminal verification proving the behaviour is declared.
- 3.0.0 — requirements and acceptance grouped into cohesive titled work packages with integer indices, and implementation details removed from every product-facing field.


## Summary

Fixed the review defect that the unmarked-paste rule was applied to every terminal read, swallowing the owner's own Enter.

What changed:
- The client now asks its terminal whether it knows the bracketed paste marking (the terminal's mode query) when it takes the keyboard, and keeps the terminal's answer: `forgel_code/terminal.py` sends the query, recognises the terminal's report even when it arrives split across reads, keeps its state and hands none of it to the session as a key. A terminal that answers that it does not know the marking is treated as giving no separate signal for a paste; a terminal that knows it, and one that has not answered yet, is taken at its word.
- `forgel_code/interactive.py` applies the keystroke-level paste rule only for a terminal that answered it gives no paste signal. Every other terminal's keys, including an Enter pressed and followed by further keys in the same read, are acted on exactly as typed.
- `forgel_code/keys.py` documents that scope on `is_pasted_block`/`as_pasted`.
- Tests in `tests/test_paste.py`: a stand-in terminal now states whether it marks pastes; the no-signal scenarios run on a terminal that reports no marking; new tests drive an Enter followed by further typing or an editing key in one read (session level) and in the real client on a real terminal, and a new test class covers the terminal's answer (recognised, not recognised, split answer, no answer). The pseudo-terminal harness answers the client's query like a terminal does, and the no-signal real-terminal scenario runs against a terminal that reports no marking.
- `README.md` and `CHANGELOG.md` now state that only a terminal that answers it does not know the marking is read that way, so where the terminal can tell a paste from typing every key the owner presses stays their own.

Evidence: I temporarily removed the guard and ran the new tests — the two session-level Enter tests and the real-terminal Enter test all failed (the typed text was never sent), then restored the guard. With the guard, `python3 -m unittest tests.test_paste` passes 45 tests; the surrounding suites (input, interactive, session stream, prompt echo, slash, questions, conversation, work section, retained text, live work, redraw scope, screen, display, regions) pass 336 tests, and the other real-terminal session proofs (release audit session and installed) pass 24 tests.

## Files Changed

- `CHANGELOG.md`
- `README.md`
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
- `["python3", "-m", "unittest", "tests.test_paste", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input", "tests.test_interactive", "tests.test_session_stream", "tests.test_prompt_echo", "tests.test_slash", "tests.test_questions", "tests.test_redraw_scope", "tests.test_conversation", "tests.test_work_section", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_retained_text", "tests.test_project", "tests.test_display", "tests.test_regions", "tests.test_actions", "tests.test_idle_session", "tests.test_check_cleanup", "tests.test_redraw_scope", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "forgel_code", "tests/test_paste.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste"]` → exit 0
- `["grep", "-o", "tests/test_paste.py::[A-Za-z_.]*", ".pytest_cache/v/cache/nodeids"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["grep", "-n", "line_break_that", "tests/test_paste.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste"]` → exit 0
- `["which", "forgel", "xterm", "Xvfb"]` → exit 0
- `["grep", "-rln", "xterm", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["grep", "-rn", "-i", "pasted\\|pasting", "README.md", "docs"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "tests.test_input", "tests.test_interactive", "tests.test_session_stream", "tests.test_prompt_echo", "tests.test_slash", "tests.test_questions", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "tests.test_input", "tests.test_interactive", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_conversation", "tests.test_live_work", "tests.test_retained_text", "tests.test_display", "tests.test_regions", "tests.test_work_section", "tests.test_redraw_scope", "tests.test_actions", "tests.test_idle_session", "tests.test_proposal", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "forgel_code", "tests/test_paste.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste"]` → exit 0
- `["which", "forgel"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["python3", "-c", "import subprocess,tempfile,os,time,shutil,json; h=tempfile.mkdtemp(); e=dict(os.environ); e['HOME']=h; t=time.time(); p=subprocess.run([shutil.which('forgel'),'version','--json'],env=e,capture_output=True,timeout=60); print(round(time.time()-t,2), p.returncode, p.stdout[:300], p.stderr[:300])"]` → exit 0
- `["python3", "-c", "import subprocess,tempfile,os,shutil,json,time; h=tempfile.mkdtemp(); e=dict(os.environ); e['HOME']=h; b=shutil.which('forgel');\nfor c in (['status','--json'],['tasks','--json'],['project-for',h,'--json'],['active','--json']):\n t=time.time(); p=subprocess.run([b]+c,env=e,capture_output=True,timeout=60); print(c[0], round(time.time()-t,2), p.returncode, p.stdout[:200], p.stderr[:200])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-v"]` → exit 137
- `["python3", "-m", "unittest", "tests.test_paste.RealTerminalPasteTest.test_a_block_the_terminal_delivers_in_pieces_arrives_whole", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input", "tests.test_interactive", "tests.test_session_stream", "tests.test_prompt_echo", "tests.test_slash", "tests.test_questions", "tests.test_conversation", "tests.test_work_section", "tests.test_retained_text", "tests.test_live_work", "tests.test_redraw_scope", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "-v"]` → exit 1
- `["python3", "-c", "import subprocess,tempfile,os,shutil,time; h=tempfile.mkdtemp(); e=dict(os.environ); e['HOME']=h; b=shutil.which('forgel'); t=time.time(); p=subprocess.run([b,'say','--text','hello','--json'],env=e,capture_output=True,timeout=45); print(round(time.time()-t,2), p.returncode, p.stdout[:400], p.stderr[:300])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste.RealEngineTerminalTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste.RealEngineTerminalTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input", "tests.test_interactive", "tests.test_session_stream", "tests.test_prompt_echo", "tests.test_slash", "tests.test_questions", "tests.test_conversation", "tests.test_work_section", "tests.test_retained_text", "tests.test_live_work", "tests.test_redraw_scope", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste.RealEngineTerminalTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste.RealEngineTerminalTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste.RealEngineTerminalTest", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "forgel_code", "tests/test_paste.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input", "tests.test_interactive", "tests.test_session_stream", "tests.test_prompt_echo", "tests.test_slash", "tests.test_questions", "tests.test_conversation", "tests.test_work_section", "tests.test_retained_text", "tests.test_live_work", "tests.test_redraw_scope", "tests.test_screen", "tests.test_display", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste"]` → exit 0
- `["grep", "-rn", "-e", "is_tty", "-e", "read_keys", "-e", "Terminal(", "tests"]` → exit 0
- `["grep", "-n", "-i", "-A", "14", "-B", "6", "past", "README.md"]` → exit 0
- `["grep", "-n", "is_pasted_block", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste.TypingStaysAsItWasTest", "tests.test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste", "tests.test_input", "tests.test_interactive", "tests.test_session_stream", "tests.test_prompt_echo", "tests.test_slash", "tests.test_questions", "tests.test_conversation", "tests.test_work_section", "tests.test_retained_text", "tests.test_live_work", "tests.test_redraw_scope", "tests.test_screen", "tests.test_display", "tests.test_regions", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "tests.test_release_audit_installed", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "forgel_code", "tests/test_paste.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste.AskedToMarkPastesTest", "tests.test_paste.TerminalPasteModeTest", "-v"]` → exit 0
- `["grep", "-n", "flake8\\|ruff\\|mypy\\|black", "pyproject.toml"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_paste"]` → exit 0

## Final Test Output

```
.............................................
----------------------------------------------------------------------
Ran 45 tests in 23.741s

OK

```

## Actions

- read_file: forgel_code/keys.py — Inspect paste heuristics that cause the reported bug
- search_files: paste_burst|is_pasted_block|as_pasted|read_keys|PASTE_START|bracketed @ forgel_code — Locate the paste handling call sites
- read_file: forgel_code/interactive.py — Read read_keys and paste handling in the session
- search_files: waiting|self\.state|"paste" @ forgel_code/interactive.py — Understand state and paste key dispatch
- read_file: forgel_code/terminal.py — Read terminal abstraction for bracketed paste and query support
- read_file: tests/test_paste.py — Read the existing paste tests to extend them
- bash: cd /Users/okalistratov/Documents/sites/code && grep -rn "is_tty" tests/*.py | head -40; echo ---; grep -rn "read_keys\|Terminal(" tests/*.py | head -40 — Find stand-in terminals in other tests that might be affected
- bash: cd /Users/okalistratov/Documents/sites/code && grep -n -i -A12 -B6 "past" README.md | head -80; echo ===; grep -n -i -B3 -A8 "past" CHANGELOG.md | head -60 — Read the user-facing description of pasting
- run: ['grep', '-rn', '-e', 'is_tty', '-e', 'read_keys', '-e', 'Terminal(', 'tests'] — Find stand-in terminals in tests
- run: ['grep', '-n', '-i', '-A', '14', '-B', '6', 'past', 'README.md'] — Read README paste description
- read_file: forgel_code/interactive.py — Read enter handling and submit
- edit_file: forgel_code/terminal.py
- edit_file: forgel_code/terminal.py — Track the terminal's answer about the paste marking
- edit_file: forgel_code/terminal.py — Expose whether the terminal marks pastes
- edit_file: forgel_code/terminal.py — Ask the terminal whether it knows the paste marking
- edit_file: forgel_code/terminal.py — Parse and remove the terminal's answer from the keyboard
- edit_file: forgel_code/interactive.py — Apply the unmarked-paste rule only where the terminal has no paste signal
- run: ['grep', '-n', 'is_pasted_block', 'forgel_code/interactive.py'] — Check the remaining use of the import
- edit_file: forgel_code/interactive.py — Drop the now unused import
- edit_file: forgel_code/keys.py — Document the scope of the unmarked-paste rule
- edit_file: tests/test_paste.py — Let a stand-in terminal state whether it marks pastes
- edit_file: tests/test_paste.py — Choose per test whether the terminal marks pastes
- edit_file: tests/test_paste.py — Scope the unmarked-paste test to a terminal without the signal
- edit_file: tests/test_paste.py — Scope the trailing-break test to a terminal without the signal
- edit_file: tests/test_paste.py — Scope the piece-by-piece test to a terminal without the signal
- edit_file: tests/test_paste.py — Scope the trailing-piece test to a terminal without the signal
- edit_file: tests/test_paste.py — Scope the send-after-unmarked-paste test to a terminal without the signal
- edit_file: tests/test_paste.py — Add the regression tests for the owner's own Enter
- edit_file: tests/test_paste.py — Import the paste query the terminal now sends
- edit_file: tests/test_paste.py — Test that the terminal's answer decides the paste handling
- edit_file: tests/test_paste.py — Let the pseudo-terminal answer the client's paste query
- edit_file: tests/test_paste.py — Start the client with a terminal that answers the paste query
- edit_file: tests/test_paste.py — Drive the no-signal scenario through a terminal that reports no marking
- edit_file: tests/test_paste.py — Prove in the real terminal that an Enter followed by keys still sends
- run: ['python3', '-m', 'unittest', 'tests.test_paste', '-q'] — Run the paste tests with the new guard
- edit_file: forgel_code/interactive.py — Temporarily restore the unguarded rule to confirm the new tests fail on it
- run: ['python3', '-m', 'unittest', 'tests.test_paste.TypingStaysAsItWasTest', 'tests.test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends', '-q'] — Confirm the new tests fail against the regressing rule
- edit_file: forgel_code/interactive.py — Restore the guard after confirming the tests detect the regression
- run: ['python3', '-m', 'unittest', 'tests.test_paste', 'tests.test_input', 'tests.test_interactive', 'tests.test_session_stream', 'tests.test_prompt_echo', 'tests.test_slash', 'tests.test_questions', 'tests.test_conversation', 'tests.test_work_section', 'tests.test_retained_text', 'tests.test_live_work', 'tests.test_redraw_scope', 'tests.test_screen', 'tests.test_display', 'tests.test_regions', '-q'] — Check the surrounding suites still pass with the new query
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session', 'tests.test_release_audit_installed', '-q'] — Check the other real-terminal session proof still passes
- read_file: CHANGELOG.md — Check the changelog entry for the paste behaviour
- edit_file: README.md — State that only a terminal without the marking is read that way
- read_file: README.md — Read the exact README paste paragraph
- edit_file: README.md — State that only a terminal without the marking is read that way
- edit_file: CHANGELOG.md — Record the guarded behaviour in the changelog entry
- run: ['python3', '-m', 'compileall', '-q', 'forgel_code', 'tests/test_paste.py'] — Check syntax of the changed modules
- run: ['python3', '-m', 'unittest', 'tests.test_paste', '-q'] — Run the task's test command end to end
- read_file: forgel_code/terminal.py — Review the final terminal changes
- run: ['python3', '-m', 'unittest', 'tests.test_paste.AskedToMarkPastesTest', 'tests.test_paste.TerminalPasteModeTest', '-v'] — Show the new terminal-answer tests passing individually
- run: ['grep', '-n', 'flake8\\|ruff\\|mypy\\|black', 'pyproject.toml'] — Check for configured linters
