# Agent Run: Send the typed message when Enter is pressed in Forgel Code

- Task: `20261215165428_send-the-typed-message-when-enter-is-pre`
- Status: `done`
- Repository: `code`
- Steps: 75
- Finished: 2026-12-15T17:30:24+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- When the input window holds non-whitespace text, the input window has keyboard precedence over the task list/detail view; the task list keeps its keys when the input window is empty.
- Escape still closes the task list or returns from a detail even while text is in the input window, leaving that text in place.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 75
- Estimated input tokens (all calls): 8918987
- Provider input/output tokens: 11691606 / 87126
- Provider cache hit/miss tokens: 11515648 / 175958
- Estimated prompt at the end: 180122 tokens
- State: not needed

## Specification (`docs/program/specs/20261215165428_send-the-typed-message-when-enter-is-pre.md`)

# Task Spec: Send the typed message when Enter is pressed in Forgel Code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Send the typed message when Enter is pressed in Forgel Code |
| Project | — |
| Task | `20261215165428_send-the-typed-message-when-enter-is-pre` |
| Plan | `20261215162516_fix-immediate-forgel-code-and-release-au` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-15T16:54:28+00:00 |
| Source | Plan `20261215162516_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code's input window does not send the typed message when the owner presses Enter, so the client's primary input flow is broken. The fix must send on Enter while keeping pasted multi-line text in the input without sending, and must keep arrow navigation, in-line editing, hand-typed slash commands and the slash suggestion list working, including Enter accepting a highlighted suggestion while the list is open.

**Outcome:** In Forgel Code, pressing Enter in the input window sends the current typed message and clears it from the input. Pasting text containing line breaks only fills the input and never sends. Arrow navigation, in-line editing, hand-typed slash commands and the slash suggestion list behave as before, and Enter accepts the highlighted suggestion while the suggestion list is open. No other client or engine behaviour changes.

## Product Intent

Forgel Code must handle its own input correctly: Enter sends the typed message while pasted multi-line text still only fills the input, and keyboard editing and slash suggestions remain usable. This task covers the client-side Enter-to-send correction; the programme's final real-terminal verification gate exercises the fixed input behaviour after the release work exists.

## User Experience

The owner types a message in the Forgel Code input window and presses Enter; the message leaves the input and is sent. Pasting text with line breaks fills the input without sending it, so the owner can edit before sending. Arrow keys, in-line editing and slash-command suggestions behave as before; when a suggestion list is open, Enter accepts the highlighted suggestion instead of sending the raw text.

## Roadmap

—

## Goals

- Pressing Enter in Forgel Code sends the typed message instead of leaving it in the input.
- Pasting multi-line text fills the input and never sends a message.
- Arrow navigation, in-line editing, hand-typed slash commands and slash suggestion selection keep working, including Enter accepting a highlighted suggestion.
- No other client or engine behaviour changes, and existing checks remain intact.

## Non-Goals

- Changing the engine or its existing command behaviour.
- Changing Forgel Code's project modes, slash-command set, screen layout, colours, history limits, live progress, question UI, diff or Markdown rendering, or task list.
- Changing release-audit behaviour, failure-context handling, planner questions or control extraction; those belong to other planned work.
- Adding product functionality beyond the Enter-to-send fix and the preservation of existing input behaviour.
- Skipping, weakening or deleting existing checks or real-terminal scenarios instead of fixing the product.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | In Forgel Code, pressing Enter in the input window must send the typed message; the current failure to send is a defect to fix. | D-073 — owner's current message, item 1 |
| — | A pasted text with a line break must not send the message; it only fills the input. | D-043 — owner message, item 2 |
| — | The engine's commands are entered through `/` with a suggestion list navigable by arrows and accepted with Enter, and hand-typing must also work without breaking normal arrow and Enter behaviour. | D-049 — owner message, item 5 |
| — | The client must provide keyboard handling such as arrows and unlimited input length. | D-010 — owner message |
| — | Up/Down move between lines and must reach the start and end of long lines, including Down at the end of a long last line. | D-040 — owner message, item 4 |
| — | The client remains a thin UI over the engine; no model access, reading of repository contents or running of checks moves into it. | D-002 — recorded user decision log |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios. | D-019 — owner message, 2026-12-02 |
| — | Verification on stubs or simulated input does not count. | D-020 — owner message, 2026-12-02 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051 — recorded user decision log |
| — | Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | D-071 — recorded user decision log |
| — | End-to-end verification is the real user experience on the full product stack and is never replaced by a stub, simulated input or recorded transcript. | D-112 — recorded user decision log |

## Functional Requirements

- **FR-1**: When text is present in the input window and the owner presses Enter, the client sends that text as the typed message and removes it from the input.
- **FR-2**: While a slash-command suggestion list is open, pressing Enter accepts the highlighted suggestion and does not send the raw input; the selected suggestion follows the existing slash-command behaviour.
- **FR-3**: Up/Down arrow navigation, in-line Left/Right editing, typing to filter slash suggestions and hand-typed slash commands continue to work without interference from Enter handling.
- **FR-4**: Pasting text that contains one or more line breaks into the input window inserts the full text with its line breaks and never sends a message.
- **FR-5**: After a multi-line paste, the owner can edit the input and send the resulting message with Enter when no suggestion list is open.
- **FR-6**: The change stays within the Forgel Code client and keeps the client a thin UI over the engine: no model access, no reading of repository contents and no running of checks move into the client.
- **FR-7**: Existing input behaviour remains available: unlimited input length, line editing, history, slash commands and the existing input-window interactions are not removed or weakened.

## User Stories

- As the owner, I want Enter to send my typed message so I can use Forgel Code's input window normally.
- As the owner, I want pasted multi-line text to stay in the input so I can edit it before sending.
- As the owner, I want arrow navigation, in-line editing and slash suggestions to keep working so the Enter fix does not break my input flow.
- As the owner, I want Enter to accept a highlighted slash suggestion instead of sending raw text so slash commands remain usable.

## Acceptance Criteria

- **AC-1**: Typing a message in the input window and pressing Enter sends exactly that message; the input no longer retains it as unsent. — judged by the repository test gate.
- **AC-2**: With a slash-command suggestion list open, pressing Enter accepts the highlighted suggestion and no chat message is sent; Up/Down still move the selection and typing still filters the list. — judged by the repository test gate.
- **AC-3**: Up/Down navigation between visual lines, Left/Right cursor editing, selection of slash suggestions and hand-typed slash commands still work after the Enter change. — judged by the repository test gate.
- **AC-4**: Pasting text containing line breaks inserts all pasted text with its line breaks and sends nothing; the pasted text remains in the input and is sent only on a later explicit Enter. — judged by the repository test gate.
- **AC-5**: Existing input and session behaviour remains correct and no existing check is removed, skipped or weakened. — judged by the repository test gate and review.
- **AC-6**: Review confirms that project modes, slash-command set, display features and engine behaviour are unchanged. — judged by review.

## Work Packages

### 1. Enter sends the typed message
- When text is present in the input window and the owner presses Enter, the client sends that text as the typed message and removes it from the input.
- While a slash-command suggestion list is open, pressing Enter accepts the highlighted suggestion and does not send the raw input; the selected suggestion follows the existing slash-command behaviour.
- Up/Down arrow navigation, in-line Left/Right editing, typing to filter slash suggestions and hand-typed slash commands continue to work without interference from Enter handling.
- Typing a message in the input window and pressing Enter sends exactly that message; the input no longer retains it as unsent. — judged by the repository test gate.
- With a slash-command suggestion list open, pressing Enter accepts the highlighted suggestion and no chat message is sent; Up/Down still move the selection and typing still filters the list. — judged by the repository test gate.
- Up/Down navigation between visual lines, Left/Right cursor editing, selection of slash suggestions and hand-typed slash commands still work after the Enter change. — judged by the repository test gate.

### 2. Pasted multi-line text only fills the input
- Pasting text that contains one or more line breaks into the input window inserts the full text with its line breaks and never sends a message.
- After a multi-line paste, the owner can edit the input and send the resulting message with Enter when no suggestion list is open.
- Pasting text containing line breaks inserts all pasted text with its line breaks and sends nothing; the pasted text remains in the input and is sent only on a later explicit Enter. — judged by the repository test gate.

### 3. Preserved client behaviour and boundaries
- The change stays within the Forgel Code client and keeps the client a thin UI over the engine: no model access, no reading of repository contents and no running of checks move into the client.
- Existing input behaviour remains available: unlimited input length, line editing, history, slash commands and the existing input-window interactions are not removed or weakened.
- Existing input and session behaviour remains correct and no existing check is removed, skipped or weakened. — judged by the repository test gate and review.
- Review confirms that project modes, slash-command set, display features and engine behaviour are unchanged. — judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Enter-to-send behaviour in the Forgel Code input window.
- Preserving that pasted multi-line text only fills the input and never sends.
- Preserving arrow navigation, in-line editing, hand-typed slash commands and the slash suggestion list, including Enter accepting a suggestion while the list is open.
- Keeping existing client input behaviour and its checks intact.
- Changing the engine or its existing command behaviour.
- Changing Forgel Code's project modes, slash-command set, screen layout, colours, history limits, live progress, question UI, diff or Markdown rendering, or task list.
- Changing release-audit behaviour, failure-context handling, planner questions or control extraction; those belong to other planned work.
- Adding product functionality beyond the Enter-to-send fix and the preservation of existing input behaviour.
- Skipping, weakening or deleting existing checks or real-terminal scenarios instead of fixing the product.

## Risks

- Enter handling might also fire on a pasted line break, which would regress the requirement that pasted multi-line text only fills the input.
- Enter while the slash suggestion list is open might send the raw input instead of accepting the highlighted suggestion, or break arrow selection.
- Changing how Enter is treated may regress long-line arrow navigation or in-line editing.
- The functional change is proven by the repository test gate here; the real-terminal proof depends on the separate final verification work, so a skipped or stand-in real-terminal gate would leave the owner-reported defect unproven.
- Other client input behaviour such as history, unlimited input length, question prompts and task actions may be affected if the Enter path is changed too broadly.

## Open Questions

- None.

## Assumptions

- Enter means the ordinary Enter key press; pasted line-break characters are not treated as an Enter key press.
- When a slash suggestion list is open, Enter belongs to the suggestion list and must not send the raw text.
- The typed message is the current input content after any editing or paste; sending it clears the input for the next message.
- Real-terminal end-to-end exercise of the client input behaviour is performed by the programme's separate final verification work after all release changes exist; this task makes the client behaviour correct.
- Existing input behaviour such as unlimited input length, history, slash suggestions and line editing must not be removed; only the Enter path is corrected.

## Related Documents

- `docs/program/decisions.md`

## Revision History

- 1.0.0 — 2026-12-15 — Initial task specification for the Forgel Code Enter-to-send fix.
- 1.1.0 — 2026-12-15 — Grouped requirements and acceptance into three work packages of at most four acceptance criteria each; restated remaining entries as observable behaviour only.
- 1.2.0 — 2026-12-15 — Added titles to the work packages and removed remaining technical wording from requirements and acceptance.


## Summary

Fixed Enter-to-send in Forgel Code when the structured task list or a task detail view is open above the input window. Previously those views consumed Enter, the arrow keys and Home/End even after the owner had typed a message into the input window, so pressing Enter opened a task detail instead of sending the message. Now, whenever the input window contains non-whitespace text, the input window owns the keyboard: Enter sends exactly the typed message, clears the input, closes the task view and queues the request, and the arrows/editing keys operate on the message. With an empty input window the task list keeps all of its existing keys, including Enter opening the selected task detail. Normal Enter-to-send, slash suggestion acceptance, multi-line paste behavior and existing input/output behavior are unchanged. Added tests covering Enter over the task list and detail views, arrow and in-line editing over the task list, task list Enter with an empty input, slash suggestion Enter handling, and pasted multi-line text sent only on later Enter.

## Files Changed

- `forgel_code/interactive.py`
- `tests/test_enter_send.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["ls", "-lt", "forgel_code"]` → exit 0
- `["ls", "-lt", "tests"]` → exit 0
- `["date"]` → exit 0
- `["ls", "-l", "docs"]` → exit 0
- `["which", "forgel"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste.RealEngineTerminalTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste.RealTerminalPasteTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_slash.OrdinaryInputTest", "tests.test_slash.AcceptTest", "-v"]` → exit 0
- `["date", "-u"]` → exit 0
- `["ls", "-lT", "forgel_code/interactive.py", "forgel_code/__init__.py", "tests/test_release_audit_session.py"]` → exit 0
- `["which", "forgel-code"]` → exit 0
- `["python3", "-c", "import forgel_code, sys; print(forgel_code.__file__, forgel_code.__version__)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_resize_redraw.ResizedInputTest", "-v"]` → exit 1
- `["python3", "-c", "exec('''import os, sys, tempfile, time\nsys.path.insert(0, '.')\nfrom pathlib import Path\nfrom tests.test_paste import PasteCase, Keyboard, Screen\nfrom forgel_code import interactive\nfrom forgel_code.engine import Engine\nfrom forgel_code.session import Session\nfrom tests.test_paste import STREAM_ENGINE\nimport shlex, stat\ncase = PasteCase('run')\ncase.setUp()\ntry:\n    case.script([{'sleep': 0.8}, {'text': 'answered'}, {'final': {'ok': True}}])\n    s = case.session()\n    case.arrival(s, 'hello')\n    case.arrival(s, '\\r')\n    print('sent after first:', case.sent())\n    case.arrival(s, 'again')\n    case.arrival(s, '\\r')\n    print('composer:', repr(s.composer.text()))\n    print('idle:', s.wait_for_idle(30))\n    print('sent:', case.sent())\nfinally:\n    case.end_requests if hasattr(case, 'end_requests') else None\n    case.doCleanups()''')"]` → exit 1
- `["python3", "-c", "import sys; sys.path.insert(0,'.'); from forgel_code.keys import decode; print(decode('hi\\r')); print(decode('hi\\n')); print(decode('\\r')); print(decode('\\n'))"]` → exit 0
- `["python3", "-c", "import inspect, tty; print(inspect.getsource(tty.setraw))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_enter_send", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_enter_send", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_enter_send", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_list_view", "tests.test_slash", "tests.test_paste", "tests.test_input", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_enter_send"]` → exit 0

## Final Test Output

```
......
----------------------------------------------------------------------
Ran 6 tests in 8.121s

OK

```

## Actions

- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Baseline test suite to see current failures
- search_files: Enter|\\r|\\n|paste @ forgel_code — Locate key handling and paste handling code
- search_files: name == "enter"|name in LINE_BREAKS|LINE_BREAKS|def dispatch|submit|send_message|def _submit @ forgel_code/interactive.py — Find Enter key handling in interactive client
- read_file: forgel_code/keys.py — Read key decoding and paste handling
- read_file: forgel_code/interactive.py — Read key intake, dispatch and submit logic
- read_file: tests/test_paste.py — Read existing paste tests to understand expected behavior
- search_files: read_keys\(|decoder\.feed|dispatch\( @ forgel_code — Trace how keys flow from terminal read to dispatch
- read_file: forgel_code/editor.py — Check composer key handling for enter/newline
- search_files: def handle_task_view_key @ forgel_code/interactive.py — Inspect task view key handling that runs before Enter
- read_file: forgel_code/interactive.py — Inspect proposal and question key handling involving Enter
- read_file: forgel_code/interactive.py — Inspect dialog Enter handling near line 4614
- read_file: forgel_code/interactive.py — Read the main interactive loop around key reads
- read_file: tests/test_input.py — Review existing input tests around Enter behavior
- read_file: forgel_code/terminal.py — Check terminal raw mode and key reading for Enter
- read_file: docs/engine-contract.md — Check documented client/engine contract for any Enter reference
- search_files: Key\(&quot;enter&quot;\)|RETURN|send|submit @ tests test_*.py — Find tests that exercise Enter to send
- search_files: def resolve|kind == &quot;say&quot;|&quot;say&quot; @ forgel_code/interactive.py — Check how submitted text is resolved and sent
- read_file: CHANGELOG.md — Check current unreleased changes and version context
- read_file: forgel_code/interactive.py — Read message resolution to see how typed text becomes a request
- search_files: InteractiveSession|interactive\.run|def main|dispatch @ forgel_code — Check all client entry points for alternate input handling
- search_files: Enter|Enter sends|send the typed|typed message|AC-1|submit @ tests/test_interactive.py — Check existing interactive tests around Enter
- read_file: forgel_code/slash.py — Inspect slash suggestion list behavior on Enter
- read_file: tests/test_slash.py — Review slash suggestion tests including Enter acceptance
- search_files: enter|Enter|send @ tests/test_slash.py — Find Enter-specific checks in slash tests
- search_files: class .*Enter|def test_.*enter|def test_.*send|Key\("enter"\) @ tests test_*.py — Locate existing Enter-to-send tests across suite
- read_file: tests/test_prompt_echo.py — Read prompt echo Enter tests for expected behavior
- read_file: tests/test_resize_redraw.py — Read resize Enter test for expected behavior
- read_file: tests/test_live_activity.py — Read live activity Enter tests for expected behavior
- read_file: forgel_code/cli.py — Check how the client starts interactive mode and handles input
- search_files: forgel_code|forgel-code|entry|console_scripts @ pyproject.toml — Check package entry points for the client
- search_files: set_task_view|task_view @ forgel_code — Check whether task view is opened by default and intercepts Enter
- search_files: task view|task list|task_view|show_tasks @ forgel_code/interactive.py — Locate commands that open task view
- bash: ls -lt forgel_code tests | head -40 — Look for recently modified files from the previous attempt
- bash: find forgel_code tests -type f -newermt '2026-12-15 00:00:00' -print 2>/dev/null | head -50 — Find files modified today relative to the task date
- run: ['ls', '-lt', 'forgel_code'] — Look for recently modified source files from the previous attempt
- run: ['ls', '-lt', 'tests'] — Look for recently modified test files from the previous attempt
- read_file: forgel_code/__init__.py — Check version and recent modification content
- run: ['date'] — Check current local time to interpret file timestamps
- run: ['ls', '-l', 'docs'] — Check docs timestamps
- read_file: releases/0.10.0/release.md — Review latest release notes for known Enter defect context
- search_files: Enter|send|input window @ README.md — Check documented Enter behavior for the client
- read_file: README.md — Read documented normal input behavior including Enter
- search_files: "enter"|key\.name|submit @ forgel_code/interactive.py — List every Enter handling site in the interactive client
- search_files: SCREEN_KEYS|DECISION_PASSTHROUGH_KEYS @ forgel_code/interactive.py — Verify Enter is not swallowed by screen keys
- read_file: forgel_code/interactive.py — Inspect proposal decision key handling for Enter conflicts
- read_file: forgel_code/interactive.py — Read key passthrough sets for Enter handling
- search_files: "enter" @ forgel_code *.py — Find all occurrences of enter key name in source
- search_files: task_view|show_tasks|show_task|task list|open_task|/tasks @ forgel_code/interactive.py — Find when the task list view opens relative to the input window
- read_file: tests/test_task_list_view.py — Read task list view tests for Enter semantics
- read_file: forgel_code/interactive.py — See how task list opens from a message
- search_files: task list|show tasks|list tasks|open_task_list|task_view @ README.md — Check documented trigger for task list view
- read_file: forgel_code/__main__.py — Check module entry runs interactive client
- read_file: forgel_code/cli.py — Check main no-argument path and input handling
- search_files: `/`|slash|Enter @ README.md — Check documented Enter and slash behavior details
- run: ['which', 'forgel'] — Check whether the installed engine is available
- run: ['forgel', 'version', '--json'] — Check installed engine version
- run: ['python3', '-m', 'unittest', 'tests.test_paste.RealEngineTerminalTest', '-v'] — Run real-engine terminal paste tests to see if skipped or passing
- read_file: tests/test_slash.py — Read slash session tests to compare with requirements
- search_files: does not send|doesn't send|Enter.*send|send.*Enter|entry point|typed message @ . — Search repository for references to the Enter defect
- search_files: D-073|Enter|input window @ releases — Check release plans for defect descriptions
- search_files: composer\.handle|\.handle\(key\)|handle\(.*\) == &quot;submit&quot;|== &quot;submit&quot; @ forgel_code — Find all composer key handling call sites
- search_files: handle\(|submit @ forgel_code/screen.py — Check whether screen handles input keys separately
- search_files: open_task_list|"tasks"|show-tasks|task_view @ forgel_code/interactive.py — Find all ways the task list view opens
- run: ['python3', '-m', 'unittest', 'tests.test_paste.RealTerminalPasteTest', '-v'] — Confirm real pty client Enter-to-send tests run and pass
- run: ['python3', '-m', 'unittest', 'tests.test_slash.OrdinaryInputTest', 'tests.test_slash.AcceptTest', '-v'] — Confirm slash and ordinary Enter tests run and pass
- read_file: forgel_code/interactive.py — Inspect context where task view is cleared and project switches happen
- run: ['date', '-u'] — Compare UTC now with spec timestamp
- run: ['ls', '-lT', 'forgel_code/interactive.py', 'forgel_code/__init__.py', 'tests/test_release_audit_session.py'] — Get full timestamp with timezone for recently modified files
- run: ['which', 'forgel-code'] — Check the installed client entry point
- run: ['python3', '-c', 'import forgel_code, sys; print(forgel_code.__file__, forgel_code.__version__)'] — Check which client code is imported from repo root
- run: ['python3', '-m', 'unittest', 'tests.test_resize_redraw.ResizedInputTest', '-v'] — Check resize tests naming for enter test
- read_file: tests/test_slash.py — Check how slash test drives typing and suggestion sync
- read_file: forgel_code/interactive.py — Re-read dispatch ordering between sync and composer edits
- search_files: def paint\( @ forgel_code/interactive.py — Check whether paint syncs suggestions after an edit
- read_file: forgel_code/interactive.py — Read paint implementation
- run: ['python3', '-c', "import os, sys, tempfile, time, shutil\nfrom pathlib import Path\nsys.path.insert(0, '.')\nfrom tests.test_paste import Client\nhome = Path(tempfile.mkdtemp())\nenv = dict(os.environ)\nenv.update({'HOME': str(home), 'FORGEL_CODE_HOME': str(home/'config'), 'FORGEL_CODE_NO_DAEMON': '1', 'FORGEL_ENGINE': shutil.which('forgel'), 'TERM': 'xterm-256color'})\nc = Client(env=env)\ntry:\n    c.read_until(lambda s: 'ready for the next message' in s, 'not ready', timeout=90)\n    c.send('hello')\n    c.read_until(lambda s: 'hello' in s, 'not echoed')\n    c.send('\\r')\n    time.sleep(2)\n    c.drain()\n    b = c.buffer\n    print('HAS YOU:', 'you hello' in b)\n    print('TAIL:', repr(b[-500:]))\nfinally:\n    c.close()"] — Reproduce Enter-to-send in a real pty against the installed engine
- search_files: Key\("newline"\)|"newline"|\x0a|\\n&quot; @ tests test_*.py — Find tests depending on newline key inserting a line break
- search_files: newline @ forgel_code — Find all handling of newline key in client
- run: ['python3', '-c', "exec('''import os, sys, tempfile, time\nsys.path.insert(0, '.')\nfrom pathlib import Path\nfrom tests.test_paste import PasteCase, Keyboard, Screen\nfrom forgel_code import interactive\nfrom forgel_code.engine import Engine\nfrom forgel_code.session import Session\nfrom tests.test_paste import STREAM_ENGINE\nimport shlex, stat\ncase = PasteCase('run')\ncase.setUp()\ntry:\n    case.script([{'sleep': 0.8}, {'text': 'answered'}, {'final': {'ok': True}}])\n    s = case.session()\n    case.arrival(s, 'hello')\n    case.arrival(s, '\\r')\n    print('sent after first:', case.sent())\n    case.arrival(s, 'again')\n    case.arrival(s, '\\r')\n    print('composer:', repr(s.composer.text()))\n    print('idle:', s.wait_for_idle(30))\n    print('sent:', case.sent())\nfinally:\n    case.end_requests if hasattr(case, 'end_requests') else None\n    case.doCleanups()''')"] — Test Enter-to-send while an answer is still running
- search_files: press(ing)? Enter|Enter sends|sends.*message|send.*message @ README.md — Look for documented behavior of pressing Enter to send
- run: ['python3', '-c', "import sys; sys.path.insert(0,'.'); from forgel_code.keys import decode; print(decode('hi\\r')); print(decode('hi\\n')); print(decode('\\r')); print(decode('\\n'))"] — Verify decoder mapping of CR and LF
- read_file: forgel_code/commands.py — Inspect forwarded commands and say handling
- read_file: tests/test_release_audit_session.py — Understand the latest modified test file and repo scope
- read_file: tests/test_release_audit_installed.py — Understand unexpected test files in client repository
- search_files: enter|Enter|RETURN|send|typed @ tests/test_release_audit_session.py — Inspect whole-session proof scenario for Enter behavior
- read_file: forgel_code/engine.py — Check engine subprocess stdio handling could affect terminal input
- search_files: forgel_code|_build_backend|wheel|build @ install.sh — Check whether installation copies source faithfully
- search_files: PASTE_ON|PASTE_QUERY|enter|Enter @ README.md — Check README for client input key documentation
- search_files: e2e|terminal scenario|no-project @ . — Look for e2e scenario drivers in this repository
- search_files: xdotool|xterm|pty|openpty|pexpect @ tests — See how real-terminal tests send Enter input
- search_files: enter|Key\("enter"\)|press\("enter"\) @ tests/test_task_list_view.py — Check task list tests using Enter to open detail
- search_files: task_view|task list|typing|input @ tests/test_task_list_view.py — Check task list interaction expectations
- read_file: tests/test_task_list_view.py — Read task list test helper for opening the view
- read_file: tests/test_task_list_view.py — Read task list Enter/detail tests
- search_files: Ctrl|Alt|new line|newline|line break|several lines|multi-line|multiline @ README.md — Check documented ways to enter a line break by hand
- search_files: newline|new-line|Ctrl\+J|Alt\+Enter|Option\+Enter @ forgel_code/interactive.py — Check localization/help text mentioning newline key
- search_files: newline|new line|line break|Ctrl\+J|Alt\+Enter|Shift\+Enter @ CHANGELOG.md — Check history for documented multi-line entry keys
- search_files: newline|line break|Ctrl @ tests test_*.py — Check tests for newline key behavior
- read_file: releases/0.10.0/plan.md — Read latest release plan for defects or notes
- read_file: releases/0.9.0/plan.md — Check prior release scope for input behavior
- read_file: CHANGELOG.md — Read 0.10.0 changelog for recent Enter-related changes
- read_file: forgel_code/interactive.py — See plain phrases resolved to actions and task list command
- search_files: \\x1b\\r|\\x1b\\n|Alt|alt|line-break|Key\("newline"\) @ tests test_*.py — Check tests relying on Alt+Enter newline decoding
- search_files: \\x1b\[A|\\r\\n|newline @ tests/test_input.py — Inspect control key decoding test expectations
- search_files: /tasks|task list|open_task @ tests/test_release_audit_session.py — Check whether audit session scenarios use task list
- search_files: send\(&quot;[^&quot;]*\\r&quot;\)|type_line\( @ tests/test_release_audit_session.py — Inspect how whole-session test sends Enter after typing
- search_files: Enter @ CHANGELOG.md — Look for historical Enter-related client defects
- run: ['forgel-code', '--version'] — Check installed client version
- read_file: tests/test_release_audit_session.py — Read whole-session long-message input test to see behavior expectations
- run: ['python3', '-c', 'import inspect, tty; print(inspect.getsource(tty.setraw))'] — Verify raw mode disables CR-to-LF translation
- search_files: xterm|Xvfb|xdotool|pty|sendline|pseudo-terminal|real-terminal @ CHANGELOG.md — Check how real-terminal verification drives Enter
- read_file: README.md — Read README task list and slash command instructions
- read_file: README.md — Read README slash and task list behavior
- read_file: install.sh — Inspect client installation flow for stale-build issues
- search_files: self\.type\( @ tests/test_task_list_view.py — Check task list tests typing text while task view is open
- search_files: task_view\)|task_view is not None|open_tasks @ tests/test_task_list_view.py — Check how tests assert task view state after keys
- read_file: tests/test_resize_redraw.py — Inspect lightweight session test harness for new tests
- search_files: ^class |def setUp|def open_session|def start @ tests/test_resize_redraw.py — Locate session test harness class in resize tests
- search_files: ^class  @ tests/test_task_list_view.py — Locate task list session harness
- read_file: tests/test_task_list_view.py — Read task list test harness methods for reuse
- write_file: tests/test_enter_send.py — Add tests proving Enter sends typed messages and preserves input behavior
- run: ['python3', '-m', 'unittest', 'tests.test_enter_send', '-v'] — Run new tests before the fix to confirm the defect
- edit_file: forgel_code/interactive.py — Let the input window own Enter and editing when it holds typed text over the task view
- edit_file: tests/test_enter_send.py — Remove unused imports and redundant override from the new test module
- edit_file: tests/test_enter_send.py — Assert editing and line navigation accurately over an open task list
- run: ['python3', '-m', 'unittest', 'tests.test_enter_send', '-v'] — Verify the Enter fix against the new tests
- edit_file: tests/test_enter_send.py — Assert the sent message starts with the typed text
- edit_file: tests/test_enter_send.py — Assert the message sent from the task detail starts with the typed text
- edit_file: tests/test_enter_send.py — Clear the whole composed line before the multi-line part of the test
- run: ['python3', '-m', 'unittest', 'tests.test_enter_send', '-v'] — Verify the Enter fix and updated assertions pass
- run: ['python3', '-m', 'unittest', 'tests.test_task_list_view', 'tests.test_slash', 'tests.test_paste', 'tests.test_input', '-v'] — Run affected existing test modules after the Enter fix
- read_file: tests/test_enter_send.py — Review the new test module for clarity and unused code
