# Task Spec: Sitzung mit Logo und beiden Versionen eröffnen

## Document Information

| Field | Value |
|-------|-------|
| Feature | Sitzung mit Logo und beiden Versionen eröffnen |
| Project | — |
| Task | `20261205175634_sitzung-mit-logo-und-beiden-versionen-er` |
| Plan | `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T17:56:34+00:00 |
| Source | Plan `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive Forgel Code client gives no sign of identity when it opens: nothing on the first screen says which program the owner is running or which Forgel engine it is talking to, so the owner cannot tell whether the client and the engine in front of them are the pair they mean to use. The previous release fixed the terminal behaviour (no repeated status, selection that stays, immediate keystrokes), and adding a startup identity block risks bringing those defects back if the block is painted again after the first paint.

**Outcome:** An interactive start of the client opens with a small ASCII product mark and, next to it, the version of the engine the client is talking to and the version of the Forgel Code copy that is running. The block sits at the top of the screen above the working-state section and the input line, is painted once, and never appears again while the owner types, scrolls, selects, copies or resizes the window; those behaviours keep working exactly as before.

## Product Intent

Forgel Code should behave like a polished terminal application rather than a console that dumps engine output: the owner immediately sees the product's identity and both versions in play, and the terminal keeps behaving like a normal terminal application. The client already behaves like Claude Code and must keep that behaviour: nothing it adds may disturb typing, scrolling, selecting or copying.

## User Experience

The owner starts the client in a repository inside a real terminal. The first screen opens with an ASCII logo and, next to it, the engine version and the Forgel Code version. The block stays at the top; as the owner types a phrase, scrolls through earlier output, selects text with the mouse and copies it, the logo and the two versions do not appear again and no status line is reprinted, and characters appear as they are typed.

## Roadmap

—

## Goals

- The owner can tell from the first screen which client and which engine this session consists of.
- The owner sees the product's identity immediately, without reading a wall of engine output.
- The identity block is painted once and never disturbs typing, scrolling, selecting or copying.

## Non-Goals

- The compact working-state section (current task, last completed task with a count, next queued task with a count, no-project statement) — a separate task of the same release
- Colour separation of the screen's regions and the border around the input window — a separate task of the same release
- Redesigning the dialog, the answers, the diffs or the markdown rendering
- Adding new commands or changing existing ones
- Changing how the engine records, orders or counts tasks and projects
- Changing anything in the engine repository

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | On start the client shows an ASCII logo together with the engine version and the Forgel Code version. | D-030, owner's message remark 2, recorded in docs/program/decisions.md |
| — | The client is unusable if it reprints its status message on scrolling or selection, loses the selection so text cannot be copied, or types with a visible delay; these defects must be fixed, not worked around. | D-018, owner message 2026-12-02, recorded in docs/program/decisions.md |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stubs or simulated input does not count. | D-019 and D-020, owner message 2026-12-02, recorded in docs/program/decisions.md |
| — | The client is a thin UI over the engine and takes nothing from the engine's internals; the engine keeps the parameterized command surface. | D-002, D-003, D-004, recorded in docs/program/decisions.md |
| — | A published version is immutable; a change after it is a new version. | Project rules FORGEL.md, Releases |

## Functional Requirements

- **FR-1**: [Identity block] An interactive start of the client shows an ASCII product mark for Forgel Code at the top of the screen.
- **FR-2**: [Identity block] Together with the mark the screen shows two versions, each labelled so they cannot be confused: the version of the Forgel Code copy that is actually running, and the version of the Forgel engine the client is talking to.
- **FR-3**: [Identity block] The engine version shown is the one the engine states about itself; when the engine states none, the screen says plainly that the engine version is unavailable instead of showing a value that was not received.
- **FR-4**: [Identity block] The identity block sits above the working-state section and the input line and stays readable when the terminal is too narrow for the mark and both versions on one line: the mark wraps or shortens, but no version is dropped.
- **FR-5**: [Calm screen] The identity block is painted once at start and is not painted again by later screen updates, including while the owner types, scrolls, selects text, copies and resizes the window.
- **FR-6**: [Calm screen] With the identity block present, typed characters still appear as they are typed, a mouse selection persists and can be copied, and no status message is printed again on scrolling, selection or window resize.

## User Stories

- As the owner, I want the first screen to show an ASCII logo with the engine version and the Forgel Code version, so that I know which client and which engine this session consists of.
- As the owner, I want these versions to be the real ones of the running pair, so that I do not misjudge what I am testing against.
- As the owner, I want the identity block painted once and never repeated, so that the screen stays calm while I type, scroll, select and copy.
- As the owner, I want typing, scrolling, selecting and copying to keep behaving like a normal terminal application after the logo is added.

## Acceptance Criteria

- **AC-1**: [Identity block] In a real terminal session of the installed client against the real engine, the first screen shows an ASCII mark together with the running client's version and the engine's version, each labelled, and nothing resembling a long list of engine output precedes it.
- **AC-2**: [Identity block] In that session the client version shown is the one of the running copy and the engine version shown is the one the engine states about itself; when the engine states no version, the screen states plainly that it is unavailable rather than showing a value.
- **AC-3**: [Identity block] On a terminal narrow enough that the mark and both versions do not fit on one line, all three are still readable, the working-state section and the input line remain on the first screen, and no version is dropped.
- **AC-4**: [Calm screen] In a real terminal, scrolling, selecting text with the mouse, copying it and resizing the window paint neither the identity block nor the status message again, and the selection stays and can be copied.
- **AC-5**: [Calm screen] In a real terminal, typed characters appear as they are typed with the identity block present, and what is shown above the input line does not change while typing.

## Work Packages

### 1. Identity with both versions on an interactive start
- [Identity block] An interactive start of the client shows an ASCII product mark for Forgel Code at the top of the screen.
- [Identity block] Together with the mark the screen shows two versions, each labelled so they cannot be confused: the version of the Forgel Code copy that is actually running, and the version of the Forgel engine the client is talking to.
- [Identity block] The engine version shown is the one the engine states about itself; when the engine states none, the screen says plainly that the engine version is unavailable instead of showing a value that was not received.
- [Identity block] The identity block sits above the working-state section and the input line and stays readable when the terminal is too narrow for the mark and both versions on one line: the mark wraps or shortens, but no version is dropped.
- [Identity block] In a real terminal session of the installed client against the real engine, the first screen shows an ASCII mark together with the running client's version and the engine's version, each labelled, and nothing resembling a long list of engine output precedes it.
- [Identity block] In that session the client version shown is the one of the running copy and the engine version shown is the one the engine states about itself; when the engine states no version, the screen states plainly that it is unavailable rather than showing a value.
- [Identity block] On a terminal narrow enough that the mark and both versions do not fit on one line, all three are still readable, the working-state section and the input line remain on the first screen, and no version is dropped.

### 2. A screen that stays still after the first paint
- [Calm screen] The identity block is painted once at start and is not painted again by later screen updates, including while the owner types, scrolls, selects text, copies and resizes the window.
- [Calm screen] With the identity block present, typed characters still appear as they are typed, a mouse selection persists and can be copied, and no status message is printed again on scrolling, selection or window resize.
- [Calm screen] In a real terminal, scrolling, selecting text with the mouse, copying it and resizing the window paint neither the identity block nor the status message again, and the selection stays and can be copied.
- [Calm screen] In a real terminal, typed characters appear as they are typed with the identity block present, and what is shown above the input line does not change while typing.

## Scope Boundaries

- An ASCII product mark shown when the interactive client opens
- The version of the engine the client is talking to, shown next to the mark
- The version of the running Forgel Code copy, shown next to the mark
- Placement of the identity block at the top of the screen, above the working-state section and the input line
- Painting the identity block once, so typing, scrolling, selection, copying and window resize never paint it again
- Keeping the fixed terminal behaviours (immediate keystrokes, selection that stays, no repeated status output) intact with the identity block present
- Readability of the identity block where the mark and both versions do not fit on one line
- The compact working-state section (current task, last completed task with a count, next queued task with a count, no-project statement) — a separate task of the same release
- Colour separation of the screen's regions and the border around the input window — a separate task of the same release
- Redesigning the dialog, the answers, the diffs or the markdown rendering
- Adding new commands or changing existing ones
- Changing how the engine records, orders or counts tasks and projects
- Changing anything in the engine repository

## Risks

- A block painted again after the first paint can reintroduce repeated status printing or break the terminal's own scrollback and selection.
- Repainting after the owner scrolls or selects can steal or clear the selection.
- On a narrow terminal the mark and both versions can wrap and take space, so the working-state section or the input line no longer fits on the first screen and a version is lost.
- The engine may state no version, leaving the block empty or tempting a value that was not received.
- The extra work on the first paint can slow startup or the keystroke path and bring back the typing delay.
- Showing the identity block only at start leaves it stale if the session later talks to a different engine, so what the first screen claims must match the session that follows.

## Open Questions

- None.

## Assumptions

- The ASCII mark is a plain text brand mark chosen by the implementer; no specific lettering is mandated.
- The two versions are labelled distinctly, because the owner must be able to tell which version belongs to which side.
- The identity block is shown on every interactive start, not only the first one of a session.
- The engine version shown is the one the engine states at the start of the session; if the engine states none, the session still opens and the block states the absence plainly.
- The Forgel Code version shown is the version of the copy that is actually running, not a fixed string unrelated to it.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- releases/0.5.0/plan.md

## Revision History

- 1.0.0 — 2026-12-05 — Initial specification of the startup identity block (ASCII logo with both versions), scoped to the client repository.
- 1.1.0 — 2026-12-05 — Grouped requirements and acceptance into cohesive work packages (at most four acceptance criteria each); removed verification-step wording from acceptance criteria; restricted constraints, goals, user stories, risks and assumptions to observable product behaviour.
- 1.2.0 — 2026-12-05 — Reworded the narrow-terminal risk so it describes the observable loss only; removed the requirement and acceptance criterion about scripted output because it described non-interactive output outside this task's intent.
- 1.3.0 — 2026-12-05 — Removed the leftover requirement about scripted output so every requirement index appears in a work package; that behaviour is stated once, as a constraint.
