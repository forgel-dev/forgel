# Task Spec: Keep Forgel Code typing responsive in every session condition

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep Forgel Code typing responsive in every session condition |
| Project | — |
| Task | `20270101171659_keep-forgel-code-typing-responsive-in-ev` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T17:17:01+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the Forgel Code terminal client a typed character is not always shown at the keystroke: beside a long, fast stream of an arriving answer the owner's responsiveness bound is missed today, and the bound must hold in every condition the session can be in — on a full screen, beside a long live answer, while the engine is asked for state, and while a screen or state update is already under way. Typing must never wait on arriving work, and the responsiveness must be proven both by the client's own checks and in a real terminal with the bound unchanged.

**Outcome:** In every session condition — idle, with a state request to the engine still open, beside a long and fast stream of arriving answer pieces, beside a long live answer, on a screen filled with a long transcript above the input window, and while a screen or state update is already under way — each character the owner types is shown in the input window within the owner's stated latency bound, text typed in a burst is shown whole and in order, and arriving answer content, live work events, the current work state and the indicator of the action in progress still reach the screen as they arrive, in order and exactly once. The client's unit suite and the declared real-terminal typing check pass with the bound at its current value and with no check removed, skipped or loosened.

## Product Intent

Forgel Code is the owner's interactive terminal client for the Forgel engine, built as a Claude Code-like environment. The owner has stated that typed letters must appear with a delay of no more than 100 milliseconds and that this must be covered end to end, because typing lag has returned before and made the client unusable. Input responsiveness is therefore a permanent product property of the client and must hold in all session conditions, not only in a quiet session.

## User Experience

The owner opens Forgel Code in a terminal and types. Whether the screen is nearly empty or filled with a long conversation, and whether the engine is quietly waiting or an answer is streaming in piece after piece, each character appears in the input window at the keystroke. A sentence typed in a burst appears complete and in the right order. Meanwhile the arriving answer keeps arriving, the live work state and the indicator of what the agent is doing keep updating, nothing already shown above the input window is repeated or rewritten, and the text in the input window is never lost, altered or sent while the owner is still typing. Nothing in the session ever feels frozen.

## Roadmap

—

## Goals

- A typed character is shown in the input window within the owner's latency bound in every session condition, including beside a long, fast stream of an arriving answer and on a full screen.
- Typing latency no longer grows with the amount of content displayed or with answer traffic arriving.
- Text typed in a burst is echoed whole and in order and is never sent while the owner types.
- Arriving answer content, live work events, the current work state and the action indicator keep reaching the screen as they arrive, in order and exactly once, while the owner types.
- The client's unit suite and the declared real-terminal typing check pass with the bound at its current value and with no check weakened.

## Non-Goals

- No change to the engine, the daemon interface or the client library: the work is confined to the Forgel Code client.
- No change to the declared real-terminal typing scenario, its conditions, its bound or its assertions: it is the proof, not the target of the change.
- No new user-visible feature and no change to anything other than typing responsiveness and the delivery of arriving work beside it: screens, colours, commands, configuration, questions and session behaviour stay as they are.
- No relaxation, skipping, deletion or replacement of existing checks, and no raising of the latency bound.
- No new end-to-end scenario is added by this task.
- No duration or time budget or limit is introduced anywhere for the end-to-end run or for state reset; the owner's typing-latency bound is an owner-stated responsiveness requirement and is not a duration budget.
- No hard limit or retry counter that interrupts the development loop is introduced.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Typing lag in the real terminal is a defect to be fixed, not worked around: the client must not be slow to echo input. | D-018 (owner message, 2026-12-02) |
| — | End-to-end verification must be the real client in a real terminal, and verification on stubs or simulated input never counts as evidence. | D-019, D-020, D-051, D-071 |
| — | The owner stated the typing responsiveness requirement explicitly: typed letters must appear with a delay of no more than 100 milliseconds, and this must be covered end to end so the regression does not return. | Owner message adding the roadmap release 'Fix Forgel Code typing performance' (recorded in the conversation and on the roadmap) |
| — | Changes in this line of work concern Forgel Code mainly, with engine changes permitted where they are needed; this task itself is confined to the client. | D-162, D-026, D-121 |
| — | Every end-to-end scenario has a deterministic, reliably verifiable outcome and state is fully reset between scenarios or scenario groups with a proportionate cost. | D-122 (also D-142) |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085, D-087, D-094 |
| — | No duration or time budget or limit may ever be introduced anywhere — requirements, acceptance criteria, specifications, checks, gates or code — while the owner's own typing-latency bound is kept, being a responsiveness requirement and not a duration budget protecting the development loop. | Owner's replan request item 3 (stated in this replan request; its recording as a numbered decision is a separate task and is not claimed as done here), with the plan note that the typing-latency bound stays |

## Functional Requirements

- **FR-1**: R1: A character the owner types is shown in the input window no later than the owner's stated bound after the keystroke reaches the client: no more than 100 milliseconds, in every session condition — an idle session, a session with a state request to the engine still open, a session with an answer arriving and live work events arriving, a session showing a long live answer, and a session whose screen is filled with a long transcript above the input window.
- **FR-2**: R2: The bound holds beside a long, fast stream of arriving answer content: continuous arrival of answer pieces at the fastest rate the engine delivers them never delays a typed character past the bound, and a character appears without waiting for the arriving answer to finish and without waiting for content above the input window to be rendered.
- **FR-3**: R3: The time to show a typed character does not grow with the amount of content already displayed: it stays within the bound on a screen filled with a long transcript above the input window and beside a live answer thousands of rows long, and it does not grow as the number of displayed rows or the length of the live answer grows.
- **FR-4**: R4: A sentence typed in one fast burst is shown whole and in order: no character is lost, duplicated, reordered or delayed past the bound, the input window holds exactly the text the owner typed, and the typed text is not sent to the engine while the owner is still typing.
- **FR-5**: R5: While the owner types, answer content arriving from the engine, live work events, the current work state and the indicator of the action in progress still reach the screen as they arrive, in the order they arrived, each exactly once, without rewriting content already shown above the input window and without altering the text in the input window.
- **FR-6**: R6: When a screen update or a state update is already under way, a typed character still appears within the bound, and the update under way then completes, shows its content on the screen exactly once and leaves the text in the input window unchanged.
- **FR-7**: R7: The owner's responsiveness bound stays at its current value and every existing check of typing responsiveness keeps its bound and its conditions; no check of typing responsiveness is removed, skipped or loosened, and no other check is removed or weakened to make the result pass.
- **FR-8**: R8: Typing responsiveness is proven both by the client's unit suite and by the declared real-terminal typing check, which runs the real client in a real terminal and measures keystrokes in the conditions it declares, failing if any keystroke exceeds the bound.

## User Stories

- As the owner typing in Forgel Code, I want every character I type to appear in the input window at once even while a long answer is streaming in, so that the client never feels frozen.
- As the owner, I want typing to be as fast on a full screen with a long history as in an empty session, so that long sessions stay usable.
- As the owner, I want a sentence I type quickly or paste to appear whole and in order and not be sent while I am still typing.
- As the owner, I want the arriving answer, the live work state and the indicator of what the agent is doing to keep updating while I type, so that responsiveness is never bought by losing information.
- As a maintainer, I want the responsiveness checks to keep their bound and to cover the streaming and full-screen conditions, so that the regression cannot come back unnoticed.

## Acceptance Criteria

- **AC-1**: A1: In a real terminal, every character typed while an answer arrives progressively and while live work events arrive appears on screen within the owner's bound; the run reports the slowest measured keystroke within the bound and fails if any keystroke exceeds it — judged by the repository's declared real-terminal gate.
- **AC-2**: A2: Beside a long live answer and beside a long, fast stream of arriving answer pieces a typed character is shown within the bound, and the bound used by those checks is the same value as before the change — judged by the repository test gate.
- **AC-3**: A3: On a screen filled with a long transcript above the input window the time to show a typed character stays within the bound and does not grow with the number of rows already displayed — judged by the repository test gate.
- **AC-4**: A4: A sentence typed in one fast burst beside arriving content is shown whole and in order, the input window holds exactly that text, and nothing is sent while the owner types — judged by the repository test gate.
- **AC-5**: A5: While the owner types, arriving answer pieces, live work events, the current work state and the indicator of the action in progress appear on the screen as they arrive, in order and exactly once, with the typed text intact — judged by the repository test gate.
- **AC-6**: A6: A screen or state update held under way does not delay a typed character past the bound, and once it completes its content appears exactly once without altering the typed text — judged by the repository test gate.
- **AC-7**: A7: No typing-responsiveness check was removed, skipped or loosened, and the bound in the unit checks and in the real-terminal check is unchanged — judged by review.
- **AC-8**: A8: The client's full unit suite and the declared real-terminal typing check pass, and no other test was removed, skipped or weakened — judged by the repository test gate and by review.

## Work Packages

### 1. Typing stays responsive under arriving work
- R1: A character the owner types is shown in the input window no later than the owner's stated bound after the keystroke reaches the client: no more than 100 milliseconds, in every session condition — an idle session, a session with a state request to the engine still open, a session with an answer arriving and live work events arriving, a session showing a long live answer, and a session whose screen is filled with a long transcript above the input window.
- R2: The bound holds beside a long, fast stream of arriving answer content: continuous arrival of answer pieces at the fastest rate the engine delivers them never delays a typed character past the bound, and a character appears without waiting for the arriving answer to finish and without waiting for content above the input window to be rendered.
- R4: A sentence typed in one fast burst is shown whole and in order: no character is lost, duplicated, reordered or delayed past the bound, the input window holds exactly the text the owner typed, and the typed text is not sent to the engine while the owner is still typing.
- A1: In a real terminal, every character typed while an answer arrives progressively and while live work events arrive appears on screen within the owner's bound; the run reports the slowest measured keystroke within the bound and fails if any keystroke exceeds it — judged by the repository's declared real-terminal gate.
- A2: Beside a long live answer and beside a long, fast stream of arriving answer pieces a typed character is shown within the bound, and the bound used by those checks is the same value as before the change — judged by the repository test gate.
- A4: A sentence typed in one fast burst beside arriving content is shown whole and in order, the input window holds exactly that text, and nothing is sent while the owner types — judged by the repository test gate.

### 2. Responsiveness does not depend on how much is displayed or on an update under way
- R3: The time to show a typed character does not grow with the amount of content already displayed: it stays within the bound on a screen filled with a long transcript above the input window and beside a live answer thousands of rows long, and it does not grow as the number of displayed rows or the length of the live answer grows.
- R6: When a screen update or a state update is already under way, a typed character still appears within the bound, and the update under way then completes, shows its content on the screen exactly once and leaves the text in the input window unchanged.
- A3: On a screen filled with a long transcript above the input window the time to show a typed character stays within the bound and does not grow with the number of rows already displayed — judged by the repository test gate.
- A6: A screen or state update held under way does not delay a typed character past the bound, and once it completes its content appears exactly once without altering the typed text — judged by the repository test gate.

### 3. Arriving work still lands beside typing and the proof stays honest
- R5: While the owner types, answer content arriving from the engine, live work events, the current work state and the indicator of the action in progress still reach the screen as they arrive, in the order they arrived, each exactly once, without rewriting content already shown above the input window and without altering the text in the input window.
- R7: The owner's responsiveness bound stays at its current value and every existing check of typing responsiveness keeps its bound and its conditions; no check of typing responsiveness is removed, skipped or loosened, and no other check is removed or weakened to make the result pass.
- R8: Typing responsiveness is proven both by the client's unit suite and by the declared real-terminal typing check, which runs the real client in a real terminal and measures keystrokes in the conditions it declares, failing if any keystroke exceeds the bound.
- A5: While the owner types, arriving answer pieces, live work events, the current work state and the indicator of the action in progress appear on the screen as they arrive, in order and exactly once, with the typed text intact — judged by the repository test gate.
- A7: No typing-responsiveness check was removed, skipped or loosened, and the bound in the unit checks and in the real-terminal check is unchanged — judged by review.
- A8: The client's full unit suite and the declared real-terminal typing check pass, and no other test was removed, skipped or weakened — judged by the repository test gate and by review.

## End-to-end Scope

—

## Scope Boundaries

- Responsiveness of typing in the input window in every session condition: an idle session, a session with a state request to the engine held open, a session beside a long and fast stream of arriving answer pieces, a session beside a long live answer, a screen filled with a long transcript above the input window, and a session with a screen or state update already under way.
- Keeping the arriving side alive while the owner types: answer pieces, live work events, the current work state and the indicator of the action in progress continue to reach the screen as they arrive, in order and exactly once.
- Whole and in-order echo of text typed or pasted in a burst, with the input window holding exactly the typed text and nothing being sent while the owner types.
- Keeping the existing typing-responsiveness checks and the declared real-terminal typing check at their current bound and passing, extending them only where the conditions above need covering, and never loosening them.
- No change to the engine, the daemon interface or the client library: the work is confined to the Forgel Code client.
- No change to the declared real-terminal typing scenario, its conditions, its bound or its assertions: it is the proof, not the target of the change.
- No new user-visible feature and no change to anything other than typing responsiveness and the delivery of arriving work beside it: screens, colours, commands, configuration, questions and session behaviour stay as they are.
- No relaxation, skipping, deletion or replacement of existing checks, and no raising of the latency bound.
- No new end-to-end scenario is added by this task.
- No duration or time budget or limit is introduced anywhere for the end-to-end run or for state reset; the owner's typing-latency bound is an owner-stated responsiveness requirement and is not a duration budget.
- No hard limit or retry counter that interrupts the development loop is introduced.

## Risks

- Responsiveness could be bought by suppressing or deferring screen updates, which would drop or delay the arriving answer, live work events, the current work state or the action indicator; the requirements on the arriving side forbid that trade.
- A tight 100-millisecond bound measured against real timing can become flaky on a loaded machine if the echo path still depends on how much work is being rendered; the fix must remove that dependency rather than tune the bound, and the checks must stay deterministic by holding the competing work open rather than by racing it.
- The prohibition on duration and time budgets could be misread as requiring the owner's typing-latency bound to be deleted; the bound is an owner-stated responsiveness requirement the owner kept, and removing or relaxing it would contradict the request.
- The defect may originate partly in how the engine delivers answer pieces; since this task is confined to the client, the client still has to keep the bound under that delivery pattern, and an engine-side cause must be reported as separate work rather than used as a reason to relax the bound.
- Many existing checks assert screen content while an answer arrives and are closely coupled to the echo path; the change risks breaking them, and the temptation to adjust or delete them instead of fixing the client must be resisted.
- The real-terminal typing scenario depends on the client's screen layout; this task changes only responsiveness, so the scenario must pass unchanged, and any screen-visible change to its conditions would need an explicit, non-weakening alignment.

## Open Questions

- None.

## Assumptions

- The owner's responsiveness bound is the value the client's existing checks and the declared real-terminal typing check already use: a typed character stands in the input window no later than 100 milliseconds after the keystroke reaches the client. The value stays unchanged.
- The conditions the bound must hold in are the ones the client's checks already construct: answer pieces delivered continuously while the owner types, a live answer thousands of rows long, a transcript of well over a thousand rows above the input window, a state request to the engine held open, and a screen or state update in progress.
- The root cause lies in the client's own echo path, so the bound is achievable without changing the engine; if a condition proves impossible without an engine change, that gap is reported to the planner instead of the bound being relaxed.
- The owner's prohibition on duration and time budgets was stated in the replan request item 3 and is being recorded by a separate task; this task neither records it nor claims it is recorded, and cites it only to make clear that the existing typing-latency bound is a responsiveness requirement the owner kept, not a duration budget protecting the development loop.
- The declared real-terminal typing scenario already measures keystrokes under its declared conditions and enforces the bound; it is the end-to-end proof for this task and is not edited here.
- Burst typing, editing and pasting into the input window share the same echo path, so the bound and the whole-and-in-order property are required for them as well.

## Related Documents

- `docs/program/decisions.md`

## Revision History

- 1.0.0 — initial specification of the task 'Keep Forgel Code typing responsive in every session condition'.
- 1.0.1 — grouped requirements and acceptance into cohesive work packages with integer indices; removed implementation detail and check commands from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.0.2 — gave every work package a title.
