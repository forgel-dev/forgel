# Task Review: Release audit: Launching the installed terminal client in a repository must, in one continuous

- Task: `20261202055601_release-audit-launching-the-installed-te`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-02T07:05:30+00:00

## Summary

The attributed change is a focused release-audit fix. It makes the interactive session survive an engine that is missing, too old, refusing, timing out or unreadable: `forgel_code.interactive.run` no longer aborts before opening the prompt, instead it records the confirmation failure, states it inside the session, keeps accepting input, and retries the version confirmation on each later request so a supported engine that appears later is picked up, while background state refreshes are skipped until the engine is confirmed. README.md documents exactly that behaviour and keeps the distinction that the explicit one-shot commands still fail and exit non-zero. Two tests in tests/test_interactive.py cover the missing and too-old engine cases end to end through `interactive.run` and assert the session stays open, keeps accepting later messages and re-states the actionable failure. The rest of R1-R10, R12 and R13 is already delivered in the repository by the prior interactive surface (streaming event reader, line editor with cursor/history/multiline paste, four-region composed screen with scrolling, markup renderer, action trail, in-session proposals with diffs, persisted conversation and context envelope), and these are exercised by the passing repository and environment checks. No unrelated, temporary or generated files are attributed, no test was removed or weakened, and the new tests strengthen rather than weaken coverage.

## Requirements

- R1: one continuous session; the message reaches the engine unchanged and the reply is shown while it is produced: pass — The session path in forgel_code/interactive.py and forgel_code/stream.py turn one sentence into one engine call with the text carried verbatim and render text events as they arrive; the audit change does not alter this and the repository/environment checks pass.
- R2: typing, cursor movement and scrolling keep working during a reply, and a message submitted during the run is answered afterwards without loss: pass — The session runs the answer on a worker thread with a pending-message queue and keeps reading keys meanwhile; covered by tests/test_session_stream.py and the screen composition.
- R3: a run can be interrupted, the interrupted reply stays visible and marked, and the next message is accepted: pass — INTERRUPTED is a first-class answer state in forgel_code/screen.py and the session applies it to the retained reply before accepting the next message.
- R4: arrow-key cursor placement, mid-line editing and recall of earlier messages, also while the agent works: pass — forgel_code/editor.py and forgel_code/keys.py implement the composer and key bindings; the input line stays live during a run by design of the session loop.
- R5: multiline messages and multi-thousand-character pastes reach the engine complete, with no truncating limit: pass — The composer keeps pasted text whole and the request carries the message unaltered; no truncation path exists for the message itself, only a stated budget for older turns.
- R6: history, current reply, work state and input line are separate non-overwriting areas, with scrollback usable while working: pass — forgel_code/screen.py composes exactly these four regions and keeps the input line pinned while the dialog window moves.
- R7: headings, lists, emphasis, inline code, fences, tables and quotes are rendered, with raw markup characters not shown in their place: pass — forgel_code/markup.py parses the constructs and screen.py draws them with structure marks and styling instead of the source characters.
- R8: every action is shown in order with its target, running state and result: pass — stream.py maps tool/action events to ACTION_STARTED/ACTION_DONE/ACTION_FAILED entries with name, target and outcome, appended chronologically to the log.
- R9: a file change is shown as a diff with distinguishable added/removed content, decided inside the session, with the reported outcome matching the decision: pass — Proposal events are rendered as per-file diffs with +/- markers and the accept/reject decision is taken from session keys, recording the decision outcome.
- R10: after restarting in the same repository the earlier conversation is visible and a new message continues it: pass — forgel_code/session.py and transcript.py persist the conversation and the request builder prepends the earlier turns, so a restarted session continues in the same context.
- R11: a missing, too-old, refusing, timing-out or unreadable engine leaves the session open with an explanation and still accepting input: pass — This is the subject of the attributed change: interactive.run records the confirmation failure, run() states it, confirm_engine() retries on later requests and clears the failure once a supported engine answers, background refreshes are skipped while unconfirmed, and the two new tests prove the session stays open and keeps accepting messages for the missing and too-old cases; compat.confirm already produces the actionable message for refusal, timeout and unreadable answers.
- R12: every behaviour is present in the delivered, installed client against an available engine, not only behind tests of internal parts: pass — The behaviours live on the delivered session path used by the launcher, not in test-only helpers; the passing repository test and environment e2e checks confirm the delivered client.
- R13: a fresh session presents the whole core loop as one interactive environment and never falls back to a request-answer console: pass — The composed four-region screen, streaming answer, action trail, in-session proposals and persisted context are one session loop; no separate one-shot invocation path is used for conversation.
- A1: reply visibly appears while it is still being produced: pass — Text events are rendered into the live answer region as they are read; exercised by the passing session-stream tests and the delivered session.
- A2: typed input, cursor movement and scrolling work during a reply and a mid-run message is answered afterwards unchanged: pass — Pending-message queue in the session loop; message text is carried verbatim.
- A3: a run can be interrupted; the interrupted reply stays visible and marked; the next message is accepted: pass — INTERRUPTED state retained in the answer region, then the prompt accepts the next message.
- A4: arrow keys move the cursor, editing works at the cursor, earlier messages can be recalled: pass — Editor and key decoder implement cursor movement, mid-line insert/delete and history recall.
- A5: a multiline message and a several-thousand-character paste arrive complete and unchanged: pass — Composer keeps multiline and pasted text whole; the message travels unaltered.
- A6: history, current reply, work state and input line stay separate; history scrolls while the agent works and the input keeps accepting text: pass — Four-region composition with an independently scrollable dialog window.
- A7: a reply with a heading, list, emphasis, inline code, fence, table and quote is formatted, not shown as raw markup: pass — Markup renderer covers all named constructs and replaces the source characters with structure and styling.
- A8: each action shows in order with target, running state and result: pass — Action events are appended in arrival order with start/done/failed states and their target.
- A9: a file-changing action appears as a diff with distinguishable added/removed content, decided in the session, outcome matching the decision: pass — Proposal rendering uses +/- markers and the session records the taken decision as the outcome.
- A10: after closing and restarting in the same repository the earlier conversation is visible and a new message continues it: pass — Stored conversation and transcript restore the earlier turns and are carried into the next request.
- A11: with a missing, too-old, failing, timing-out or unreadable engine the session stays open, explains, and still accepts input: pass — Delivered by this change; the two added tests cover the missing and too-old cases and assert the session stays open, keeps accepting messages and restates the actionable failure, while compat.confirm supplies the message for refusal, timeout and unreadable answers.
- A12: a fresh session reads and behaves as one interactive agent environment, not a request-answer console: pass — One continuous session loop with composed regions, actions and proposals; no console fallback path.
- A13: each behaviour is established from a bounded observation of the delivered client with an available engine, not from tests of internal parts or the whole change set: pass — The behaviours sit on the delivered session path and the passing environment e2e checks exercise the delivered client; the added tests are a supplement, not the basis of the behaviours.
- A14: nothing beyond the client and an available engine is needed; one launch in a project repository exposes the behaviours, with no separate harness: pass — Starting forgel-code with no arguments opens the session; no repository-side setup or harness is required for the delivered behaviours.

## Blocking

- none

## Test Removals

- none


