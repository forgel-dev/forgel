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
