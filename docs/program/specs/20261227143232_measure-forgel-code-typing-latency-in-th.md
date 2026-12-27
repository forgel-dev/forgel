# Task Spec: Measure Forgel Code typing latency in the real terminal and fail on regression

## Document Information

| Field | Value |
|-------|-------|
| Feature | Measure Forgel Code typing latency in the real terminal and fail on regression |
| Project | — |
| Task | `20261227143232_measure-forgel-code-typing-latency-in-th` |
| Plan | `20261227142142_typing-letters-in-the-forgel-code-input-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T14:32:32+00:00 |
| Source | Plan `20261227142142_typing-letters-in-the-forgel-code-input-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Typing latency in the Forgel Code input window regressed and came back, and the existing real-terminal gate cannot hold the required line: it times only a first and a last character against a loose bound, and it observes the terminal by reading the screen in a way whose own cost is comparable with the bound being judged. A character that takes far too long to appear can therefore still pass, and the same gate can also fail a healthy client because its own reading time lands in the measured value. Nothing turns 'a typed character appears within 100 milliseconds' into a measured, repeatable, failing check.

**Outcome:** The declared real-terminal client gate measures typing latency itself, per keystroke, on the full local stack: for every character it types into the client's input window it records the time from the key event reaching the terminal to that character being visible on the terminal's own screen, with the gate's own observation cost excluded from the value and the observation resolution finer than the bound. Typing is measured while the session is idle, while an answer arrives progressively, and while live work events arrive with a populated session on screen. Any measured keystroke beyond 100 milliseconds fails the run, the failing verdict states the measured delay, the condition and the keystroke, and the previous looser bound no longer exists as an accepted outcome. The measurement and bound logic are covered by the repository's unit suite without a display and without a client session, and the declared real-terminal typing scenario is the permanent regression gate.

## Product Intent

Forgel Code is the real interactive terminal client of the Forgel studio; typing into it must feel immediate. The studio's own rule is that real-terminal end-to-end verification exercises the real user experience on the full product stack and fails on any regression (D-019, D-020, D-051, D-071). A numeric responsiveness promise the product makes to its owner is only worth as much as the check that measures it honestly; this task makes the check honest, strict and permanent.

## User Experience

The owner runs the declared real-terminal run and sees, for each typing condition, the measured per-character delay and a green result only when every typed character appears on the terminal screen within 100 milliseconds. When typing slows down, the run turns red and the failing verdict names how slow the character was, in which condition it was typed and which keystroke it was, so the owner sees a real delay rather than an artefact of the check itself. When the check cannot resolve the bound, it says so and fails instead of quietly passing. The developer sees the same arithmetic covered by the repository's unit suite, which runs without a display and without a client session.

## Roadmap

—

## Goals

- Measure typing latency in the real terminal on the full local stack, per keystroke, from the key event to the character visible on the terminal's own screen.
- Make 100 milliseconds the only accepted bound and remove the previously declared looser bound as an accepted outcome.
- Guarantee that the measurement's own observation cost cannot inflate the reported value and that its resolution is fine enough to judge the bound, failing as unverifiable when it is not.
- Measure typing while the session is idle, while an answer arrives progressively and while live work events arrive with a populated session on screen.
- Keep the typing scenario deterministic, order-independent and within the gate's duration budget.
- Cover the measurement and bound logic with unit coverage and keep the declared real-terminal typing scenario as the permanent regression gate.

## Non-Goals

- Reducing the client's input latency itself: that remediation is delivered separately and is not part of this task.
- Changing the client's interface, commands, rendering, colours or any other client behaviour.
- Adding, removing, renaming or redefining declared real-terminal scenarios, or relaxing any other real-terminal check.
- Measuring latency for anything other than typing into the client's input window (scrolling, resizing, question layout, streaming render rate).
- Adding external dependencies, services, providers or credentials for the measurement.
- Automated checks that read documentation files; documentation is judged by review of its text.
- Changing the engine's runtime, work handling or scheduling to make rendering faster.
- Verification on stubs, fake screens, recorded transcripts or simulated input as measurement evidence.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-018: the client's input lag (about half a second when reported) is a defect to be fixed rather than worked around; selection and scrolling must not be disturbed. | User decisions log, D-018 (owner message, 2026-12-02) |
| — | D-019: verification must be a full end-to-end run in a real terminal covering the main usage scenarios, including typing text. | User decisions log, D-019 (owner message, 2026-12-02) |
| — | D-020: verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | User decisions log, D-020 (owner message, 2026-12-02) |
| — | D-051 / D-071: real-terminal end-to-end verification is mandatory and must fail on a regression, and never accepts stub or simulated input as evidence. | User decisions log, D-051 and D-071 |
| — | D-122 / D-142: e2e rules are binding on plans, specifications, acceptance, implementation, QA, review and release audit — every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | User decisions log, D-122 and D-142 |
| — | D-141 / D-121: the engine may be changed where that is required to reach the agreed experience. | User decisions log, D-141 (and D-121) |
| — | The owner's recorded request for the next work: typing letters in the Forgel Code input window are laggy again, the root cause must be found and fixed so a typed character appears within 100 milliseconds, and the fix must be covered by end-to-end verification in a real terminal that measures typing latency and fails on regression; previously delivered real-terminal requirements remain in force. | Owner message recorded in the roadmap as 'Fix Forgel Code typing performance' |

## Functional Requirements

- **FR-1**: R1 (Measuring typing latency in the real terminal): every keystroke the gate synthesizes while a message is typed into the client's input window is measured on its own — the elapsed time from the delivery of that key event to the terminal until the character it produces is visible on that terminal's own screen — attributed to that keystroke, and the slowest measured keystroke of the run is reported.
- **FR-2**: R2 (Measuring typing latency in the real terminal): the measurement runs on the full local stack, with the installed client driven in a real terminal on a real display, the installed engine and the running daemon, and with real key events delivered to the terminal window; no client, engine, daemon, terminal or screen behaviour is simulated or stubbed, and no character is written into the client's input stream in place of the terminal's key event. Only the external model service's answers are supplied from outside the local stack.
- **FR-3**: R3 (Measuring typing latency in the real terminal): the appearance of the character is judged on what the terminal itself shows — the character counted is the character visible on the terminal's own screen in the client's input window — and a keystroke whose character never appears on that screen is reported as a failed measurement rather than skipped or ignored.
- **FR-4**: R4 (Measuring typing latency in the real terminal): the reported latency excludes the gate's own observation cost: the value is the time until the character became visible on the screen, never the time at which an observation of the screen finished, so a slow screen reading never inflates the measured delay.
- **FR-5**: R5 (The 100 millisecond bound, its evidence and the regression gate): the bound is 100 milliseconds — any measured keystroke whose character appears on the terminal screen later than 100 milliseconds after its key event fails the gate — and the previously declared looser bound exists nowhere in the gate as an accepted outcome.
- **FR-6**: R6 (The 100 millisecond bound, its evidence and the regression gate): a failing verdict carries the evidence of how far beyond the bound typing was — the measured value in milliseconds together with the condition under which the keystroke was typed and the keystroke it belongs to — and the gate as a whole ends in failure whenever any measured keystroke is beyond the bound.
- **FR-7**: R7 (The 100 millisecond bound, its evidence and the regression gate): the real-terminal run stays the regression gate for typing latency — red by construction whenever typed characters take longer than the bound to appear — and no other check of the gate, no other check of the repository and no rule of the measurement may accept a delay beyond the bound or turn a red typing result into a pass.
- **FR-8**: R8 (Resolution, the measured conditions and determinism): the gate's observation of the terminal screen resolves the bound — a character appearing inside the bound is reported inside the bound and one appearing beyond it is reported beyond it; the gate records the cost of its own observation and, when that cost is not fine enough to resolve the bound, the affected keystroke fails as unverifiable instead of passing.
- **FR-9**: R9 (Resolution, the measured conditions and determinism): latency is measured under three conditions in one run — typing while the session is idle and settled, typing while an answer from the engine arrives on the screen progressively, and typing while live work events arrive with a populated session on screen (dialogue history plus the working-state area) — and every measured keystroke in every condition must satisfy the bound.
- **FR-10**: R10 (Resolution, the measured conditions and determinism): the measurement is deterministic and independent of scenario order: each measured condition begins from a known, settled session state with scripted answers from the external model service, and the verdict of the typing measurement does not depend on which other scenarios ran before it, on their order, or on how quickly the model service answered.
- **FR-11**: R11 (Where the measurement is declared and what covers it): the measurement is exercised by the already declared real-terminal typing scenario of the declared client gate, and the declared set of real-terminal scenarios keeps its current names and membership — no scenario is removed, renamed or added.
- **FR-12**: R12 (Where the measurement is declared and what covers it): the repository's unit suite covers the measurement and the bound logic without a display, a terminal or a running client: the elapsed-time arithmetic, the boundary at 100 milliseconds on both sides, the failure evidence carrying the measured value, the exclusion of the observation cost from the reported value, and the failure of a measurement whose observation cannot resolve the bound.

## User Stories

- As the owner, I want the declared real-terminal run to tell me how long each typed character takes to appear on the terminal screen, so that I can trust that typing in the client is immediate.
- As a maintainer, I want the declared real-terminal run to go red with the measured delay whenever typing slows past 100 milliseconds, so that the performance regression cannot silently come back.
- As a maintainer, I want the measurement's own reading cost and resolution to be accounted for and self-checked, so that a slow check never looks like a slow client and a coarse check never looks like a pass.

## Acceptance Criteria

- **AC-1**: AC1 (Measuring typing latency in the real terminal): in the declared real-terminal run of the typing scenario, each keystroke of the typed message is reported with its own latency, taken from the delivery of its key event to the appearance of its character on the terminal's own screen, and the run reports the slowest measured value. Judged by the declared real-terminal typing scenario.
- **AC-2**: AC2 (Measuring typing latency in the real terminal): the measurement is taken on the real stack — installed client in a real terminal on a real display, installed engine, running daemon — with real key events; the reviewer finds no stub, fake screen, recorded transcript or simulated input in the measurement path, and only the external model service is scripted. Judged by review of the change and of the run's output.
- **AC-3**: AC3 (Measuring typing latency in the real terminal): a keystroke whose character never appears on the terminal screen is reported as a failed measurement, not silently omitted. Judged by the repository's unit suite and by review.
- **AC-4**: AC4 (Measuring typing latency in the real terminal): with a controlled screen and clock, in which reading the screen takes a known duration and the character is already visible when that reading begins, the reported latency does not contain that reading's duration. Judged by the repository's unit suite.
- **AC-5**: AC5 (The 100 millisecond bound, its evidence and the regression gate): a character appearing later than 100 milliseconds after its key event fails the typing scenario and ends the run in failure, while a character appearing just inside 100 milliseconds passes. Judged by the repository's unit suite for the boundary and by the declared real-terminal typing scenario for the bound.
- **AC-6**: AC6 (The 100 millisecond bound, its evidence and the regression gate): a failing verdict states the measured value in milliseconds together with the condition and the keystroke, and no verdict of the gate accepts the previously declared looser delay. Judged by the repository's unit suite and by review of the verdict text.
- **AC-7**: AC7 (The 100 millisecond bound, its evidence and the regression gate): no other check is deleted, skipped or weakened; the repository's unit suite and the other declared real-terminal scenarios remain green. Judged by the repository's test gate and the declared real-terminal run.
- **AC-8**: AC8 (Resolution, the measured conditions and determinism): the declared run measures typing under all three conditions — idle session, an answer arriving progressively, and live work events with a populated session on screen — and every measured keystroke of every condition is compared against the bound. Judged by the declared real-terminal typing scenario.
- **AC-9**: AC9 (Resolution, the measured conditions and determinism): when the gate's own observation of the screen is too coarse to resolve the bound, the affected keystroke fails as unverifiable rather than passing. Judged by the repository's unit suite.
- **AC-10**: AC10 (Resolution, the measured conditions and determinism): the typing scenario begins each measured condition from a known settled state with scripted answers, and its verdict is the same whichever other scenarios ran before it and in whatever order. Judged by the declared real-terminal typing scenario run on its own and as part of a longer scenario set.
- **AC-11**: AC11 (Resolution, the measured conditions and determinism): repeated real-terminal runs of the same scenario on the same stack give the same verdict, so the typing measurement is neither intermittently red on a healthy stack nor intermittently green on a delayed one. Judged by repeated runs of the declared real-terminal typing scenario and by review of the measurement's self-checks.
- **AC-12**: AC12 (Where the measurement is declared and what covers it): the measurement is exercised by the already declared typing scenario of the declared real-terminal client gate, and the declared real-terminal scenario set keeps its current names and membership. Judged by the declared real-terminal set and by review.
- **AC-13**: AC13 (Where the measurement is declared and what covers it): the repository's unit suite covers, without a display or a terminal session, the elapsed-time arithmetic, the 100 millisecond boundary on both sides, the failure evidence with the measured value, the exclusion of the observation cost, and the unverifiable-resolution failure. Judged by the repository's test gate.

## Work Packages

### 1. Measuring typing latency in the real terminal
- R1 (Measuring typing latency in the real terminal): every keystroke the gate synthesizes while a message is typed into the client's input window is measured on its own — the elapsed time from the delivery of that key event to the terminal until the character it produces is visible on that terminal's own screen — attributed to that keystroke, and the slowest measured keystroke of the run is reported.
- R2 (Measuring typing latency in the real terminal): the measurement runs on the full local stack, with the installed client driven in a real terminal on a real display, the installed engine and the running daemon, and with real key events delivered to the terminal window; no client, engine, daemon, terminal or screen behaviour is simulated or stubbed, and no character is written into the client's input stream in place of the terminal's key event. Only the external model service's answers are supplied from outside the local stack.
- R3 (Measuring typing latency in the real terminal): the appearance of the character is judged on what the terminal itself shows — the character counted is the character visible on the terminal's own screen in the client's input window — and a keystroke whose character never appears on that screen is reported as a failed measurement rather than skipped or ignored.
- R4 (Measuring typing latency in the real terminal): the reported latency excludes the gate's own observation cost: the value is the time until the character became visible on the screen, never the time at which an observation of the screen finished, so a slow screen reading never inflates the measured delay.
- AC1 (Measuring typing latency in the real terminal): in the declared real-terminal run of the typing scenario, each keystroke of the typed message is reported with its own latency, taken from the delivery of its key event to the appearance of its character on the terminal's own screen, and the run reports the slowest measured value. Judged by the declared real-terminal typing scenario.
- AC2 (Measuring typing latency in the real terminal): the measurement is taken on the real stack — installed client in a real terminal on a real display, installed engine, running daemon — with real key events; the reviewer finds no stub, fake screen, recorded transcript or simulated input in the measurement path, and only the external model service is scripted. Judged by review of the change and of the run's output.
- AC3 (Measuring typing latency in the real terminal): a keystroke whose character never appears on the terminal screen is reported as a failed measurement, not silently omitted. Judged by the repository's unit suite and by review.
- AC4 (Measuring typing latency in the real terminal): with a controlled screen and clock, in which reading the screen takes a known duration and the character is already visible when that reading begins, the reported latency does not contain that reading's duration. Judged by the repository's unit suite.

### 2. The 100 millisecond bound, its evidence and the regression gate
- R5 (The 100 millisecond bound, its evidence and the regression gate): the bound is 100 milliseconds — any measured keystroke whose character appears on the terminal screen later than 100 milliseconds after its key event fails the gate — and the previously declared looser bound exists nowhere in the gate as an accepted outcome.
- R6 (The 100 millisecond bound, its evidence and the regression gate): a failing verdict carries the evidence of how far beyond the bound typing was — the measured value in milliseconds together with the condition under which the keystroke was typed and the keystroke it belongs to — and the gate as a whole ends in failure whenever any measured keystroke is beyond the bound.
- R7 (The 100 millisecond bound, its evidence and the regression gate): the real-terminal run stays the regression gate for typing latency — red by construction whenever typed characters take longer than the bound to appear — and no other check of the gate, no other check of the repository and no rule of the measurement may accept a delay beyond the bound or turn a red typing result into a pass.
- AC5 (The 100 millisecond bound, its evidence and the regression gate): a character appearing later than 100 milliseconds after its key event fails the typing scenario and ends the run in failure, while a character appearing just inside 100 milliseconds passes. Judged by the repository's unit suite for the boundary and by the declared real-terminal typing scenario for the bound.
- AC6 (The 100 millisecond bound, its evidence and the regression gate): a failing verdict states the measured value in milliseconds together with the condition and the keystroke, and no verdict of the gate accepts the previously declared looser delay. Judged by the repository's unit suite and by review of the verdict text.
- AC7 (The 100 millisecond bound, its evidence and the regression gate): no other check is deleted, skipped or weakened; the repository's unit suite and the other declared real-terminal scenarios remain green. Judged by the repository's test gate and the declared real-terminal run.

### 3. Resolution, the measured conditions and determinism
- R8 (Resolution, the measured conditions and determinism): the gate's observation of the terminal screen resolves the bound — a character appearing inside the bound is reported inside the bound and one appearing beyond it is reported beyond it; the gate records the cost of its own observation and, when that cost is not fine enough to resolve the bound, the affected keystroke fails as unverifiable instead of passing.
- R9 (Resolution, the measured conditions and determinism): latency is measured under three conditions in one run — typing while the session is idle and settled, typing while an answer from the engine arrives on the screen progressively, and typing while live work events arrive with a populated session on screen (dialogue history plus the working-state area) — and every measured keystroke in every condition must satisfy the bound.
- R10 (Resolution, the measured conditions and determinism): the measurement is deterministic and independent of scenario order: each measured condition begins from a known, settled session state with scripted answers from the external model service, and the verdict of the typing measurement does not depend on which other scenarios ran before it, on their order, or on how quickly the model service answered.
- AC8 (Resolution, the measured conditions and determinism): the declared run measures typing under all three conditions — idle session, an answer arriving progressively, and live work events with a populated session on screen — and every measured keystroke of every condition is compared against the bound. Judged by the declared real-terminal typing scenario.
- AC9 (Resolution, the measured conditions and determinism): when the gate's own observation of the screen is too coarse to resolve the bound, the affected keystroke fails as unverifiable rather than passing. Judged by the repository's unit suite.
- AC10 (Resolution, the measured conditions and determinism): the typing scenario begins each measured condition from a known settled state with scripted answers, and its verdict is the same whichever other scenarios ran before it and in whatever order. Judged by the declared real-terminal typing scenario run on its own and as part of a longer scenario set.
- AC11 (Resolution, the measured conditions and determinism): repeated real-terminal runs of the same scenario on the same stack give the same verdict, so the typing measurement is neither intermittently red on a healthy stack nor intermittently green on a delayed one. Judged by repeated runs of the declared real-terminal typing scenario and by review of the measurement's self-checks.

### 4. Where the measurement is declared and what covers it
- R11 (Where the measurement is declared and what covers it): the measurement is exercised by the already declared real-terminal typing scenario of the declared client gate, and the declared set of real-terminal scenarios keeps its current names and membership — no scenario is removed, renamed or added.
- R12 (Where the measurement is declared and what covers it): the repository's unit suite covers the measurement and the bound logic without a display, a terminal or a running client: the elapsed-time arithmetic, the boundary at 100 milliseconds on both sides, the failure evidence carrying the measured value, the exclusion of the observation cost from the reported value, and the failure of a measurement whose observation cannot resolve the bound.
- AC12 (Where the measurement is declared and what covers it): the measurement is exercised by the already declared typing scenario of the declared real-terminal client gate, and the declared real-terminal scenario set keeps its current names and membership. Judged by the declared real-terminal set and by review.
- AC13 (Where the measurement is declared and what covers it): the repository's unit suite covers, without a display or a terminal session, the elapsed-time arithmetic, the 100 millisecond boundary on both sides, the failure evidence with the measured value, the exclusion of the observation cost, and the unverifiable-resolution failure. Judged by the repository's test gate.

## End-to-end Scope

—

## Scope Boundaries

- Measuring typing latency per keystroke in the declared real-terminal client gate of this repository, on the full local stack (the installed client in a real terminal on a real display, the installed engine and the running daemon).
- Reporting the latency of each measured keystroke and the slowest measured value of the run.
- Replacing the previously declared looser typing bound with the 100 millisecond bound and removing the looser bound as an accepted outcome.
- Excluding the gate's own screen-observation cost from the reported value and proving that the observation resolves the bound.
- Measuring typing under three conditions: session idle and settled, an answer arriving progressively on the screen, and live work events arriving with a populated session on screen.
- Making the typing measurement deterministic and independent of scenario order, with the state of each measured condition reset and known.
- Unit coverage of the measurement arithmetic, the bound, the failure evidence and the exclusion of the observation cost, without a display or a terminal session.
- Reporting the measured latency in the gate's verdicts and failing the run whenever any measured keystroke exceeds the bound.
- Reducing the client's input latency itself: that remediation is delivered separately and is not part of this task.
- Changing the client's interface, commands, rendering, colours or any other client behaviour.
- Adding, removing, renaming or redefining declared real-terminal scenarios, or relaxing any other real-terminal check.
- Measuring latency for anything other than typing into the client's input window (scrolling, resizing, question layout, streaming render rate).
- Adding external dependencies, services, providers or credentials for the measurement.
- Automated checks that read documentation files; documentation is judged by review of its text.
- Changing the engine's runtime, work handling or scheduling to make rendering faster.
- Verification on stubs, fake screens, recorded transcripts or simulated input as measurement evidence.

## Risks

- The gate's existing way of reading the terminal screen is expensive, so if the measurement keeps using it unchanged the reported value will be inflated by the reading cost: the gate would fail a healthy client and could hide a real regression behind a coarse sample.
- Real timing on a machine shared with other work is noisy; a threshold or an observation granularity too close to the bound will make the scenario intermittently red or intermittently green, which breaks the rule that every declared scenario has a deterministic, reliably verifiable outcome.
- Measuring every keystroke under three conditions multiplies the typing scenario's running time; if the measurement is not cheap, the declared duration budget of the gate or the proportionate reset share may be exceeded and force a redesign.
- The conditions in which an answer arrives progressively and in which live work events arrive depend on the scripted timing of the external model service; if the scripted answer completes too quickly, the condition may end before enough keystrokes are measured, making the outcome depend on machine speed or scenario order.
- Adding the progressive-answer and live-work conditions inside the existing typing scenario can disturb the checks it already makes (the whole message echoed, nothing above the input line rewritten) unless those checks keep their own settled state.
- The remediation of the client's input lag is delivered separately from this task; until it has landed the tightened scenario is red by design, and loosening the bound or skipping a condition to get a green run must be resisted.
- A measurement that timestamps the end of a long observation could report a value far above the true delay, and one that never records its own observation cost could not tell an unverifiable sample from a passing one; both would break the gate's trustworthiness in opposite directions.
- Existing checks written against the previous looser bound, and the unit coverage of the gate's own scenario logic, may encode the old behaviour and must be rewritten to the stricter bound rather than deleted or weakened.

## Open Questions

- None.

## Assumptions

- The declared real-terminal client gate is the existing one that drives the installed client in a real terminal on a real display against the installed engine and a real running daemon, and the only boundary supplied from outside the local stack is the external model service's answer.
- The 100 millisecond bound applies to each keystroke's own delay rather than to an average, and the slowest measured keystroke of a condition decides that condition's verdict.
- The measurement belongs inside the existing declared typing scenario, so the declared scenario names stay stable and the gate's declared scenario set does not change.
- The remediation of the client's input lag is delivered separately and is not part of this task; the typing scenario may therefore legitimately be red on the installed stack until that remediation has landed.
- A fast observation of the terminal screen with a recorded cost can be built from what the declared run already uses to drive and read the terminal, with no new external dependency.
- The scripted answer of the external model service can be delivered progressively as well as whole, so the condition in which an answer arrives progressively is exercisable from outside the local stack.
- The recorded owner answer to question q-f651bc460810 (signals for the next-release selection agent) settles no ambiguity of this task and is not used here.

## Related Documents

- docs/program/state.md
- docs/program/decisions.md
- tests/e2e/README.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — first specification of the task: real-terminal typing-latency measurement on the full local stack, 100 millisecond bound replacing the looser one, three measured conditions, cost-excluded and resolution-checked observation, unit coverage, declared scenario set unchanged.
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages with integer indices; removed implementation detail (commands, paths, tool and library names, environment variables, file-level references) from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.2.0 — every work package now carries its own title; risk and assumption wording no longer names the gate's internal reading technique.
- 1.3.0 — constraints and risks restated as observable scope and outcome without naming repository layout.
