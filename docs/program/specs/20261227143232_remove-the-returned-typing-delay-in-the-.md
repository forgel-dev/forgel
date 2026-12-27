# Task Spec: Remove the returned typing delay in the Forgel Code input window

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the returned typing delay in the Forgel Code input window |
| Project | — |
| Task | `20261227143232_remove-the-returned-typing-delay-in-the-` |
| Plan | `20261227142142_typing-letters-in-the-forgel-code-input-` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T14:32:32+00:00 |
| Source | Plan `20261227142142_typing-letters-in-the-forgel-code-input-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Typing letters in the Forgel Code input window is laggy again: a typed character can take roughly half a second to appear instead of appearing at the keystroke. The delay had been removed before and has returned. It shows in the ordinary session, while the client also does its own background work: following the task and release state from the engine while the owner waits, applying live work events, redrawing the working-state section, the in-flight indicator and the conversation journal, and laying out a long transcript on a full screen. Previously delivered real-terminal behaviour (clean redraw, preserved scrollback and selection, resize without artefacts, bounded opening history, Enter to send, command suggestions, the question surface) must stay intact while the input path becomes immediate again.

**Outcome:** A character typed at the Forgel Code prompt is displayed in the input window no later than 100 ms after the keystroke, in every session state — idle, while a reply is streaming, while live work events arrive, while the client's own background state reads are in flight against a slowly answering engine, and with a long transcript on a full screen. The echo never waits for background reads, background repaints or rendering whose cost grows with the text already on the screen, and the bound is reached by removing the wait, not by suppressing background work. The client's own tests measure the keystroke-to-display time as real elapsed time and fail if a keystroke ever waits on background work again, and the declared real-terminal client gate scenario that exercises typing keeps passing against this behaviour. Every previously delivered terminal behaviour is unchanged.

## Product Intent

Forgel Code is the real interactive terminal client of Forgel. Typing at its prompt must feel immediate in every state the session can be in, and a regression of that experience must be caught by the client's own tests and by the declared real-terminal client gate before a release rather than by the owner after it.

## User Experience

The owner runs Forgel Code in a real terminal and types. Each letter, punctuation mark and space appears in the framed input window at the keystroke, whether the session is idle, an answer is streaming, the working-state section and the live progress are updating, the client is following the engine's state in the background, or a long conversation fills the screen. A sentence typed during any of that is echoed whole and in order, with nothing dropped or reordered, and deletion, cursor movement, history recall and pasting take effect at the keystroke. The screen stays coherent while typing and background updates interleave: the typed text appears once, no row is duplicated, no status is repeated and no artefact is left. Scrolling, selecting and copying finished rows, a clean redraw on resize, a bounded opening history, Enter to send, a multi-line paste that sends nothing, command suggestions after a slash, agent questions and the live progress all keep behaving exactly as delivered.

## Roadmap

—

## Goals

- A typed character appears in the Forgel Code input window within 100 ms in every session state, including while background state reads, live work events, background repaints and a long transcript are in play.
- The root cause of the returned delay is found and removed rather than worked around, and background work keeps delivering the same screen results as before.
- The client's own checks measure the keystroke-to-display time and fail when a keystroke waits on background work, so the regression cannot return silently.
- Every previously delivered terminal behaviour — clean redraw, preserved scrollback and selection, resize without artefacts, bounded opening history, Enter to send, multi-line paste, command suggestions, agent questions, live progress, working-state section — stays intact, including the declared real-terminal typing scenario that exercises it.

## Non-Goals

- Raising or otherwise changing the real-terminal typing bound measured end to end; the tightening of that bound is delivered by its own separate piece of work, and this task only delivers the behaviour the scenario exercises.
- Changing the engine, its published contract or the client's use of it.
- Redesigning the screen, its regions, its colours or the appearance of the input window.
- Removing, throttling, shortening or deferring the client's background state reads or live work events in order to gain responsiveness.
- Any change outside the Forgel Code client.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-018: the reported terminal defects — the status message reprinted on scrolling or selection, a selection that disappears, and an input lag of roughly half a second — must be fixed rather than worked around. | User decision log, owner message 2026-12-02 |
| — | D-019 and D-020: verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stubs or simulated input does not count. | User decision log, owner message 2026-12-02 |
| — | D-051 and D-071: real-terminal end-to-end verification remains mandatory and must fail on a regression; stub or simulated input is never acceptance evidence. | User decision log |
| — | D-008 and D-009: Forgel Code is a full interactive agent environment, and the delivered slice of that functionality must be a real one, not a console utility with a single input-output stream. | User decision log, client rework decisions |
| — | D-010 and D-011: non-linear I/O, genuine keyboard handling such as arrows, unlimited input length, Markdown highlighting, visible tool calls and actions, diffs, history, and never a single-threaded I/O dialog. | User decision log, owner messages on the Forgel Code rework |
| — | D-041: previously delivered screen, colour and real-terminal requirements stay in force. | User decision log, remarks on Forgel Code |
| — | D-067 and D-068: window resize must leave no frame artefacts and the input border must redraw cleanly; the opening history must be limited and must not fill the terminal. | User decision log, remarks on live progress and the client screen |
| — | D-073 and D-083: pressing Enter in the input window must send the typed message, including after the task list command, whose empty output previously stayed on the screen and intercepted the input. | User decision log |
| — | D-043, D-044, D-045, D-046 and D-049: a pasted text with a line break sends nothing; the agent question surface offers options, a typed answer and a separate checkbox multi-select, several questions as a list; commands are entered through a slash with a suggestion list navigated by arrows and accepted with Enter, and hand-typing keeps working. | User decision log, remarks on the client screen |
| — | D-122: every end-to-end scenario has a deterministic, reliably verifiable outcome and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | User decision log, binding end-to-end rules |
| — | The only recorded owner answer of this planning session, on the signals the next-release selection agent uses, is recorded and does not bear on this release; the request itself states the 100 ms bound and the verification requirement, so no owner question is needed. | Plan notes of this planning session, recorded answer to question q-f651bc460810 |

## Functional Requirements

- **FR-1**: A character typed at the input window is displayed in that window no later than 100 ms after the keystroke reaches the client, in every state the session can be in: idle, while a reply is streaming, while live work events are being delivered, while the client's own background state reads are in flight against a slowly answering engine, and with a long transcript on a full screen.
- **FR-2**: The display of a keystroke never waits for background work: a background state read that has not returned, a background repaint or state update of the working-state section, in-flight indicator, pending question, suggestion list or conversation journal, and rendering whose cost grows with the number of rows already displayed or the length of the transcript must not delay the displayed character.
- **FR-3**: A run of characters typed while background work is in flight is displayed at keystroke time, in order, with no character dropped, duplicated or reordered, and editing keys — deletion, cursor movement, history recall and pasting — take effect at the keystroke.
- **FR-4**: The bound is reached by removing the wait and not by suppressing background work: once a slow background read, a live work delivery or a background repaint finishes, the work state, questions, engine messages, live progress, task view and in-flight indicator still reach the screen as before, and while typing and background updates interleave the screen stays coherent — the typed text appears once, no row is duplicated and no artefact is left.
- **FR-5**: The client's own automated tests assert the keystroke-to-display time as real elapsed time under 100 ms in every session state of the first package, so a client that shows the character only after background work finishes fails them.
- **FR-6**: Those tests deliberately hold background work open — a state read the engine answers only after a delay, a background repaint or state update, live work events — while typing, and fail if the character is displayed only after that held work completes.
- **FR-7**: Those tests cover the bound with a long transcript on a full screen and while a reply is streaming, as well as the idle session.
- **FR-8**: No existing test is deleted, skipped or weakened; the client's test suite passes in full and fails again if the input path ever makes a keystroke wait on background work.
- **FR-9**: A streamed reply still appears as it arrives; finished rows above the input are written once and never rewritten; the terminal's own scrollback and a selection made on finished rows survive typing, waiting and background updates; an idle session writes nothing.
- **FR-10**: A window resize during typing and live work redraws the live region cleanly with no leftover or duplicated frame rows and no repeated status; the opening screen shows a bounded recent part of the restored history; the framed input window, the distinct region colours, the working-state section, the task view, the question surface and the in-flight indicator keep their delivered appearance and behaviour.
- **FR-11**: Enter sends the typed message; a multi-line paste fills the input and sends nothing; a slash opens the command suggestion list, further characters narrow it, the arrows move the highlight, Enter accepts it, Escape closes it, a hand-typed command behaves the same, and arrows and Enter behave normally wherever no list is open; after the task list is opened and closed, empty or not, the input keeps focus and the first Enter sends the typed text.
- **FR-12**: Agent questions still render and are answerable — single choice, typed answer, multi-select with checkboxes, several questions at once — and the working-state section, live progress, task view and detail remain correct while typing, streaming, live events and background reads are all in play.

## User Stories

- As the owner composing a message in Forgel Code, I want each character I type to appear in the input window at the keystroke — even while an answer is streaming, the work state is updating and the client is following the work in the background — so that typing never feels laggy.
- As the owner, I want the client's own checks and the declared real-terminal typing scenario to fail if a keystroke ever waits on background work again, so that this regression is caught before a release instead of after it.
- As the owner, I want everything that already works in the real terminal — scrollback, selection and copy, clean redraw on resize, bounded opening history, Enter to send, command suggestions, agent questions and live progress — to keep working exactly as before while the input becomes immediate.

## Acceptance Criteria

- **AC-1**: A keystroke typed into an idle session is visible in the input window in under 100 ms of measured elapsed time from the keystroke to the display.
- **AC-2**: With a reply streaming and with live work events being delivered, a keystroke is visible in the input window in under 100 ms.
- **AC-3**: With the client's own background state read held open by an engine that answers only after a deliberate delay, a keystroke is visible in the input window in under 100 ms, and a sentence typed during that read is echoed whole and in order.
- **AC-4**: With a long transcript on a full screen, a keystroke is visible in the input window in under 100 ms, and the measured echo time does not grow with the number of rows already displayed.
- **AC-5**: The client's test suite carries an elapsed-time assertion from keystroke to display while a deliberately slow background state read is in flight, and review confirms that assertion would fail if the character were displayed only after that read returned; the character merely being present somewhere on the screen does not satisfy this.
- **AC-6**: The suite carries the equivalent failing-on-wait check for a background repaint or state update — work state, in-flight indicator, live event application — running concurrently with the keystroke.
- **AC-7**: The suite asserts the same bound for a long transcript on a full screen and for a streaming reply.
- **AC-8**: No existing test is deleted, skipped or weakened, and the client's full test suite passes.
- **AC-9**: A reply still arriving appears as it streams, finished rows above the input are not rewritten, an idle session writes nothing, and a selection over finished rows survives typing and background updates.
- **AC-10**: A resize during typing and live work leaves one clean frame with no leftover or duplicated border rows, and the opening screen shows a bounded recent history rather than the whole transcript.
- **AC-11**: Enter sends the typed text; a multi-line paste sends nothing; the suggestion list narrows with further characters, navigates with the arrows, accepts with Enter and closes with Escape while hand-typed commands still work; after an empty task list the first Enter sends the typed text.
- **AC-12**: Pending questions — single pick, typed answer, multi-select with checkboxes, several at once — render and are answered exactly as delivered, and the working-state section, live progress, task view and detail still show the engine's current state.

## Work Packages

### 1. Bounded input echo in every session state
- A character typed at the input window is displayed in that window no later than 100 ms after the keystroke reaches the client, in every state the session can be in: idle, while a reply is streaming, while live work events are being delivered, while the client's own background state reads are in flight against a slowly answering engine, and with a long transcript on a full screen.
- The display of a keystroke never waits for background work: a background state read that has not returned, a background repaint or state update of the working-state section, in-flight indicator, pending question, suggestion list or conversation journal, and rendering whose cost grows with the number of rows already displayed or the length of the transcript must not delay the displayed character.
- A run of characters typed while background work is in flight is displayed at keystroke time, in order, with no character dropped, duplicated or reordered, and editing keys — deletion, cursor movement, history recall and pasting — take effect at the keystroke.
- The bound is reached by removing the wait and not by suppressing background work: once a slow background read, a live work delivery or a background repaint finishes, the work state, questions, engine messages, live progress, task view and in-flight indicator still reach the screen as before, and while typing and background updates interleave the screen stays coherent — the typed text appears once, no row is duplicated and no artefact is left.
- A keystroke typed into an idle session is visible in the input window in under 100 ms of measured elapsed time from the keystroke to the display.
- With a reply streaming and with live work events being delivered, a keystroke is visible in the input window in under 100 ms.
- With the client's own background state read held open by an engine that answers only after a deliberate delay, a keystroke is visible in the input window in under 100 ms, and a sentence typed during that read is echoed whole and in order.
- With a long transcript on a full screen, a keystroke is visible in the input window in under 100 ms, and the measured echo time does not grow with the number of rows already displayed.

### 2. Checks that fail when a keystroke waits on background work
- The client's own automated tests assert the keystroke-to-display time as real elapsed time under 100 ms in every session state of the first package, so a client that shows the character only after background work finishes fails them.
- Those tests deliberately hold background work open — a state read the engine answers only after a delay, a background repaint or state update, live work events — while typing, and fail if the character is displayed only after that held work completes.
- Those tests cover the bound with a long transcript on a full screen and while a reply is streaming, as well as the idle session.
- No existing test is deleted, skipped or weakened; the client's test suite passes in full and fails again if the input path ever makes a keystroke wait on background work.
- The client's test suite carries an elapsed-time assertion from keystroke to display while a deliberately slow background state read is in flight, and review confirms that assertion would fail if the character were displayed only after that read returned; the character merely being present somewhere on the screen does not satisfy this.
- The suite carries the equivalent failing-on-wait check for a background repaint or state update — work state, in-flight indicator, live event application — running concurrently with the keystroke.
- The suite asserts the same bound for a long transcript on a full screen and for a streaming reply.
- No existing test is deleted, skipped or weakened, and the client's full test suite passes.

### 3. Previously delivered terminal behaviour preserved
- A streamed reply still appears as it arrives; finished rows above the input are written once and never rewritten; the terminal's own scrollback and a selection made on finished rows survive typing, waiting and background updates; an idle session writes nothing.
- A window resize during typing and live work redraws the live region cleanly with no leftover or duplicated frame rows and no repeated status; the opening screen shows a bounded recent part of the restored history; the framed input window, the distinct region colours, the working-state section, the task view, the question surface and the in-flight indicator keep their delivered appearance and behaviour.
- Enter sends the typed message; a multi-line paste fills the input and sends nothing; a slash opens the command suggestion list, further characters narrow it, the arrows move the highlight, Enter accepts it, Escape closes it, a hand-typed command behaves the same, and arrows and Enter behave normally wherever no list is open; after the task list is opened and closed, empty or not, the input keeps focus and the first Enter sends the typed text.
- Agent questions still render and are answerable — single choice, typed answer, multi-select with checkboxes, several questions at once — and the working-state section, live progress, task view and detail remain correct while typing, streaming, live events and background reads are all in play.
- A reply still arriving appears as it streams, finished rows above the input are not rewritten, an idle session writes nothing, and a selection over finished rows survives typing and background updates.
- A resize during typing and live work leaves one clean frame with no leftover or duplicated border rows, and the opening screen shows a bounded recent history rather than the whole transcript.
- Enter sends the typed text; a multi-line paste sends nothing; the suggestion list narrows with further characters, navigates with the arrows, accepts with Enter and closes with Escape while hand-typed commands still work; after an empty task list the first Enter sends the typed text.
- Pending questions — single pick, typed answer, multi-select with checkboxes, several at once — render and are answered exactly as delivered, and the working-state section, live progress, task view and detail still show the engine's current state.

## End-to-end Scope

—

## Scope Boundaries

- The client's input path in a real terminal: a character typed at the prompt is echoed in the input window within 100 ms when the session is idle, when an answer is streaming, when live work events arrive, when the client's own background state reads are in flight against a slowly answering engine, and when a long transcript fills the screen.
- Removing the root cause of the returned delay, including any dependence of the echo on background state reads, background repaints of the work state, indicator, question, suggestions and journal, and rendering whose cost grows with the number of rows already displayed.
- Keeping background work effective: state reads, live work events, work-state updates, questions, engine messages, task view and the in-flight indicator still reach the screen as before once slow background work completes.
- Client-side automated tests that measure keystroke-to-display time as real elapsed time and fail when a keystroke waits on background work, across the states above.
- Preserving every previously delivered terminal behaviour and its tests, including the declared real-terminal typing scenario of the client terminal gate, whose behaviour this change directly affects.
- Raising or otherwise changing the real-terminal typing bound measured end to end; the tightening of that bound is delivered by its own separate piece of work, and this task only delivers the behaviour the scenario exercises.
- Changing the engine, its published contract or the client's use of it.
- Redesigning the screen, its regions, its colours or the appearance of the input window.
- Removing, throttling, shortening or deferring the client's background state reads or live work events in order to gain responsiveness.
- Any change outside the Forgel Code client.

## Risks

- If only the idle wait is removed while a background repaint still holds the drawing path during the layout of a long transcript, the echo will still exceed the bound under load; all three named sources of waiting — background state reads, background repaints and transcript-size-dependent rendering — must be covered.
- The delay is a timing property, so the proof must measure real elapsed time with background work deliberately held open; a check that only confirms the character is somewhere on the screen would pass on a slow client and let the regression return.
- Timing assertions can be flaky on a loaded machine; the proof should hold background work open until it is released, so that the non-blocking relationship is what is demonstrated rather than the bound being soaked to hide a real wait.
- Removing the wait must not drop or delay the result of background work: a careless change could leave the work state, questions or engine messages stale or lost.
- Making the echo immediate while another writer updates the screen can interleave output; the screen must stay coherent without making the echo wait for a long write.
- The tempting ways to gain responsiveness — redrawing the screen whole or clearing it — would break previously delivered behaviour and its tests.
- Existing tests around the idle state refresh and the live work feed may encode the current waiting behaviour; they must be rewritten to the new behaviour rather than weakened or removed.
- The declared real-terminal typing scenario still enforces its current, looser bound; raising that bound to 100 ms is delivered by the separate later piece of work, and if the real stack still lags after this change that tightened gate will fail at the release audit.

## Open Questions

- None.

## Assumptions

- The bound is measured from the moment the keystroke reaches the client to the moment the character is written into the client's terminal output.
- The declared real-terminal client gate scenario that exercises typing measures the same keystroke-to-display behaviour against the real client in a real terminal, so this task declares that scenario as affected: the behaviour it measures is the behaviour this task changes. Tightening the bound that scenario enforces to 100 ms belongs to the later separate piece of work and is not part of this change.
- The session states the bound must hold in are: idle; a reply streaming; live work events arriving and being applied; the client's own background state reads in flight against a slowly answering engine; and a long transcript on a full screen.
- The client's background work — state reads, live work events, work-state updates, indicator updates, engine messages — keeps its current behaviour and cadence; only the input path's dependence on it is removed.
- The root cause lies in the client's own input path, where background state reads and live work began sharing the input path's waiting and drawing, and no engine change is needed to meet the bound.
- The only recorded owner answer from this planning session, on the signals the next-release selection agent uses, does not bear on this release and is not used here; the owner's request itself states the 100 ms bound and the verification requirement, so no owner question is needed.
- The previously delivered real-terminal behaviour — clean redraw, preserved scrollback and selection, resize without artefacts, bounded opening history, Enter to send, multi-line paste, command suggestions, the question surface, live progress — stays binding on this task.

## Related Documents

- CHANGELOG.md
- README.md

## Revision History

- 1.0.0 — initial specification for the client repository.
- 1.1.0 — removed implementation-level wording from requirements, acceptance, constraints, goals, risks and assumptions.
- 1.2.0 — gave every work package its title.
- 1.3.0 — grouped the requirements and acceptance criteria into three cohesive work packages of at most four acceptance criteria each.
- 1.4.0 — removed the remaining repository references from non-goals, constraints and assumptions.
- 1.5.0 — declared the affected real-terminal client gate scenario 'typing' as end-to-end verification of this change, and dropped the assumption that the client-side change is proven by unit tests alone; the tightening of the measured bound itself stays with the later piece of work.
- 1.6.0 — restored the named work packages so every requirement and acceptance index sits in exactly one package of at most four acceptance criteria, and removed the remaining implementation-level wording from requirements, acceptance, constraints, goals, user stories, risks, assumptions and user decisions.
