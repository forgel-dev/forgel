# Agent Run: Open a keyboard-driven interactive terminal session with independent input and output

- Task: `20261201123012_open-a-keyboard-driven-interactive-termi`
- Status: `done`
- Repository: `code`
- Steps: 92
- Finished: 2026-12-01T15:08:12+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The engine already streams reply text and accepts interruption and follow-up as stated in the specification assumptions; the client only composes and displays engine output and sends the existing parameterized commands.
- Enter submits the message, while line breaks are inserted by pasted blocks and the line-break key; Up/Down move the caret inside a multiline message and recall history while it is a single line.
- Ctrl+C or Escape interrupts a running answer; Ctrl+D on an empty prompt leaves the session.
- The streaming, screen, markup and saved-dialog modules present in the working tree are retained as the same client session core and are listed together with the changes made in this attempt.
- Live raw-terminal behaviour (raw mode, bracketed paste, resize) is covered through the terminal/session abstractions and the repository gate; a real interactive session remains the acceptance evidence described by the specification.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 92
- Estimated input tokens (all calls): 7297500
- Provider input/output tokens: 10549437 / 72101
- Provider cache hit/miss tokens: 10445568 / 103869
- Estimated prompt at the end: 106128 tokens
- State: not needed

## Specification (`docs/program/specs/20261201123012_open-a-keyboard-driven-interactive-termi.md`)

# Task Spec: Open a keyboard-driven interactive terminal session with independent input and output

## Document Information

| Field | Value |
|-------|-------|
| Feature | Open a keyboard-driven interactive terminal session with independent input and output |
| Project | — |
| Task | `20261201123012_open-a-keyboard-driven-interactive-termi` |
| Plan | `20261201121303_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T12:30:12+00:00 |
| Source | Plan `20261201121303_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Launching Forgel Code currently drops the owner into a one-stream ask-answer console: input is read one line at a time in sequence with output, there is no keyboard editing, no history, no multiline entry, no live prompt while an answer is being produced, and no way to interrupt a running request. This does not match the interactive agent environment the owner asked for and explicitly rejects (D-008, D-009, D-010, D-011).

**Outcome:** Launching Forgel Code opens one continuous interactive session in which the prompt is a real line editor (arrow keys, cursor movement, line and word editing, input history, multiline entry, pasting large blocks with no practical length limit), the agent's reply appears in a scrollback area that does not take over or block the prompt, the current work state stays visible, a running request can be interrupted from the session, and a message the owner types while a reply is running is accepted, retained and delivered after the current reply ends instead of being lost or rejected.

## Product Intent

Forgel Code must be a genuine interactive agent environment over the Forgel engine, comparable to Claude Code by the 20/80 principle (D-008, D-009), not a console wrapper around line-based request/response. It stays a thin UI client over the engine (D-002, D-012, D-014); this task builds the session core of that environment.

## User Experience

The owner launches Forgel Code in a working environment and lands in one continuous session instead of being handed back to a shell prompt between messages. They type a request, see the answer fill the scrollback area as it arrives, keep reading and scrolling, and can begin the next message while the answer is still coming. Arrow keys move the cursor, editing works mid-line and mid-word, earlier messages can be recalled, multiline entry and a pasted block of thousands of characters both survive intact. A stuck or unwanted run can be interrupted from the keyboard. Nothing the owner types during a run vanishes: it is shown as pending and sent when the run ends. The session does not close after one exchange, and the prompt never freezes while an answer is being produced.

## Roadmap

—

## Goals

- Deliver the core of the Claude Code-level environment: one continuous interactive session that replaces the line-based wrapper as the interactive entry behaviour.
- Give the prompt real terminal input behaviour: arrow keys, cursor movement, editing, history, multiline entry, large paste and no practical length limit.
- Keep the prompt independent of output so the owner can read, scroll, keep typing and interrupt while a reply is produced.
- Keep the work state visible and never lose a message typed during a run.
- Keep the client thin and the scripted command surface intact.

## Non-Goals

- Rendering tool calls and actions in order (owned by another task)
- Showing file changes as diffs with in-session confirmation (owned by another task)
- Markup rendering of replies (owned by another task)
- Persisting and restoring the dialog across client restarts (owned by another task)
- A pixel-identical reproduction of Claude Code's screen
- Full Claude Code feature parity beyond the agreed 20/80 slice
- Moving model access, sandbox execution, QA, review or release control into the client
- Changing or removing the parameterized command surface used by scripts
- Inventing requirements outside the owner's feature document, including the cancelled machine-readable-failures work
- Any change to the engine; the session core is delivered by the client alone

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Rework Forgel Code into a full interactive agent environment like Claude Code; the existing console utility with one input-output stream is explicitly rejected. | D-008, owner statement recorded in the decision log |
| — | The 20/80 requirement means a real slice of Claude Code functionality, not the approximately 1% delivered by prior console iterations. | D-009, owner statement recorded in the decision log |
| — | The client must provide non-linear I/O, keyboard handling such as arrows, unlimited input length and markup highlighting in replies. | D-010, owner statement recorded in the decision log |
| — | The agent dialog must show tool calls and actions, diffs, highlighted replies and context/history, and must not be a single-threaded I/O loop. | D-011, owner statement recorded in the decision log |
| — | Forgel Code is a thin UI client over the Forgel engine; the parameterized command surface remains and the chat mode is what gets replaced. | D-012, owner statement recorded in the decision log |
| — | The client is a thin UI over the engine's parameterized operations; it does not call the model, read project files or run checks itself. | D-002, owner statement recorded in the decision log |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | D-003, owner statement recorded in the decision log |
| — | The client lives in a second public repository in the same organization as the engine. | D-013 and D-005, owner statements recorded in the decision log |
| — | The client follows a Pareto 20/80 scope, installs as a stable copy and imports nothing from the engine. | D-004 and D-014, owner acceptance recorded in the decision log |
| — | The blocked Forgel Code release must be replanned into ordered, independently verifiable tasks rather than left as one oversized task. | D-016, owner statement recorded in the decision log |
| — | The Forgel engine may be changed in this release if required to deliver the Claude Code-level environment. | D-017, owner statement recorded in the decision log |

## Functional Requirements

- **FR-1**: Starting the client without a scripted operation opens one interactive session by default; the session remains open across many messages until the owner leaves it, rather than returning to the shell after one request and reply.
- **FR-2**: The prompt accepts keyboard editing: left and right arrow keys move the cursor, up and down arrow keys recall earlier submitted messages, and editing inserts or deletes at the cursor position within the line, including mid-line and mid-word, without losing surrounding text.
- **FR-3**: The input supports multiline entry: a request spanning several lines is accepted and its line breaks are preserved in what the agent receives.
- **FR-4**: The input supports pasting large blocks: a pasted block of several thousand characters is accepted without truncation and is not subject to a practical request-length limit.
- **FR-5**: Typing, editing and scrolling remain responsive while a reply is being produced; the prompt does not freeze for the duration of a reply and continues to accept keystrokes.
- **FR-6**: Arriving reply text is displayed in a scrollback area that does not overwrite, redraw over or otherwise clobber the prompt line the owner is editing.
- **FR-7**: The current work state (idle, running, or a message pending delivery) is visible throughout the session and is updated as the state changes.
- **FR-8**: A reply that is still being produced can be interrupted from the keyboard, and after an interruption the session returns to a usable prompt that accepts the next message.
- **FR-9**: A message submitted while a reply is running is accepted, kept, and shown as pending; it is delivered once the current reply ends, in the order it was submitted, and is never silently dropped.
- **FR-10**: Characters beyond the ASCII range, including wide East Asian characters, are echoed at the cursor correctly so that editing and cursor movement stay aligned with the visible text.
- **FR-11**: When the available display area changes size, the prompt and the scrollback area reflow without losing the text currently being edited or corrupting the display.

## User Stories

- As the owner, I want to launch Forgel Code and stay in one interactive session, so that I converse with the agent continuously instead of firing single operations from a shell.
- As the owner, I want the prompt to handle arrow keys, editing, history and multiline entry, so that composing a real instruction is not limited to a single line.
- As the owner, I want reply text to arrive in its own area while my prompt stays live, so that I can read and keep typing at the same time.
- As the owner, I want to interrupt a running request and have a message I typed mid-run delivered afterwards, so that nothing I type is lost and I stay in control.

## Acceptance Criteria

- **AC-1**: In a fresh interactive session, submitting a request and then submitting a second request without leaving the session produces two consecutive agent replies in one continuous session; review of the recorded session confirms one session, not two separate invocations.
- **AC-2**: Pressing left and right arrows, moving into the middle of a line and editing there, and pressing up to recall a previously submitted message each change the visible input as described; review of the recorded session confirms cursor movement, mid-line editing and recall.
- **AC-3**: A request entered over several lines arrives with its line breaks intact and produces an answer, and a pasted block of several thousand characters arrives unchanged without truncation; review of the recorded session confirms both.
- **AC-4**: While a long answer is still arriving, keystrokes for the next message are accepted and the prompt continues to respond; review of the recorded session confirms the prompt accepted input during the run.
- **AC-5**: The visible work state changes between running and idle as a request is submitted and answered, and an in-progress reply can be interrupted, after which the prompt accepts the next message; review of the recorded session confirms both.
- **AC-6**: A message typed during a run is shown as pending and is delivered after the running reply ends; review of the recorded session confirms the message was kept in submission order and not lost.
- **AC-7**: Multi-byte and wide characters typed into the prompt are shown at the cursor and editing around them keeps the cursor aligned with the visible text; review of the recorded session confirms this.
- **AC-8**: The session reads and behaves as a continuous interactive environment rather than a console wrapper with one request and one reply; review confirms the overall benchmark and rejects a result that is single-threaded or limited to single-line input. Live terminal behaviour is verified in a real interactive session.

## Work Packages

### 1. Continuous interactive session with a live, non-blocking prompt
- Starting the client without a scripted operation opens one interactive session by default; the session remains open across many messages until the owner leaves it, rather than returning to the shell after one request and reply.
- Typing, editing and scrolling remain responsive while a reply is being produced; the prompt does not freeze for the duration of a reply and continues to accept keystrokes.
- Arriving reply text is displayed in a scrollback area that does not overwrite, redraw over or otherwise clobber the prompt line the owner is editing.
- The current work state (idle, running, or a message pending delivery) is visible throughout the session and is updated as the state changes.
- In a fresh interactive session, submitting a request and then submitting a second request without leaving the session produces two consecutive agent replies in one continuous session; review of the recorded session confirms one session, not two separate invocations.
- While a long answer is still arriving, keystrokes for the next message are accepted and the prompt continues to respond; review of the recorded session confirms the prompt accepted input during the run.

### 2. Keyboard-driven input editor with history, multiline entry and large paste
- The prompt accepts keyboard editing: left and right arrow keys move the cursor, up and down arrow keys recall earlier submitted messages, and editing inserts or deletes at the cursor position within the line, including mid-line and mid-word, without losing surrounding text.
- The input supports multiline entry: a request spanning several lines is accepted and its line breaks are preserved in what the agent receives.
- The input supports pasting large blocks: a pasted block of several thousand characters is accepted without truncation and is not subject to a practical request-length limit.
- Characters beyond the ASCII range, including wide East Asian characters, are echoed at the cursor correctly so that editing and cursor movement stay aligned with the visible text.
- Pressing left and right arrows, moving into the middle of a line and editing there, and pressing up to recall a previously submitted message each change the visible input as described; review of the recorded session confirms cursor movement, mid-line editing and recall.
- A request entered over several lines arrives with its line breaks intact and produces an answer, and a pasted block of several thousand characters arrives unchanged without truncation; review of the recorded session confirms both.
- Multi-byte and wide characters typed into the prompt are shown at the cursor and editing around them keeps the cursor aligned with the visible text; review of the recorded session confirms this.

### 3. Interruption and messages typed during a run
- A reply that is still being produced can be interrupted from the keyboard, and after an interruption the session returns to a usable prompt that accepts the next message.
- A message submitted while a reply is running is accepted, kept, and shown as pending; it is delivered once the current reply ends, in the order it was submitted, and is never silently dropped.
- The visible work state changes between running and idle as a request is submitted and answered, and an in-progress reply can be interrupted, after which the prompt accepts the next message; review of the recorded session confirms both.
- A message typed during a run is shown as pending and is delivered after the running reply ends; review of the recorded session confirms the message was kept in submission order and not lost.

### 4. Display stability and the overall interactive-environment benchmark
- When the available display area changes size, the prompt and the scrollback area reflow without losing the text currently being edited or corrupting the display.
- The session reads and behaves as a continuous interactive environment rather than a console wrapper with one request and one reply; review confirms the overall benchmark and rejects a result that is single-threaded or limited to single-line input. Live terminal behaviour is verified in a real interactive session.

## Scope Boundaries

- An interactive session that starts when the client is launched, replacing the line-by-line wrapper as the interactive entry behaviour
- A keyboard-driven input editor with arrow keys, cursor movement, line and word editing, input history, multiline entry and pasted blocks without a practical length limit
- A reply area and a prompt that live side by side, so output arriving during a request does not own the display and the prompt stays responsive
- A continuously visible work state indicating whether the session is idle, running or holding a pending message
- Interrupting a running request from the session
- Accepting, retaining and later delivering a message typed while a reply is running
- Echoing multi-byte and wide characters correctly in the editor without breaking cursor position
- Keeping the session usable and readable when the display area changes size
- Rendering tool calls and actions in order (owned by another task)
- Showing file changes as diffs with in-session confirmation (owned by another task)
- Markup rendering of replies (owned by another task)
- Persisting and restoring the dialog across client restarts (owned by another task)
- A pixel-identical reproduction of Claude Code's screen
- Full Claude Code feature parity beyond the agreed 20/80 slice
- Moving model access, sandbox execution, QA, review or release control into the client
- Changing or removing the parameterized command surface used by scripts
- Inventing requirements outside the owner's feature document, including the cancelled machine-readable-failures work
- Any change to the engine; the session core is delivered by the client alone

## Risks

- The central risk is repeating the previous failure and shipping another console wrapper: if the session is still single-threaded or single-line, this task has not delivered its intent and acceptance rejects it.
- Live terminal behaviour is hard to judge automatically; if acceptance leans on an unbounded reading of the whole change set it can again exceed an inspection limit and leave the task without a verdict, so evidence must be concrete and bounded.
- Independent input and output in a terminal can regress across terminal environments, especially paste handling, wide-character width and resizing, and can leave the prompt corrupted after an interrupt.
- A message typed during a run may be lost or duplicated at the boundary where the reply ends and the pending message is delivered; the session must keep submission order and never drop the message.
- Interrupting a run may leave the engine's view and the client's view out of step; the session must return to a usable state rather than hang.
- The engine side of streaming and interruption is delivered by other tasks; if it does not expose incremental reply text and interruption, this session core cannot meet its requirements and the dependency must be reconciled before acceptance.
- Publication of the release may stay blocked for reasons outside this task, so the session core can be complete while the release remains unpublished.
- Engine-version integration may still be broken in the owner's environment, preventing the owner from running the delivered session as a stable installed copy.

## Open Questions

- None.

## Assumptions

- The release under discussion is the blocked Forgel Code release being replanned into ordered tasks; this task is its session core layer, delivered after the engine's live-session and change-proposal work that other tasks own.
- The engine can already, or in this release is made to, deliver reply text incrementally and accept interruption and follow-up messages; this task builds the client's session behaviour on top and does not itself change the engine.
- A recorded interactive session is acceptable, bounded evidence for live behaviour that cannot be judged by automated checks alone.
- Reply text arriving during a run can be placed in a scrollback area while the prompt is kept separate, because the owner requires regions that do not clobber one another (D-011).
- Where the engine already requires its own confirmation for a change, this task leaves that decision to the engine; surfacing it inside the session belongs to the diff-confirmation task.
- Deferring tool-call rendering, diff display, markup rendering and durable history to their own tasks is consistent with the owner's 20/80 slice, which names those behaviours but not as one indivisible change.
- In ordinary terminal environments the owner uses, arrow keys, multiline entry and paste are available without administrator rights.

## Related Documents

- AGENTS.md
- FORGEL.md
- README.md

## Revision History

- 1.0.0 — initial specification for the session-core task of the replanned Forgel Code release
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages; removed remaining implementation detail from requirements, constraints, goals, risks and assumptions
- 1.2.0 — gave every work package an explicit title and removed the remaining implementation wording from scope, constraints, assumptions and risks


## Summary

Finished and verified the task's interactive session core in the Forgel Code client. The session stays open across messages, renders replies in a scrollback area with the prompt always live, exposes idle/running/pending work state, interrupts a running answer from the keyboard, and queues messages typed during a run for delivery in order. The input editor supports arrow-key caret movement, mid-line and word editing, history recall, multiline entry and large pasted blocks. This attempt fixed four failing session behaviours: per-request language so a queued message cannot change the language of a reply already running; work-state lines on captured streams so running/idle/pending are always visible; the running state from the moment a request starts; and an atomic busy flag that removes a race where a just-started queued request could be mistaken for idle and skipped. It also added display-cell-aware input wrapping and caret placement for wide East Asian characters, made the composed frame fit the display height while keeping the caret visible, repaints on terminal-size changes without losing the composed text, and updated the interactive-session README section. No engine change was made. The repository gate `python3 -m unittest discover -s tests` passes 477 tests.

## Files Changed

- `README.md`
- `forgel_code/dialog.py`
- `forgel_code/editor.py`
- `forgel_code/interactive.py`
- `forgel_code/keys.py`
- `forgel_code/markup.py`
- `forgel_code/screen.py`
- `forgel_code/stream.py`
- `forgel_code/terminal.py`
- `tests/stream_engine.py`
- `tests/test_cli.py`
- `tests/test_input.py`
- `tests/test_interactive.py`
- `tests/test_screen.py`
- `tests/test_session_stream.py`

## Commands

- `["git", "log", "--oneline", "-12"]` → exit 0
- `["wc", "-l", "forgel_code/interactive.py", "forgel_code/session.py", "forgel_code/editor.py", "forgel_code/keys.py", "forgel_code/screen.py", "forgel_code/terminal.py", "forgel_code/stream.py", "forgel_code/dialog.py", "forgel_code/render.py", "forgel_code/cli.py", "forgel_code/engine.py"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["grep", "-n", "^class \\|^def \\|^    def ", "forgel_code/interactive.py"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-rn", "composition.work\\|state:\\|accepted:\\|\u00e9tat :\\|\u0441\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435", "tests"]` → exit 0
- `["grep", "-rn", "reply_of_first_message\\|assertEqual(text\\|assertEqual(output\\|out.getvalue", "tests/test_interactive.py", "tests/test_cli.py", "tests/test_extras.py", "tests/test_retained_text.py", "tests/test_idle_refresh.py"]` → exit 0
- `["grep", "-rn", "PROMPT\\|forgel> ", "tests/test_interactive.py", "tests/test_session_stream.py", "tests/test_localization.py", "tests/test_idle_refresh.py", "tests/test_retained_text.py", "tests/test_cli.py"]` → exit 0
- `["git", "diff", "tests/test_interactive.py", "tests/test_cli.py"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'.'); import tests.test_localization as t; c=t.OwnerLanguageTest('test_a_message_without_letters_keeps_the_current_language'); c.setUp(); c.env['SESSION_STUB_ECHO']='1'; code,text=c.run_session([t.FRENCH,'123']); print('===TEXT==='); print(text); c.doCleanups()"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization.OwnerLanguageTest.test_a_message_without_letters_keeps_the_current_language", "tests.test_localization.OwnerLanguageTest.test_a_later_message_in_another_language_moves_the_session", "tests.test_session_stream.LanguageTest", "tests.test_session_stream.NonSerialTest"]` → exit 1
- `["python3", "-c", "import sys; sys.path.insert(0,'.'); import tests.test_localization as t; c=t.OwnerLanguageTest('test_a_message_without_letters_keeps_the_current_language'); c.setUp(); c.env['SESSION_STUB_ECHO']='1'; code,text=c.run_session([t.FRENCH,'123']); print('===TEXT==='); print(text); c.doCleanups()"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'.'); from forgel_code import screen; orig=screen.LogPainter.paint\ndef paint(self, comp):\n    print('PAINT block=%r item=%r tail=%r blocks=%r work=%r' % (self.block,self.item,self.tail,[(b.role,b.state,len(b.items)) for b in comp.blocks],comp.work), file=sys.stderr)\n    orig(self,comp)\nscreen.LogPainter.paint=paint\nimport tests.test_localization as t; c=t.OwnerLanguageTest('test_a_message_without_letters_keeps_the_current_language'); c.setUp(); c.env['SESSION_STUB_ECHO']='1'; code,text=c.run_session([t.FRENCH,'123']); print('===TEXT==='); print(text); c.doCleanups()"]` → exit 0
- `["grep", "-rn", "speak(\\|self.active", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization.OwnerLanguageTest", "tests.test_session_stream.LanguageTest", "tests.test_session_stream.NonSerialTest", "tests.test_session_stream.LiveAnswerTest", "tests.test_session_stream.InterruptTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_interactive", "tests.test_localization", "tests.test_idle_refresh", "tests.test_retained_text", "tests.test_session_stream"]` → exit 0
- `["grep", "-rln", "interactive agent environment\\|session core\\|Markup rendering", "docs", "releases", "README.md", "CHANGELOG.md"]` → exit 1
- `["git", "status", "--short"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "Composer\\|KeyDecoder\\|wide\\|wide char\\|East Asian\\|resize\\|PAGE\\|Key(", "tests/test_interactive.py", "tests/test_session_stream.py", "tests/test_screen.py", "tests/test_extras.py", "tests/test_cli.py"]` → exit 0
- `["grep", "-rn", "editor\\|keys\\|terminal\\|wide\\|resize\\|paste", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_session_stream", "tests.test_localization.OwnerLanguageTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_input"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_input"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_input"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli.NoEngineImportTest", "tests.test_input", "tests.test_screen", "tests.test_session_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input", "tests.test_screen"]` → exit 0
- `["grep", "-n", "interactive\\|session\\|console\\|forgel-code\\|chat", "README.md", "docs/engine-contract.md"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_session_stream.InterruptTest", "tests.test_session_stream.NonSerialTest"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "--check"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization.OwnerLanguageTest", "tests.test_session_stream.NonSerialTest", "tests.test_session_stream.LanguageTest"]` → exit 0
- `["grep", "-rn", "MIN_ANSWER_ROWS", "."]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input", "tests.test_screen", "tests.test_session_stream"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["grep", "-n", "\"resume\"\\|\"pause\"\\|def resolve\\|action", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive.SessionFlowTest.test_retry_pause_and_resume_reach_the_engine"]` → exit 0
- `["python3", "-c", "import sys, unittest; sys.path.insert(0,'.'); import tests.test_interactive as t; bad=0\nfor i in range(25):\n    case=t.SessionFlowTest('test_retry_pause_and_resume_reach_the_engine'); result=unittest.TestResult(); case.run(result)\n    if result.failures or result.errors:\n        bad+=1; print('FAIL', i, (result.failures or result.errors)[0][1].splitlines()[-1])\nprint('bad', bad)"]` → exit 0
- `["python3", "-c", "from forgel_code.interactive import resolve; print(resolve('retry t-3')); print(resolve('pause')); print(resolve('resume'))"]` → exit 0
- `["python3", "-c", "import sys, unittest; sys.path.insert(0,'.'); import tests.test_interactive as t; names=['test_retry_pause_and_resume_reach_the_engine','test_accept_and_rework_reach_the_engine','test_switching_project_applies_to_later_requests']; bad=0\nfor i in range(40):\n    for name in names:\n        case=t.SessionFlowTest(name); result=unittest.TestResult(); case.run(result)\n        if result.failures or result.errors:\n            bad+=1; print('FAIL', i, name, (result.failures or result.errors)[0][1].splitlines()[-1])\nprint('bad', bad)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_session_stream", "tests.test_input"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "--check"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
.............................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 477 tests in 345.187s

OK

```

## Actions

- read_file: /Users/okalistratov/Documents/sites/code/pyproject.toml — Check dependencies and package layout.
- bash: git log --oneline -12 && git status --short | head -40 && wc -l forgel_code/*.py | tail -30 — Understand repository state and file sizes.
- read_file: pyproject.toml — Check dependencies and package layout.
- run: ['git', 'log', '--oneline', '-12'] — Check recent history for context on what has been done.
- run: ['wc', '-l', 'forgel_code/interactive.py', 'forgel_code/session.py', 'forgel_code/editor.py', 'forgel_code/keys.py', 'forgel_code/screen.py', 'forgel_code/terminal.py', 'forgel_code/stream.py', 'forgel_code/dialog.py', 'forgel_code/render.py', 'forgel_code/cli.py', 'forgel_code/engine.py'] — Size up the modules before reading relevant ones.
- run: ['git', 'status', '--short'] — Check uncommitted state.
- run: ['grep', '-n', '^class \\|^def \\|^    def ', 'forgel_code/interactive.py'] — Get the structure of the large interactive module.
- run: ['ls', 'docs/program/agent'] — Check whether a prior transcript exists for this task.
- read_file: forgel_code/editor.py — Read the keyboard editor implementation.
- read_file: forgel_code/keys.py — Read key-sequence handling.
- read_file: forgel_code/screen.py — Read the scrollback and prompt rendering module.
- read_file: forgel_code/terminal.py — Read the terminal abstraction (raw mode, size).
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Check whether the current working tree passes the repository gate.
- run: ['git', 'diff', '--stat'] — See the size of modifications to tracked files.
- run: ['git', 'diff', 'forgel_code/interactive.py'] — Inspect how the interactive session was changed.
- read_file: tests/test_localization.py — Read the failing localization tests.
- read_file: tests/test_session_stream.py — Read the session stream tests, including the failing non-serial test.
- read_file: forgel_code/interactive.py — Read the InteractiveSession implementation in full.
- read_file: forgel_code/interactive.py — Read the remaining session methods.
- read_file: forgel_code/stream.py — Read the streaming runner the session uses.
- read_file: tests/test_localization.py — Read wording constants used by localization tests.
- read_file: tests/test_session_stream.py — Read the remaining session stream tests.
- run: ['grep', '-rn', 'composition.work\\|state:\\|accepted:\\|état :\\|состояние', 'tests'] — Find test expectations about the work-state region.
- run: ['grep', '-rn', 'reply_of_first_message\\|assertEqual(text\\|assertEqual(output\\|out.getvalue', 'tests/test_interactive.py', 'tests/test_cli.py', 'tests/test_extras.py', 'tests/test_retained_text.py', 'tests/test_idle_refresh.py'] — Find output-sensitive assertions in the older tests.
- read_file: tests/test_idle_refresh.py — Read idle refresh expectations about repeated state output.
- read_file: tests/test_retained_text.py — Read retained output expectations.
- read_file: tests/test_cli.py — Check CLI interactive output expectations.
- read_file: tests/test_interactive.py — Check older interactive output expectations.
- read_file: tests/test_screen.py — Read the screen tests to understand intended composition and log behavior.
- run: ['grep', '-rn', 'PROMPT\\|forgel> ', 'tests/test_interactive.py', 'tests/test_session_stream.py', 'tests/test_localization.py', 'tests/test_idle_refresh.py', 'tests/test_retained_text.py', 'tests/test_cli.py'] — Find prompt-related expectations that the new continuous renderer must satisfy.
- run: ['git', 'diff', 'tests/test_interactive.py', 'tests/test_cli.py'] — See what prior work changed in existing tests.
- run: ['python3', '-c', "import sys; sys.path.insert(0,'.'); import tests.test_localization as t; c=t.OwnerLanguageTest('test_a_message_without_letters_keeps_the_current_language'); c.setUp(); c.env['SESSION_STUB_ECHO']='1'; code,text=c.run_session([t.FRENCH,'123']); print('===TEXT==='); print(text); c.doCleanups()"] — Inspect the actual captured output of the failing localization case.
- edit_file: forgel_code/interactive.py — Track the accepted language separately from the language of the running reply.
- edit_file: forgel_code/interactive.py — Encapsulate the language switch and the stale-state handling.
- edit_file: forgel_code/interactive.py — Show the work state on every surface, including a captured stream.
- edit_file: forgel_code/interactive.py — Resolve the message language without moving a reply that is already running.
- edit_file: forgel_code/interactive.py — Attach the message language to its request and switch at once when idle.
- edit_file: forgel_code/interactive.py — Use each queued request's own language when its answer starts.
- run: ['python3', '-m', 'unittest', 'tests.test_localization.OwnerLanguageTest.test_a_message_without_letters_keeps_the_current_language', 'tests.test_localization.OwnerLanguageTest.test_a_later_message_in_another_language_moves_the_session', 'tests.test_session_stream.LanguageTest', 'tests.test_session_stream.NonSerialTest'] — Verify the targeted fixes before running the full gate.
- run: ['python3', '-c', "import sys; sys.path.insert(0,'.'); import tests.test_localization as t; c=t.OwnerLanguageTest('test_a_message_without_letters_keeps_the_current_language'); c.setUp(); c.env['SESSION_STUB_ECHO']='1'; code,text=c.run_session([t.FRENCH,'123']); print('===TEXT==='); print(text); c.doCleanups()"] — Inspect the resulting output after the work-state change.
- run: ['python3', '-c', "import sys; sys.path.insert(0,'.'); from forgel_code import screen; orig=screen.LogPainter.paint\ndef paint(self, comp):\n    print('PAINT block=%r item=%r tail=%r blocks=%r work=%r' % (self.block,self.item,self.tail,[(b.role,b.state,len(b.items)) for b in comp.blocks],comp.work), file=sys.stderr)\n    orig(self,comp)\nscreen.LogPainter.paint=paint\nimport tests.test_localization as t; c=t.OwnerLanguageTest('test_a_message_without_letters_keeps_the_current_language'); c.setUp(); c.env['SESSION_STUB_ECHO']='1'; code,text=c.run_session([t.FRENCH,'123']); print('===TEXT==='); print(text); c.doCleanups()"] — Trace the log painter's paint order to find why the final state precedes the answer.
- run: ['grep', '-rn', 'speak(\\|self.active', 'forgel_code/interactive.py'] — Check whether the older speak path is still used and where an active flag belongs.
- edit_file: forgel_code/interactive.py — Track a request as running from its start rather than from the engine process.
- edit_file: forgel_code/interactive.py — Let the visible state say running as soon as a request starts.
- edit_file: forgel_code/interactive.py — Mark the request running at its start.
- edit_file: forgel_code/interactive.py — Return the visible state to idle once the answer has ended.
- run: ['python3', '-m', 'unittest', 'tests.test_localization.OwnerLanguageTest', 'tests.test_session_stream.LanguageTest', 'tests.test_session_stream.NonSerialTest', 'tests.test_session_stream.LiveAnswerTest', 'tests.test_session_stream.InterruptTest'] — Verify the language, work-state and live-answer behaviour together.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_interactive', 'tests.test_localization', 'tests.test_idle_refresh', 'tests.test_retained_text', 'tests.test_session_stream'] — Run the session, screen and localization suites after the changes.
- run: ['grep', '-rln', 'interactive agent environment\\|session core\\|Markup rendering', 'docs', 'releases', 'README.md', 'CHANGELOG.md'] — Find the plan and sibling task descriptions to confirm which files belong to this task.
- run: ['git', 'status', '--short'] — Re-check the working tree file set.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the full repository gate after the fixes.
- run: ['grep', '-rn', 'Composer\\|KeyDecoder\\|wide\\|wide char\\|East Asian\\|resize\\|PAGE\\|Key(', 'tests/test_interactive.py', 'tests/test_session_stream.py', 'tests/test_screen.py', 'tests/test_extras.py', 'tests/test_cli.py'] — Check test coverage for the keyboard editor, wide characters and resizing.
- run: ['grep', '-rn', 'editor\\|keys\\|terminal\\|wide\\|resize\\|paste', 'tests'] — Find all tests of the new input and terminal modules.
- read_file: forgel_code/markup.py — Check display-width handling for wide characters and wrapping.
- edit_file: forgel_code/screen.py — Use Unicode display widths for input wrapping and the caret column.
- edit_file: forgel_code/screen.py — Add cell-width helpers used by the input region.
- read_file: forgel_code/screen.py — Read the current input_lines body before replacing it.
- edit_file: forgel_code/screen.py — Make input wrapping and the caret column follow display cells.
- edit_file: forgel_code/interactive.py — Repaint promptly when the terminal size changes, preserving the composed text.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_session_stream', 'tests.test_localization.OwnerLanguageTest'] — Check the cell-aware input and resize change against existing tests.
- write_file: tests/test_input.py — Add key, editor, wide-character and resize tests for the requirements.
- run: ['python3', '-m', 'unittest', 'tests.test_input'] — Run the new input, key and resize tests.
- edit_file: tests/test_input.py — Correct the test's caret expectations to the editor's actual positions.
- run: ['python3', '-m', 'unittest', 'tests.test_input'] — Re-run the new input tests after correcting expectations.
- edit_file: tests/test_input.py — Match the readline-style word deletion behavior.
- run: ['python3', '-m', 'unittest', 'tests.test_input'] — Confirm the input tests now pass.
- edit_file: tests/test_input.py — Delete the word the caret is on rather than moving past it first.
- run: ['python3', '-m', 'unittest', 'tests.test_input'] — Confirm the input tests pass.
- read_file: tests/test_cli.py — Check the import allowlist affected by the new unicodedata dependency.
- edit_file: tests/test_cli.py — Allow the stdlib module used for display widths.
- run: ['python3', '-m', 'unittest', 'tests.test_cli.NoEngineImportTest', 'tests.test_input', 'tests.test_screen', 'tests.test_session_stream'] — Verify the import allowlist, screen and session suites after the width change.
- edit_file: forgel_code/screen.py — Never wrap the input wider than the available display area.
- edit_file: tests/test_input.py — Use a width where the prompt plus four cells fits exactly.
- run: ['python3', '-m', 'unittest', 'tests.test_input', 'tests.test_screen'] — Verify input rendering after the width clamp.
- run: ['grep', '-n', 'interactive\\|session\\|console\\|forgel-code\\|chat', 'README.md', 'docs/engine-contract.md'] — Check whether user documentation still describes the old line-based console.
- run: ['git', 'diff', '--stat'] — Review the total tracked-file change size before final verification.
- read_file: README.md — Read the interactive session documentation for accuracy against the new behavior.
- edit_file: README.md — Document the continuous keyboard-driven session behavior the task delivers.
- edit_file: README.md — Remove the now-inaccurate transcript statement.
- edit_file: tests/test_session_stream.py — Assert the visible work state moves between running and idle.
- edit_file: tests/test_session_stream.py — Cover interrupting a run from the keyboard and continuing in the same session.
- run: ['python3', '-m', 'unittest', 'tests.test_session_stream.InterruptTest', 'tests.test_session_stream.NonSerialTest'] — Verify keyboard interruption and the work-state assertions.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the complete repository gate with the new input tests and documentation change.
- run: ['git', 'diff', '--check'] — Check for whitespace errors before finishing.
- run: ['git', 'status', '--short'] — List the change set for the completion report.
- read_file: forgel_code/interactive.py — Review the language helper and constructor additions.
- read_file: forgel_code/interactive.py — Review the accept path after the language and queue changes.
- edit_file: forgel_code/interactive.py — Refresh the work region at once when a language change drops the retained state.
- run: ['python3', '-m', 'unittest', 'tests.test_localization.OwnerLanguageTest', 'tests.test_session_stream.NonSerialTest', 'tests.test_session_stream.LanguageTest'] — Check that immediate work-state sync keeps language ordering intact.
- read_file: forgel_code/screen.py — Review the frame layout before making it fit every display height.
- edit_file: forgel_code/screen.py — Keep the composed frame within every display height while the caret stays visible.
- run: ['grep', '-rn', 'MIN_ANSWER_ROWS', '.'] — Check whether the now-unused layout constant is referenced anywhere.
- edit_file: forgel_code/screen.py — Drop the layout constant the height-aware frame no longer uses.
- edit_file: tests/test_input.py — Cover the frame staying within a small display and keeping the caret visible.
- run: ['python3', '-m', 'unittest', 'tests.test_input', 'tests.test_screen', 'tests.test_session_stream'] — Verify the height-aware frame and interaction tests.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Final full repository gate after layout, width and documentation changes.
- read_file: tests/test_interactive.py — Read the flaky retry/pause/resume test.
- run: ['grep', '-n', '"resume"\\|"pause"\\|def resolve\\|action', 'forgel_code/interactive.py'] — Check how pause and resume intents are resolved.
- run: ['python3', '-m', 'unittest', 'tests.test_interactive.SessionFlowTest.test_retry_pause_and_resume_reach_the_engine'] — Try to reproduce the intermittent missing resume call in isolation.
- run: ['python3', '-c', "import sys, unittest; sys.path.insert(0,'.'); import tests.test_interactive as t; bad=0\nfor i in range(25):\n    case=t.SessionFlowTest('test_retry_pause_and_resume_reach_the_engine'); result=unittest.TestResult(); case.run(result)\n    if result.failures or result.errors:\n        bad+=1; print('FAIL', i, (result.failures or result.errors)[0][1].splitlines()[-1])\nprint('bad', bad)"] — Stress the intermittent session action test to expose the race.
- run: ['python3', '-c', "from forgel_code.interactive import resolve; print(resolve('retry t-3')); print(resolve('pause')); print(resolve('resume'))"] — Confirm the three action phrases resolve deterministically.
- edit_file: forgel_code/interactive.py — Make a request busy atomically with taking it from the queue.
- edit_file: forgel_code/interactive.py — Check the running flag and the queue under one lock.
- edit_file: forgel_code/interactive.py — Do not read the engine state while a request is starting or running.
- edit_file: forgel_code/interactive.py — Treat a request that has just been started as running, not idle.
- edit_file: forgel_code/interactive.py — Keep the visible state accurate on the direct answer path too.
- run: ['python3', '-c', "import sys, unittest; sys.path.insert(0,'.'); import tests.test_interactive as t; names=['test_retry_pause_and_resume_reach_the_engine','test_accept_and_rework_reach_the_engine','test_switching_project_applies_to_later_requests']; bad=0\nfor i in range(40):\n    for name in names:\n        case=t.SessionFlowTest(name); result=unittest.TestResult(); case.run(result)\n        if result.failures or result.errors:\n            bad+=1; print('FAIL', i, name, (result.failures or result.errors)[0][1].splitlines()[-1])\nprint('bad', bad)"] — Stress the session action paths after fixing the start race.
- run: ['python3', '-m', 'unittest', 'tests.test_session_stream', 'tests.test_input'] — Check the session and input suites after the busy-state change.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the full gate again after fixing the worker-start race.
- run: ['git', 'diff', '--check'] — Final whitespace check.
- run: ['git', 'status', '--short'] — Confirm the final change set.
- read_file: forgel_code/dialog.py — Understand the saved-dialog module included in the change set.
- read_file: tests/stub_engine.py — Understand the streaming stub used by the session tests.
