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
