# Task Spec: Make typed characters appear promptly in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make typed characters appear promptly in the session |
| Project | — |
| Task | `20261203111750_make-typed-characters-appear-promptly-in` |
| Plan | `20261203105546_the-owner-reports-that-the-released-forg` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-03T11:17:50+00:00 |
| Source | Plan `20261203105546_the-owner-reports-that-the-released-forg` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The released Forgel Code client makes typing unusable: a typed character reaches the screen only after roughly half a second, because showing the typed text is tied to background session-state work with the engine and to an answer still being composed, and long or multi-line pasted input can be lost. The interactive input behaviour was evidently never exercised as a person actually uses it.

**Outcome:** A typed character appears the moment its key is pressed, whether or not the client is busy with session state and whether or not an answer is still arriving; the prompt accepts a message of any length and a multi-line paste in full and in order; and prompt editing — moving the cursor, recalling earlier messages, deleting, submitting — behaves as it did before.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code. Typing in it must feel like typing in any well-behaved terminal application: characters appear as they are typed, and input is never truncated or silently dropped.

## User Experience

The owner opens the installed client in a terminal inside a repository and types. Each character appears as it is pressed, with no lag a person would notice, including while the client is busy reporting session state and while an agent answer is still arriving. Pasting a large block or a long message keeps every character and line in the right order, and the message can be submitted whole.

## Roadmap

—

## Goals

- Remove the perceptible delay between a keypress and the character appearing.
- Keep typing responsive while the client reports session state and while an answer is being composed.
- Accept input of any length and a multi-line paste intact and in order.
- Keep existing prompt editing behaviour unchanged.

## Non-Goals

- The status message being printed again on scrolling, selection or window resizing — a later step in the same release.
- Lost mouse selection and copy behaviour — a later step in the same release.
- Markdown, code, diff and long-output display, and continuing an earlier conversation — later steps in the same release.
- The real-terminal end-to-end verification of the whole release, which is a later step that must confirm behaviour already in place.
- New client capabilities; the delivered Pareto feature set stays as it is.
- Redesigning the engine's answers or its chat mode.
- Rewriting the client from scratch.
- Assigning or publishing the release version.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks. | D-002, user 2026-11-16 18:31 |
| — | The console utility with one input-output stream is rejected; Forgel Code must be a full interactive agent environment like Claude Code. | D-008 |
| — | The original 20/80 requirement means a real slice of Claude Code functionality, not the roughly 1% delivered before. | D-009 |
| — | The client must provide non-linear input and output, keyboard handling such as arrows, no limit on input length, and Markdown highlighting. | D-010 |
| — | The agent dialog must show tool calls, diffs, Markdown-highlighted replies and history, and must not be a single-threaded input-output loop. | D-011 |
| — | The client remains a thin UI client over the Forgel engine; the chat mode is what gets replaced, the parameterised engine command surface stays. | D-012 |
| — | The reported defects — the status message printed again on almost any terminal action, a selection that immediately disappears, and roughly half a second of input lag — must be fixed rather than worked around. | D-018, owner 2026-12-02 |
| — | Verification must be a full end-to-end run in a real terminal covering typing text, entering commands, scrolling, selection and copying, diffs, markdown and everything else in the requirements. | D-019, owner 2026-12-02 |
| — | Verification on stubs or simulated input does not count; the real client's terminal behaviour must be exercised. | D-020, owner 2026-12-02 |
| — | The release is replanned; the client work already started is carried forward and work proceeds by the new order, then verification and publication. | D-021 |
| — | Changing the engine itself is permitted in this line of work when required to reach the agreed experience. | D-022 |

## Functional Requirements

- **FR-1**: A typed character appears in the session at the moment its key is pressed, with no delay a person typing at normal speed would notice.
- **FR-2**: A typed character appears immediately even while the client is busy reporting session state from the engine.
- **FR-3**: A typed character appears immediately even while an agent answer is still being composed and arriving, so the owner can keep typing during an answer.
- **FR-4**: The prompt accepts a message of any length: a very long single line is accepted whole, without truncation, loss or reordering of characters.
- **FR-5**: A multi-line paste is inserted in full at the cursor, with every line preserved in order and no character lost.
- **FR-6**: Typing does not print the session status or informational message again for a state that has not changed: a typed line adds no further copies beyond the single one for the current state.
- **FR-7**: Prompt editing continues to behave as it did before this change: moving the cursor, recalling earlier messages, deleting and submitting work on short, long and multi-line messages alike.

## User Stories

- As the owner, I want typed characters to appear the moment I press a key so that I can type at normal speed instead of waiting about half a second per character.
- As the owner, I want to keep typing while an answer is still arriving so that I am not blocked by the agent.
- As the owner, I want a long message or a multi-line paste accepted whole so that nothing I typed is silently lost.

## Acceptance Criteria

- **AC-1**: In a real terminal session of the real client, a reviewer typing a sentence at normal speed sees every character appear as it is typed, with no delay comparable to the reported half second. Judged by review of the live session.
- **AC-2**: In a real terminal session, typing continues to show each character immediately while the client is busy reporting session state. Judged by review of the live session.
- **AC-3**: In a real terminal session, typing continues to show each character immediately while an agent answer is still arriving. Judged by review of the live session.
- **AC-4**: In a real terminal session, a message of many thousands of characters is entered and read back whole, with nothing truncated. Judged by review of the live session.
- **AC-5**: In a real terminal session, a multi-line block is pasted and the composed message contains every line in its original order. Judged by review of the live session.
- **AC-6**: In a real terminal session, typing a line yields no extra copies of the session status message beyond the single one for the unchanged state. Judged by review of the live session.
- **AC-7**: Moving the cursor, recalling earlier messages, deleting and submitting still behave as before for short, long and multi-line messages. Judged by the repository's own checks.

## Work Packages

### 1. Characters appear as they are typed
- A typed character appears in the session at the moment its key is pressed, with no delay a person typing at normal speed would notice.
- Typing does not print the session status or informational message again for a state that has not changed: a typed line adds no further copies beyond the single one for the current state.
- Prompt editing continues to behave as it did before this change: moving the cursor, recalling earlier messages, deleting and submitting work on short, long and multi-line messages alike.
- In a real terminal session of the real client, a reviewer typing a sentence at normal speed sees every character appear as it is typed, with no delay comparable to the reported half second. Judged by review of the live session.
- In a real terminal session, typing a line yields no extra copies of the session status message beyond the single one for the unchanged state. Judged by review of the live session.
- Moving the cursor, recalling earlier messages, deleting and submitting still behave as before for short, long and multi-line messages. Judged by the repository's own checks.

### 2. Typing stays responsive while the client is busy
- A typed character appears immediately even while the client is busy reporting session state from the engine.
- A typed character appears immediately even while an agent answer is still being composed and arriving, so the owner can keep typing during an answer.
- In a real terminal session, typing continues to show each character immediately while the client is busy reporting session state. Judged by review of the live session.
- In a real terminal session, typing continues to show each character immediately while an agent answer is still arriving. Judged by review of the live session.

### 3. Any length of input and paste arrives intact
- The prompt accepts a message of any length: a very long single line is accepted whole, without truncation, loss or reordering of characters.
- A multi-line paste is inserted in full at the cursor, with every line preserved in order and no character lost.
- In a real terminal session, a message of many thousands of characters is entered and read back whole, with nothing truncated. Judged by review of the live session.
- In a real terminal session, a multi-line block is pasted and the composed message contains every line in its original order. Judged by review of the live session.

## Scope Boundaries

- Showing typed characters as they are typed.
- Keeping typing responsive while the client is busy reporting session state.
- Keeping typing responsive while an agent answer is being composed and still arriving.
- Accepting input of any length without truncation or loss.
- Accepting a multi-line paste intact and in order.
- Preserving existing prompt editing: moving the cursor, recalling earlier messages, deleting, submitting.
- The status message being printed again on scrolling, selection or window resizing — a later step in the same release.
- Lost mouse selection and copy behaviour — a later step in the same release.
- Markdown, code, diff and long-output display, and continuing an earlier conversation — later steps in the same release.
- The real-terminal end-to-end verification of the whole release, which is a later step that must confirm behaviour already in place.
- New client capabilities; the delivered Pareto feature set stays as it is.
- Redesigning the engine's answers or its chat mode.
- Rewriting the client from scratch.
- Assigning or publishing the release version.

## Risks

- Part of the lag may be the engine's response time rather than the client's; closing it inside the client is still required, and a genuinely engine-side cause would need separate work.
- Showing each keystroke immediately by redrawing everything on screen could reintroduce the status message being printed again — the very defect this release is fixing; typing must touch only what it changes.
- Terminal applications differ, so the improvement must hold in the terminals people commonly use rather than in one of them.
- A very large paste can arrive in pieces; the client must still accept the whole pasted block without losing characters.
- Existing checks that assume the current timing may need adjusting; adjusting them must not weaken what they guarantee.
- This task does not itself add the release-wide real-terminal end-to-end verification, so the regression guard for the owner's three reported defects only exists once that later step lands.

## Open Questions

- None.

## Assumptions

- No perceptible delay means well under the reported half second — a person typing at normal speed sees no lag.
- A terminal window running the real installed client is the real interactive session; substituted or simulated input is not.
- The lag originates in the client itself; if part of it turns out to be the engine's response time, closing the client-side part is still required and an engine change would be separate work under the standing permission.
- A status message may appear once per unchanged state and must not be repeated by typing.
- The client remains a thin client over the engine, so no second way of reaching the engine is introduced.
- Reversible details of the fix are decided by the implementer; nothing here waits on an owner answer.

## Related Documents

- README.md
- docs/engine-contract.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification of keystroke promptness, responsiveness during background work and input integrity.
- 1.1.0 — requirements and acceptance regrouped into work packages of at most four acceptance criteria each; the release-wide real-terminal end-to-end verification moved to its own later step of the replanned release; implementation detail removed throughout.
- 1.2.0 — every work package given a title, as the specification format requires.
