# Task Spec: Forgel Code: usable terminal session and real-terminal end-to-end verification

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code: usable terminal session and real-terminal end-to-end verification |
| Project | — |
| Task | `20261202180122_forgel-code-usable-terminal-session-and-` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T18:04:15+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The released Forgel Code client cannot be used in a normal terminal: almost any terminal action (scrolling, selecting text) prints the session status again, a pointer selection disappears immediately so text cannot be copied, and typed characters appear with a visible delay. Nothing in the delivered client proves that its interactive behaviour — the thing that makes it an agent terminal rather than a script — was ever exercised in a real terminal, so these defects shipped unnoticed.

**Outcome:** The client behaves like a well-behaved terminal application: typing echoes immediately, nothing is reprinted because of typing, idling, scrolling, selection or resizing, earlier output scrolls back unchanged, pointer selection survives and can be copied, and every promised capability works in a real terminal session. Each delivered client carries an automated end-to-end verification that drives the real client in a real terminal session through typing, commands, scrolling, selection and copying, diffs with confirmation, markdown and code, long output, multi-line input and session continuation, and that fails when any of those reported defects comes back.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code rather than a console wrapper around line-based request/response. The owner wants to open it in a repository and work in it as in any well-behaved terminal application: instant typing, a stable screen, the terminal's own scrolling and text selection, and everything the client promises in its answers — diffs, markdown and code, long output, multi-line input, continued session — actually working in a real terminal. Verification that only exercises simulated input is explicitly not accepted as proof of the released experience.

## User Experience

The owner runs the client in a terminal inside a repository. Characters appear as they are typed; nothing is redrawn or reprinted because of typing, idling or resizing the window. Scrolling back through earlier output shows it normally, with no extra status lines and no duplication. A pointer selection stays while dragging and after release, and the selected text can be copied into the system clipboard and matches exactly. In the same session the owner can enter and edit text, submit commands, read the detailed view of tool activity, read a diff before confirming it, read markdown and code without broken formatting, scroll through output longer than the window, enter multi-line input, interrupt a running activity, and continue an earlier conversation.

## Roadmap

—

## Goals

- Typed characters appear in the interface as they are typed, with no perceptible delay.
- Typing, idling, scrolling, selecting text or resizing the window neither prints nor reprints a status or informational message, and the interface does not flicker or visibly repaint.
- Standard terminal scrollback works: earlier output is shown as produced, without duplication or reordering.
- A pointer selection stays and can be copied with the usual terminal means, with the copied content equal to the selection.
- Resizing the window and interrupting a running activity leave a readable, usable view from which the session continues.
- All offered capabilities work together in one real terminal session, including the detailed view of tool activity, diffs before confirmation, markdown and code formatting, long output, multi-line input and continuing an earlier conversation.
- Each delivered client carries an automated real-terminal end-to-end verification covering those scenarios, which fails when the reported defects are reintroduced and which uses the real client rather than simulated input.

## Non-Goals

- Changing the engine's behaviour, answers or versioning; this task is about the client's terminal experience.
- Adding new product capabilities, screens or commands to the client beyond what it already promises.
- Redesigning the visual style of the client or adding new formatting features.
- Changing how the client is packaged, installed, updated or released.
- Supporting terminal contexts outside ordinary daily desktop use.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 (docs/program/decisions.md, D-002) |
| — | D-008: Forgel Code is a full interactive agent environment like Claude Code; a console utility with one input-output stream is explicitly rejected. | Owner message recorded as D-008 in the user decision log |
| — | D-009: The 20/80 requirement means a real slice of Claude Code functionality, not the roughly 1% delivered by prior console iterations. | Owner message recorded as D-009 in the user decision log |
| — | D-010: The client provides non-linear I/O, keyboard handling such as arrows, unlimited input length and markdown highlighting. | Owner message recorded as D-010 in the user decision log |
| — | D-011: The agent dialog shows tool calls and actions, diffs, markdown-highlighted replies and context/history, and is not a single-threaded I/O loop. | Owner message recorded as D-011 in the user decision log |
| — | D-017: The engine may be changed in this release if that is required to deliver the Claude Code-level environment; this task keeps its scope on the client and records the narrowing as a risk. | Owner message recorded as D-017 in the user decision log |

## Functional Requirements

- **FR-1**: Each typed character appears in the input line as it is typed, without waiting for an answer from the engine, and no character is lost, reordered or duplicated, including when text is pasted or typed quickly.
- **FR-2**: Typing, idling, scrolling, selecting text with the pointer, or resizing the terminal window never prints or reprints a status or informational message.
- **FR-3**: A status or informational message about the current session is shown once for the state it describes and does not appear again until that state actually changes.
- **FR-4**: The interface neither flickers nor visibly repaints in response to typing, idling, scrolling, selection or window resizing.
- **FR-5**: Scrolling back through earlier output shows that content as it was produced, in the same order, with no duplication, reordering or interleaved repeated lines; returning to the bottom restores the current view.
- **FR-6**: A text selection made with the pointer stays visible while the pointer moves and after the button is released, and the client's own output does not clear it.
- **FR-7**: Selected text can be copied with the terminal's usual copy means, and the copied content equals the text that was selected.
- **FR-8**: Resizing the window keeps the current view readable — no repeated output, no corrupted or truncated view — and the input line and the current answer remain usable afterwards.
- **FR-9**: Interrupting a running activity returns to a usable prompt with earlier output intact, and the session continues with further input afterwards.
- **FR-10**: In one real terminal session every offered capability works: entering and editing text, submitting commands, reading the detailed view of tool activity, reading a diff before confirming it, reading markdown and code with correct formatting, reading output longer than the window, entering and submitting multi-line input, and continuing an earlier conversation.
- **FR-11**: A delivery of the client includes an automated end-to-end verification that starts the real interactive client inside a real terminal session and covers at least typing, command entry, scrolling back through earlier output, selecting and copying text, a diff with a confirmation step, a markdown-and-code answer, output longer than the window, multi-line input, and continuing an earlier conversation.
- **FR-12**: The verification reports a failure when a reported defect is reintroduced: a repeated status message during scrolling or selection, a lost selection, a delayed typing echo, broken formatting, or a promised capability that does not respond.
- **FR-13**: The verification drives the real interactive client and its own screen handling inside a real terminal session; a stand-in engine, a scripted fake screen, a recorded transcript, or any input path that bypasses the client's terminal handling does not satisfy this requirement.

## User Stories

- As the owner, I want characters to appear the moment I type them, so that composing a long instruction in the client feels like typing anywhere else.
- As the owner, I want scrolling and selecting text in the terminal to behave normally, so that I can read earlier output and copy parts of it without the screen rewriting itself.
- As the owner, I want the session's status shown once and not repeated, so that the screen stays stable and my selection is not destroyed.
- As the owner, I want diffs, markdown, code, long output, multi-line input and session continuation to work in the real terminal, so that I can review and act on the agent's work without leaving the client.
- As the owner, I want an automated verification that drives the real client in a real terminal, so that the defects I found cannot silently return in the next delivery.

## Acceptance Criteria

- **AC-1**: In a real terminal session a typed sentence shows each character as it is typed, with no delay a person typing normally would notice. Check: the automated real-terminal verification passes the typing scenario, which reports a failure when a character's echo lags noticeably behind the keypress.
- **AC-2**: Scrolling up and down through the session output adds no extra status or informational lines and shows earlier content unchanged. Check: the automated real-terminal verification passes the scroll scenario, which reports a failure when any additional status or informational line appears during scrolling.
- **AC-3**: Idling and resizing the window produce no repeated output and no visible flicker or corrupted view. Check: the automated real-terminal verification passes the idle and resize scenarios, which report a failure when screen content changes although nothing in the session changed.
- **AC-4**: A selection made with the pointer remains after release and the copied text matches the selected text. Check: the automated real-terminal verification passes the selection-and-copy scenario, comparing the copied content with the text that was selected.
- **AC-5**: In a real terminal session a diff is shown before it is confirmed, markdown and code are formatted correctly, and output longer than the window can be read by scrolling. Check: the automated real-terminal verification passes the diff, formatting and long-output scenarios, and review of the recorded session confirms the formatting is readable rather than broken.
- **AC-6**: In a real terminal session multi-line input is entered and submitted, an interrupt returns to a usable prompt, and an earlier conversation continues. Check: the automated real-terminal verification passes the multi-line, interrupt and continuation scenarios.
- **AC-7**: The automated real-terminal verification runs the scenarios above and passes on the delivered client; when a reported defect is reintroduced the same verification reports a failure. Check: the verification reports passing on the delivered client, and reintroducing one reported defect makes it report a failure, with that evidence reviewed.
- **AC-8**: The offered capabilities were each exercised in the real-terminal verification and not through simulated input. Check: review of the verification's scenarios and recorded session evidence confirms a real client behind a real terminal, with no stand-in screen or input path.

## Work Packages

### 1. Responsive input and a stable screen
- Each typed character appears in the input line as it is typed, without waiting for an answer from the engine, and no character is lost, reordered or duplicated, including when text is pasted or typed quickly.
- Typing, idling, scrolling, selecting text with the pointer, or resizing the terminal window never prints or reprints a status or informational message.
- A status or informational message about the current session is shown once for the state it describes and does not appear again until that state actually changes.
- The interface neither flickers nor visibly repaints in response to typing, idling, scrolling, selection or window resizing.
- In a real terminal session a typed sentence shows each character as it is typed, with no delay a person typing normally would notice. Check: the automated real-terminal verification passes the typing scenario, which reports a failure when a character's echo lags noticeably behind the keypress.
- Scrolling up and down through the session output adds no extra status or informational lines and shows earlier content unchanged. Check: the automated real-terminal verification passes the scroll scenario, which reports a failure when any additional status or informational line appears during scrolling.
- Idling and resizing the window produce no repeated output and no visible flicker or corrupted view. Check: the automated real-terminal verification passes the idle and resize scenarios, which report a failure when screen content changes although nothing in the session changed.

### 2. Native scrollback, selection, copying and resizing
- Scrolling back through earlier output shows that content as it was produced, in the same order, with no duplication, reordering or interleaved repeated lines; returning to the bottom restores the current view.
- A text selection made with the pointer stays visible while the pointer moves and after the button is released, and the client's own output does not clear it.
- Selected text can be copied with the terminal's usual copy means, and the copied content equals the text that was selected.
- Resizing the window keeps the current view readable — no repeated output, no corrupted or truncated view — and the input line and the current answer remain usable afterwards.
- A selection made with the pointer remains after release and the copied text matches the selected text. Check: the automated real-terminal verification passes the selection-and-copy scenario, comparing the copied content with the text that was selected.

### 3. Interruption and the full capability set in a real terminal session
- Interrupting a running activity returns to a usable prompt with earlier output intact, and the session continues with further input afterwards.
- In one real terminal session every offered capability works: entering and editing text, submitting commands, reading the detailed view of tool activity, reading a diff before confirming it, reading markdown and code with correct formatting, reading output longer than the window, entering and submitting multi-line input, and continuing an earlier conversation.
- In a real terminal session a diff is shown before it is confirmed, markdown and code are formatted correctly, and output longer than the window can be read by scrolling. Check: the automated real-terminal verification passes the diff, formatting and long-output scenarios, and review of the recorded session confirms the formatting is readable rather than broken.
- In a real terminal session multi-line input is entered and submitted, an interrupt returns to a usable prompt, and an earlier conversation continues. Check: the automated real-terminal verification passes the multi-line, interrupt and continuation scenarios.

### 4. Automated real-terminal end-to-end verification and its proof
- A delivery of the client includes an automated end-to-end verification that starts the real interactive client inside a real terminal session and covers at least typing, command entry, scrolling back through earlier output, selecting and copying text, a diff with a confirmation step, a markdown-and-code answer, output longer than the window, multi-line input, and continuing an earlier conversation.
- The verification reports a failure when a reported defect is reintroduced: a repeated status message during scrolling or selection, a lost selection, a delayed typing echo, broken formatting, or a promised capability that does not respond.
- The verification drives the real interactive client and its own screen handling inside a real terminal session; a stand-in engine, a scripted fake screen, a recorded transcript, or any input path that bypasses the client's terminal handling does not satisfy this requirement.
- The automated real-terminal verification runs the scenarios above and passes on the delivered client; when a reported defect is reintroduced the same verification reports a failure. Check: the verification reports passing on the delivered client, and reintroducing one reported defect makes it report a failure, with that evidence reviewed.
- The offered capabilities were each exercised in the real-terminal verification and not through simulated input. Check: review of the verification's scenarios and recorded session evidence confirms a real client behind a real terminal, with no stand-in screen or input path.

## Scope Boundaries

- The client's terminal input path: keystroke echo, echo latency, editing, and fast or pasted input.
- The client's screen behaviour: status and informational messages, repainting, flicker, and the effect of typing, idling, scrolling, selection and window resize on what is on screen.
- Native terminal scrollback, pointer selection and copying inside the client's session.
- All interactive capabilities the client already offers, exercised together in one real terminal session, including interruption and continuing an earlier conversation.
- An automated end-to-end verification that drives the real client in a real terminal session and reports a failure when these basic behaviours regress.
- Extending the client's existing automated checks so the corrected behaviour stays guarded.
- Changing the engine's behaviour, answers or versioning; this task is about the client's terminal experience.
- Adding new product capabilities, screens or commands to the client beyond what it already promises.
- Redesigning the visual style of the client or adding new formatting features.
- Changing how the client is packaged, installed, updated or released.
- Supporting terminal contexts outside ordinary daily desktop use.

## Risks

- Real-terminal automation is environment sensitive: focus, window mapping, pointer coordinates and clipboard ownership vary between runs, so the verification can report false failures; it must synchronise on observable screen state.
- Native scrollback and pointer selection can conflict with a full-screen interface that captures the pointer; if the current design captures the screen or the mouse, satisfying scrollback and selection is larger than a defect fix.
- Terminal emulators differ in how they report mouse activity, handle the alternate screen and own the clipboard, so a fix that satisfies one may regress another; the behaviour must be checked in more than one ordinary terminal.
- The request states that engine answers stay unchanged while a recorded decision allows engine changes in this release; if usable terminal behaviour cannot be delivered entirely inside the client, the scope of this task is insufficient and the gap must be reported rather than silently widened.
- Existing automated checks may assert the current repeating-status behaviour; changing them to the corrected behaviour is allowed only as extension, and shrinking coverage would be a process violation.
- The verification's perceptibility judgement is an assumption; if it is too loose, the lag the owner reported can still pass.
- The real-terminal environment assumed for the verification was not reachable while this specification was written; if it lacks any required capability, the verification cannot be satisfied honestly and the gap must surface rather than be replaced by a simulation.
- A verification built on a mocked screen or a replayed transcript would look green while the released experience stays broken, so its scenarios and evidence need independent review.

## Open Questions

- None.

## Assumptions

- Selection, scrollback and clipboard are the terminal's own mechanisms; the client must not capture the pointer or repaint in a way that destroys them.
- A visible delay means a character appearing noticeably after the keypress to a person typing at a normal pace; the verification compares the moment of the keypress with the moment the character is on screen.
- A status or informational message may appear once per state change and must not repeat while the state is unchanged.
- An unattended automated terminal environment is acceptable for the verification and is available to the project.
- Existing checks that encode the current repainting or single-stream behaviour are updated to the corrected behaviour rather than deleted, so total coverage does not shrink.
- Where the corrected behaviour cannot be reached without changing the engine, that gap is reported rather than absorbed silently into this task.

## Related Documents

- docs/engine-contract.md
- README.md
- CHANGELOG.md
- releases/0.4.0/plan.md
- releases/0.4.0/observation.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for the client's usable terminal session and automated real-terminal end-to-end verification.
- 1.1.0 — Split requirements and acceptance into four cohesive work packages and removed implementation and timing detail from behaviour fields.
- 1.2.0 — Named each work package with a title, kept indices as integers, and removed remaining environment, tool and timing specifics from the behaviour fields while keeping verification of written guidance review-only.
