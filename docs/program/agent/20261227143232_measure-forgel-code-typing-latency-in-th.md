# Agent Run: Measure Forgel Code typing latency in the real terminal and fail on regression

- Task: `20261227143232_measure-forgel-code-typing-latency-in-th`
- Status: `done`
- Repository: `main`
- Steps: 101
- Finished: 2026-12-27T15:15:11+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Measured messages contain only visible characters so every keystroke's character can be judged on the terminal's own screen; setup messages typed in the typing scenario are also measured under the idle condition.
- The accepted bound is 100 ms; the gate's observation resolution is limited to a quarter of the bound (25 ms), while the real terminal row observation measured about 1-3 ms locally.
- The external model service supplies fixed scripted answers; progressive delivery and live work replies are released deterministically by the gate so the three conditions do not depend on model answer speed.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 101
- Estimated input tokens (all calls): 15964798
- Provider input/output tokens: 24546284 / 176276
- Provider cache hit/miss tokens: 24350976 / 195308
- Estimated prompt at the end: 215192 tokens
- State: not needed

## Specification (`docs/program/specs/20261227143232_measure-forgel-code-typing-latency-in-th.md`)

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


## Summary

Implemented per-keystroke typing-latency measurement in the declared real-terminal typing scenario with a 100 ms bound and regression failure.

- Added display-free measurement and bound logic in `tests/e2e/typing_latency.py`: elapsed time from key event to the observation that first shows the character, using the observation's start time so its own reading cost is excluded; observation cost recorded with a resolution check that fails as unverifiable when too coarse; missing characters fail as failed measurements; 100 ms boundary (inside passes, beyond fails); condition verdicts report every keystroke, the slowest value and failing evidence with measured value, condition and keystroke. The previous 300 ms bound was removed.
- Extended the real-terminal driver with timed key events (`type_character`) and a cheap row observation through the terminal's own selection (`observe_row`/`select_row`), plus deterministic scripted progressive answers and gate-controlled held replies in the external model bridge.
- Reworked the `typing` scenario to measure every synthesized message keystroke under the three required conditions in one run: idle/settled session, an arriving progressive answer, and live work events with a populated session (dialogue history plus working-state area), each starting from a known settled state with scripted answers; per-condition and run-level verdicts fail the gate on any keystroke beyond the bound. Existing typing checks were retained with the stricter bound; the declared scenario set is unchanged.
- Added unit coverage in `tests/test_typing_latency.py` for elapsed-time arithmetic, the 100 ms boundary on both sides, failure evidence, observation-cost exclusion, unverifiable-resolution failure and missing-character failure; added a bridge reset test in `tests/test_client_terminal_gate.py`.
- Updated the real-terminal gate documentation text in `tests/e2e/README.md`.

Tests run: `python3 -m unittest tests.test_typing_latency tests.test_client_terminal_gate` (44 passed), plus the affected client-terminal unit modules (181 passed). The declared real-terminal e2e was not run here; it is owned by QA/release verification.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/terminal_driver.py`
- `tests/e2e/typing_latency.py`
- `tests/test_client_terminal_gate.py`
- `tests/test_typing_latency.py`

## Commands

- `["which", "Xvfb", "xterm"]` → exit 0
- `["python3", "--version"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_xterm_actions", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 0
- `["python3", "-m", "compileall", "-q", "tests/e2e/terminal_driver.py", "tests/e2e/typing_latency.py", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_typing_latency", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_verify", "tests.test_typing_latency", "-v"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0, 'tests/e2e'); import run_client_terminal_e2e; print('import ok')"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_probe_typing_observe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_typing_latency", "tests.test_client_terminal_gate", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_decisions", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_remote", "tests.test_client_terminal_resume", "tests.test_client_terminal_verify", "tests.test_client_terminal_work_state", "tests.test_client_terminal_identity", "tests.test_typing_latency", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_typing_latency", "tests.test_client_terminal_gate", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_typing_latency", "tests.test_client_terminal_gate"]` → exit 0

## Final Test Output

```
running tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000147, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.1e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok", "type": "test_start"}
passed tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes (0.000s)
running tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails
passed tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails (0.000s)
running tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes
passed tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes (0.000s)
running tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted
passed tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted (0.000s)
running tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds
passed tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok
passed tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke", "type": "test_start"}
passed tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000221, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict", "type": "test_start"}
passed tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named
passed tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict
passed tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded", "type": "test_start"}
running tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed", "type": "test_start"}
passed tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value (0.000s)
running tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded
passed tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded (0.000s)
running tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start
passed tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start (0.000s)
running tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed
passed tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000139, "status": "passed", "test": "tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable", "type": "test_start"}
running tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable
passed tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable (0.000s)
running tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable", "type": "test_start"}
passed tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value (0.000s)
running tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable
passed tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable (0.000s)
running tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable
passed tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable (0.000s)
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable", "type": "test_finish"}
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001141, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_start"}
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000431, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_finish"}
running tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically (0.000s)
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_finish"}
running tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_start"}
passed tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed (0.000s)
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000196, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_start"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_finish"}
running tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_start"}
passed tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository (0.274s)
FORGEL_TEST_EVENT {"duration": 0.274443, "status": "passed", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000134, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_start"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001104, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_start"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000436, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_finish"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared (0.267s)
FORGEL_TEST_EVENT {"duration": 0.267161, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_finish"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children (0.294s)
FORGEL_TEST_EVENT {"duration": 0.293526, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_finish"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000533, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_start"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step
FORGEL_TEST_EVENT {"duration": 0.000188, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000448, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001593, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001112, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
running tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_start"}
passed tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals (0.005s)
FORGEL_TEST_EVENT {"duration": 0.00515, "status": "passed", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_finish"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_start"}
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears (0.000s)
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_start"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204827, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_finish"}

----------------------------------------------------------------------
Ran 44 tests in 1.058s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 44, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: tests/e2e/README.md — Understand the declared real-terminal e2e gate and scenarios
- read_file: tests/scenarios/forgel-code.json — Inspect declared real-terminal scenarios incl. typing scenario
- read_file: tests/scenarios/session-cases.json — Inspect session cases and scripted answers
- read_file: environment.yaml — See declared e2e commands and named scenarios
- search_files: typing|latency|looser|bound|500|ms @ tests/e2e/run_client_terminal_e2e.py — Locate typing scenario and existing latency bound
- search_files: def |scenario|typing|latency @ tests/e2e/terminal_driver.py — Understand terminal driver capabilities (key events, screen reading)
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the current typing scenario implementation
- read_file: tests/e2e/terminal_driver.py — Read terminal driver press/type/screen APIs
- read_file: tests/e2e/terminal_driver.py — Read terminal driver wait_for API
- read_file: tests/e2e/run_client_terminal_e2e.py — Read constants and scenario list declarations
- search_files: TYPING_BOUND|MESSAGE\b|scripted|def _input|def _add|def _settled|def _send|def _read|def _journal|def _wait|def _frame_rows @ tests/e2e/run_client_terminal_e2e.py — Locate bound and session helper methods used by typing scenario
- search_files: TYPING_BOUND|typing|typing latency @ tests — Find existing unit tests referencing typing bound/gate
- read_file: tests/e2e/README.md — Read real-terminal client gate documentation and scenario list
- read_file: tests/e2e/terminal_driver.py — Read terminal driver constants, scripted bridge, session setup
- read_file: tests/e2e/terminal_driver.py — Read rest of terminal driver incl. bridge, session, window
- read_file: tests/test_client_terminal_gate.py — Read unit tests for the terminal gate
- read_file: tests/e2e/terminal_driver.py — Read constants incl. replies, sequences and TYPING_BOUND
- read_file: tests/e2e/terminal_driver.py — Read bridge reply/write and TerminalSession setup
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Steps harness: setup, adds, read/settled/wait/send
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Steps input reading and scenario execution
- read_file: tests/e2e/run_client_terminal_e2e.py — Read send/wait/ready methods and run loop structure
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scenario runner, bridge reset and scripted timing setup
- read_file: tests/test_client_terminal_gate.py — Read remaining unit tests for terminal gate
- read_file: tests/test_client_terminal_behaviours.py — Read unit test style for terminal behaviours
- read_file: tests/e2e/terminal_driver.py — Read X11 character/key event and selection/image methods
- read_file: tests/e2e/terminal_driver.py — Read X11 selection property and helper methods
- read_file: tests/e2e/terminal_driver.py — Read character()/press() event synthesis
- search_files: response\.txt|request\.json|FORGEL_MODEL_MODE|script @ src/forgel — Understand file-bridge response format and progressive support
- search_files: FORGEL_E2E_SCENARIOS|def main|scenario|bridge\.reset|configure_bridge @ tests/e2e/run_client_terminal_e2e.py — See scenario runner and bridge configuration per scenario
- run: ['which', 'Xvfb', 'xterm'] — Check whether the real terminal tooling is available locally
- run: ['python3', '--version'] — Check Python version
- search_files: response\.txt|request\.json @ src/forgel — Locate the file bridge that reads model responses
- search_files: file_bridge|FILE_BRIDGE|bridge_dir|model_bridge @ src/forgel — Find bridge configuration and progressive delivery support
- search_files: stream|chunk|progressiv @ src/forgel/model.py — Check model streaming support in engine
- read_file: src/forgel/model.py — Read scripted model client (file bridge) contract incl. streaming
- read_file: src/forgel/model.py — Read model client selection and streaming interface
- search_files: class .*Model|FORGEL_MODEL_MODE|Scripted|scripted @ src/forgel/model.py — Locate scripted model client classes
- read_file: src/forgel/model.py — Read BridgeModelClient complete path and config
- read_file: src/forgel/model.py — Read BridgeModelClient stream finalization logic
- read_file: src/forgel/model.py — Read BridgeModelClient init and poll interval
- search_files: file_changes|response\.txt|\.response\.json|"kind" @ src/forgel — Find parser of scripted bridge reply JSON (kind answer/file_changes)
- search_files: model-bridge|FORGEL_MODEL_BRIDGE_DIR|BridgeModelClient @ tests/e2e/run_client_terminal_e2e.py — See how the gate configures the bridge and engine model mode
- search_files: FORGEL_MODEL_MODE|FORGEL_MODEL_BRIDGE_DIR|scripted @ tests/e2e/terminal_driver.py — See driver-side bridge setup and response writing
- read_file: tests/e2e/terminal_driver.py — Verify exact bridge response file extension and reply handling
- read_file: tests/e2e/run_client_terminal_e2e.py — Read gate environment setup including model bridge settings
- search_files: class Steps|def _session|def _select|def run_gate|def _session_values @ tests/e2e/run_client_terminal_e2e.py — Locate session startup and scenario invocation wiring
- search_files: last_stream_whole|delta|piece|stream @ src/forgel/live.py — Understand how streamed model pieces reach the client event stream
- search_files: stream|delta|kind.*text|kind.*token @ src/forgel/client_cli.py — See how client renders streamed answer pieces and event kinds
- search_files: def stream|\.stream\(|yield @ src/forgel/agent.py — See how agent streams model output to the client
- search_files: stream|progressiv|piece|chunk @ tests/e2e/run_client_terminal_e2e.py — Find existing handling of progressively arriving answers
- search_files: answer|long_answer|live_progress|work_state @ tests/e2e/run_client_terminal_e2e.py — Locate scenarios manipulating live work state and answer display
- read_file: src/forgel/live.py — Read live session request handling and streamed answer emission
- search_files: stream|piece|live_text|on_text|kind.*text @ src/forgel/daemon.py — See daemon API forwarding of text events/streaming
- search_files: def _answer|stream|live|text @ src/forgel/forwarding.py — See how daemon forwards request streaming to the daemon API
- search_files: on_text|supports_stream|stream\( @ src/forgel/agent.py — See how agent streams model answer pieces to on_text
- read_file: src/forgel/agent.py — Read agent streaming logic and extraction of live text
- search_files: class _ReplyStream|def feed @ src/forgel/agent.py — Locate partial JSON reply extraction for live streaming
- read_file: src/forgel/agent.py — Read _ReplyStream partial JSON extraction semantics
- read_file: tests/e2e/run_client_terminal_e2e.py — Read work_state scenario and populated working-state area setup
- read_file: tests/e2e/run_client_terminal_e2e.py — Read live_progress scenario for holding answers and live events
- read_file: tests/e2e/run_client_terminal_e2e.py — Read live_activity scenario with worked actions and delays
- read_file: tests/e2e/run_client_terminal_e2e.py — Read timing constants and delays for scripted scenarios
- search_files: BUDGET|budget|elapsed|dominant @ tests/e2e/run_client_terminal_e2e.py — Check the gate's duration budget and reset proportionality check
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scenario duration budget assertions
- read_file: tests/e2e/run_client_terminal_e2e.py — Read session startup, selection and terminal command helper
- run: ['sh', '-c', "strings /opt/X11/bin/xterm | grep -E 'select-(cursor|all|line)' | sort -u | head -20"] — Check xterm translation actions available for fast screen selection
- bash: strings /opt/X11/bin/xterm | grep -E 'select-(cursor|all|line)' | sort -u | head -30 — Check xterm's supported selection translation actions
- run: ['python3', '-c', "import re;data=open('/opt/X11/bin/xterm','rb').read();print('\\n'.join(sorted(set(re.findall(rb'select-[a-z-]+',data)))[:50]))"] — Check xterm binary for selection action names
- read_file: Makefile — See allowed local test/build commands
- read_file: tests/e2e/run_client_terminal_e2e.py — Read remaining declared scenario list and gate budget constants
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scenario loop setup to know what Steps gets per scenario
- search_files: def composed_text|def window_lines|def input_content_rows|def prompt_row_of @ tests/e2e/run_client_terminal_e2e.py — Inspect input text extraction helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read input window extraction helper implementations
- read_file: tests/e2e/run_client_terminal_e2e.py — Read composed_text and window_lines helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read input_content_rows helper
- read_file: tests/e2e/run_client_terminal_e2e.py — Read prompt_row_of helper
- read_file: tests/e2e/terminal_driver.py — Read X11 ctypes signatures and library loading
- read_file: tests/e2e/terminal_driver.py — Read property read/write and helper functions
- search_files: ACTIVITY_PATH|fixture_notes|ACTIVITY_CONTENT @ tests/e2e/run_client_terminal_e2e.py — Check fixture files available for scripted work actions
- search_files: def action_entries|def _seed_activity_release|def _plan_release|def _stage_release|def _work_now @ tests/e2e/run_client_terminal_e2e.py — Locate helpers for live work actions and releases used by typing condition
- read_file: src/forgel/agent.py — Verify partial JSON string parsing across streamed chunks
- write_file: tests/e2e/typing_latency.py — Add the display-free typing latency measurement and bound logic
- edit_file: tests/e2e/terminal_driver.py — Remove the previous looser typing bound from the terminal driver
- edit_file: tests/e2e/terminal_driver.py — Add progressive answer and held reply state structures for deterministic conditions
- edit_file: tests/e2e/terminal_driver.py — Initialise bridge state for progressive answers and held replies
- edit_file: tests/e2e/terminal_driver.py — Reset and expose progressive/held reply controls on the bridge
- edit_file: tests/e2e/terminal_driver.py — Stream progressive replies and honour held reply timing in the bridge
- edit_file: tests/e2e/terminal_driver.py — Bind an unused terminal key to select the cursor row for fast screen observation
- edit_file: tests/e2e/terminal_driver.py — Expose timed character delivery and fast cursor-row observation on the terminal
- edit_file: tests/e2e/terminal_driver.py — Track the persistent selection requestor window
- edit_file: tests/e2e/terminal_driver.py — Destroy the persistent requestor window on close
- edit_file: tests/e2e/terminal_driver.py — Add fast cursor-line selection observation through the terminal's own selection
- write_file: tests/test_probe_typing_observe.py — Temporary probe to verify xterm cursor-line selection and observation cost
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Probe the real xterm fast observation and measure its cost
- edit_file: tests/test_probe_typing_observe.py — Let the probe find xterm through the system PATH
- edit_file: tests/test_probe_typing_observe.py — Pass a PATH that includes the installed xterm to the probe
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Probe the real xterm fast observation and its cost again
- edit_file: tests/e2e/terminal_driver.py — Probe which selection translation actions xterm accepts
- edit_file: tests/test_probe_typing_observe.py — Check which xterm selection action produces a selection
- edit_file: tests/test_probe_typing_observe.py — Shorten the probe while diagnosing xterm selection
- edit_file: tests/test_probe_typing_observe.py — Match the shortened probe text
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Run the shortened xterm selection probe
- edit_file: tests/test_probe_typing_observe.py — Inspect xterm stderr and whether typed text reached the screen
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Run the diagnostic probe for xterm screen, stderr and selection
- write_file: tests/test_probe_xterm_actions.py — Probe xterm action names for fast screen selection
- run: ['python3', '-m', 'unittest', 'tests.test_probe_xterm_actions', '-v'] — Discover which xterm selection translation actions exist
- edit_file: tests/e2e/terminal_driver.py — Test candidate xterm selection action sequences
- write_file: tests/test_probe_typing_observe.py — Probe which xterm action sequence selects the cursor line
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Test candidate xterm selection action sequences in the real terminal
- edit_file: tests/e2e/terminal_driver.py — Test pointer-based xterm selection actions
- write_file: tests/test_probe_typing_observe.py — Probe pointer-triggered selection of a rendered terminal row
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Test pointer-based selection of a terminal row
- write_file: tests/test_probe_typing_observe.py — Measure fast pointer-based terminal row selection
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Test fast pointer selection timing and rows
- write_file: tests/test_probe_typing_observe.py — Map pointer y coordinates to terminal rows
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Probe terminal row coordinates for pointer selection
- write_file: tests/test_probe_typing_observe.py — Compare pointer drag and selection actions at the same row coordinates
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Compare drag and pointer action selection rows
- write_file: tests/test_probe_typing_observe.py — Map pixel y coordinates to rendered terminal rows
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Map pointer coordinates to rendered terminal rows
- edit_file: tests/e2e/terminal_driver.py — Keep only the verified fast row-selection terminal bindings
- edit_file: tests/e2e/terminal_driver.py — Observe one terminal row quickly via the terminal's own selection
- edit_file: tests/e2e/terminal_driver.py — Select a terminal row fast using the terminal's own selection actions
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the gate's import block to add new driver and latency symbols
- edit_file: tests/e2e/terminal_driver.py — Add the typing-latency scenario's scripted messages and answers
- edit_file: tests/e2e/terminal_driver.py — Register scripted replies for the typing latency conditions
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import typing latency messages and scripted answers
- edit_file: tests/e2e/run_client_terminal_e2e.py — Replace the removed loose bound import with the new scenario symbols
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect action_entries helper for live work evidence
- edit_file: tests/e2e/terminal_driver.py — Add a way to release held replies after the live work condition
- edit_file: tests/e2e/typing_latency.py — Distinguish an observed input window from a row without the prompt
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add fast terminal-screen typing measurement helpers
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import the keystroke measurement type for the gate helper annotations
- edit_file: tests/e2e/run_client_terminal_e2e.py — Name the three typing latency conditions explicitly
- edit_file: tests/e2e/run_client_terminal_e2e.py — Measure per-keystroke typing latency under the three declared conditions
- search_files: TYPING_BOUND\b|TYPING_BOUND_MS|typing_latency @ tests — Verify the old loose bound is gone and new imports resolve
- search_files: MEASURED @ tests/e2e/run_client_terminal_e2e.py — Check unused import for cleanliness
- run: ['python3', '-m', 'compileall', '-q', 'tests/e2e/terminal_driver.py', 'tests/e2e/typing_latency.py', 'tests/e2e/run_client_terminal_e2e.py'] — Compile the modified gate modules
- edit_file: tests/e2e/run_client_terminal_e2e.py — Drop the unused measurement constant import
- write_file: tests/test_typing_latency.py — Add unit coverage for the typing latency measurement and bound logic
- run: ['python3', '-m', 'unittest', 'tests.test_typing_latency', '-v'] — Run the new typing latency unit tests
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_verify', 'tests.test_typing_latency', '-v'] — Verify the gate's existing unit suite and new measurement tests pass
- run: ['python3', '-c', "import sys; sys.path.insert(0, 'tests/e2e'); import run_client_terminal_e2e; print('import ok')"] — Import the gate module to catch syntax or name errors
- write_file: tests/test_probe_typing_observe.py — Probe the fast observation on a bordered input-window row
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Verify observation and extraction on a bordered input row
- edit_file: tests/test_probe_typing_observe.py — Probe the row observation with a UTF-8 terminal locale
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Re-probe bordered row extraction with a UTF-8 terminal
- edit_file: tests/test_probe_typing_observe.py — Observe the prompt row of the bordered input window
- run: ['python3', '-m', 'unittest', 'tests.test_probe_typing_observe', '-v'] — Verify extraction of the bordered prompt row
- delete_file: tests/test_probe_typing_observe.py — Remove the temporary probe test after verifying the observation
- delete_file: tests/test_probe_xterm_actions.py — Remove the temporary action probe test
- search_files: TYPING_BOUND|typing bound|TYPING_BOUND = 0\.30 @ . — Check no reference to the removed looser typing bound remains
- search_files: typing|latency @ environment.yaml — Confirm the declared scenario set and its description
- search_files: typing|bound|latency|second|characters @ tests/e2e/README.md — Find documentation describing the typing scenario and its checks
- read_file: tests/e2e/README.md — Read the client terminal gate scenario description in README
- edit_file: tests/e2e/README.md — Document the typing scenario's measured behavior without volatile details
- edit_file: tests/e2e/run_client_terminal_e2e.py — Avoid a race reading progressive stream progress before it renders
- edit_file: tests/e2e/terminal_driver.py — Measure the whole row observation cost from its start
- edit_file: tests/e2e/typing_latency.py — Fail as unverifiable when any observation of the keystroke was too coarse
- edit_file: tests/e2e/typing_latency.py — Record the coarsest observation cost for a missing character too
- edit_file: tests/test_typing_latency.py — Cover a coarse intermediate observation failing as unverifiable
- edit_file: tests/e2e/typing_latency.py — Show each keystroke's observation cost in the condition verdict
- edit_file: tests/test_client_terminal_gate.py — Cover reset of the bridge's progressive and held-reply state
- run: ['python3', '-m', 'unittest', 'tests.test_typing_latency', 'tests.test_client_terminal_gate', '-v'] — Run the typing measurement and gate unit tests after all changes
- read_file: tests/e2e/run_client_terminal_e2e.py — Check the gate's sys.path setup for the new typing_latency module
- search_files: sys\.path|from tests\.e2e|import terminal_driver @ tests/e2e — Check import conventions for sibling e2e helper modules
- read_file: tests/e2e/run_client_terminal_e2e.py — Review the rewritten typing scenario for correctness and clarity
- read_file: tests/e2e/run_client_terminal_e2e.py — Check existing scenario behavior of the prompt row during live content
- edit_file: tests/e2e/typing_latency.py — Make an unmeasured condition's verdict state it was not verified
- edit_file: tests/test_typing_latency.py — Cover an unmeasured condition verdict
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_remote', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_work_state', 'tests.test_client_terminal_identity', 'tests.test_typing_latency', '-v'] — Run the affected client terminal unit tests and new typing latency tests
- search_files: probe_typing|probe_xterm @ tests — Confirm temporary probe files are gone
- search_files: observe_row|cursor_line|select_row|select-cursor-line|select-all|F9|F10 @ tests/e2e/terminal_driver.py — Verify only valid terminal selection bindings remain
- read_file: tests/e2e/terminal_driver.py — Review final Terminal xterm translations and new methods
- read_file: tests/e2e/terminal_driver.py — Confirm final xterm translation lines
- read_file: tests/e2e/terminal_driver.py — Review final timed character and row observation methods
- read_file: tests/e2e/terminal_driver.py — Review final row selection helper
- edit_file: tests/e2e/run_client_terminal_e2e.py — Strengthen the live work condition's screen evidence
- edit_file: tests/e2e/run_client_terminal_e2e.py — Avoid treating an empty transient screen as changed work entries
- run: ['python3', '-m', 'unittest', 'tests.test_typing_latency', 'tests.test_client_terminal_gate', '-v'] — Run the task's changed unit tests after final adjustments
