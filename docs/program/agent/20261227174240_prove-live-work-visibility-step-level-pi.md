# Agent Run: Prove live work visibility, step-level pickup and status answers in a real-terminal end-to-end run

- Task: `20261227174240_prove-live-work-visibility-step-level-pi`
- Status: `done`
- Repository: `main`
- Steps: 970
- Finished: 2026-12-29T17:48:37+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- tests/test_client_terminal_behaviours.py::FrameCleanTest::test_an_intact_frame_with_nothing_below_passes: replaced -> tests/test_client_terminal_behaviours.py::FrameCleanTest::test_an_intact_frame_with_the_two_line_block_below_passes

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 970
- Estimated input tokens (all calls): 260499016
- Provider input/output tokens: 328132217 / 825318
- Provider cache hit/miss tokens: 325629184 / 2503033
- Estimated prompt at the end: 75792 tokens
- State: not needed

## Specification (`docs/program/specs/20261227174240_prove-live-work-visibility-step-level-pi.md`)

# Task Spec: Prove live work visibility, step-level pickup and status answers in a real-terminal end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove live work visibility, step-level pickup and status answers in a real-terminal end-to-end run |
| Project | — |
| Task | `20261227174240_prove-live-work-visibility-step-level-pi` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T17:42:41+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The five behaviours the owner asked for — a sent message that never disappears, step-level pickup of owner messages at every stage of every agent, a live two-line project/release/task block under the input window, concrete actions with a one-page diff and release work history in the main area, and truthful plain-language answers from the chat agent about the live state including during planning — are delivered by the other tasks of this release but are not proven anywhere in the real terminal. The project's real-terminal verification exercises the installed Forgel Code client against the running engine, but today it covers only the earlier screen, keyboard, question and decision behaviours and holds screen expectations that the screen this release delivers invalidates: the area below the input window, the live entries the main area now carries, the presentation of a diff, and what selection, copying and scrolling read back from a fuller screen. Without scenarios that drive and judge the five new behaviours on the real screen against the engine's real state, and without the existing scenarios whose screen expectations the delivered screen invalidates brought in line with it, the verification either misses a regression silently or fails on outdated screen expectations that no task owns.

**Outcome:** The project's real-terminal verification exercises the installed Forgel Code client against a real running engine and proves all five behaviours end to end: a sent message stays visible at every sampled moment until its work output appears; a message sent while an agent works is taken up after the next single step at planning, requirements writing, coding, quality verification, review, release audit and release finalization alike; the two lines directly below the input window name the current project, the current release and the current task with the task's concrete stage, the release's stage from planning through audit and finalization and the finished and total task counts, updating by themselves; the main area shows individual actions, a diff shortened to one page with a truncation marker and the release's work history; and the chat agent's answers about the state during planning and during work match the state the engine holds and use ordinary words. Every existing real-terminal scenario whose screen expectations the delivered screen invalidates — the two rows below the input window, the live entries with the work's concrete actions, the one-page shortened diff with its truncation marker and the release's work history — expects that screen on the display and keeps every other check it had, so the whole verification runs green together. Every scenario has a deterministic, reliably verifiable outcome, resets state fully before it runs, passes alone and inside the full set, and turns the verification red naming the behaviour when any of these breaks.

## Product Intent

The owner wants Forgel Code to be a trustworthy live window into the work: what the owner types never vanishes into nothing, a message the owner sends is picked up at the very next step of whatever agent is working so the owner never waits for an agent to finish or hand over, and the screen always shows where the work really stands — the current project, the current release with its stage and task counts, the current task with its concrete stage, the actual actions being taken, the code changes being made, and the history of the release — together with a chat agent that answers about the current state truthfully, matching live reality at every stage, in words a user understands instead of internal process labels.

## User Experience

The owner works in Forgel Code in a real terminal: types a message and presses Enter and the message stays on screen until the work output for it appears; sends a message while an agent works and sees it taken at the next single step; sees the two lines directly below the input window carrying the current project, the current release with its stage and finished and total task counts and the current task with its concrete stage, all moving by themselves; sees the individual actions, one-page diffs with a truncation marker and the release's work history in the main area; and asks the chat agent about the work at any moment, including right after a release is chosen and while planning is under way, getting a plain-language answer that matches what is really happening. With this task the owner can also rely on the product's own real-terminal verification to demonstrate those experiences, to expect the delivered screen wherever it reads the screen, and to turn red before a release if any of them breaks.

## Roadmap

—

## Goals

- The project's real-terminal verification proves, on a real terminal with the installed client and a running engine, that a sent message never disappears before its work output appears.
- It proves that a message sent while an agent works is taken up after the next completed single step at every stage, including planning, requirements writing, verification, review, audit and finalization, without waiting for a handover, a task end or a stage end.
- It proves the two-line block directly below the input window with the current project, the current release, the current task, the concrete task stage, the release stage from planning through finalization, the finished and total task counts and the block's own live updating, agreeing with the engine's state.
- It proves the main area shows individual actions, a one-page diff with a truncation marker and the release's work history.
- It proves the chat agent's answers during planning and during work agree with the live state and carry no unexplained internal vocabulary.
- Every existing real-terminal scenario whose screen expectations the screen this release delivers invalidates expects that screen on the display while keeping every other check, so the whole verification stays green with the new screen.
- Every new scenario is deterministic, fully isolated by state reset, part of the project's real-terminal verification and fails loudly when one of these behaviours regresses.

## Non-Goals

- Redesigning the work process, its stages, its gates or the release policy; the request asks for accurate reporting of them, not a different process.
- Delivering again the client and engine behaviours themselves, which other tasks of this release deliver; this task proves them in the real terminal.
- Re-opening already delivered terminal requirements such as typing latency, region colours, resize cleanliness, bounded startup history, question handling, slash commands or project modes; they stay in force and stay covered, and are not the subject of this task.
- Changing the client product or the library it ships with; both are used as the installed artefacts the run exercises.
- Adding a new repository, a new client surface or a new messaging channel.
- Adding or keeping any automated check that reads a documentation file; the wording of documentation is judged by review of its text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-156: a message sent in Forgel Code must stay continuously visible and must not disappear while the engine accepts it or starts work on it. | Owner message, item 1; user decision log D-156 |
| — | D-157: any user message is taken up at the next completed step of whatever agent is working — one model call, one tool call or one command — at every stage of every agent, not only between large units such as a handover. | Owner message, item 2; user decision log D-157 |
| — | D-158: the current project, current release and current task are shown in a separate block of two lines directly below the input window, updating in real time as work on the task and release progresses. | Owner message, item 3; user decision log D-158 |
| — | D-159: the task line shows the task's concrete stage — every role and stage it passes through — and the release line shows every stage from planning through audit and finalization together with the total and finished task counts. | Owner message, item 3; user decision log D-159 |
| — | D-160: the main area shows concrete actions, code diffs limited to at most one page with a truncation marker, and the history of work on the release, not only transitions between tasks. | Owner message, item 4; user decision log D-160 |
| — | D-161: the chat agent answers any question about the current state with full correspondence to actual reality at every stage, and without internal jargon the owner cannot understand. | Owner message, item 5; user decision log D-161 |
| — | D-162: changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | Owner message, opening paragraph; user decision log D-162 |
| — | D-019 and D-020: verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stubs or simulated input does not count. | Owner messages of 2026-12-02; user decision log D-019, D-020 |
| — | D-051 and D-071: real-terminal end-to-end verification is mandatory and must fail on a regression. | User decision log D-051, D-071 |
| — | D-122: every end-to-end scenario has a deterministic verifiable outcome (restate the criterion, or remove the scenario with its justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner message introducing binding end-to-end rules; user decision log D-122 |
| — | D-123: automated tests that read documentation files are forbidden; the correctness of documentation is established by review of the text. | Owner message; user decision log D-123 |
| — | D-129 and D-131: any test at any stage runs with progress reported as it happens, and the project's own test environment is brought onto that single progress-reporting way. | Owner messages; user decision log D-129, D-131 |
| — | D-119: Forgel Code lives in its own public repository alongside the engine and remains a thin client. | User decision log D-119, D-128 |

## Functional Requirements

- **FR-1**: A message the owner sends from the installed Forgel Code client stays visible on the terminal screen continuously from the moment of sending until the work output for it appears.
- **FR-2**: No interval occurs in which the sent message is absent from the screen, including while the engine receives it, queues it and starts work on it.
- **FR-3**: The verification observes the screen between sending the message and its first work output and fails naming the moment at which the message was absent.
- **FR-4**: A message sent while an agent is working is taken up after the next completed single step of that agent — one model call, one tool call or one command — without waiting for a handover between agents, the end of a task, the end of a work stage or the end of a release.
- **FR-5**: The working agent's remaining steps wait until the queued owner message has been handled, and the message is taken at every stage of the work, at minimum planning, requirements writing, coding, quality verification, review, release audit and release finalization.
- **FR-6**: Those stages are driven while the product really runs, and the verification fails naming the stage at which the message was not taken at the next step.
- **FR-7**: A separate block of two lines directly below the input window names the current project, the current release and the current task.
- **FR-8**: The task line carries the task's concrete stage — every role and stage it passes through, such as coding, quality verification and review — and the release line carries the release's stage from planning through every stage up to audit and finalization together with the finished and total task counts.
- **FR-9**: The block updates by itself, without any action by the owner, as the task's stage, the release's stage and the counts change while the session stays open.
- **FR-10**: The stages and counts shown in the block agree with the state the engine holds at the same moment, and the block keeps its two-line form directly below the input window without artefacts elsewhere on the screen.
- **FR-11**: The main area shows the concrete actions of the work as they happen — model steps and runtime operations — and not only transitions between tasks.
- **FR-12**: A code change appears as a diff, and a diff larger than one page is drawn as at most one page with a visible marker that it has been shortened and a way to reach the remaining part.
- **FR-13**: The main area keeps the history of work on the release, and not only the tasks of the release.
- **FR-14**: Asked at any moment — including right after a release has been chosen and while it is being planned — the chat agent answers about the current release and its stage, the current task and its stage, the agent working and what it is doing, and the roadmap.
- **FR-15**: The chat agent's answer agrees with the state the engine holds at the moment the question is asked.
- **FR-16**: The answer describes the state in ordinary words without unexplained internal stage or role labels.
- **FR-17**: Every scenario proving these behaviours has an outcome that is deterministic and can be verified reliably; when an outcome cannot be verified reliably the criterion is restated as one that can, and when that is not possible the scenario is removed with its justification recorded — no scenario is skipped.
- **FR-18**: State is fully reset before each such scenario, or before a related group of scenarios, so that running order cannot change any outcome and a scenario alone gives the same result as the full set, with a reset cost proportionate to the goal it serves.
- **FR-19**: No existing scenario or check is removed, skipped or weakened to make these scenarios pass; the only expectations updated are the screen expectations the delivered screen invalidates — the two rows directly below the input window, the live entries carrying the work's concrete actions, the one-page shortened diff with its truncation marker and the release's work history — and every other check of those scenarios stays in force unchanged in strength.
- **FR-20**: A regression in any of these behaviours makes the project's real-terminal verification fail naming the behaviour that broke.
- **FR-21**: Every existing real-terminal scenario whose screen expectations the delivered screen invalidates — the startup identity, the labelled regions of the live screen and their colours, the placement and wording of the work-state rows, the movement of work, live progress, live activity, the bound on the startup history, the cleanliness of the frame and of the bottom of the screen after a resize, the responsiveness of typing, the presentation of a diff, selection and copy, and scrolling — expects the delivered screen wherever it reads the screen: the two rows directly below the input window where it judges the area beneath the input window, the one-page diff with its truncation marker where it judges a diff, and the delivered live entries and release history where it reads the main area; every other check each of those scenarios made stays in force unchanged in strength.
- **FR-22**: The updated existing scenarios and the new scenarios pass together in one run of the project's real-terminal verification with the delivered screen on display, each passing alone and inside the full set; a run in which one of the updated existing scenarios still treats the delivered screen as a defect fails and names that scenario and the expectation it rejected.

## User Stories

- As the owner, I want the product's own real-terminal verification to demonstrate that my sent message never disappears, so that I can trust it was not lost while the engine picked it up.
- As the owner, I want a real-terminal run to show my message being taken at the next step of the working agent at planning, coding, review and finalization alike, so that I never wait for an agent or a handover before being heard.
- As the owner, I want a real-terminal run to show the two-line block under the input window tracking the real project, release, task, stages and counts, so that I know the screen tells the truth while work moves.
- As the owner, I want a real-terminal run to show concrete actions, a shortened one-page diff marked as shortened and the release's work history, so that the window is a live account of the work and a regression turns the run red.
- As the owner, I want a real-terminal run to show that the chat agent answers truthfully about the live state during planning and during work in words I understand, so that I can rely on its answers.
- As the owner, I want the product's own verification to stop contradicting the screen the product now draws, so that the run shows the two-line block, the live entries, the shortened diff and the release history where they now stand and still checks everything it checked before.

## Acceptance Criteria

- **AC-1**: A sampled absence of the sent message between sending and its first work output fails the verification and names the moment, so a regression in message visibility turns the real-terminal verification red.
- **AC-2**: The visibility judgement is made on the real terminal screen of the installed client and on the engine's real state, with no stand-in screen, recorded transcript or simulated input standing in for the product.
- **AC-3**: The visibility scenario passes on its own and inside the full set and presents, as its evidence, the screens it sampled between sending and the first work output.
- **AC-4**: In the pickup scenarios the message is taken up within one single step of the working agent at coding, at planning or requirements writing, and at quality verification, review, audit or finalization, while the agent's remaining steps wait.
- **AC-5**: A run in which pickup waits for a handover between agents, a task end, a stage end or a release end fails naming the boundary it waited for.
- **AC-6**: Each pickup scenario records the stage, the agent, the step that completed and the moment the message was taken, so a run without step-level pickup at any of those stages turns the verification red.
- **AC-7**: The observed screen shows two lines directly below the input window naming the current project, the current release and the current task, with the task's concrete stage, the release's stage and the finished and total task counts.
- **AC-8**: Those values change by themselves while the session stays open and no action by the owner occurs, and the block keeps two lines directly below the input window with no artefacts elsewhere on the screen.
- **AC-9**: A stale, missing or wrong value fails naming the element it judged, and a run in which the block is absent, misplaced or does not update by itself fails the verification.
- **AC-10**: The main area shows individual actions of the work as they happen rather than only transitions between tasks.
- **AC-11**: A deliberately oversized code change is drawn as at most one page with a visible truncation marker and its remaining part reachable; a diff drawn unshortened or without the marker fails the scenario.
- **AC-12**: Material describing the history of work on the release appears in the main area alongside the tasks, and a run missing the actions, the truncation marker or the history fails naming the missing part.
- **AC-13**: Asked while a release has been chosen and is being planned, the chat agent's answer names that release and that planning is under way and agrees with the state the engine holds at that moment.
- **AC-14**: During work the answer agrees with the state for the current release and its stage, the current task and its stage, the working agent and its action, and the roadmap; an answer contradicting that state fails naming the contradiction.
- **AC-15**: The answers shown to the owner carry no unexplained internal stage or role labels; the wording is judged by review of the answer text the scenarios present.
- **AC-16**: Every scenario passes alone and inside the full set with state fully reset before it, and the recorded reset stays within the verification's stated time budget.
- **AC-17**: Any criterion that could not be verified reliably is either restated as a reliably verifiable one or removed together with its justification recorded; no scenario is skipped or silently dropped.
- **AC-18**: The project's own checks stay green, the new scenarios run as part of its real-terminal verification, and the description of that verification names the added scenarios — the rightness of that wording is judged by review of its text.
- **AC-19**: In the updated existing scenarios the verification's evidence shows the screen each scenario read with the two rows directly below the input window, the one-page shortened diff with its truncation marker, and the live entries of actions and the release's work history where that scenario reads them, and shows the scenario passing.
- **AC-20**: Review of those updated existing scenarios shows every other check each of them carried still present and unchanged in strength — the labelled regions and their colours, the work-state rows, the bound on the startup history, resize cleanliness, typing responsiveness, diff presentation, selection and copy, and scrolling — and shows no other scenario or check removed, skipped or weakened.
- **AC-21**: The updated existing scenarios and the new scenarios each pass alone and together in one run of the project's real-terminal verification with the delivered screen on display; a run in which one of them still treats the delivered screen as a defect fails and names that scenario and the expectation it rejected.

## Work Packages

### 1. A sent message stays visible until its work output appears
- A message the owner sends from the installed Forgel Code client stays visible on the terminal screen continuously from the moment of sending until the work output for it appears.
- No interval occurs in which the sent message is absent from the screen, including while the engine receives it, queues it and starts work on it.
- The verification observes the screen between sending the message and its first work output and fails naming the moment at which the message was absent.
- A sampled absence of the sent message between sending and its first work output fails the verification and names the moment, so a regression in message visibility turns the real-terminal verification red.
- The visibility judgement is made on the real terminal screen of the installed client and on the engine's real state, with no stand-in screen, recorded transcript or simulated input standing in for the product.
- The visibility scenario passes on its own and inside the full set and presents, as its evidence, the screens it sampled between sending and the first work output.

### 2. An owner message is taken at the next single step at every stage
- A message sent while an agent is working is taken up after the next completed single step of that agent — one model call, one tool call or one command — without waiting for a handover between agents, the end of a task, the end of a work stage or the end of a release.
- The working agent's remaining steps wait until the queued owner message has been handled, and the message is taken at every stage of the work, at minimum planning, requirements writing, coding, quality verification, review, release audit and release finalization.
- Those stages are driven while the product really runs, and the verification fails naming the stage at which the message was not taken at the next step.
- In the pickup scenarios the message is taken up within one single step of the working agent at coding, at planning or requirements writing, and at quality verification, review, audit or finalization, while the agent's remaining steps wait.
- A run in which pickup waits for a handover between agents, a task end, a stage end or a release end fails naming the boundary it waited for.
- Each pickup scenario records the stage, the agent, the step that completed and the moment the message was taken, so a run without step-level pickup at any of those stages turns the verification red.

### 3. The two-line block below the input window shows live project, release and task state
- A separate block of two lines directly below the input window names the current project, the current release and the current task.
- The task line carries the task's concrete stage — every role and stage it passes through, such as coding, quality verification and review — and the release line carries the release's stage from planning through every stage up to audit and finalization together with the finished and total task counts.
- The block updates by itself, without any action by the owner, as the task's stage, the release's stage and the counts change while the session stays open.
- The stages and counts shown in the block agree with the state the engine holds at the same moment, and the block keeps its two-line form directly below the input window without artefacts elsewhere on the screen.
- The observed screen shows two lines directly below the input window naming the current project, the current release and the current task, with the task's concrete stage, the release's stage and the finished and total task counts.
- Those values change by themselves while the session stays open and no action by the owner occurs, and the block keeps two lines directly below the input window with no artefacts elsewhere on the screen.
- A stale, missing or wrong value fails naming the element it judged, and a run in which the block is absent, misplaced or does not update by itself fails the verification.

### 4. The main area shows concrete actions, a one-page diff marked as shortened and the release work history
- The main area shows the concrete actions of the work as they happen — model steps and runtime operations — and not only transitions between tasks.
- A code change appears as a diff, and a diff larger than one page is drawn as at most one page with a visible marker that it has been shortened and a way to reach the remaining part.
- The main area keeps the history of work on the release, and not only the tasks of the release.
- The main area shows individual actions of the work as they happen rather than only transitions between tasks.
- A deliberately oversized code change is drawn as at most one page with a visible truncation marker and its remaining part reachable; a diff drawn unshortened or without the marker fails the scenario.
- Material describing the history of work on the release appears in the main area alongside the tasks, and a run missing the actions, the truncation marker or the history fails naming the missing part.

### 5. The chat agent answers truthfully and plainly about the live state, including while planning
- Asked at any moment — including right after a release has been chosen and while it is being planned — the chat agent answers about the current release and its stage, the current task and its stage, the agent working and what it is doing, and the roadmap.
- The chat agent's answer agrees with the state the engine holds at the moment the question is asked.
- The answer describes the state in ordinary words without unexplained internal stage or role labels.
- Asked while a release has been chosen and is being planned, the chat agent's answer names that release and that planning is under way and agrees with the state the engine holds at that moment.
- During work the answer agrees with the state for the current release and its stage, the current task and its stage, the working agent and its action, and the roadmap; an answer contradicting that state fails naming the contradiction.
- The answers shown to the owner carry no unexplained internal stage or role labels; the wording is judged by review of the answer text the scenarios present.

### 6. The proof is deterministic, isolated and fails on regression
- Every scenario proving these behaviours has an outcome that is deterministic and can be verified reliably; when an outcome cannot be verified reliably the criterion is restated as one that can, and when that is not possible the scenario is removed with its justification recorded — no scenario is skipped.
- State is fully reset before each such scenario, or before a related group of scenarios, so that running order cannot change any outcome and a scenario alone gives the same result as the full set, with a reset cost proportionate to the goal it serves.
- No existing scenario or check is removed, skipped or weakened to make these scenarios pass; the only expectations updated are the screen expectations the delivered screen invalidates — the two rows directly below the input window, the live entries carrying the work's concrete actions, the one-page shortened diff with its truncation marker and the release's work history — and every other check of those scenarios stays in force unchanged in strength.
- A regression in any of these behaviours makes the project's real-terminal verification fail naming the behaviour that broke.
- Every scenario passes alone and inside the full set with state fully reset before it, and the recorded reset stays within the verification's stated time budget.
- Any criterion that could not be verified reliably is either restated as a reliably verifiable one or removed together with its justification recorded; no scenario is skipped or silently dropped.
- The project's own checks stay green, the new scenarios run as part of its real-terminal verification, and the description of that verification names the added scenarios — the rightness of that wording is judged by review of its text.

### 7. Every existing real-terminal scenario whose screen expectations the delivered screen invalidates is brought in line with it
- Every existing real-terminal scenario whose screen expectations the delivered screen invalidates — the startup identity, the labelled regions of the live screen and their colours, the placement and wording of the work-state rows, the movement of work, live progress, live activity, the bound on the startup history, the cleanliness of the frame and of the bottom of the screen after a resize, the responsiveness of typing, the presentation of a diff, selection and copy, and scrolling — expects the delivered screen wherever it reads the screen: the two rows directly below the input window where it judges the area beneath the input window, the one-page diff with its truncation marker where it judges a diff, and the delivered live entries and release history where it reads the main area; every other check each of those scenarios made stays in force unchanged in strength.
- The updated existing scenarios and the new scenarios pass together in one run of the project's real-terminal verification with the delivered screen on display, each passing alone and inside the full set; a run in which one of the updated existing scenarios still treats the delivered screen as a defect fails and names that scenario and the expectation it rejected.
- In the updated existing scenarios the verification's evidence shows the screen each scenario read with the two rows directly below the input window, the one-page shortened diff with its truncation marker, and the live entries of actions and the release's work history where that scenario reads them, and shows the scenario passing.
- Review of those updated existing scenarios shows every other check each of them carried still present and unchanged in strength — the labelled regions and their colours, the work-state rows, the bound on the startup history, resize cleanliness, typing responsiveness, diff presentation, selection and copy, and scrolling — and shows no other scenario or check removed, skipped or weakened.
- The updated existing scenarios and the new scenarios each pass alone and together in one run of the project's real-terminal verification with the delivered screen on display; a run in which one of them still treats the delivered screen as a defect fails and names that scenario and the expectation it rejected.

## End-to-end Scope

—

## Scope Boundaries

- Extending the project's real-terminal verification with scenarios that drive the installed Forgel Code client in a real terminal against a running engine and prove the five behaviours.
- Proving that a message sent while an agent works is taken up after the next completed single step at every stage — at minimum planning, requirements writing, coding, quality verification, review, release audit and release finalization — with those stages really driven.
- Proving the two-line block directly below the input window, the concrete task stage, the release stage from planning through audit and finalization, the finished and total task counts and the block's own live updating.
- Proving the main area with individual actions, diffs shortened to at most one page with a truncation marker and the history of work on the release.
- Proving the chat agent's answers about the live state while a release has been chosen and is being planned and while work runs, in plain words a user understands.
- Bringing every existing real-terminal scenario whose screen expectations the delivered screen invalidates in line with that screen — the two rows directly below the input window, the live entries with the work's concrete actions, the one-page shortened diff with its truncation marker and the release's work history — while every other check those scenarios make stays in force unchanged in strength.
- Making every such scenario deterministic, fully isolated by state reset, part of the project's real-terminal verification, and failing loudly on regression.
- Redesigning the work process, its stages, its gates or the release policy; the request asks for accurate reporting of them, not a different process.
- Delivering again the client and engine behaviours themselves, which other tasks of this release deliver; this task proves them in the real terminal.
- Re-opening already delivered terminal requirements such as typing latency, region colours, resize cleanliness, bounded startup history, question handling, slash commands or project modes; they stay in force and stay covered, and are not the subject of this task.
- Changing the client product or the library it ships with; both are used as the installed artefacts the run exercises.
- Adding a new repository, a new client surface or a new messaging channel.
- Adding or keeping any automated check that reads a documentation file; the wording of documentation is judged by review of its text.

## Risks

- The scenarios drive the installed client built from the sibling client product; if a delivered client behaviour is absent or differs at the time this task runs, the scenarios fail for a cause outside this change set, and the finding belongs to the owning client task rather than to this proof.
- Driving the engine through planning, verification, review, audit and finalization inside one terminal run requires those stages to be controlled deterministically; a stage that cannot be driven deterministically forces the criterion to be restated or the scenario removed with recorded justification rather than left unreliable.
- Real-terminal scenarios are sensitive to timing: observation windows, reveals and waits can become unreliable, which would breach the binding determinism rule and make the verification untrustworthy.
- Showing that a regression turns the verification red cannot be done by changing the client product from this task; the property must be demonstrable through the scenario's own judging conditions and the project's checks, and could otherwise be claimed without evidence.
- Adding scenarios lengthens an already heavy run, and a full reset between them can exceed the verification's stated time budget, which would call for a cheaper reset approach instead of accepting the cost.
- The chat agent's wording is generated by a model; with the external model supplied in the run, truthfulness and plain wording can only be proven as far as the recorded state and the presented answer allow, so that proof must be claimed honestly.
- The existing real-terminal scenarios hold screen expectations about the area below the input window, the whole live screen's labelled regions and their colours, the work-state rows, the frame and bottom of the screen after a resize, the presentation of a diff, selection and copy, scrolling, live activity and typing; if any of them is not brought in line with the screen this release delivers in this same change, the release's full real-terminal run fails on it and no other task of this release owns that change.
- Updating the screen expectations of existing scenarios can silently weaken them; the narrowing is only allowed to reach the expectations the delivered screen invalidates, and every other check of those scenarios has to be shown still present and unchanged in strength.

## Open Questions

- None.

## Assumptions

- The five behaviours are delivered by the other tasks of this release; this task proves them and does not deliver them, so a scenario that finds a behaviour missing fails instead of standing in for it.
- The two-line block below the input window, the live entries of actions, the one-page shortened diff with its truncation marker and the release's work history are delivered by other tasks of this release; in this task they are what the scenarios expect on the screen and what the existing scenarios whose screen expectations they invalidate are brought in line with.
- The new scenarios are given distinct names so they can be exercised on their own and together with the rest of the verification.
- One page of a diff means one visible page of the main area at the window size the run uses.
- The chat agent's answers come from the external model service, so correspondence with live state is proven by comparing the answer shown with the state the engine holds and the state given to the chat agent at that moment; the plainness of the wording is judged by review of the answer text the scenarios present.
- The run continues to work in the same isolated, disposable environment with its own real terminal emulator as the existing real-terminal scenarios, reaching the product through its real client path.
- Previously delivered terminal requirements — region colours, bounded startup history, typing latency, resize cleanliness, questions, slash commands and project modes — stay in force and stay covered by their existing scenarios, except that the screen expectations those scenarios hold about the area below the input window, the content of the main area, the presentation of a diff, selection and copy and scrolling are updated in this task to expect the screen this release delivers; no other check of theirs changes in strength.

## Related Documents

- FORGEL.md
- AGENTS.md
- environment.yaml
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification of the task proving the five live-visibility behaviours in the declared real-terminal end-to-end run.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages with integer indices, at most four acceptance criteria per package, and removed implementation detail from every behavioural field.
- 1.2.0 — reworded the risk about run length and state-reset cost so it carries no implementation verb.
- 1.3.0 — added the requirement, acceptance criteria, work package, assumption, constraint, risk and scope entry that bring the existing real-terminal scenarios whose screen expectations the two lines below the input window invalidate in line with the new screen without weakening their other checks, and listed those affected existing scenarios explicitly in the end-to-end scope.
- 1.4.0 — gave every work package a title, removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions, and moved the prohibition on automated checks that read a documentation file to constraints only.
- 1.5.0 — stated the work packages at the top level of the specification so every requirement and acceptance criterion sits in exactly one cohesive package of at most four acceptance criteria.
- 1.6.0 — widened the in-line update to exactly the affected existing scenario set named by the tasks that change the client screen (the two rows below the input window, the live entries of actions, the one-page shortened diff with its truncation marker and the release work history): rewrote requirement 20, added requirement 21 and acceptance criteria 18-20, enlarged the sole-exception constraint, widened the scope, outcome, problem, goal, assumption and risk to match, and set the end-to-end scope to exactly the same existing scenario set beside the new scenarios.
- 1.7.0 — stated the work packages as objects carrying a title, requirement indices and acceptance indices, so every index sits in exactly one package.


## Summary

Resolved the sole review blocking defect (unjustified test removal) and confirmed the task tests stay green.

What this retry addresses:
- The previous attempt renamed `FrameCleanTest.test_an_intact_frame_with_nothing_below_passes` to `test_an_intact_frame_with_the_two_line_block_below_passes` in `tests/test_client_terminal_behaviours.py`, because the delivered screen now requires the two-line live work block directly below the input frame: `clean_frame` accepts a frame only with the block beneath it and refuses a frame with nothing below it. The rename updated an expectation the delivered screen invalidates (spec FR-19/FR-21) and added stronger refusal cases (`test_a_frame_with_no_row_for_the_block_is_refused`, `test_a_frame_missing_the_second_block_row_is_refused`, `test_an_extra_row_below_the_block_is_refused`), but the removal was not recorded in `done.test_removals`, so the review gate failed it.
- This attempt records that removal as `replaced` with the replacement test named, so the reviewer sees the justification alongside the detected removal. No product or test code changed in this retry; the previous attempt's harness fixes and the task's delivered behaviour and real-terminal scenarios remain as committed.

Verification:
- Ran the task unit command (`python3 -m unittest tests.test_live_work_reporting tests.test_client_terminal_live_work tests.test_client_terminal_verify tests.test_daemon_event_stream tests.test_command_forwarding tests.test_client_terminal_behaviours tests.test_supervisor_routing tests.test_client_terminal_gate`): 176 tests passed, 0 failed, 0 skipped.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `environment.yaml`
- `src/forgel/client_cli.py`
- `src/forgel/event_stream.py`
- `src/forgel/forwarding.py`
- `src/forgel/work_state.py`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/run_release_session_e2e.py`
- `tests/e2e/terminal_driver.py`
- `tests/test_client_terminal_behaviours.py`
- `tests/test_client_terminal_gate.py`
- `tests/test_client_terminal_live_work.py`
- `tests/test_client_terminal_verify.py`
- `tests/test_daemon_event_stream.py`
- `tests/test_live_work_reporting.py`
- `tmp/diag_actions.py`
- `tmp/diag_bigdiff.py`
- `tmp/diag_block.py`
- `tmp/diag_daemonlog.py`
- `tmp/diag_e2e.py`
- `tmp/diag_history.py`
- `tmp/diag_journal.py`
- `tmp/diag_poll.py`
- `tmp/diag_screens.py`
- `tmp/diag_scroll.py`
- `tmp/diag_scroll2.py`

## Commands

- `["wc", "-l", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py", "tests/test_client_terminal_work_state.py", "tests/test_client_terminal_verify.py", "tests/test_client_terminal_gate.py", "tests/test_client_terminal_behaviours.py"]` → exit 2
- `["grep", "-rn", "run_client_terminal_e2e", "tests", "--include=*.py", "-l"]` → exit 0
- `["git", "log", "--oneline", "-30"]` → exit 0
- `["git", "show", "--stat", "d2131be8", "8c644d9d", "8716a836", "d5178354", "c06542de", "5f8e79d2"]` → exit 0
- `["find", "docs/program", "-maxdepth", "3", "-type", "f"]` → exit 0
- `["find", "docs/program", "-name", "*20261227174240*"]` → exit 0
- `["grep", "-n", "-E", "project|release|task|stage|line|below", "docs/program/agent/20261227174240_show-a-two-line-live-project-release-and.md"]` → exit 0
- `["grep", "-n", "-E", "\"project:|\"release:|\"task:|block_|block_project|block_release|block_stage|block_task|write_block|work_block", "docs/program/agent/20261227174240_show-a-two-line-live-project-release-and.md"]` → exit 0
- `["grep", "-n", "-E", "forgel_code/|work_feed|sdk", "docs/program/agent/20261227174240_show-a-two-line-live-project-release-and.md"]` → exit 0
- `["grep", "-n", "-E", "^    def |^def |^class ", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["grep", "-c", "history", "docs/program/agent/20261227174240_show-concrete-work-actions-one-page-diff.md"]` → exit 0
- `["grep", "-n", "-A", "40", "^## Summary", "docs/program/agent/20261227174240_show-concrete-work-actions-one-page-diff.md"]` → exit 0
- `["grep", "-n", "-A", "30", "^## Summary", "docs/program/agent/20261227174240_keep-a-sent-message-visible-until-the-wo.md", "docs/program/agent/20261227174240_take-a-queued-owner-message-at-every-sin.md", "docs/program/agent/20261227174240_report-the-concrete-task-stage-release-s.md", "docs/program/agent/20261227174240_answer-any-question-about-the-current-wo.md"]` → exit 0
- `["grep", "-n", "-E", "step_boundary|boundary|owner message|OwnerMessage|held|arm|step in progress|uptake", "tests/e2e/run_release_session_e2e.py"]` → exit 2
- `["grep", "-n", "-E", "^class |^def |^    def ", "tests/e2e/run_release_session_e2e.py"]` → exit 2
- `["grep", "-n", "-E", "^class |^    def ", "tests/e2e/terminal_driver.py"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261227174240_show-a-two-line-live-project-release-and.qa.md", "docs/program/agent/20261227174240_show-concrete-work-actions-one-page-diff.qa.md", "docs/program/agent/20261227174240_keep-a-sent-message-visible-until-the-wo.qa.md", "docs/program/agent/20261227174240_take-a-queued-owner-message-at-every-sin.qa.md", "docs/program/agent/20261227174240_report-the-concrete-task-stage-release-s.qa.md"]` → exit 0
- `["grep", "-n", "-E", "project|release|task|block|planning|coding", "docs/program/agent/20261227174240_show-a-two-line-live-project-release-and.qa.md"]` → exit 0
- `["grep", "-n", "-E", "below its bottom|below the input|bounded_history|resize_live|resize_cleanup|two rows|two-line|block", "docs/program/agent/20261227174240_show-a-two-line-live-project-release-and.qa.md"]` → exit 0
- `["grep", "-n", "-E", "project:|release:|task:|planning|coding|terminal-e2e", "docs/program/agent/20261227174240_show-concrete-work-actions-one-page-diff.qa.md", "docs/program/agent/20261227174240_keep-a-sent-message-visible-until-the-wo.qa.md", "docs/program/agent/20261227174240_take-a-queued-owner-message-at-every-sin.qa.md"]` → exit 0
- `["grep", "-n", "-o", "-E", "project: [^\u2502]{0,100}", "docs/program/agent/20261227174240_show-a-two-line-live-project-release-and.qa.md", "docs/program/agent/20261227174240_show-concrete-work-actions-one-page-diff.qa.md", "docs/program/agent/20261227174240_report-the-concrete-task-stage-release-s.qa.md", "docs/program/agent/20261227174240_take-a-queued-owner-message-at-every-sin.qa.md", "docs/program/agent/20261227174240_keep-a-sent-message-visible-until-the-wo.qa.md"]` → exit 0
- `["grep", "-n", "-E", "shortened|truncat|diff is|remaining|more lines|page|show the rest|whole diff", "docs/program/agent/20261227174240_show-concrete-work-actions-one-page-diff.qa.md"]` → exit 0
- `["grep", "-n", "Summary", "docs/program/agent/20261227174240_report-the-concrete-task-stage-release-s.md"]` → exit 0
- `["grep", "-n", "project:", "docs/program/agent/20261227174240_report-the-concrete-task-stage-release-s.qa.md"]` → exit 1
- `["grep", "-n", "-o", "-E", "(project|release|task): [^\u2502]{0,160}", "docs/program/agent/20261227174240_show-concrete-work-actions-one-page-diff.qa.md"]` → exit 0
- `["grep", "-n", "project", "docs/program/agent/20261227174240_keep-a-sent-message-visible-until-the-wo.qa.md"]` → exit 0
- `["grep", "-rn", "-E", "stage: (planning|execution|verification|review|audit|finalization)|\u00b7 (planning|execution|verification|audit|finalization)", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "-E", "whole diff|show more|more lines|shortened|truncat|remaining|rest of the (diff|change)|a page", "docs/program/agent/20261227174240_show-concrete-work-actions-one-page-diff.md", "docs/program/agent/20261227174240_show-concrete-work-actions-one-page-diff.qa.md", "docs/program/agent/20261227174240_show-concrete-work-actions-one-page-diff.review.md", "docs/program/specs/20261227174240_show-concrete-work-actions-one-page-diff.md"]` → exit 2
- `["env", "FORGEL_E2E_SCENARIOS=work_state", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,bounded_history,diff,select_and_copy,scrolling", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_screens.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=select_and_copy", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=enter_send", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_scroll.py", "message"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_scroll2.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_journal.py"]` → exit 0
- `["grep", "-rn", "serve the client operation", "docs/program/agent", "docs/program/specs", "docs/daemon-api.md", "docs/engine-behaviour.md"]` → exit 0
- `["git", "log", "--oneline", "-10", "--", "src/forgel/event_stream.py"]` → exit 0
- `["git", "log", "--oneline", "-10", "--", "src/forgel/progress.py"]` → exit 0
- `["git", "show", "--stat", "5deb3ad7"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_daemonlog.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_poll.py"]` → exit 0
- `["grep", "-rn", "def set_paused", "src/forgel/control.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_poll.py"]` → exit 0
- `["grep", "-n", "EVENTS_PATH", "src/forgel/daemon_http.py"]` → exit 0
- `["sed", "-n", "2870,2950p", "tests/e2e/run_daemon_api_e2e.py"]` → exit 2
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_daemonlog.py"]` → exit 0
- `["sed", "-n", "2895,2945p", "tests/e2e/run_daemon_api_e2e.py"]` → exit 2
- `["sed", "-n", "5350,5400p", "tests/e2e/run_daemon_api_e2e.py"]` → exit 2
- `["grep", "-rn", "\"tasks\"", "tests/e2e/run_daemon_api_e2e.py", "tests/test_daemon_event_stream.py", "tests/e2e/sdk_probe_client.py"]` → exit 2
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_journal.py"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["grep", "-rn", "prove-live-work-visibility", "docs/program/plans", "docs/program/releases"]` → exit 0
- `["grep", "-rn", "\"status\"", "docs/program/tasks"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_poll.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,work_state,screen_regions,bounded_history,work_movement", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_history.py", "30"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_history.py", "50"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_history.py", "30"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_history.py", "50"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=bounded_history", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=resize_live,resize_cleanup,diff,select_and_copy,scrolling,idle,resize,long_answer", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_bigdiff.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=live_progress,live_activity,in_flight_indicator", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_actions.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_block.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_block.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=oversized_diff", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=message_visibility", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["grep", "-n", "-A", "15", "def lines", "tests/e2e/terminal_driver.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["grep", "-n", "E2E_SCENARIOS\\|choose\\|scenario_selection\\|def main", "tests/e2e/run_release_session_e2e.py"]` → exit 2
- `["env", "FORGEL_E2E_SCENARIOS=owner_message_planning", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["grep", "-n", "set_session_project\\|session_project", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["grep", "-n", "def set_session_project\\|def set_session\\b", "src/forgel/session.py", "src/forgel/ledger.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["grep", "-n", "-A", "40", "def _dispatch_operation", "src/forgel/forwarding.py"]` → exit 0
- `["env", "DIAG_LOG=tmp/ops.log", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["head", "-n", "80", "tests/e2e/run_release_session_e2e.py"]` → exit 2
- `["grep", "-n", "_dispatch_operation\\|class DaemonRequestServer", "src/forgel/forwarding.py"]` → exit 0
- `["grep", "-n", "DIAG_LOG", "src/forgel/forwarding.py"]` → exit 0
- `["find", ".", "-name", "ops.log", "-maxdepth", "4"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_daemonlog.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=release_history_actions", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=release_history_actions", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=live_activity", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=live_activity", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["grep", "-n", "diag", "src/forgel/forwarding.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_live_work", "tests.test_client_terminal_gate", "tests.test_daemon_event_stream"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_live_work"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=live_activity", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-rn", "-E", "serial|ordered|A read is not ordered|not ordered", "tests/e2e/run_daemon_api_e2e.py", "tests/test_daemon_event_stream.py", "docs/daemon-api.md"]` → exit 2
- `["grep", "-rn", "-E", "ordered|serial|not ordered|read.*order", "tests/test_daemon_api.py", "tests/test_daemon.py", "tests/test_daemon_api_e2e.py", "tests/test_parallel_projects.py"]` → exit 0
- `["grep", "-n", "SUPERVISOR_OPERATIONS", "src/forgel/forwarding.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_coding", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_coding", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_live_work", "tests.test_client_terminal_gate", "tests.test_client_terminal_work_state", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_daemon_api_e2e"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_live_work", "tests.test_client_terminal_gate", "tests.test_client_terminal_verify", "tests.test_client_terminal_work_state", "tests.test_daemon_event_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_daemon_api", "tests.test_parallel_projects", "tests.test_daemon_questions_interrupt", "tests.test_owner_message_interruption", "tests.test_pending_messages"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects", "tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state,work_movement,other_project,folder_project,no_inheritance,project_command,live_progress,live_activity,in_flight_indicator,task_list,bounded_history,resize_live,long_line,typing,enter_send,empty_task_list,free_text,command,slash,hand_typed,ordinary_input,answer,details,markup,select_and_copy,diff,multi_line,paste,edit_line,edit_multi_line,long_answer,scrolling,idle,resize,resize_cleanup,interrupt,continuing,session_exit,question_pick,question_typed,question_multi,question_list,task_accept,task_send_back,remote_daemon", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=task_list,typing", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=typing", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=task_list,typing", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=typing", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=message_visibility,oversized_diff,release_history_actions,status_answers,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=oversized_diff", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=oversized_diff", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_live_work"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=oversized_diff", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=message_visibility,oversized_diff,release_history_actions,status_answers,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state,work_movement,other_project,folder_project,no_inheritance,project_command,live_progress,live_activity,in_flight_indicator,task_list,bounded_history,resize_live,long_line,typing,enter_send,empty_task_list,free_text,command,slash,hand_typed,ordinary_input,answer,details,markup,select_and_copy,diff,multi_line,paste,edit_line,edit_multi_line,long_answer,scrolling,idle,resize,resize_cleanup,interrupt,continuing,session_exit,question_pick,question_typed,question_multi,question_list,task_accept,task_send_back,remote_daemon,work_block_live", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["diff", "-u", "tmp/baseline/src/forgel/event_stream.py", "src/forgel/event_stream.py"]` → exit 1
- `["diff", "-u", "tmp/baseline/src/forgel/forwarding.py", "src/forgel/forwarding.py"]` → exit 1
- `["ls", ".venv/lib/python3.14/site-packages"]` → exit 0
- `["diff", "-u", "tmp/baseline/tests/test_daemon_event_stream.py", "tests/test_daemon_event_stream.py"]` → exit 1
- `["diff", "-q", "tmp/baseline/docs/daemon-api.md", "docs/daemon-api.md"]` → exit 2
- `["env", "FORGEL_E2E_SCENARIOS=folder_project", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=empty_task_list", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=folder_project", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["diff", "-u", "tmp/baseline/src/forgel/progress.py", "src/forgel/progress.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["diff", "-u", "tmp/baseline/src/forgel/event_stream.py", "src/forgel/event_stream.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_live_work_reporting"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["ls", "-l", "tmp/baseline/tests/test_live_work_reporting.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'src'); from forgel import work_state as w; print([w.stage_words('task',s,t) for s,t in [('execution','running'),('verification','running'),('review','review'),('planning','pending')]]); print([w.stage_words('release',s,t) for s,t in [('planning','planned'),('execution','running'),('verification','running'),('audit','running'),('finalization','finalizing')]])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_live_work_reporting", "tests.test_daemon", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_parallel_projects", "tests.test_owner_message_interruption", "tests.test_pending_messages", "tests.test_daemon_questions_interrupt"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_command_forwarding"]` → exit 1
- `["ls", "-l", "src/forgel/forwarding.py", "src/forgel/progress.py", "src/forgel/work_state.py", "src/forgel/event_stream.py", "src/forgel/client_cli.py", "src/forgel/preemption.py", "src/forgel/pending.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live,live_activity,message_visibility,pickup_coding,live_progress,release_history_actions,status_answers,oversized_diff", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["diff", "-u", "tmp/baseline/tests/e2e/terminal_driver.py", "tests/e2e/terminal_driver.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=project_command", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["diff", "-u", "tmp/baseline/src/forgel/preemption.py", "src/forgel/preemption.py"]` → exit 1
- `["diff", "-u", "tmp/baseline/src/forgel/daemon.py", "src/forgel/daemon.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingProtocolTest"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_planning", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=project_command,pickup_requirements,pickup_audit,pickup_finalization", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_requirements", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_requirements", "PYTHONPATH=src", "python3", "tmp/diag_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_requirements", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_requirements", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding", "tests.test_every_stage_owner_message_uptake", "tests.test_owner_message_interruption", "tests.test_pending_messages", "tests.test_daemon", "tests.test_daemon_api", "tests.test_parallel_projects", "tests.test_daemon_event_stream", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_client_terminal_gate", "tests.test_client_terminal_work_state", "tests.test_work_state"]` → exit 0
- `["diff", "-u", "tmp/baseline/tests/test_client_terminal_verify.py", "tests/test_client_terminal_verify.py"]` → exit 1
- `["diff", "-u", "tmp/baseline/environment.yaml", "environment.yaml"]` → exit 2
- `["grep", "-n", "fields = block_fields(work_block(screen)", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding"]` → exit 0
- `["grep", "-n", "End-to-end Scope", "-A", "20", "docs/program/specs/20261227174240_prove-live-work-visibility-step-level-pi.md"]` → exit 0
- `["ls", "-la", "docs/program"]` → exit 0
- `["ls", "-la", "."]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["grep", "-n", "-E", "\"e2e\"|status_answers|environment e2e|FORGEL_E2E_SCENARIOS", "docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json"]` → exit 0
- `["ls", "-l", "docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json", "docs/program/specs/20261227174240_prove-live-work-visibility-step-level-pi.md"]` → exit 0
- `["grep", "-n", "-E", "\"e2e\"|scenarios", "docs/program/specs/20261227174240_prove-live-work-visibility-step-level-pi.md"]` → exit 0
- `["ls", "-la", "tmp", "--hide=baseline", "--hide=forgel-e2e"]` → exit 1
- `["grep", "-n", "-E", "^tmp/?$|^tmp/|/tmp/", ".gitignore"]` → exit 0
- `["grep", "-n", "-E", "FORGEL_E2E_SCENARIOS|def main|SCENARIO|scenarios", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["python3", "-c", "import sys; sys.path.insert(0,'src'); from forgel.environment import load_environment; from forgel.layout import ProjectLayout; env=load_environment(ProjectLayout.detect('.')); cmd=[c for c in env.commands('e2e') if 'run_client_terminal_e2e.py' in c][0]; print(len(env.scenarios(cmd))); print(','.join(env.scenarios(cmd)))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_state", "tests.test_client_terminal_work_state", "tests.test_client_terminal_gate", "tests.test_every_stage_owner_message_uptake"]` → exit 0
- `["diff", "-rq", "tmp/baseline/src", "src"]` → exit 1
- `["diff", "-rq", "tmp/baseline/tests", "tests"]` → exit 1
- `["diff", "-q", "tmp/baseline/pyproject.toml", "pyproject.toml"]` → exit 1
- `["python3", "-m", "json.tool", "docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_coding", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-n", "tmp", ".gitignore"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tmp/diag_pickup_coding.py"]` → exit 0
- `["grep", "-n", "-E", "TERMINAL_RELEASE_STATUSES|\"ready\"|'ready'|\"audited\"|\"tagged\"", "src/forgel/release_train.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_coding", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_coding", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=message_visibility,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization,work_block_live,oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding"]` → exit 0
- `["grep", "-n", "FORGEL_E2E_SCENARIOS", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["diff", "-rq", "tmp/baseline/src", "src"]` → exit 1
- `["diff", "-rq", "tmp/baseline/tests", "tests"]` → exit 1
- `["diff", "-q", "tmp/baseline/environment.yaml", "environment.yaml"]` → exit 2
- `["diff", "-q", "tmp/baseline/docs/daemon-api.md", "docs/daemon-api.md"]` → exit 2
- `["diff", "-q", "tmp/baseline/tests/e2e/README.md", "tests/e2e/README.md"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_supervisor_routing", "tests.test_client_terminal_behaviours"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_behaviours.FrameCleanTest", "-v"]` → exit 1
- `["diff", "-u", "tmp/baseline/src/forgel/forwarding.py", "src/forgel/forwarding.py"]` → exit 1
- `["diff", "-u", "tmp/baseline/tests/test_client_terminal_behaviours.py", "tests/test_client_terminal_behaviours.py"]` → exit 0
- `["diff", "-u", "tmp/baseline/tests/test_supervisor_routing.py", "tests/test_supervisor_routing.py"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_supervisor_routing", "tests.test_client_terminal_behaviours"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding"]` → exit 0
- `["ls", "-1", "tmp"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects", "tests.test_every_stage_owner_message_uptake", "tests.test_client_terminal_gate", "tests.test_client_terminal_work_state", "tests.test_work_state"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'src'); from forgel.environment import load_environment; from forgel.layout import ProjectLayout; env=load_environment(ProjectLayout.detect('.')); cmd=[c for c in env.commands('e2e') if 'run_client_terminal_e2e.py' in c][0]; s=list(env.scenarios(cmd)); print(len(s)); print(','.join(s))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state,work_movement,other_project,folder_project,no_inheritance,project_command,live_progress,live_activity,in_flight_indicator,task_list,bounded_history,resize_live,long_line,typing,enter_send,empty_task_list,free_text,command,slash,hand_typed,ordinary_input,answer,details,markup,select_and_copy,diff,multi_line,paste,edit_line,edit_multi_line,long_answer,scrolling,idle,resize,resize_cleanup,interrupt,continuing,session_exit,question_pick,question_typed,question_multi,question_list,task_accept,task_send_back,remote_daemon,message_visibility,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization,work_block_live,oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_coding", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["diff", "-u", "tmp/baseline/tests/e2e/run_client_terminal_e2e.py", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=pickup_coding,pickup_planning,pickup_requirements,pickup_quality,pickup_review,pickup_audit,pickup_finalization", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=pickup_coding,pickup_planning", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=message_visibility,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization,work_block_live,oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=work_block_live", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=message_visibility,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization,work_block_live,oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state,work_movement,other_project,folder_project,no_inheritance,project_command,live_progress,live_activity,in_flight_indicator,task_list,bounded_history,resize_live,long_line,typing,enter_send,empty_task_list,free_text,command,slash,hand_typed,ordinary_input,answer,details,markup,select_and_copy,diff,multi_line,paste,edit_line,edit_multi_line,long_answer,scrolling,idle,resize,resize_cleanup,interrupt,continuing,session_exit,question_pick,question_typed,question_multi,question_list,task_accept,task_send_back,remote_daemon,message_visibility,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization,work_block_live,oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=in_flight_indicator", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=in_flight_indicator", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=in_flight_indicator", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_behaviours.FrameCleanTest", "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work", "tests.test_every_stage_owner_message_uptake", "tests.test_owner_message_interruption", "tests.test_pending_messages"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state,work_movement,other_project,folder_project,no_inheritance,project_command,live_progress,live_activity,in_flight_indicator,task_list,bounded_history,resize_live,long_line,typing,enter_send,empty_task_list,free_text,command,slash,hand_typed,ordinary_input,answer,details,markup,select_and_copy,diff,multi_line,paste,edit_line,edit_multi_line,long_answer,scrolling,idle,resize,resize_cleanup,interrupt,continuing,session_exit,question_pick,question_typed,question_multi,question_list,task_accept,task_send_back,remote_daemon,message_visibility,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization,work_block_live,oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=in_flight_indicator", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=in_flight_indicator", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=in_flight_indicator", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state,work_movement,other_project,folder_project,no_inheritance,project_command,live_progress,live_activity,in_flight_indicator,task_list,bounded_history,resize_live,long_line,typing,enter_send,empty_task_list,free_text,command,slash,hand_typed,ordinary_input,answer,details,markup,select_and_copy,diff,multi_line,paste,edit_line,edit_multi_line,long_answer,scrolling,idle,resize,resize_cleanup,interrupt,continuing,session_exit,question_pick,question_typed,question_multi,question_list,task_accept,task_send_back,remote_daemon,message_visibility,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization,work_block_live,oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["ls", "-1", "tmp"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing"]` → exit 0
- `["grep", "-rn", "connectable", "tests", "src"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state,work_movement,other_project,folder_project,no_inheritance,project_command,live_progress,live_activity,in_flight_indicator,task_list,bounded_history,resize_live,long_line,typing,enter_send,empty_task_list,free_text,command,slash,hand_typed,ordinary_input,answer,details,markup,select_and_copy,diff,multi_line,paste,edit_line,edit_multi_line,long_answer,scrolling,idle,resize,resize_cleanup,interrupt,continuing,session_exit,question_pick,question_typed,question_multi,question_list,task_accept,task_send_back,remote_daemon,message_visibility,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization,work_block_live,oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state,work_movement,other_project,folder_project,no_inheritance,project_command,live_progress,live_activity,in_flight_indicator,task_list,bounded_history,resize_live,long_line,typing,enter_send,empty_task_list,free_text,command,slash,hand_typed,ordinary_input,answer,details,markup,select_and_copy,diff,multi_line,paste,edit_line,edit_multi_line,long_answer,scrolling,idle,resize,resize_cleanup,interrupt,continuing,session_exit,question_pick,question_typed,question_multi,question_list,task_accept,task_send_back,remote_daemon,message_visibility,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization,work_block_live,oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["diff", "-u", "tmp/baseline/tests/e2e/run_client_terminal_e2e.py", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=idle", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=in_flight_indicator", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=in_flight_indicator", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=in_flight_indicator,idle", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state,work_movement,other_project,folder_project,no_inheritance,project_command,live_progress,live_activity,in_flight_indicator,task_list,bounded_history,resize_live,long_line,typing,enter_send,empty_task_list,free_text,command,slash,hand_typed,ordinary_input,answer,details,markup,select_and_copy,diff,multi_line,paste,edit_line,edit_multi_line,long_answer,scrolling,idle,resize,resize_cleanup,interrupt,continuing,session_exit,question_pick,question_typed,question_multi,question_list,task_accept,task_send_back,remote_daemon,message_visibility,pickup_planning,pickup_requirements,pickup_coding,pickup_quality,pickup_review,pickup_audit,pickup_finalization,work_block_live,oversized_diff,release_history_actions,status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_gate"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate"]` → exit 0

## Final Test Output

```
running tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live", "type": "test_start"}
passed tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live (0.313s)
FORGEL_TEST_EVENT {"duration": 0.313278, "status": "passed", "test": "tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ClientStatusStagesTest.test_a_working_task_reports_its_concrete_stage_and_an_idle_task_none", "type": "test_start"}
running tests.test_live_work_reporting.ClientStatusStagesTest.test_a_working_task_reports_its_concrete_stage_and_an_idle_task_none
passed tests.test_live_work_reporting.ClientStatusStagesTest.test_a_working_task_reports_its_concrete_stage_and_an_idle_task_none (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025826, "status": "passed", "test": "tests.test_live_work_reporting.ClientStatusStagesTest.test_a_working_task_reports_its_concrete_stage_and_an_idle_task_none", "type": "test_finish"}
running tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_each_concrete_stage_from_planning_to_finalization
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_each_concrete_stage_from_planning_to_finalization", "type": "test_start"}
passed tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_each_concrete_stage_from_planning_to_finalization (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021527, "status": "passed", "test": "tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_each_concrete_stage_from_planning_to_finalization", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework", "type": "test_start"}
running tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework
passed tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework (0.157s)
FORGEL_TEST_EVENT {"duration": 0.156506, "status": "passed", "test": "tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life", "type": "test_start"}
running tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life
passed tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life (0.348s)
FORGEL_TEST_EVENT {"duration": 0.348123, "status": "passed", "test": "tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life", "type": "test_finish"}
running tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage", "type": "test_start"}
passed tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041318, "status": "passed", "test": "tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history", "type": "test_start"}
running tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history
passed tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history (0.020s)
FORGEL_TEST_EVENT {"duration": 0.01968, "status": "passed", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history", "type": "test_finish"}
running tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history", "type": "test_start"}
passed tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022007, "status": "passed", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work", "type": "test_start"}
running tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work
passed tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work (0.029s)
FORGEL_TEST_EVENT {"duration": 0.028909, "status": "passed", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.StreamProjectNameTest.test_every_stream_frame_names_its_project", "type": "test_start"}
running tests.test_live_work_reporting.StreamProjectNameTest.test_every_stream_frame_names_its_project
passed tests.test_live_work_reporting.StreamProjectNameTest.test_every_stream_frame_names_its_project (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011327, "status": "passed", "test": "tests.test_live_work_reporting.StreamProjectNameTest.test_every_stream_frame_names_its_project", "type": "test_finish"}
running tests.test_client_terminal_live_work.AnswerReadingTest.test_no_answer_section_is_an_empty_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.AnswerReadingTest.test_no_answer_section_is_an_empty_answer", "type": "test_start"}
passed tests.test_client_terminal_live_work.AnswerReadingTest.test_no_answer_section_is_an_empty_answer (0.000s)
running tests.test_client_terminal_live_work.AnswerReadingTest.test_the_answer_keeps_paragraphs_and_bullets_until_the_live_rows
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.AnswerReadingTest.test_no_answer_section_is_an_empty_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.AnswerReadingTest.test_the_answer_keeps_paragraphs_and_bullets_until_the_live_rows", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.AnswerReadingTest.test_the_answer_keeps_paragraphs_and_bullets_until_the_live_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_a_block_without_a_release_or_task_is_read_plainly", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_a_block_without_a_release_or_task_is_read_plainly", "type": "test_finish"}
passed tests.test_client_terminal_live_work.AnswerReadingTest.test_the_answer_keeps_paragraphs_and_bullets_until_the_live_rows (0.000s)
running tests.test_client_terminal_live_work.BlockParsingTest.test_a_block_without_a_release_or_task_is_read_plainly
passed tests.test_client_terminal_live_work.BlockParsingTest.test_a_block_without_a_release_or_task_is_read_plainly (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_a_missing_or_extra_row_below_the_frame_is_refused", "type": "test_start"}
running tests.test_client_terminal_live_work.BlockParsingTest.test_a_missing_or_extra_row_below_the_frame_is_refused
passed tests.test_client_terminal_live_work.BlockParsingTest.test_a_missing_or_extra_row_below_the_frame_is_refused (0.000s)
running tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_reads_project_release_stage_counts_task_and_stage
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_a_missing_or_extra_row_below_the_frame_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_reads_project_release_stage_counts_task_and_stage", "type": "test_start"}
passed tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_reads_project_release_stage_counts_task_and_stage (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000174, "status": "passed", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_reads_project_release_stage_counts_task_and_stage", "type": "test_finish"}
running tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_sits_exactly_two_rows_below_the_input_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_sits_exactly_two_rows_below_the_input_frame", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_sits_exactly_two_rows_below_the_input_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_a_shortened_diff_reports_its_marker_and_hint", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_a_shortened_diff_reports_its_marker_and_hint", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_an_expanded_diff_has_no_shortening_marker", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_an_expanded_diff_has_no_shortening_marker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_the_latest_rendering_decides_the_diff_state", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_the_latest_rendering_decides_the_diff_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.FrameBlockTest.test_a_clean_frame_carries_the_two_line_block_below_it", "type": "test_start"}
passed tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_sits_exactly_two_rows_below_the_input_frame (0.000s)
running tests.test_client_terminal_live_work.DiffReadingTest.test_a_shortened_diff_reports_its_marker_and_hint
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.FrameBlockTest.test_a_clean_frame_carries_the_two_line_block_below_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.FrameBlockTest.test_a_frame_without_the_block_is_not_clean", "type": "test_start"}
passed tests.test_client_terminal_live_work.DiffReadingTest.test_a_shortened_diff_reports_its_marker_and_hint (0.000s)
running tests.test_client_terminal_live_work.DiffReadingTest.test_an_expanded_diff_has_no_shortening_marker
passed tests.test_client_terminal_live_work.DiffReadingTest.test_an_expanded_diff_has_no_shortening_marker (0.000s)
running tests.test_client_terminal_live_work.DiffReadingTest.test_the_latest_rendering_decides_the_diff_state
passed tests.test_client_terminal_live_work.DiffReadingTest.test_the_latest_rendering_decides_the_diff_state (0.000s)
running tests.test_client_terminal_live_work.FrameBlockTest.test_a_clean_frame_carries_the_two_line_block_below_it
passed tests.test_client_terminal_live_work.FrameBlockTest.test_a_clean_frame_carries_the_two_line_block_below_it (0.000s)
running tests.test_client_terminal_live_work.FrameBlockTest.test_a_frame_without_the_block_is_not_clean
passed tests.test_client_terminal_live_work.FrameBlockTest.test_a_frame_without_the_block_is_not_clean (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.FrameBlockTest.test_a_frame_without_the_block_is_not_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.PassiveRefreshReadTest.test_state_refresh_reads_are_not_recorded_as_work_actions", "type": "test_start"}
running tests.test_client_terminal_live_work.PassiveRefreshReadTest.test_state_refresh_reads_are_not_recorded_as_work_actions
passed tests.test_client_terminal_live_work.PassiveRefreshReadTest.test_state_refresh_reads_are_not_recorded_as_work_actions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000801, "status": "passed", "test": "tests.test_client_terminal_live_work.PassiveRefreshReadTest.test_state_refresh_reads_are_not_recorded_as_work_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.ReleaseHistoryReadingTest.test_release_and_task_transitions_and_actions_are_history", "type": "test_start"}
running tests.test_client_terminal_live_work.ReleaseHistoryReadingTest.test_release_and_task_transitions_and_actions_are_history
passed tests.test_client_terminal_live_work.ReleaseHistoryReadingTest.test_release_and_task_transitions_and_actions_are_history (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000148, "status": "passed", "test": "tests.test_client_terminal_live_work.ReleaseHistoryReadingTest.test_release_and_task_transitions_and_actions_are_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.StateAnswerTextTest.test_the_answer_text_is_the_live_state_block_the_engine_gave", "type": "test_start"}
running tests.test_client_terminal_live_work.StateAnswerTextTest.test_the_answer_text_is_the_live_state_block_the_engine_gave
passed tests.test_client_terminal_live_work.StateAnswerTextTest.test_the_answer_text_is_the_live_state_block_the_engine_gave (0.000s)
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.StateAnswerTextTest.test_the_answer_text_is_the_live_state_block_the_engine_gave", "type": "test_finish"}
running tests.test_client_terminal_verify.EngineTaskPayloadTest.test_the_task_payload_carries_release_and_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.EngineTaskPayloadTest.test_the_task_payload_carries_release_and_requirements", "type": "test_start"}
passed tests.test_client_terminal_verify.EngineTaskPayloadTest.test_the_task_payload_carries_release_and_requirements (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001546, "status": "passed", "test": "tests.test_client_terminal_verify.EngineTaskPayloadTest.test_the_task_payload_carries_release_and_requirements", "type": "test_finish"}
running tests.test_client_terminal_verify.HelperTest.test_action_entries_hold_a_tool_and_its_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_action_entries_hold_a_tool_and_its_result", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_action_entries_hold_a_tool_and_its_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_detail_sections_read_one_task_only", "type": "test_start"}
passed tests.test_client_terminal_verify.HelperTest.test_action_entries_hold_a_tool_and_its_result (0.000s)
running tests.test_client_terminal_verify.HelperTest.test_detail_sections_read_one_task_only
passed tests.test_client_terminal_verify.HelperTest.test_detail_sections_read_one_task_only (0.000s)
running tests.test_client_terminal_verify.HelperTest.test_indicator_text_reads_the_current_action_and_absent_is_empty
passed tests.test_client_terminal_verify.HelperTest.test_indicator_text_reads_the_current_action_and_absent_is_empty (0.000s)
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_detail_sections_read_one_task_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_indicator_text_reads_the_current_action_and_absent_is_empty", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_indicator_text_reads_the_current_action_and_absent_is_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_single_input_frame_rejects_a_second_border", "type": "test_start"}
running tests.test_client_terminal_verify.HelperTest.test_single_input_frame_rejects_a_second_border
passed tests.test_client_terminal_verify.HelperTest.test_single_input_frame_rejects_a_second_border (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00018, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_single_input_frame_rejects_a_second_border", "type": "test_finish"}
running tests.test_client_terminal_verify.HelperTest.test_task_entries_parse_compact_list_rows
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_task_entries_parse_compact_list_rows", "type": "test_start"}
passed tests.test_client_terminal_verify.HelperTest.test_task_entries_parse_compact_list_rows (0.000s)
running tests.test_client_terminal_verify.HelperTest.test_transition_rows_keep_only_arrow_entries
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_task_entries_parse_compact_list_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_transition_rows_keep_only_arrow_entries", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_transition_rows_keep_only_arrow_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_visible_history_bound_rejects_a_flooded_screen", "type": "test_start"}
passed tests.test_client_terminal_verify.HelperTest.test_transition_rows_keep_only_arrow_entries (0.000s)
running tests.test_client_terminal_verify.HelperTest.test_visible_history_bound_rejects_a_flooded_screen
passed tests.test_client_terminal_verify.HelperTest.test_visible_history_bound_rejects_a_flooded_screen (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000235, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_visible_history_bound_rejects_a_flooded_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_reader_never_breaks_a_step_report", "type": "test_start"}
running tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_reader_never_breaks_a_step_report
passed tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_reader_never_breaks_a_step_report (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000225, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_reader_never_breaks_a_step_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_step_observer_never_stops_the_work", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_step_observer_never_stops_the_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_concurrent_sources_pair_each_step_with_its_own_start", "type": "test_start"}
running tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_step_observer_never_stops_the_work
passed tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_step_observer_never_stops_the_work (0.000s)
running tests.test_client_terminal_verify.RequestActivityTest.test_concurrent_sources_pair_each_step_with_its_own_start
passed tests.test_client_terminal_verify.RequestActivityTest.test_concurrent_sources_pair_each_step_with_its_own_start (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000326, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_concurrent_sources_pair_each_step_with_its_own_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_step_events_print_the_start_and_result_of_an_action", "type": "test_start"}
running tests.test_client_terminal_verify.RequestActivityTest.test_step_events_print_the_start_and_result_of_an_action
passed tests.test_client_terminal_verify.RequestActivityTest.test_step_events_print_the_start_and_result_of_an_action (0.000s)
running tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_reports_a_stage_change
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_step_events_print_the_start_and_result_of_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_reports_a_stage_change", "type": "test_start"}
passed tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_reports_a_stage_change (0.001s)
running tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_stop_event_keeps_thread_methods
FORGEL_TEST_EVENT {"duration": 0.000761, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_reports_a_stage_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_stop_event_keeps_thread_methods", "type": "test_start"}
passed tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_stop_event_keeps_thread_methods (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000597, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_stop_event_keeps_thread_methods", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_survives_a_failing_read_and_report", "type": "test_start"}
running tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_survives_a_failing_read_and_report
passed tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_survives_a_failing_read_and_report (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001335, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_survives_a_failing_read_and_report", "type": "test_finish"}
running tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failed_runtime_operation_reports_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failed_runtime_operation_reports_failed", "type": "test_start"}
passed tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failed_runtime_operation_reports_failed (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048879, "status": "passed", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failed_runtime_operation_reports_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failing_step_reporter_never_changes_the_work", "type": "test_start"}
running tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failing_step_reporter_never_changes_the_work
passed tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failing_step_reporter_never_changes_the_work (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051161, "status": "passed", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failing_step_reporter_never_changes_the_work", "type": "test_finish"}
running tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_each_runtime_operation_reports_running_then_completed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_each_runtime_operation_reports_running_then_completed", "type": "test_start"}
passed tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_each_runtime_operation_reports_running_then_completed (0.125s)
FORGEL_TEST_EVENT {"duration": 0.124707, "status": "passed", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_each_runtime_operation_reports_running_then_completed", "type": "test_finish"}
running tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_new_and_previous_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_new_and_previous_scenarios_are_declared", "type": "test_start"}
passed tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_new_and_previous_scenarios_are_declared (0.002s)
running tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_removed_no_project_scenarios_are_not_declared
FORGEL_TEST_EVENT {"duration": 0.001796, "status": "passed", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_new_and_previous_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_removed_no_project_scenarios_are_not_declared", "type": "test_start"}
passed tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_removed_no_project_scenarios_are_not_declared (0.001s)
running tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_requirements_marker_names_the_task
FORGEL_TEST_EVENT {"duration": 0.00138, "status": "passed", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_removed_no_project_scenarios_are_not_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_requirements_marker_names_the_task", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_requirements_marker_names_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_start"}
passed tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_requirements_marker_names_the_task (0.000s)
running tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest
passed tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001253, "status": "passed", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_start"}
running tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers
passed tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers (0.043s)
FORGEL_TEST_EVENT {"duration": 0.04287, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_finish"}
running tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_start"}
passed tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01791, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_start"}
running tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion
passed tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion (0.500s)
FORGEL_TEST_EVENT {"duration": 0.500276, "status": "passed", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_finish"}
running tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_start"}
passed tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every (0.905s)
FORGEL_TEST_EVENT {"duration": 0.904864, "status": "passed", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_finish"}
running tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_start"}
passed tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events (0.311s)
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events
FORGEL_TEST_EVENT {"duration": 0.311375, "status": "passed", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_start"}
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events (0.304s)
FORGEL_TEST_EVENT {"duration": 0.304481, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client (0.503s)
FORGEL_TEST_EVENT {"duration": 0.502944, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running (0.511s)
FORGEL_TEST_EVENT {"duration": 0.510502, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_finish"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_start"}
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly (0.170s)
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream
FORGEL_TEST_EVENT {"duration": 0.170099, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_start"}
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream (0.470s)
FORGEL_TEST_EVENT {"duration": 0.470182, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (1.134s)
FORGEL_TEST_EVENT {"duration": 1.134177, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (1.488s)
FORGEL_TEST_EVENT {"duration": 1.487876, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (1.170s)
FORGEL_TEST_EVENT {"duration": 1.170355, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (3.198s)
FORGEL_TEST_EVENT {"duration": 3.197621, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (1.972s)
FORGEL_TEST_EVENT {"duration": 1.972448, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (3.403s)
FORGEL_TEST_EVENT {"duration": 3.402718, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (27.549s)
FORGEL_TEST_EVENT {"duration": 27.548596, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (2.244s)
FORGEL_TEST_EVENT {"duration": 2.243941, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.001s)
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
FORGEL_TEST_EVENT {"duration": 0.001056, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.622s)
FORGEL_TEST_EVENT {"duration": 0.621575, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.539s)
FORGEL_TEST_EVENT {"duration": 0.538759, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.290s)
FORGEL_TEST_EVENT {"duration": 0.290304, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.656s)
FORGEL_TEST_EVENT {"duration": 2.656039, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.047s)
FORGEL_TEST_EVENT {"duration": 0.047191, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.011s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
FORGEL_TEST_EVENT {"duration": 0.010979, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.018s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
FORGEL_TEST_EVENT {"duration": 0.018349, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (1.590s)
FORGEL_TEST_EVENT {"duration": 1.589572, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.108s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
FORGEL_TEST_EVENT {"duration": 0.107805, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (2.261s)
FORGEL_TEST_EVENT {"duration": 2.261339, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.221s)
FORGEL_TEST_EVENT {"duration": 0.220757, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.081s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
FORGEL_TEST_EVENT {"duration": 0.081133, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023911, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016476, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.406s)
FORGEL_TEST_EVENT {"duration": 0.405739, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
running tests.test_client_terminal_behaviours.ComposedTextTest.test_a_typing_marker_lands_where_the_caret_was
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_a_typing_marker_lands_where_the_caret_was", "type": "test_start"}
passed tests.test_client_terminal_behaviours.ComposedTextTest.test_a_typing_marker_lands_where_the_caret_was (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000131, "status": "passed", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_a_typing_marker_lands_where_the_caret_was", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_the_border_and_the_prompt_are_not_part_of_the_message", "type": "test_start"}
running tests.test_client_terminal_behaviours.ComposedTextTest.test_the_border_and_the_prompt_are_not_part_of_the_message
passed tests.test_client_terminal_behaviours.ComposedTextTest.test_the_border_and_the_prompt_are_not_part_of_the_message (0.000s)
running tests.test_client_terminal_behaviours.ComposedTextTest.test_the_wrapped_rows_are_the_message_the_owner_typed
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_the_border_and_the_prompt_are_not_part_of_the_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_the_wrapped_rows_are_the_message_the_owner_typed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_the_wrapped_rows_are_the_message_the_owner_typed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_every_project_is_drawn", "type": "test_start"}
passed tests.test_client_terminal_behaviours.ComposedTextTest.test_the_wrapped_rows_are_the_message_the_owner_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_every_project_is_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_the_work_area_is_drawn", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_the_work_area_is_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_screen_before_the_work_is_drawn_is_not_the_first_screen", "type": "test_start"}
running tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_every_project_is_drawn
passed tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_every_project_is_drawn (0.000s)
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_screen_before_the_work_is_drawn_is_not_the_first_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_statement_that_no_project_is_set_alone_is_not_drawn", "type": "test_start"}
running tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_the_work_area_is_drawn
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_statement_that_no_project_is_set_alone_is_not_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_finished_code_block_is_not_a_frame_fragment", "type": "test_start"}
passed tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_the_work_area_is_drawn (0.000s)
running tests.test_client_terminal_behaviours.FirstFrameTest.test_a_screen_before_the_work_is_drawn_is_not_the_first_screen
passed tests.test_client_terminal_behaviours.FirstFrameTest.test_a_screen_before_the_work_is_drawn_is_not_the_first_screen (0.000s)
running tests.test_client_terminal_behaviours.FirstFrameTest.test_a_statement_that_no_project_is_set_alone_is_not_drawn
passed tests.test_client_terminal_behaviours.FirstFrameTest.test_a_statement_that_no_project_is_set_alone_is_not_drawn (0.000s)
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_finished_code_block_is_not_a_frame_fragment
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_finished_code_block_is_not_a_frame_fragment (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_finished_code_block_is_not_a_frame_fragment", "type": "test_finish"}
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_missing_the_second_block_row_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_missing_the_second_block_row_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_missing_the_second_block_row_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_with_no_row_for_the_block_is_refused", "type": "test_start"}
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_missing_the_second_block_row_is_refused (0.000s)
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_with_no_row_for_the_block_is_refused
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_with_no_row_for_the_block_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_with_no_row_for_the_block_is_refused", "type": "test_finish"}
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_labelled_state_rule_is_not_a_frame_fragment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_labelled_state_rule_is_not_a_frame_fragment", "type": "test_start"}
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_labelled_state_rule_is_not_a_frame_fragment (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_labelled_state_rule_is_not_a_frame_fragment", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_leftover_rule_below_the_frame_is_stray", "type": "test_start"}
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_leftover_rule_below_the_frame_is_stray
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_leftover_rule_below_the_frame_is_stray (0.000s)
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_missing_frame_fails
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_leftover_rule_below_the_frame_is_stray", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_missing_frame_fails", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_missing_frame_fails", "type": "test_finish"}
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_missing_frame_fails (0.000s)
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_side_character_below_the_frame_is_stray
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_side_character_below_the_frame_is_stray", "type": "test_start"}
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_side_character_below_the_frame_is_stray (0.000s)
running tests.test_client_terminal_behaviours.FrameCleanTest.test_an_extra_row_below_the_block_is_refused
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_side_character_below_the_frame_is_stray", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_an_extra_row_below_the_block_is_refused", "type": "test_start"}
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_an_extra_row_below_the_block_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_an_extra_row_below_the_block_is_refused", "type": "test_finish"}
running tests.test_client_terminal_behaviours.FrameCleanTest.test_an_intact_frame_with_the_two_line_block_below_passes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_an_intact_frame_with_the_two_line_block_below_passes", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_an_intact_frame_with_the_two_line_block_below_passes", "type": "test_finish"}
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_an_intact_frame_with_the_two_line_block_below_passes (0.000s)
running tests.test_client_terminal_behaviours.LiveStateTest.test_a_screen_without_an_input_window_states_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_screen_without_an_input_window_states_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_screen_without_an_input_window_states_nothing", "type": "test_finish"}
passed tests.test_client_terminal_behaviours.LiveStateTest.test_a_screen_without_an_input_window_states_nothing (0.000s)
running tests.test_client_terminal_behaviours.LiveStateTest.test_a_session_that_is_working_says_so_in_its_live_area
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_session_that_is_working_says_so_in_its_live_area", "type": "test_start"}
passed tests.test_client_terminal_behaviours.LiveStateTest.test_a_session_that_is_working_says_so_in_its_live_area (0.000s)
running tests.test_client_terminal_behaviours.LiveStateTest.test_a_state_left_in_the_dialogue_is_not_the_live_state
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_session_that_is_working_says_so_in_its_live_area", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_state_left_in_the_dialogue_is_not_the_live_state", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_state_left_in_the_dialogue_is_not_the_live_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_the_live_area_state_is_the_one_the_session_holds", "type": "test_start"}
passed tests.test_client_terminal_behaviours.LiveStateTest.test_a_state_left_in_the_dialogue_is_not_the_live_state (0.000s)
running tests.test_client_terminal_behaviours.LiveStateTest.test_the_live_area_state_is_the_one_the_session_holds
passed tests.test_client_terminal_behaviours.LiveStateTest.test_the_live_area_state_is_the_one_the_session_holds (0.000s)
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_folder_derived_project_is_recognised
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_the_live_area_state_is_the_one_the_session_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_folder_derived_project_is_recognised", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_folder_derived_project_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_row_that_states_no_source_states_none", "type": "test_start"}
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_folder_derived_project_is_recognised (0.000s)
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_row_that_states_no_source_states_none
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_row_that_states_no_source_states_none (0.000s)
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_row_that_states_no_source_states_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_statement_of_no_project_is_not_an_origin", "type": "test_start"}
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_statement_of_no_project_is_not_an_origin
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_statement_of_no_project_is_not_an_origin (0.000s)
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_engine_source_is_still_read_so_the_gate_can_refuse_it
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_statement_of_no_project_is_not_an_origin", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_engine_source_is_still_read_so_the_gate_can_refuse_it", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_engine_source_is_still_read_so_the_gate_can_refuse_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_inherited_row_is_not_read_as_a_folder_row", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_inherited_row_is_not_read_as_a_folder_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_the_owner_s_own_selection_is_recognised", "type": "test_start"}
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_engine_source_is_still_read_so_the_gate_can_refuse_it (0.000s)
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_inherited_row_is_not_read_as_a_folder_row
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_inherited_row_is_not_read_as_a_folder_row (0.000s)
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_the_owner_s_own_selection_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_plain_stage_is_read", "type": "test_start"}
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_the_owner_s_own_selection_is_recognised
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_the_owner_s_own_selection_is_recognised (0.000s)
running tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_plain_stage_is_read
passed tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_plain_stage_is_read (0.000s)
running tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_row_without_a_release_names_no_stage
passed tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_row_without_a_release_names_no_stage (0.000s)
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_plain_stage_is_read", "type": "test_finish"}
running tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_version_before_the_stage_is_left_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_row_without_a_release_names_no_stage", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_row_without_a_release_names_no_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_version_before_the_stage_is_left_out", "type": "test_start"}
passed tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_version_before_the_stage_is_left_out (0.000s)
running tests.test_client_terminal_behaviours.ReleaseStageTest.test_an_unknown_release_states_no_stage_of_the_record
passed tests.test_client_terminal_behaviours.ReleaseStageTest.test_an_unknown_release_states_no_stage_of_the_record (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_version_before_the_stage_is_left_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_an_unknown_release_states_no_stage_of_the_record", "type": "test_start"}
running tests.test_client_terminal_behaviours.SuggestionRowsTest.test_a_narrowed_list_holds_only_its_entry
passed tests.test_client_terminal_behaviours.SuggestionRowsTest.test_a_narrowed_list_holds_only_its_entry (0.000s)
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_an_unknown_release_states_no_stage_of_the_record", "type": "test_finish"}
running tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_list_is_read_without_the_work_rows
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_a_narrowed_list_holds_only_its_entry", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_a_narrowed_list_holds_only_its_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_list_is_read_without_the_work_rows", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_list_is_read_without_the_work_rows", "type": "test_finish"}
passed tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_list_is_read_without_the_work_rows (0.000s)
running tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_live_indicator_row_is_not_part_of_the_suggestion_list
passed tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_live_indicator_row_is_not_part_of_the_suggestion_list (0.000s)
running tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_prompt_row_is_the_row_the_prompt_stands_on
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_live_indicator_row_is_not_part_of_the_suggestion_list", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_live_indicator_row_is_not_part_of_the_suggestion_list", "type": "test_finish"}
passed tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_prompt_row_is_the_row_the_prompt_stands_on (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_prompt_row_is_the_row_the_prompt_stands_on", "type": "test_start"}
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_newer_list_states_where_each_project_stands_now
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_prompt_row_is_the_row_the_prompt_stands_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_newer_list_states_where_each_project_stands_now", "type": "test_start"}
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_newer_list_states_where_each_project_stands_now (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000234, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_newer_list_states_where_each_project_stands_now", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_that_is_not_listed_states_no_state", "type": "test_start"}
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_that_is_not_listed_states_no_state
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_that_is_not_listed_states_no_state (0.000s)
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_that_is_not_listed_states_no_state", "type": "test_finish"}
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_the_wrap_split_is_read_back_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_the_wrap_split_is_read_back_whole", "type": "test_start"}
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_the_wrap_split_is_read_back_whole (0.000s)
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_the_wrap_split_is_read_back_whole", "type": "test_finish"}
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_screen_without_a_list_states_no_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_screen_without_a_list_states_no_state", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_screen_without_a_list_states_no_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_state_the_wrap_split_is_the_state_that_was_written", "type": "test_start"}
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_screen_without_a_list_states_no_state (0.000s)
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_state_the_wrap_split_is_the_state_that_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_every_project_is_read_with_its_own_state", "type": "test_start"}
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_state_the_wrap_split_is_the_state_that_was_written
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_every_project_is_read_with_its_own_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_a_character_the_window_lost_is_visible", "type": "test_start"}
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_state_the_wrap_split_is_the_state_that_was_written (0.000s)
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_every_project_is_read_with_its_own_state
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_every_project_is_read_with_its_own_state (0.000s)
running tests.test_client_terminal_behaviours.WindowLinesTest.test_a_character_the_window_lost_is_visible
passed tests.test_client_terminal_behaviours.WindowLinesTest.test_a_character_the_window_lost_is_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_a_character_the_window_lost_is_visible", "type": "test_finish"}
running tests.test_client_terminal_behaviours.WindowLinesTest.test_a_space_the_window_lost_is_visible
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_a_space_the_window_lost_is_visible", "type": "test_start"}
passed tests.test_client_terminal_behaviours.WindowLinesTest.test_a_space_the_window_lost_is_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_a_space_the_window_lost_is_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_rows_that_carry_no_prompt_hold_no_message", "type": "test_start"}
running tests.test_client_terminal_behaviours.WindowLinesTest.test_rows_that_carry_no_prompt_hold_no_message
passed tests.test_client_terminal_behaviours.WindowLinesTest.test_rows_that_carry_no_prompt_hold_no_message (0.000s)
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_rows_that_carry_no_prompt_hold_no_message", "type": "test_finish"}
running tests.test_client_terminal_behaviours.WindowLinesTest.test_the_padding_up_to_the_border_is_not_the_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_the_padding_up_to_the_border_is_not_the_message", "type": "test_start"}
passed tests.test_client_terminal_behaviours.WindowLinesTest.test_the_padding_up_to_the_border_is_not_the_message (0.000s)
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_the_padding_up_to_the_border_is_not_the_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_the_rows_hold_the_message_with_its_spaces", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_the_rows_hold_the_message_with_its_spaces", "type": "test_finish"}
running tests.test_client_terminal_behaviours.WindowLinesTest.test_the_rows_hold_the_message_with_its_spaces
passed tests.test_client_terminal_behaviours.WindowLinesTest.test_the_rows_hold_the_message_with_its_spaces (0.000s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project (0.046s)
FORGEL_TEST_EVENT {"duration": 0.046248, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events (0.287s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream
FORGEL_TEST_EVENT {"duration": 0.287486, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream (0.007s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work
FORGEL_TEST_EVENT {"duration": 0.007206, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work (0.047s)
FORGEL_TEST_EVENT {"duration": 0.046549, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project (0.123s)
FORGEL_TEST_EVENT {"duration": 0.123448, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034107, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held (0.113s)
FORGEL_TEST_EVENT {"duration": 0.112726, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request (0.687s)
FORGEL_TEST_EVENT {"duration": 0.68709, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds (0.270s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams
FORGEL_TEST_EVENT {"duration": 0.27019, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105705, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project (0.068s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held
FORGEL_TEST_EVENT {"duration": 0.067607, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054947, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006631, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006919, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events (0.287s)
FORGEL_TEST_EVENT {"duration": 0.287245, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064126, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060183, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work", "type": "test_finish"}
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000907, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_finish"}
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000715, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_finish"}
running tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000168, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_start"}
running tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed
passed tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000177, "status": "passed", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001312, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said
FORGEL_TEST_EVENT {"duration": 0.002199, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said", "type": "test_finish"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said (0.002s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget (0.402s)
FORGEL_TEST_EVENT {"duration": 0.402417, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned (0.159s)
FORGEL_TEST_EVENT {"duration": 0.159101, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit (0.314s)
FORGEL_TEST_EVENT {"duration": 0.313583, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket (0.000s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000186, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079655, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000401, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_start"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000246, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read (0.000s)
running tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_start"}
passed tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository (0.270s)
FORGEL_TEST_EVENT {"duration": 0.269852, "status": "passed", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal (0.000s)
running tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_finish"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal (0.000s)
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named (0.001s)
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named
FORGEL_TEST_EVENT {"duration": 0.000883, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000222, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_start"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared (0.199s)
FORGEL_TEST_EVENT {"duration": 0.199241, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_finish"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children (0.271s)
FORGEL_TEST_EVENT {"duration": 0.270566, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_finish"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining
FORGEL_TEST_EVENT {"duration": 0.000407, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.000455, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.002s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is
FORGEL_TEST_EVENT {"duration": 0.001714, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001256, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000136, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_start"}
running tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals
passed tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00601, "status": "passed", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_finish"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_start"}
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears (0.000s)
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_finish"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_start"}
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204729, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_finish"}

----------------------------------------------------------------------
Ran 176 tests in 60.213s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 176, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: test_an_intact_frame_with_nothing_below_passes @ . — Locate the test the reviewer says was removed without justification
- read_file: tmp/baseline/tests/test_client_terminal_behaviours.py — Inspect the removed test and its neighbours in the baseline
- read_file: tests/test_client_terminal_behaviours.py — Read the current FrameCleanTest section to see the removed test
- run: ['bash', '-lc', 'diff -u tmp/baseline/tests/test_client_terminal_behaviours.py tests/test_client_terminal_behaviours.py'] — Show exact test differences against baseline
- search_files: test_removals @ . — Find whether repository tooling tracks removed tests
- run: ['python3', '-c', "import ast,pathlib\n\ndef names(p):\n    t=ast.parse(pathlib.Path(p).read_text())\n    out=set()\n    for n in ast.walk(t):\n        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name.startswith('test'):\n            out.add(n.name)\n    return out\nbase=pathlib.Path('tmp/baseline')\nfor p in pathlib.Path('tests').rglob('test_*.py'):\n    bp=base/p\n    if not bp.exists():\n        continue\n    b=names(bp); c=names(p)\n    rem=sorted(b-c)\n    if rem:\n        print(p)\n        for r in rem: print('  -', r)\n"] — List all test methods present in baseline but missing in current test files
- search_files: def detected_test_removals|def .*test_removal @ src/forgel — Find how the reviewer detects removed tests
- search_files: test_removals|unjustified @ src/forgel/task_review.py — Inspect review logic for removed tests
- read_file: src/forgel/task_review.py — Read the detected removal format and justification check
- read_file: src/forgel/task_review.py — Read the blocking-removal gate
- read_file: .gitignore — Check whether temporary diagnostic scripts are ignored
- search_files: test_an_intact_frame @ tests — Confirm current name of the frame-cleanliness test
- search_files: test_removals @ src/forgel — Check how the runtime persists done.test_removals and whether it validates it
- read_file: src/forgel/coding_agent.py — Understand how previous and new test_removals are merged on retry
- read_file: src/forgel/coding_agent.py — Check accepted reasons and fields for test_removals
- read_file: src/forgel/coding_agent.py — Check the rework no-change rule before deciding whether a file must change
- search_files: def clean_frame @ src/forgel — Check the current clean_frame contract for the block check
- search_files: clean_frame @ . *.py — Locate clean_frame definition
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the current clean_frame implementation and its block contract
- read_file: src/forgel/task_review.py — Read how the review prompt presents detected and recorded removals
- run: ['python3', '-m', 'unittest', 'tests.test_live_work_reporting', 'tests.test_client_terminal_live_work', 'tests.test_client_terminal_verify', 'tests.test_daemon_event_stream', 'tests.test_command_forwarding', 'tests.test_client_terminal_behaviours', 'tests.test_supervisor_routing', 'tests.test_client_terminal_gate'] — Confirm the task tests are green before completing with the removal justification
- search_files: 20261227174240_prove-live-work-visibility-step-level-pi @ docs/program/tasks — Locate the task record to read the recorded file list from earlier attempts
- list_files — Find the control artifacts for this task
- search_files: indicator|observed stats|lane|current action @ tests/e2e/gate_report.py — Confirm gate_report.py carries changes from this task
- search_files: indicator|observed stats|lane|current action @ tmp/baseline/tests/e2e/gate_report.py — Compare baseline gate_report to see whether the file changed
