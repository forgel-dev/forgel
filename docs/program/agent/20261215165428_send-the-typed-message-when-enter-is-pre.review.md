# Task Review: Send the typed message when Enter is pressed in Forgel Code

- Task: `20261215165428_send-the-typed-message-when-enter-is-pre`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-15T17:32:10+00:00

## Summary

The change is a minimal, correctly scoped fix in the Forgel Code client: the task-view key handler now yields to the input window (except Escape) whenever the composer holds text, so Enter sends the composed message instead of opening the selected task's detail, and the arrows and in-line editing move through the message rather than the task list. With an empty input window the task list keeps its own keys, Enter still opens the task detail, slash suggestions keep taking Enter/Up/Down, and pasted multi-line text still only fills the input until an explicit Enter. A new test module covers all of these paths against the existing scripted stand-in engine, no existing test or scenario is removed, skipped or weakened, and the change touches no engine code, project modes, slash-command set, screen layout or other client features. QA and the task test command pass.

## Requirements

- FR-1: Enter with text in the input window sends that text and clears the input (AC-1).: pass — The task-view handler now returns early for every key except Escape when the composer is non-empty, so Enter reaches the send path. New tests assert the engine receives `say --text <message>` and that the composer is emptied, both with the task list and with a task detail open.
- FR-2: While a slash-command suggestion list is open, Enter accepts the highlighted suggestion and sends no chat message (AC-2).: pass — With a slash typed the composer is non-empty, so the task-view guard does not consume Enter/Up/Down and the suggestion list keeps them. The new test drives '/' + Down + Enter and asserts the highlighted command is forwarded and no free-text send occurs.
- FR-3: Up/Down line navigation, Left/Right in-line editing, filtering of slash suggestions and hand-typed slash commands keep working (AC-3).: pass — The guard delegates those keys to the composer once text is present, so editing is not hijacked by the task list; the new test verifies Left/typing, delete-line, paste and Up moving the caret inside the message while the task list index is untouched. Existing input, slash and paste suites remain unchanged and pass.
- FR-4: Pasting text with line breaks fills the input and never sends (AC-4).: pass — No paste path is touched; the new test asserts a pasted multiline block stays in the composer and produces no engine call.
- FR-5: After a multi-line paste the input can be edited and sent with a later Enter.: pass — The new test pastes a two-line block, presses Enter, and asserts `say --text` carries the block exactly and the input is cleared.
- FR-6: The change stays in the Forgel Code client and keeps it a thin UI over the engine.: pass — Only `forgel_code/interactive.py` (one early-return guard in the task-view key handler) and a new test file change; no model access, repository reading or check execution is added.
- FR-7 / AC-5: Existing input and session behaviour remains available and no existing check is removed, skipped or weakened.: pass — The attributed commit only adds a test module and a five-line guard; the detection reports no test removals, and the existing input, paste, slash and task-list suites still pass under the QA gate.
- AC-6 (review-only): Project modes, slash-command set, display features and engine behaviour are unchanged.: pass — Read of the diff confirms no engine repository change, no change to project resolution, slash commands, regions/colours, history limits, live progress, question UI, diff/Markdown rendering or task list rendering; the only behavioural delta is that the input window owns the keyboard while it holds text, and the task list keeps its keys when it is empty.
- Scope: no unrelated, temporary, debug or generated files committed.: pass — The attributed change contains exactly `forgel_code/interactive.py` and `tests/test_enter_send.py`; the worktree is clean and no escalated files exist.

## Blocking

- none

## Test Removals

- none


