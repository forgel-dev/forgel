# Task Spec: Offer slash-command suggestions in the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Offer slash-command suggestions in the client |
| Project | — |
| Task | `20261210103630_offer-slash-command-suggestions-in-the-c` |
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

The interactive client can only reach the engine's command surface if the owner remembers and types the exact command name, and nothing shows which commands exist or narrows them while the owner types. The owner asked for command entry through a slash with a suggestion list, behaving like the reference product, without losing the ordinary behaviour of the arrows and of Enter in the input.

**Outcome:** Starting a message with a slash makes the client show the engine commands it can forward, narrows them as the owner keeps typing, lets the owner walk the entries with the arrows and accept the highlighted one with Enter so the engine runs it; the same command typed by hand gives the same result, arrows and Enter keep their ordinary meaning wherever no list is open, and the free-text entry point is never offered in the list.

## Product Intent

Make Forgel Code a genuinely usable, Claude Code-level interactive terminal client whose command surface is discoverable and quick to reach, while it stays a thin UI that forwards the engine's own commands instead of implementing them.

## User Experience

The owner types a slash and sees the list of the engine's commands, types a couple more letters and watches the list narrow, presses the down arrow to move the highlight and Enter so the engine runs the highlighted command; typing the whole command by hand works just as well. Anywhere the list is not open the arrows still move inside the message, recall earlier messages and walk the ends of long wrapped lines, and Enter still sends ordinary text, including a multi-line message.

## Roadmap

—

## Goals

- Make the engine's command surface discoverable and quick to reach through a slash and a narrowing suggestion list.
- Let the owner accept a highlighted entry with Enter and also type the same command by hand with the same result.
- Keep arrow movement, history recall, long-line caret movement and Enter-sends-text exactly as they are wherever the list is not open.
- Keep the client a thin forwarder of the engine's own commands and keep the free-text entry point out of the list.

## Non-Goals

- Redesigning the client's look, colours, logo or working-state section.
- Carrying out any engine command inside the client instead of forwarding it.
- Completing or validating a command's arguments on the owner's behalf.
- Autocompleting free text or anything other than command names.
- Changing the agent question surface, the two project modes, paste handling or resize redraw, which are separate work.
- Reworking the escalated unrelated changes in the change set.
- Changing how releases are audited or published.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine's commands are entered through a slash with a suggestion list navigable by arrows and accepted with Enter, and hand-typing must also work without breaking normal arrow and Enter behaviour. | docs/program/decisions.md — D-049 (owner message, item 5) |
| — | The free-text entry point may be excluded from the slash commands. | docs/program/decisions.md — D-050 (owner message, item 5) |
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself. | docs/program/decisions.md — D-002 (owner, 2026-11-16) |
| — | The parameterized engine command surface stays in place and the client replaces the interactive chat mode by working through it. | docs/program/decisions.md — D-003, D-012 (owner, 2026-11-16) |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression; stubs or simulated input never count. | docs/program/decisions.md — D-051, D-019, D-020 |
| — | The previously delivered screen, colours, logo, working-state section and arrow and Enter behaviour stay in force. | docs/program/decisions.md — D-041 |

## Functional Requirements

- **FR-1**: R1: A slash typed as the first character of an otherwise empty message opens a suggestion list of the engine commands the client can forward, with no further keystroke needed.
- **FR-2**: R2: While the list is open every further character narrows it to the commands whose name begins with the text typed so far, the entries keep a stable order, and the first entry is highlighted.
- **FR-3**: R3: The free-text entry point never appears in the list, and no command the client cannot forward appears in it.
- **FR-4**: R4: The list is shown next to the input window without disturbing the rest of the screen, and it disappears with no leftover row or stray character when it closes.
- **FR-5**: R5: While the list is open the up and down arrows move the highlight between entries and never move the caret, recall an earlier message or edit the text; the highlight stays on an entry and never wraps from the first entry to the last.
- **FR-6**: R6: Enter while the list is open accepts the highlighted entry: the engine runs that command and its answer is shown as the answer to any other command is shown.
- **FR-7**: R7: Accepting an entry never discards what the owner typed after the matched command name; that remainder stays in the input window for the owner to use.
- **FR-8**: R8: Dismissing the list without accepting keeps everything the owner typed in the input window, sends nothing to the engine, and the list returns only after a new slash at the start of a message.
- **FR-9**: R9: Wherever no list is open, the up and down arrows keep their ordinary meaning: they move the caret between the drawn rows of a long wrapped message and reach its start and its end, and on a message drawn as one row they recall earlier messages.
- **FR-10**: R10: Wherever no list is open, Enter sends what the owner wrote as ordinary text to the engine, including a multi-line message.
- **FR-11**: R11: A slash that is not the first character of the message opens nothing and leaves the message ordinary text.
- **FR-12**: R12: When the text after the slash matches no command, the list shows no entries, Enter sends nothing to the engine, and the typed text stays in the input window for the owner to correct.
- **FR-13**: R13: A command accepted from the list is forwarded to the engine as the engine's own command and is never carried out by the client, so accepting it and typing it by hand give the same engine result.

## User Stories

- As the owner, I want a slash to show the commands I can run so that I do not have to remember them.
- As the owner, I want the list to narrow while I type so that a couple of letters bring up the command I need.
- As the owner, I want the arrows to move the highlight and Enter to run the highlighted command so that choosing is faster than typing.
- As the owner, I want to type the whole command by hand and get the same result so that the list never gets in my way.
- As the owner, I want the arrows to keep moving my caret and Enter to keep sending my text when no list is open so that nothing I already rely on changes.
- As the owner, I want a text that matches no command to stay in my input window instead of being thrown away.

## Acceptance Criteria

- **AC-1**: AC1: A slash at the start of a message makes the suggestion list of forwardable engine commands appear at once, and the free-text entry point is not among the entries.
- **AC-2**: AC2: Characters typed after the slash narrow the list to the commands whose name begins with the typed text, with the first entry highlighted and the order unchanged between keystrokes.
- **AC-3**: AC3: The list is shown beside the input window without disturbing the rest of the screen and leaves no leftover row or stray character once it closes.
- **AC-4**: AC4: Up and down move the highlight between entries while the list is open, leave the caret, the message and the recalled history untouched, and stop at the first and at the last entry without wrapping.
- **AC-5**: AC5: Enter with the list open runs the highlighted command in the engine and the owner sees the engine's answer.
- **AC-6**: AC6: Text typed after a command name survives accepting that command and remains in the input window.
- **AC-7**: AC7: Dismissing the list keeps the typed text, sends nothing, and the list reappears only after a new slash at the start of a message.
- **AC-8**: AC8: With no list open the arrows still move the caret between the drawn rows of a long wrapped message and reach its start and its end, and still recall earlier messages on a message drawn as one row.
- **AC-9**: AC9: With no list open Enter still sends ordinary text, including a multi-line message, to the engine.
- **AC-10**: AC10: A slash placed anywhere but the start of the message opens nothing and the message stays ordinary text.
- **AC-11**: AC11: Text after the slash that matches no command shows an empty list, sends nothing to the engine on Enter and stays in the input window.
- **AC-12**: AC12: A command accepted from the list reaches the engine as the engine's own command and yields the same result as the same command typed by hand.

## Work Packages

### 1. Opening and narrowing the suggestion list
- R1: A slash typed as the first character of an otherwise empty message opens a suggestion list of the engine commands the client can forward, with no further keystroke needed.
- R2: While the list is open every further character narrows it to the commands whose name begins with the text typed so far, the entries keep a stable order, and the first entry is highlighted.
- R3: The free-text entry point never appears in the list, and no command the client cannot forward appears in it.
- R4: The list is shown next to the input window without disturbing the rest of the screen, and it disappears with no leftover row or stray character when it closes.
- AC1: A slash at the start of a message makes the suggestion list of forwardable engine commands appear at once, and the free-text entry point is not among the entries.
- AC2: Characters typed after the slash narrow the list to the commands whose name begins with the typed text, with the first entry highlighted and the order unchanged between keystrokes.
- AC3: The list is shown beside the input window without disturbing the rest of the screen and leaves no leftover row or stray character once it closes.

### 2. Moving through and accepting an entry
- R5: While the list is open the up and down arrows move the highlight between entries and never move the caret, recall an earlier message or edit the text; the highlight stays on an entry and never wraps from the first entry to the last.
- R6: Enter while the list is open accepts the highlighted entry: the engine runs that command and its answer is shown as the answer to any other command is shown.
- R7: Accepting an entry never discards what the owner typed after the matched command name; that remainder stays in the input window for the owner to use.
- R8: Dismissing the list without accepting keeps everything the owner typed in the input window, sends nothing to the engine, and the list returns only after a new slash at the start of a message.
- AC4: Up and down move the highlight between entries while the list is open, leave the caret, the message and the recalled history untouched, and stop at the first and at the last entry without wrapping.
- AC5: Enter with the list open runs the highlighted command in the engine and the owner sees the engine's answer.
- AC6: Text typed after a command name survives accepting that command and remains in the input window.
- AC7: Dismissing the list keeps the typed text, sends nothing, and the list reappears only after a new slash at the start of a message.

### 3. Ordinary input behaviour preserved
- R9: Wherever no list is open, the up and down arrows keep their ordinary meaning: they move the caret between the drawn rows of a long wrapped message and reach its start and its end, and on a message drawn as one row they recall earlier messages.
- R10: Wherever no list is open, Enter sends what the owner wrote as ordinary text to the engine, including a multi-line message.
- R11: A slash that is not the first character of the message opens nothing and leaves the message ordinary text.
- R12: When the text after the slash matches no command, the list shows no entries, Enter sends nothing to the engine, and the typed text stays in the input window for the owner to correct.
- AC8: With no list open the arrows still move the caret between the drawn rows of a long wrapped message and reach its start and its end, and still recall earlier messages on a message drawn as one row.
- AC9: With no list open Enter still sends ordinary text, including a multi-line message, to the engine.
- AC10: A slash placed anywhere but the start of the message opens nothing and the message stays ordinary text.
- AC11: Text after the slash that matches no command shows an empty list, sends nothing to the engine on Enter and stays in the input window.

### 4. Equivalent result for accepted and hand-typed commands
- R13: A command accepted from the list is forwarded to the engine as the engine's own command and is never carried out by the client, so accepting it and typing it by hand give the same engine result.
- AC12: A command accepted from the list reaches the engine as the engine's own command and yields the same result as the same command typed by hand.

## End-to-end Scope

—

## Scope Boundaries

- A suggestion list of the engine commands the client can forward, opened by a slash at the start of a message.
- Narrowing that list while the owner keeps typing, with one entry highlighted.
- Moving the highlight with the up and down arrows while the list is open.
- Accepting the highlighted entry with Enter so the engine runs that command.
- Hand-typing a command name and running it with the same result as accepting it from the list.
- Keeping the ordinary meaning of the arrows and of Enter wherever the list is not open.
- Keeping the free-text entry point out of the list.
- Showing the list beside the input window and removing it cleanly when it closes.
- Redesigning the client's look, colours, logo or working-state section.
- Carrying out any engine command inside the client instead of forwarding it.
- Completing or validating a command's arguments on the owner's behalf.
- Autocompleting free text or anything other than command names.
- Changing the agent question surface, the two project modes, paste handling or resize redraw, which are separate work.
- Reworking the escalated unrelated changes in the change set.
- Changing how releases are audited or published.

## Risks

- The arrows already carry caret navigation, history recall and end-of-long-line movement; a list that intercepts them too broadly regresses a delivered behaviour.
- Enter already sends ordinary and multi-line text; a list that stays open while the owner writes prose could swallow a message meant to be sent.
- If the offered commands drift from what the client can actually forward, accepting an entry fails in the engine and the list becomes a trap.
- Dismissing the list may be confused with clearing the input, losing text the owner typed.
- Showing the list in a small window can displace the input window or the working-state area if its size is unbounded.
- The behaviour is only proven in a session where the client actually starts and reads keys, so a start-up defect elsewhere surfaces as a failure here.

## Open Questions

- None.

## Assumptions

- The list opens only when the slash is the first character of the message; a slash inside a sentence stays ordinary text.
- Matching is by command-name prefix, the entry order is stable between keystrokes, and the first entry is highlighted as soon as the list appears.
- The highlight does not wrap: beyond the last entry a further down press leaves it in place, and likewise at the top.
- Enter with the list open runs the highlighted command immediately rather than only filling it into the input for a second Enter.
- The key that dismisses the list leaves the typed text untouched as ordinary text and is the only way to close the list without running anything.
- Text typed after a command name is kept in the input window rather than sent with the command or discarded, because completing command arguments is out of scope.
- The list occupies no more rows than the space the input area can give it, so the rest of the screen keeps its place.
- The set of commands offered is the set the client can already forward; no command it cannot forward is invented for the list.
- No agent question is involved: the suggestion list is a surface separate from the question dialog.

## Related Documents

- docs/engine-contract.md
- README.md

## Revision History

- 1.0.0 — Initial specification of slash-command suggestions in the client.
- 1.1.0 — Requirements and acceptance grouped into four cohesive work packages of at most four acceptance criteria each; verification carried by the program-level real-terminal gate rather than by this task, so no command or automated check appears here.
- 1.2.0 — Every work package given an explicit title.
- 1.3.0 — Constraint on confinement and the screen-space assumption restated as product behaviour without implementation detail.
