# Task Spec: Open the session with an ASCII logo and both product versions

## Document Information

| Field | Value |
|-------|-------|
| Feature | Open the session with an ASCII logo and both product versions |
| Project | — |
| Task | `20261205190805_open-the-session-with-an-ascii-logo-and-` |
| Plan | `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T19:08:05+00:00 |
| Source | Plan `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code client opens without any product identity: the owner sees neither an ASCII logo nor the client version nor the engine version, so at startup there is no way to tell which client is running and which engine it is talking to. The owner reported this as a startup defect of the interactive client.

**Outcome:** An interactive session now opens with a single identity block: an ASCII logo together with the Forgel Code version and the engine version the running engine reports for itself. The block is shown once at session start, is readable on a terminal without colour, is never reprinted by typing, scrolling, mouse selection, window resize or a refresh of another screen region, and states plainly when the engine version is unavailable instead of showing a blank or invented value.

## Product Intent

Forgel Code should behave like a polished terminal application rather than a console that dumps engine output. On start the owner should immediately see where they are and which product and versions are in play, while everything that already works — typing, scrolling, selecting, copying — keeps working untouched.

## User Experience

The owner starts the client in a real terminal inside a project. The first screen shows an ASCII logo, the engine version and the Forgel Code version, above the working areas of the screen. The owner can tell at a glance which client and which engine they are running and whether that pair is the one they installed. The block never reappears while the owner types, scrolls, selects text, copies, resizes the window or works in the session; a selection over or next to the block stays put and can be copied.

## Roadmap

—

## Goals

- Every interactive start names the running client and engine by version, under a recognisable ASCII logo.
- The startup identity is shown once and never becomes repeated output during normal terminal interaction.
- A version that cannot be obtained is reported plainly rather than invented.
- The identity block works on a plain terminal without colour and does not disturb typing, scrolling, selecting, copying or answer rendering.

## Non-Goals

- Changing how the engine reports its own version, or how it records, orders or counts tasks and projects.
- The compact working-state section and the removal of the full completed-task history; that is separate screen work.
- The per-region colours and the bordered input window; that is separate screen work.
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond placing the identity block above them.
- Changing the scripted or non-interactive output of the client.
- Adding new capabilities or changing existing ones.
- Producing the release's real-terminal end-to-end verification of the screen; that proof belongs to the release's terminal verification work, which this task must neither replace nor weaken.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | On start the client shows an ASCII logo together with the engine version and the Forgel Code version. | D-034 (and D-030 before it); owner message 'Замечания по Forgel Code', item 2 |
| — | The client is a thin UI over the engine: it does not call the model, read project files or run checks itself; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002; owner message 2026-11-16 18:31 |
| — | The Forgel Code client is a full interactive terminal environment like Claude Code, not a single-stream console utility. | D-008; owner message 'Сейчас `forgel-code` это просто консольная утилита с вводом…' |
| — | The owner reported that the released client could not be used in a real terminal — status message reprinted on scrolling or selection, selection disappearing so text could not be copied, input lag — and these defects must be fixed rather than worked around. | D-018; owner message 2026-12-02 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stubs or simulated input does not count. | D-019, D-020; owner message 2026-12-02 |

## Functional Requirements

- **FR-1**: An interactive session start shows an ASCII logo drawn from text characters alone, placed before the regions in which the owner reads answers and types.
- **FR-2**: The same startup block shows the Forgel Code version, being the version of the client that is actually running.
- **FR-3**: The same startup block shows the engine version exactly as the running engine reports it for itself; it is never a default value, a value remembered from an earlier session, or any value the running engine did not report.
- **FR-4**: When the running engine does not report a version, or reports something that cannot be read as a version, the session still opens and the block plainly states that the engine version is unavailable, with no blank, partial or invented value.
- **FR-5**: The identity block appears once per interactive session start and is not shown again by typing, scrolling, mouse selection, window resize, or a refresh of any other region of the screen.
- **FR-6**: With the block present, typed characters still appear immediately, with no visible delay introduced by drawing the block or by asking the engine for its version.
- **FR-7**: With the block present, a mouse selection covering or adjacent to the block stays in place and remains copyable, and the terminal's own scrollback still reaches the block.
- **FR-8**: With the block present, answers containing a diff and answers containing formatted markdown are still drawn correctly.
- **FR-9**: On a terminal that shows no colour the block remains readable and still identifies the product and both versions; nothing about it depends on colour.
- **FR-10**: Scripted, non-interactive use of the client produces the same output as before this change.

## User Stories

- As the owner, I want to see an ASCII logo together with the client version and the engine version when the session starts, so that I know which product and which versions I am actually running.
- As the owner, I want the startup identity to appear once and then stay out of my way, so that typing, scrolling, selecting and copying behave like a normal terminal application.
- As the owner, I want an engine version that cannot be read to be reported plainly, so that I am never shown a version that is not the one running.

## Acceptance Criteria

- **AC-1**: In a real interactive terminal session of the running client against the running engine, the first screen shows an ASCII logo together with the Forgel Code version and the engine version, above the region where the owner types; judged by review of the observed session.
- **AC-2**: The Forgel Code version shown is the version of the client actually running, and the engine version shown equals the version the running engine reports for itself; judged by review.
- **AC-3**: Against an engine that does not report a version, the session still opens and the block plainly states that the engine version is unavailable, with no blank or invented value; judged by review of the observed session.
- **AC-4**: In a real terminal, typing, scrolling, selecting with the mouse, copying and resizing the window after start produce no second logo or version output; judged by review of the observed session.
- **AC-5**: In a real terminal with the block present, typed characters appear immediately; judged by review of the observed session.
- **AC-6**: In a real terminal with the block present, a mouse selection covering or adjacent to the block stays in place and can be copied, and the scrollback still reaches the block; judged by review of the observed session.
- **AC-7**: With the block present, an answer containing a diff and an answer containing formatted markdown are both drawn correctly; judged by review of the observed session.
- **AC-8**: On a terminal without colour support the block still shows the logo and both versions readably, with no information lost; judged by review.
- **AC-9**: Scripted, non-interactive use of the client yields the same output as before the change; judged by review.

## Work Packages

### 1. Startup identity block with logo and both versions
- An interactive session start shows an ASCII logo drawn from text characters alone, placed before the regions in which the owner reads answers and types.
- The same startup block shows the Forgel Code version, being the version of the client that is actually running.
- The same startup block shows the engine version exactly as the running engine reports it for itself; it is never a default value, a value remembered from an earlier session, or any value the running engine did not report.
- In a real interactive terminal session of the running client against the running engine, the first screen shows an ASCII logo together with the Forgel Code version and the engine version, above the region where the owner types; judged by review of the observed session.
- The Forgel Code version shown is the version of the client actually running, and the engine version shown equals the version the running engine reports for itself; judged by review.

### 2. Plain statement when the engine version is unavailable
- When the running engine does not report a version, or reports something that cannot be read as a version, the session still opens and the block plainly states that the engine version is unavailable, with no blank, partial or invented value.
- Against an engine that does not report a version, the session still opens and the block plainly states that the engine version is unavailable, with no blank or invented value; judged by review of the observed session.

### 3. Shown once at start without delaying typing
- The identity block appears once per interactive session start and is not shown again by typing, scrolling, mouse selection, window resize, or a refresh of any other region of the screen.
- With the block present, typed characters still appear immediately, with no visible delay introduced by drawing the block or by asking the engine for its version.
- In a real terminal, typing, scrolling, selecting with the mouse, copying and resizing the window after start produce no second logo or version output; judged by review of the observed session.
- In a real terminal with the block present, typed characters appear immediately; judged by review of the observed session.

### 4. Terminal behaviour and answers preserved
- With the block present, a mouse selection covering or adjacent to the block stays in place and remains copyable, and the terminal's own scrollback still reaches the block.
- With the block present, answers containing a diff and answers containing formatted markdown are still drawn correctly.
- On a terminal that shows no colour the block remains readable and still identifies the product and both versions; nothing about it depends on colour.
- In a real terminal with the block present, a mouse selection covering or adjacent to the block stays in place and can be copied, and the scrollback still reaches the block; judged by review of the observed session.
- With the block present, an answer containing a diff and an answer containing formatted markdown are both drawn correctly; judged by review of the observed session.
- On a terminal without colour support the block still shows the logo and both versions readably, with no information lost; judged by review.

### 5. Scripted output unchanged
- Scripted, non-interactive use of the client produces the same output as before this change.
- Scripted, non-interactive use of the client yields the same output as before the change; judged by review.

## Scope Boundaries

- An identity block shown once at interactive session start, containing an ASCII logo, the Forgel Code version and the engine version.
- Taking the engine version from the running engine's own report of itself.
- A plain statement when the engine version cannot be obtained or understood, with the session still opening.
- Readability of the block on a terminal that shows no colour.
- Ensuring the block is never reprinted by typing, scrolling, mouse selection, window resize or a refresh of another screen region, and that typing, selection, copying, scrollback and answer rendering are unaffected.
- Changing how the engine reports its own version, or how it records, orders or counts tasks and projects.
- The compact working-state section and the removal of the full completed-task history; that is separate screen work.
- The per-region colours and the bordered input window; that is separate screen work.
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond placing the identity block above them.
- Changing the scripted or non-interactive output of the client.
- Adding new capabilities or changing existing ones.
- Producing the release's real-terminal end-to-end verification of the screen; that proof belongs to the release's terminal verification work, which this task must neither replace nor weaken.

## Risks

- Drawing the block on a screen path that repaints in place can reintroduce the repeated status output the owner reported and break the terminal's own scrollback and selection.
- Asking the engine for its version while the session opens can delay the first paint or the keystroke feedback, reintroducing the typing lag.
- A defaulted, remembered or otherwise unverified version can drift from the running engine, so the owner sees a pair of versions that is not what is installed.
- An engine that cannot report a version can leave a blank or misleading line if that case is not handled, which the owner would read as a working identity block.
- A wide logo can wrap on a narrow terminal and be misread as a broken layout or as repeated output.
- Terminals without colour or with unusual widths may render the block differently, so readability must not depend on one visual arrangement.
- The real-terminal evidence for this block is produced by the release's terminal verification work, which lives outside this change; if that work does not land, the block is implemented here without real-terminal proof in this release.
- Touching the startup drawing can regress the already-fixed immediate echo, stable selection or scrolling.

## Open Questions

- None.

## Assumptions

- The engine already reports its own version as part of its normal operation, and the client uses that report.
- The identity block appears on every interactive start, not only the first run after installation.
- 'The engine version cannot be obtained' covers a missing, empty or unreadable version report, and in all such cases the same plain statement is shown.
- The block is shown once as ordinary startup output that the terminal's own scrollback can reach, so it does not need to be redrawn in place.
- The ASCII logo artwork, the exact label wording and the exact sentence used when the engine version is unavailable are left to implementation within the stated behaviour.
- Scripted and redirected output keeps its current plain form and gains no identity block.
- On a terminal that does not show colour the block loses no information, because the logo and the versions are text.
- The block sits above the compact working-state section delivered by the separate screen work, so the two do not compete for the same rows.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — first specification for this task: startup identity block with an ASCII logo and both product versions, shown once, readable without colour, with a plain statement when the engine version is unavailable.
- 1.1.0 — regrouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each; removed implementation wording and any automated documentation check from the specification.
- 1.2.0 — each work package now carries an explicit title.
