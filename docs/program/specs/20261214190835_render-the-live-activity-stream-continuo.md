# Task Spec: Render the live activity stream continuously in the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Render the live activity stream continuously in the client |
| Project | — |
| Task | `20261214190835_render-the-live-activity-stream-continuo` |
| Plan | `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T19:08:35+00:00 |
| Source | Plan `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Author | Forgel requirements writer |

## Research

—

## Overview

While work runs, the Forgel Code client shows nothing of what the runtime and the models are doing: once the owner submits a request the session goes silent until an answer happens to arrive, so the owner cannot follow what is happening at each stage of a release and has to ask for status. The client must visually narrate the work as it happens.

**Outcome:** When the owner submits a request, the client continuously and visually displays the live activity the engine reports — the real actions of the runtime and the models at each stage, including tool activity — together with task status changes and release stage transitions, as they occur and without the owner asking again, for as long as the release runs; the display does not disturb typing, the existing screen regions, or the clean redraw after a window resize.

## Product Intent

Forgel Code is the owner's real interactive terminal client over the Forgel engine and must feel like Claude Code: from the moment a request is submitted to the end of the release it continuously and visibly narrates what the runtime and the models are doing, keeps the screen clean on any terminal resize, stays uncluttered on start, presents tasks in a readable structured way instead of raw documents, and never looks frozen while a request is in flight.

## User Experience

The owner submits a request in the running terminal client and, without typing anything else or asking for status, watches the session narrate the work: each action the runtime and the models perform at the current stage, each tool call, each task status change and each release stage transition appears in the dialog as it happens and stays on screen; the owner can keep typing, scroll back and resize the window while this goes on, and the borders and regions remain clean.

## Roadmap

—

## Goals

- Make the running work continuously observable in the client from request submission to release completion, with no request, keypress or refresh from the owner.
- Show the actual actions of the runtime and the models at each stage, tool activity, task status changes and release stage transitions as they happen.
- Keep typing, the existing screen regions and clean redraw intact while activity is displayed.
- Keep the client truthful and thin: display only what the engine reports.

## Non-Goals

- Producing the activity stream inside the engine; that is the engine's own side of the contract and a separate task.
- Redesigning the agent question mechanism, the two project modes, slash-command entry or paste behaviour delivered earlier.
- Changing the task-list view, the in-flight action indicator, the startup history limit or the resize redraw work; these are separate tasks of the same release.
- Changing the release policy, publication flow or roadmap mechanics.
- Adding search, filtering, export or pagination over the activity display.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | D-066, owner message item 1, 2026-12-14 |
| — | The client is a thin UI over the engine's commands; it does not call the model, read project files or run checks itself. | D-002 |
| — | The client must show current progress on the task or release in real time; earlier the task went to the engine and nothing more was printed. | D-039 |
| — | Verification in a real interactive terminal is mandatory, does not accept stub or simulated input as evidence, and must fail on regression. | D-071 (with D-019, D-020, D-051) and D-112 |
| — | Previously delivered screen, colour, project-mode, question, paste and slash-command behaviour, and clean redraw after resize, stay in force. | D-041, D-067 |

## Functional Requirements

- **FR-1**: Continually visible work — R1: From the moment the owner submits a request, the client shows the activity the engine reports for the running work — the actions of the runtime and the models at each stage, and tool activity — as it happens, and keeps showing it without the owner asking for status, pressing anything or refreshing.
- **FR-2**: Continually visible work — R2: Task status changes and release stage transitions are shown as visible entries in the session as they occur, distinguishable to the reader from the ordinary dialog text of the request and the answer.
- **FR-3**: Continually visible work — R3: Activity entries are shown in the order in which the engine reports them, each appearing as it is reported rather than in one block at the end of the work, so the owner can follow the sequence of steps as it unfolds.
- **FR-4**: Life of the display — R4: The display continues for the whole life of the release, across stage boundaries and after the answer to the request that started the work has already been shown; earlier entries are not overwritten or removed by later activity and stay available for the owner to scroll back to.
- **FR-5**: Life of the display — R5: Activity is displayed while the client sits idle at the prompt waiting for the owner: no interaction or refresh from the owner is needed for the next entry to appear.
- **FR-6**: Life of the display — R6: Activity is still shown while the owner has an agent question open or a selection in progress, without dismissing the question or the selection, and the question's own interaction keeps priority until the owner answers it.
- **FR-7**: Coexisting with terminal use — R7: Displaying activity does not interfere with typing: text typed while entries arrive is preserved, not cleared and not submitted, and cursor movement, editing and Enter keep their existing behaviour.
- **FR-8**: Coexisting with terminal use — R8: The existing screen regions — project, work state, input box with its border, logo and versions with their colours — remain intact while activity is displayed, including across a window resize in the middle of the activity, with no stray frame fragments, duplicated borders or misplaced characters.
- **FR-9**: Coexisting with terminal use — R9: The client displays only activity the engine actually reported for the running work: it invents no action, tool call, stage change or status, does not repeat the last entry on its own, and stays usable and responsive while the engine reports nothing new.

## User Stories

- As the owner, I want to watch the models and the runtime work step by step in the client so that I know what is happening without asking for status.
- As the owner, I want tool calls and stage transitions to appear as they occur so that I can tell where a release currently stands.
- As the owner, I want the live display to keep running while I type or sit at the prompt so that the session never looks frozen or silent.
- As the owner, I want the screen to stay clean while activity is displayed and the window is resized so that the input area and regions remain readable and copyable.

## Acceptance Criteria

- **AC-1**: Continually visible work — A1: In a real interactive terminal session on the full product stack, the owner submits a request and, issuing no further request or question, sees the actions of the runtime and the models at each stage, tool activity, task status changes and release stage transitions appear as the work progresses.
- **AC-2**: Continually visible work — A2: Every step the engine reports for the running work appears on screen, and no step appears that the engine did not report; tool activity, task status changes and release stage transitions are visibly different from ordinary dialog text.
- **AC-3**: Continually visible work — A3: Entries appear in the reported order, each visible as it is reported, and earlier entries remain available to scroll back to rather than being replaced by later ones.
- **AC-4**: Life of the display — A4: The display keeps running across stage boundaries and after the answer to the originating request is shown, and it continues while the owner is idle at the prompt without any keypress, including while an agent question is open.
- **AC-5**: Coexisting with terminal use — A5: Typed text is preserved and not submitted when activity arrives, and cursor movement, editing and Enter behave as before while entries are being displayed.
- **AC-6**: Coexisting with terminal use — A6: Resizing the terminal while activity is being displayed leaves the screen clean — one correct input border, existing regions and colours intact, no stray frame characters — and the activity continues at the new size.
- **AC-7**: Coexisting with terminal use — A7: With the engine reporting nothing new the screen stays stable: no invented or repeated entries, no freeze of the input area, and the session remains usable.

## Work Packages

### 1. Show live activity as it happens
- Continually visible work — R1: From the moment the owner submits a request, the client shows the activity the engine reports for the running work — the actions of the runtime and the models at each stage, and tool activity — as it happens, and keeps showing it without the owner asking for status, pressing anything or refreshing.
- Continually visible work — R2: Task status changes and release stage transitions are shown as visible entries in the session as they occur, distinguishable to the reader from the ordinary dialog text of the request and the answer.
- Continually visible work — R3: Activity entries are shown in the order in which the engine reports them, each appearing as it is reported rather than in one block at the end of the work, so the owner can follow the sequence of steps as it unfolds.
- Continually visible work — A1: In a real interactive terminal session on the full product stack, the owner submits a request and, issuing no further request or question, sees the actions of the runtime and the models at each stage, tool activity, task status changes and release stage transitions appear as the work progresses.
- Continually visible work — A2: Every step the engine reports for the running work appears on screen, and no step appears that the engine did not report; tool activity, task status changes and release stage transitions are visibly different from ordinary dialog text.
- Continually visible work — A3: Entries appear in the reported order, each visible as it is reported, and earlier entries remain available to scroll back to rather than being replaced by later ones.

### 2. Keep the display running and persistent
- Life of the display — R4: The display continues for the whole life of the release, across stage boundaries and after the answer to the request that started the work has already been shown; earlier entries are not overwritten or removed by later activity and stay available for the owner to scroll back to.
- Life of the display — R5: Activity is displayed while the client sits idle at the prompt waiting for the owner: no interaction or refresh from the owner is needed for the next entry to appear.
- Life of the display — R6: Activity is still shown while the owner has an agent question open or a selection in progress, without dismissing the question or the selection, and the question's own interaction keeps priority until the owner answers it.
- Life of the display — A4: The display keeps running across stage boundaries and after the answer to the originating request is shown, and it continues while the owner is idle at the prompt without any keypress, including while an agent question is open.
- Coexisting with terminal use — A5: Typed text is preserved and not submitted when activity arrives, and cursor movement, editing and Enter behave as before while entries are being displayed.

### 3. Coexist with terminal use and stay truthful
- Coexisting with terminal use — R7: Displaying activity does not interfere with typing: text typed while entries arrive is preserved, not cleared and not submitted, and cursor movement, editing and Enter keep their existing behaviour.
- Coexisting with terminal use — R8: The existing screen regions — project, work state, input box with its border, logo and versions with their colours — remain intact while activity is displayed, including across a window resize in the middle of the activity, with no stray frame fragments, duplicated borders or misplaced characters.
- Coexisting with terminal use — R9: The client displays only activity the engine actually reported for the running work: it invents no action, tool call, stage change or status, does not repeat the last entry on its own, and stays usable and responsive while the engine reports nothing new.
- Coexisting with terminal use — A6: Resizing the terminal while activity is being displayed leaves the screen clean — one correct input border, existing regions and colours intact, no stray frame characters — and the activity continues at the new size.
- Coexisting with terminal use — A7: With the engine reporting nothing new the screen stays stable: no invented or repeated entries, no freeze of the input area, and the session remains usable.

## End-to-end Scope

—

## Scope Boundaries

- Displaying in the client, as they occur, the live activity the engine reports: the actions of the runtime and the models at each stage, tool activity, task status changes and release stage transitions.
- Keeping that display running continuously from the moment the owner submits a request until the release completes, with no further request, keypress or refresh from the owner.
- Ensuring the live display coexists with the owner's typing, the existing screen regions, scrolling and window resizing.
- Showing only what the engine reports, without the client inventing actions, stages or statuses.
- Producing the activity stream inside the engine; that is the engine's own side of the contract and a separate task.
- Redesigning the agent question mechanism, the two project modes, slash-command entry or paste behaviour delivered earlier.
- Changing the task-list view, the in-flight action indicator, the startup history limit or the resize redraw work; these are separate tasks of the same release.
- Changing the release policy, publication flow or roadmap mechanics.
- Adding search, filtering, export or pagination over the activity display.

## Risks

- The engine may not yet report every step of model and runtime work, in which case the client cannot display what is never reported; the release-level visibility goal depends on the engine-side task landing as well.
- Frequent screen updates caused by arriving activity could reintroduce defects the owner already reported: status reprinted on scrolling or selection, selection being lost so text cannot be copied, and input lag (D-018); this must not regress.
- Showing entries during a window resize can reintroduce the stray frame fragments and duplicated input borders of D-042 and D-067.
- Unbounded growth of displayed activity could conflict with the bounded startup history requirement if applied to the current session incorrectly.
- Overlap with the separate in-flight indicator requirement (D-070): both describe what is happening while work runs, and the division must stay clear — the indicator names the current action while a request is processed, this task shows the stream of reported steps.
- Demonstrating live progress in a real terminal session depends on the engine reporting the steps, so the behaviour can remain unproven until the engine side exists.

## Open Questions

- None.

## Assumptions

- The engine delivers the activity incrementally while work proceeds; this task only shows what it receives and does not create the activity itself.
- Some kinds of activity may not yet be reported by the engine when this task is delivered; the client shows the kinds it receives, and the remaining engine reporting is the engine-side task of the same release.
- All reported activity appears in the dialog area of the session as entries arriving in time order; the exact visual form of each entry is left open as long as the kinds are distinguishable to the reader.
- The bounded startup history (D-068) stays in force on start; activity of the current session is current work and stays available for scrolling back, not subject to that startup limit.
- Activity is shown in the same terminal surface in which the owner already talks to the engine, so one real interactive session exercises it.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-contract.md
- FORGEL.md

## Revision History

- 1.0.0 — 2026-12-14 — Initial specification for rendering the engine's live activity stream continuously in the client.
- 1.0.1 — 2026-12-14 — Split requirements and acceptance criteria into cohesive work packages; removed implementation and verification-process detail from functional sections.
- 1.0.2 — 2026-12-14 — Titled every work package and removed the remaining verification command from the specification.
