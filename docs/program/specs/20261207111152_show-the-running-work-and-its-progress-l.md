# Task Spec: Show the running work and its progress live in the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show the running work and its progress live in the client |
| Project | — |
| Task | `20261207111152_show-the-running-work-and-its-progress-l` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-07T11:11:52+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The terminal client hands a sent task to the engine and then shows nothing until the answer arrives, so while the engine works the owner faces an empty screen and cannot tell whether work is running, which work it is, or how far it has progressed. The running task and, when a release runs, its current stage must be visible and must keep changing while the work happens, without turning into a scrolling log that breaks the terminal's own scrollback, selection and typing.

**Outcome:** While work runs, the client's compact working-state section names the work in progress — the current task, or the current release stage when a release runs — and what it names changes as the work moves. Each change replaces the section's previous content in place instead of appending lines, the section never grows beyond its compact size, and when the work ends the section settles on the outcome the work actually reached. Progress updates never disturb the rest of the terminal: scrollback, selection, copying and the input line keep behaving exactly as they do when nothing is running. The client's real-terminal verification exercises the running work and its movement and fails when it regresses.

## Product Intent

Forgel Code should feel like a normal session, and while work runs the owner must see it progressing rather than a silent wait.

## User Experience

The owner sends a task and watches its progress appear and update while the work happens, instead of an empty screen: the working-state section names the work in progress and changes as the work moves, and when a release runs it names the stage the release reached. When the work finishes the section settles on the final outcome and the completed result reads as it does today. The owner scrolls, selects, copies and keeps typing while the work runs and the terminal behaves exactly as it does when idle.

## Roadmap

—

## Goals

- Make long-running work visible while it happens instead of a silent wait
- Show the current task and the current release stage as they change
- Keep progress inside the compact section without breaking scrollback, selection or typing
- Settle on the outcome the work reached when the work ends
- Prove the behaviour in a real terminal session

## Non-Goals

- Changing how the engine selects, records or reports its own project
- Automatic project selection from the startup folder, which is a separate part of the same client work
- Inheriting the current project when starting outside an attached repository, which is a separate part of the same client work
- Keyboard navigation of the caret across long wrapped input lines, which is a separate part of the same client work
- Mouse-driven editing beyond what already works
- A full scrolling transcript of everything that happens during work as a substitute for the compact section
- Adding a second client or a web interface
- Reworking the startup identity block, the region colours or the input frame already delivered

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | D-039, owner's message 3 of the new remarks |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | D-041, the conversation about the client screen plus this message |
| — | The working-state section is at most two rows and shows the current task, the last completed task with a completed count and the next queued task with a remaining count. | D-028 and D-032, owner's screen remarks |
| — | The working-state section shows only the current project's work; when no project is selected it says so instead of showing other projects' tasks. | D-029 and D-033, owner's screen remarks |
| — | The reported terminal defects — the status message reprinted on almost any terminal action such as scrolling or selection, the selection disappearing so text cannot be copied, and lagging input — must be fixed rather than worked around. | D-018, owner message 2026-12-02 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stubs or simulated input does not count. | D-019 and D-020, owner message 2026-12-02 |
| — | The client only displays the work of the engine and does not perform it itself. | D-002 and D-012, owner's split decisions |
| — | Changing the engine itself is permitted in this line of work when the agreed experience requires it. | D-017 and D-022, owner's remarks on the client rework release |

## Functional Requirements

- **FR-1**: [Running work shown and kept moving] After a task is sent, the client shows that work as in progress in its working-state section for as long as the work runs, instead of showing nothing until the answer arrives.
- **FR-2**: [Running work shown and kept moving] While a release runs, the section names the current release stage, so the owner can tell what stage the release reached and that it is moving.
- **FR-3**: [Running work shown and kept moving] As the state of the running work changes — starting, moving to another stage, failing, finishing — the section's content changes with it, and a quiet period keeps showing the same running work rather than an empty section.
- **FR-4**: [Running work shown and kept moving] Progress replaces the section's previous content in place: the section stays in the same place, never accumulates appended progress lines, and never grows beyond its compact at-most-two-row size.
- **FR-5**: [Running work shown and kept moving] The running work shown is the active project's work; when no project is active the section says so plainly instead of showing another project's work.
- **FR-6**: [Outcome once the work ends] When the work ends, the section settles on the outcome that work actually reached, and the completed result is shown to the owner as it is today.
- **FR-7**: [Outcome once the work ends] Work that ends in failure is shown as failed and work that is interrupted is shown as interrupted, never as a silently finished or still-running work.
- **FR-8**: [Terminal stays usable while work runs] Progress updates are confined to the working-state section and the input line; no other line of the conversation is reprinted on scrolling, on selecting text, while idle, or when the terminal is resized.
- **FR-9**: [Terminal stays usable while work runs] While work runs, the conversation already written stays in the terminal's own scrollback, a text selection survives long enough to be copied, and the copied text is exactly the text selected.
- **FR-10**: [Terminal stays usable while work runs] While work runs, the input line stays usable: the owner can keep typing, every typed character is kept, and progress never overwrites the owner's text.
- **FR-11**: [Real-terminal proof] The client's real-terminal verification drives the installed client in a real terminal session, sends work, observes the working-state section change while the work runs and settle when it ends, and fails when the running work is not shown or stops moving.
- **FR-12**: [Real-terminal proof] Substituting a stub, a fake screen, a recorded transcript or simulated input for the real terminal session is not proof of these behaviours, and the terminal behaviours required before this change remain covered by the same verification.

## User Stories

- As the owner, I want to see the task I sent progressing while the work happens so that I know it is running and what it is doing.
- As the owner, I want to see which release stage is running so that I understand how far a release has gone.
- As the owner, I want progress to appear in its own small area without flooding the screen so that I can still scroll, select and copy the conversation.
- As the owner, I want a clear outcome when the work ends so that I know the result without guessing.

## Acceptance Criteria

- **AC-1**: [Running work shown and kept moving] Sending a task makes the running work visible in the working-state section while the work happens, the visible work keeps changing as the work moves until it ends, and while a release runs the stage named there advances as the release goes on — with the section staying in place at its compact size and no progress line appearing anywhere else on the screen.
- **AC-2**: [Outcome once the work ends] When the work ends the section shows the outcome the work actually reached — failure shown as failed, interruption shown as interrupted, never as a finished or still-running work — and the completed result is readable exactly as it was before this change.
- **AC-3**: [Terminal stays usable while work runs] During running work, scrolling the terminal, selecting and copying text, leaving the keyboard idle and resizing the window produce no reprinted status line; the selection survives until copied and the copied text matches it exactly; every typed character is kept and the input line responds immediately.
- **AC-4**: [Real-terminal proof] The client's real-terminal verification passes with the running work and its movement included and fails when the client stops showing the running work or stops updating it while work runs; a run that stands a stub, a fake screen, a recorded transcript or simulated input for the real terminal session is not acceptance evidence.

## Work Packages

### 1. All requirements
- [Running work shown and kept moving] After a task is sent, the client shows that work as in progress in its working-state section for as long as the work runs, instead of showing nothing until the answer arrives.
- [Running work shown and kept moving] While a release runs, the section names the current release stage, so the owner can tell what stage the release reached and that it is moving.
- [Running work shown and kept moving] As the state of the running work changes — starting, moving to another stage, failing, finishing — the section's content changes with it, and a quiet period keeps showing the same running work rather than an empty section.
- [Running work shown and kept moving] Progress replaces the section's previous content in place: the section stays in the same place, never accumulates appended progress lines, and never grows beyond its compact at-most-two-row size.
- [Running work shown and kept moving] The running work shown is the active project's work; when no project is active the section says so plainly instead of showing another project's work.
- [Outcome once the work ends] When the work ends, the section settles on the outcome that work actually reached, and the completed result is shown to the owner as it is today.
- [Outcome once the work ends] Work that ends in failure is shown as failed and work that is interrupted is shown as interrupted, never as a silently finished or still-running work.
- [Terminal stays usable while work runs] Progress updates are confined to the working-state section and the input line; no other line of the conversation is reprinted on scrolling, on selecting text, while idle, or when the terminal is resized.
- [Terminal stays usable while work runs] While work runs, the conversation already written stays in the terminal's own scrollback, a text selection survives long enough to be copied, and the copied text is exactly the text selected.
- [Terminal stays usable while work runs] While work runs, the input line stays usable: the owner can keep typing, every typed character is kept, and progress never overwrites the owner's text.
- [Real-terminal proof] The client's real-terminal verification drives the installed client in a real terminal session, sends work, observes the working-state section change while the work runs and settle when it ends, and fails when the running work is not shown or stops moving.
- [Real-terminal proof] Substituting a stub, a fake screen, a recorded transcript or simulated input for the real terminal session is not proof of these behaviours, and the terminal behaviours required before this change remain covered by the same verification.
- [Running work shown and kept moving] Sending a task makes the running work visible in the working-state section while the work happens, the visible work keeps changing as the work moves until it ends, and while a release runs the stage named there advances as the release goes on — with the section staying in place at its compact size and no progress line appearing anywhere else on the screen.
- [Outcome once the work ends] When the work ends the section shows the outcome the work actually reached — failure shown as failed, interruption shown as interrupted, never as a finished or still-running work — and the completed result is readable exactly as it was before this change.
- [Terminal stays usable while work runs] During running work, scrolling the terminal, selecting and copying text, leaving the keyboard idle and resizing the window produce no reprinted status line; the selection survives until copied and the copied text matches it exactly; every typed character is kept and the input line responds immediately.
- [Real-terminal proof] The client's real-terminal verification passes with the running work and its movement included and fails when the client stops showing the running work or stops updating it while work runs; a run that stands a stub, a fake screen, a recorded transcript or simulated input for the real terminal session is not acceptance evidence.

## End-to-end Scope

—

## Scope Boundaries

- Showing the running task in the working-state section while work happens on it
- Showing the running release's current stage while a release runs
- Replacing the section's content in place as the state of the work changes, without appended progress lines
- Settling the section on the outcome the work reached when the work ends, including failed and interrupted work
- Keeping scrollback, text selection, copying and the input line working while progress updates happen
- The running work and its movement being exercised by the client's real-terminal verification
- Changing how the engine selects, records or reports its own project
- Automatic project selection from the startup folder, which is a separate part of the same client work
- Inheriting the current project when starting outside an attached repository, which is a separate part of the same client work
- Keyboard navigation of the caret across long wrapped input lines, which is a separate part of the same client work
- Mouse-driven editing beyond what already works
- A full scrolling transcript of everything that happens during work as a substitute for the compact section
- Adding a second client or a web interface
- Reworking the startup identity block, the region colours or the input frame already delivered

## Risks

- A progress display that redraws by reprinting the screen would reintroduce the repeated-status and lost-selection defects the same verification must fail on.
- Very fast-changing or very long progress text could break the section's compactness or, if shortened carelessly, hide which work is running.
- A quiet period with nothing new to report could make the section look frozen; it must still show the work as running so the owner is not left with an empty screen.
- Progress updates could arrive while the owner is typing and overwrite the owner's text.
- Showing movement depends on the intermediate states of the work becoming visible to the client; if only the start and the end of a step are observable, movement cannot be shown even though the work runs.
- The outcome shown when the work ends is only as accurate as the states made visible; a wrong final state would mislead the owner after the work is done.
- If the real terminal session cannot be driven on the full product stack, the proof is missing and the work cannot be accepted.
- The rejection of the previous version describes caret movement with Up and Down across long wrapped lines; that behaviour belongs to a separate part of the same client work and is excluded here, so this task does not own it.

## Open Questions

- None.

## Assumptions

- Real-time progress means the current work and, during a release, the current release stage are shown and updated while work happens, not a streaming transcript of every step.
- The work is shown as running from the moment it is sent; each later state replaces the previous one, and a quiet period shows the same running work rather than an empty screen.
- Where a running release and a running task are both present, the section shows the task work together with the release stage it belongs to, so neither is hidden.
- The compact two-row size, the region colours and the input frame stay as delivered; this work changes what the section says over time.
- Redrawing stays confined to the section and the input line, so scrollback, selection and copying keep working as already established.
- What the section shows comes from the state the running work makes visible; the client only displays it and never determines it.
- The real-terminal verification is extended with the running work and its movement rather than replaced, and every previously required scenario remains in force.
- No service outside the product is involved: the engine that performs the work is part of the same product and runs locally, so no stand-in for it is required or permitted.

## Related Documents

- docs/engine-contract.md
- releases/0.6.0/plan.md
- releases/0.6.0/release.md

## Revision History

- 1.0.0 — initial specification for live progress of the running task and release in the client
- 1.1.0 — requirements and acceptance grouped into cohesive work packages; implementation wording removed
- 1.2.0 — work packages given titles; remaining implementation wording removed
- 1.3.0 — rewritten after the reported defect: concrete requirements and matching acceptance for the running work, its release stage and its settling outcome, leaked drafting text removed
- 1.4.0 — requirements and acceptance regrouped into four cohesive packages with one acceptance criterion each, so no package exceeds the limit; commands, paths, tool and interface wording removed from every behavioural section
