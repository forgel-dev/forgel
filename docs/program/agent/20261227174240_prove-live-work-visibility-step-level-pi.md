# Agent Run: Prove live work visibility, step-level pickup and status answers in a real-terminal end-to-end run

- Task: `20261227174240_prove-live-work-visibility-step-level-pi`
- Status: `done`
- Repository: `main`
- Steps: 1155
- Finished: 2026-12-30T14:37:11+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The remaining reviewer points concern only the judgement inside the status_answers scenario; the engine-side support and proof scenarios committed by earlier attempts were already consistent with R1–R21 and were left unchanged.
- The full declared real-terminal scenario list (environment.yaml e2e_scenarios for run_client_terminal_e2e.py, 59 scenarios) is the set that must pass from reset state; it was run with an empty FORGEL_E2E_SCENARIOS selection (whole declared set).

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 1155
- Estimated input tokens (all calls): 279867198
- Provider input/output tokens: 352234252 / 969941
- Provider cache hit/miss tokens: 349322112 / 2912140
- Estimated prompt at the end: 138825 tokens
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
| Created | 2026-12-29T20:13:50+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The work that was meant to make work reporting truthful was delivered, but none of it is proven in a real terminal, and the engine's owner-facing state, live reports, state answers and wording do not yet agree with what the terminal shows. The real-terminal proof of the five behaviours is red: the concrete stage of a task and of a release with its finished and total task counts, the identity of the project on every live report, state queries answered without being reported as work and without waiting behind running work, and one ordinary wording shared by the screen and the answers. Until that proof is green and fails on regression, the delivery stays unproven and can silently break again.

**Outcome:** The declared real-terminal proof passes against the installed terminal client and the real engine: a sent message stays on screen until its work output appears; a message sent while an agent works is taken at the next single step of planning, requirements writing, coding, quality verification, review, release audit and release finalization; the two-line block directly below the input window follows the work live with the current project, the release's concrete stage and finished and total task counts, and the task's concrete stage; the main area shows the concrete actions, a diff shortened to one page with its truncation marker and the history of the release; and the chat agent's answers about the live state, during planning and during work, agree with the engine's state and use ordinary words. Each scenario verifies a settled, deterministic outcome from reset state and fails loudly, naming the broken property, on regression. The engine-side owner-facing state, live reports, state answers and wording these proofs rely on are delivered here and covered by the project's own checks, so no criterion stays unmet and no change falls outside the task.

## Product Intent

Forgel Code is a trustworthy live window into the work: what the owner types never vanishes, an owner message is heard at the next step of whatever agent is working, and the screen and the chat agent always say where the work really stands, in words the owner understands — with the engine changed where that is what the truth requires.

## User Experience

The owner works in the installed terminal client against a running engine. A message typed and sent stays visible continuously until the work output for it appears. A message sent while an agent works is handled after that agent's next single action — one model call, one tool call or one command — at every stage from planning to release finalization, and the agent then carries on. Directly below the input window, two lines name the current project, the current release with its concrete stage and how many of its tasks are finished out of the total, and the current task with the concrete stage it is at, changing by themselves as the work moves. The main area shows each concrete action as it happens, shows a code change as a diff shortened to one page with a marker stating how many lines are not shown and letting the owner reach the rest without redoing the work, and keeps the history of work on the release. Asking the chat agent about the state at any moment — including while a chosen release is still being planned — returns the release, its stage, the task and its stage, who is working and what they are doing, and what is recorded for later releases, all matching live reality and phrased in ordinary words.

## Roadmap

—

## Goals

- A sent message stays visible in the terminal without any gap until the work output for it appears.
- A queued owner message is taken at the next completed single step of whatever agent is working, at every stage of the work.
- The two-line block below the input window shows the current project, release and task with their concrete stages and the release's finished and total task counts, updating live and never naming another project's work.
- The main area shows the concrete actions of the work, a code diff shortened to one page with a truncation marker whose rest is reachable, and the history of work on the release.
- The chat agent answers about the live state, during planning and during work, in agreement with the engine's state and in ordinary words.
- The engine exposes the owner-facing state, live reports, state answers and shared wording these behaviours need, covered by the project's own checks.
- Every scenario of the proof is deterministic, resets state and fails loudly on regression.

## Non-Goals

- Rewriting the terminal client itself: its screen behaviour is delivered outside this task and is proven here as it stands, without weakening any expectation.
- Changing the work process itself — its stages, gates, owners or release policy; this task reports them truthfully and does not redesign them.
- Adding a new product surface, a new messaging channel or a new repository.
- Re-opening the typing-latency requirement for the input window; it stays in force and is not the subject of this task.
- Replacing the real-terminal proof with a stand-in: a stub, a fake screen, a recorded transcript, simulated input or any path that bypasses the terminal interface is never evidence here.
- A general rework of the engine beyond the owner-facing state, live reports, state answers and wording these proofs require.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-156: A message sent in Forgel Code must stay continuously visible; it must not disappear while the engine accepts it or starts work on it. | Owner message, item 1, recorded request 'Forgel Code live work visibility, step-level message handling and accurate status answers' |
| — | D-157: Any user message is taken up at the next completed step of whatever agent is working — one model call, one tool call or one command — at every stage of every agent, not only between large units such as a handover between agents. | Owner message, item 2 of the same request |
| — | D-158: The current project, current release and current task are shown in a separate block of two lines directly below the input window, updating in real time as work on the task and release progresses. | Owner message, item 3 of the same request |
| — | D-159: The task line shows the task's concrete stage — every role and stage it passes through, such as coding and review — updated in real time, not only a coarse state; the release line shows every stage from planning through audit and finalization together with the total and finished task counts. | Owner message, item 3 of the same request |
| — | D-160: The main area shows concrete actions (model steps, runtime operations), code diffs limited to at most one page with a truncation marker, and the history of work on the release, not only transitions between tasks. | Owner message, item 4 of the same request |
| — | D-161: The chat agent must answer any question about the current state of the work with full correspondence to actual reality — the current release and its stage, the current task and its stage, which agent works and what it does at every stage — and its answers must not use internal jargon the owner cannot understand. | Owner message, item 5 of the same request |
| — | D-162: Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | Owner message, opening paragraph of the same request |
| — | D-121 / D-026: The engine may be changed in this work if that is required to achieve the goal. | Recorded owner decisions in the product layer |
| — | D-019 / D-020 / D-051 / D-071: Real-terminal end-to-end verification is mandatory, must exercise the real client's terminal handling, and verification on stubs or simulated input does not count. | Recorded owner decisions on real-terminal verification |
| — | D-122 / D-142: Every end-to-end scenario has a deterministic verifiable outcome (the criterion is changed, or the scenario removed with justification), and state is fully reset between scenarios or groups at a cost proportionate to the goal. | Recorded owner decisions introducing the binding end-to-end rules |
| — | D-123 / D-143: Automated checks that read documentation are forbidden; documentation correctness is established by review of its text. | Recorded owner decisions on documentation checks |

## Functional Requirements

- **FR-1**: R1: In a real terminal session of the installed client against a running engine, a message the owner sends stays on the screen at every sampled moment from the moment of sending until the work output for it appears; there is no interval in which it is absent, including while the engine receives it, queues it and starts work on it, and the message reaches the engine exactly once with the text the owner typed.
- **FR-2**: R2: This behaviour is judged only from the real terminal screen and the engine's own records; the proof fails, naming the moment it observed, whenever the message is absent at any sampled moment or the work output for it never appears.
- **FR-3**: R3: A message the owner sends while an agent is working is taken up after the next completed single step of that agent — one model call, one tool call or one command — and the agent's remaining steps wait until the message has been handled, after which the agent carries on to its own outcome; the message never waits for a handover between agents, for the end of a task, for the end of a stage or for the end of a release.
- **FR-4**: R4: This holds at every stage of the work — planning, requirements writing, coding, quality verification, review, release audit and release finalization; each stage is proven separately in a real terminal by typing into the client's own input window and reading the answer off the client's own screen, and no stage is proven by a substitute for the terminal.
- **FR-5**: R5: The terminal shows a block of exactly two lines directly below the input window: the first line names the current project, the current release with the concrete stage it has reached and how many of that release's tasks are finished out of its total, and the second line names the current task with the concrete stage that task is at.
- **FR-6**: R6: That block changes by itself while the session stays open, following the work through planning, execution, verification, review, release audit and release finalization together with the task counts of the release named on the same line, without any action by the owner, and it keeps its two lines directly below the input frame with no artefacts elsewhere on the screen.
- **FR-7**: R7: The block carries only the session's own project and never another project's release, task, stage or count, and it shows a stage only when the engine holds one at that moment, so no stale stage, task or count stays on the screen.
- **FR-8**: R8: The main area shows the concrete actions of the work individually and in the order they happen, each with the object it works on, how it ended and who performed it, rather than only the change from one task to the next.
- **FR-9**: R9: The main area shows a code change as a diff; a diff larger than one page is drawn as at most one page with a visible marker stating how many changed lines are not shown and how to see the rest, the remaining part is reachable without the change being worked out again, and the main area keeps the history of work on the release, naming its stages and its tasks.
- **FR-10**: R10: Asked from the terminal about the state of the work at any moment — including while a chosen release is still being planned and while a task is at a concrete stage — the chat agent's answer names the current release and what is happening with it, the current task and its concrete stage, which agent is working and what it is doing, and what is recorded for later releases; the answer agrees with the state the engine holds at the moment of the answer, the state placed before the agent at that moment agrees with that live state, and a release that has been chosen and is being planned is never reported as no release in progress.
- **FR-11**: R11: The answer is phrased in ordinary product words — stages and roles are named as the owner meets them on the screen — and carries no internal stage label, raw record field label or raw role identifier of the engine's own state record.
- **FR-12**: R12: The state and live reports the client reads carry, as the work stands at the moment of reading, the concrete stage of the current task (never a coarse state presented as a stage), the concrete stage of the current release together with the number of its finished tasks and its total number of tasks, and the identity of the project each report belongs to; a report never carries another project's work.
- **FR-13**: R13: The engine's state queries are answered from the state as it stands at the moment of the read: they are never reported as actions of the work and never wait behind the work running for the project they read.
- **FR-14**: R14: One ordinary wording of every concrete stage and every working role is shared by the screen and the answers, so the same stage reads the same way wherever the owner meets it, in ordinary words rather than internal identifiers, and the review stage reads as its own ordinary word rather than a label naming a stage the process no longer has.
- **FR-15**: R15: Where a proof of R1–R11 shows these engine behaviours missing or misstated, this task delivers them inside this repository — the concrete stage and task counts in the state and live reports the client reads, the project's identity on live reports, state queries answered without being reported as work or queued behind running work, and the shared wording — with the reason each was needed recorded in the report of the work the task delivers and covered by the project's own checks.
- **FR-16**: R16: Every scenario of the proof has an outcome read from the real screen and the real records that comes out the same on every run; a scenario whose outcome cannot be verified reliably has its criterion changed to one that can be, or is removed from the declared proof with the reason recorded, so nothing is dropped silently.
- **FR-17**: R17: State is fully reset between the scenarios of the proof, or between related groups of scenarios, so the order in which they run cannot change any outcome, and the cost of that reset stays proportionate to what it serves.
- **FR-18**: R18: The proof turns red, naming the property that broke and what it saw, whenever any of these behaviours regresses — a message that disappears, a message that waits for a handover or a task end, a block that stops following the work or loses its place, a diff that is not shortened or whose rest cannot be reached, an answer that contradicts the live state or carries internal labels; no unproven property counts as a pass and no unrun check is reported as success.
- **FR-19**: R19: The real-terminal checks already in force for the client remain in force; a check changes only where it contradicts a recorded owner decision, and every such change is justified in the record of what was changed and why.
- **FR-20**: R20: The record of what the task delivered names each engine-side change made for these proofs and the proof that required it.
- **FR-21**: R21: The change stays within the owner-facing state, live reports, state answers and wording the block and the answers rely on; the stages, gates, owners and release policy of the work are unchanged, and the terminal client's own behaviour is not changed here.

## User Stories

- As the owner, I want the message I just sent to stay on screen so that I know it was not lost while the engine picks it up.
- As the owner, I want my message to be taken between the single steps of the working agent, at every stage, so that I do not wait for an entire agent or a handover to be heard.
- As the owner, I want the two lines under the input window to show the current project, release and task with their real stages and task counts, changing by themselves, so that I always know where the work stands.
- As the owner, I want the main area to show the concrete actions, a diff shortened to one page with its rest reachable, and the history of the release, so that the window is a live account of the work.
- As the owner, I want the chat agent's answers about the current state to match reality at every stage and to use words I understand, so that I can trust them.
- As the owner, I want all of this proven in the real terminal so that none of it silently regresses.

## Acceptance Criteria

- **AC-1**: A1: The declared real-terminal proof reports the sent message staying on the screen at every sampled moment from sending until its work output appears, and reaching the engine once with the typed text. Judged by the real-terminal proof.
- **AC-2**: A2: That proof fails, naming the offending moment and what it observed, when the sent message is absent at any sampled moment or its work output never appears. Judged by review.
- **AC-3**: A3: The declared real-terminal proof reports the message taken at the next single step of the planner, the requirements writer, the coding agent, the verification step, the reviewer, the release auditor and the release finalizer, each in its own run. Judged by the real-terminal proof.
- **AC-4**: A4: Each of those seven runs proves the pickup from the client's own input window and screen against a real engine, with the agent's remaining steps waiting until the message is handled and the work then carrying on to its own outcome, and none proves a stage through a substitute for the terminal. Judged by review.
- **AC-5**: A5: The declared real-terminal proof reports the two-line block directly below the input window following the work by itself through planning, execution, verification, review, release audit and release finalization, showing the current project, the release with its concrete stage, the finished and total task counts and the current task with its concrete stage, while keeping exactly two lines directly below the input frame with no artefacts elsewhere on the screen. Judged by the real-terminal proof.
- **AC-6**: A6: In that proof the values shown are the ones the engine holds at the sampled moment, the counts are those of the release named on the same line, and no other project's work appears. Judged by the real-terminal proof.
- **AC-7**: A7: The project's checks confirm the state and live reports the client reads carry the concrete task stage, the concrete release stage with its finished and total task counts, and the project's identity, and never another project's work. Judged by the project's checks.
- **AC-8**: A8: The declared real-terminal proof reports the concrete actions of the work shown individually and in succession, each with its object, outcome and attribution, rather than only the change from one task to the next. Judged by the real-terminal proof.
- **AC-9**: A9: The declared real-terminal proof reports a change larger than one page drawn as one page with a visible marker stating how many changed lines are not shown, with the rest reached without the change being worked out again. Judged by the real-terminal proof.
- **AC-10**: A10: The declared real-terminal proof reports the main area keeping the history of work on the release, naming its stages and its tasks and not only task transitions. Judged by the real-terminal proof.
- **AC-11**: A11: The declared real-terminal proof reports the chat agent, asked from the terminal while a task is at a concrete stage, answering with the current release and its stage, the current task and its concrete stage, the working agent and its action, and what is recorded for later releases, all agreeing with the engine's live state at that moment. Judged by the real-terminal proof.
- **AC-12**: A12: The declared real-terminal proof reports that with a release chosen and its planning under way, the chat agent names that release and says planning is under way and never reports that no release is in progress. Judged by the real-terminal proof.
- **AC-13**: A13: The answer read from the terminal carries no internal stage label, raw record field label or raw role identifier of the engine's state record and uses the ordinary words the owner meets on the screen. Judged by the real-terminal proof.
- **AC-14**: A14: The project's checks confirm the state and live reports the client reads carry the concrete task stage, the concrete release stage with its finished and total task counts, and the project's identity, and that a report never carries another project's work. Judged by the project's checks.
- **AC-15**: A15: The project's checks confirm state queries are answered from the state as it stands, are never reported as actions of the work, and never wait behind the work running for the project they read. Judged by the project's checks.
- **AC-16**: A16: The project's checks confirm one ordinary wording per stage and role, the same stage reading the same way on the screen and in the answers, with the review stage reading its own ordinary word and no stage or role reading as an internal identifier. Judged by the project's checks.
- **AC-17**: A17: Each scenario of the proof settles an observable condition read from the screen and the records rather than a timing guess, and state is reset before each scenario or related group so execution order cannot change any outcome, at a cost proportionate to what it serves. Judged by review.
- **AC-18**: A18: The declared real-terminal proof passes its whole set starting from reset state. Judged by the real-terminal proof.
- **AC-19**: A19: Each scenario of the proof turns red, naming the broken property and what it observed, when the behaviour it proves regresses: a disappearing message, a message waiting for a handover or a task end, a block that stops following the work or loses its place, a diff not shortened or its rest unreachable, an answer contradicting the live state or carrying internal labels. Judged by review.
- **AC-20**: A20: The real-terminal checks already in force remain in force; any changed check is one that contradicted a recorded owner decision and is justified in the record of what was changed and why. Judged by review.
- **AC-21**: A21: The record of what the task delivered names each engine-side change made and the proof that required it. Judged by review.
- **AC-22**: A22: The record of what the task delivered names every scenario removed from the declared proof together with its justification, and no scenario is dropped silently. Judged by review.
- **AC-23**: A23: The change stays within the owner-facing state, live reports, state answers and wording, with the work's stages, gates, owners and release policy unchanged and the terminal client's own behaviour unchanged here. Judged by review.

## Work Packages

### 1. A sent message stays on the screen until its work output appears
- R1: In a real terminal session of the installed client against a running engine, a message the owner sends stays on the screen at every sampled moment from the moment of sending until the work output for it appears; there is no interval in which it is absent, including while the engine receives it, queues it and starts work on it, and the message reaches the engine exactly once with the text the owner typed.
- R2: This behaviour is judged only from the real terminal screen and the engine's own records; the proof fails, naming the moment it observed, whenever the message is absent at any sampled moment or the work output for it never appears.
- A1: The declared real-terminal proof reports the sent message staying on the screen at every sampled moment from sending until its work output appears, and reaching the engine once with the typed text. Judged by the real-terminal proof.
- A2: That proof fails, naming the offending moment and what it observed, when the sent message is absent at any sampled moment or its work output never appears. Judged by review.

### 2. A message sent while an agent works is taken at its next single step, at every stage
- R3: A message the owner sends while an agent is working is taken up after the next completed single step of that agent — one model call, one tool call or one command — and the agent's remaining steps wait until the message has been handled, after which the agent carries on to its own outcome; the message never waits for a handover between agents, for the end of a task, for the end of a stage or for the end of a release.
- R4: This holds at every stage of the work — planning, requirements writing, coding, quality verification, review, release audit and release finalization; each stage is proven separately in a real terminal by typing into the client's own input window and reading the answer off the client's own screen, and no stage is proven by a substitute for the terminal.
- A3: The declared real-terminal proof reports the message taken at the next single step of the planner, the requirements writer, the coding agent, the verification step, the reviewer, the release auditor and the release finalizer, each in its own run. Judged by the real-terminal proof.
- A4: Each of those seven runs proves the pickup from the client's own input window and screen against a real engine, with the agent's remaining steps waiting until the message is handled and the work then carrying on to its own outcome, and none proves a stage through a substitute for the terminal. Judged by review.

### 3. The two-line block directly below the input window follows the work live
- R5: The terminal shows a block of exactly two lines directly below the input window: the first line names the current project, the current release with the concrete stage it has reached and how many of that release's tasks are finished out of its total, and the second line names the current task with the concrete stage that task is at.
- R6: That block changes by itself while the session stays open, following the work through planning, execution, verification, review, release audit and release finalization together with the task counts of the release named on the same line, without any action by the owner, and it keeps its two lines directly below the input frame with no artefacts elsewhere on the screen.
- R7: The block carries only the session's own project and never another project's release, task, stage or count, and it shows a stage only when the engine holds one at that moment, so no stale stage, task or count stays on the screen.
- A5: The declared real-terminal proof reports the two-line block directly below the input window following the work by itself through planning, execution, verification, review, release audit and release finalization, showing the current project, the release with its concrete stage, the finished and total task counts and the current task with its concrete stage, while keeping exactly two lines directly below the input frame with no artefacts elsewhere on the screen. Judged by the real-terminal proof.
- A6: In that proof the values shown are the ones the engine holds at the sampled moment, the counts are those of the release named on the same line, and no other project's work appears. Judged by the real-terminal proof.
- A7: The project's checks confirm the state and live reports the client reads carry the concrete task stage, the concrete release stage with its finished and total task counts, and the project's identity, and never another project's work. Judged by the project's checks.

### 4. The main area shows the actions, the shortened diff and the history of the release
- R8: The main area shows the concrete actions of the work individually and in the order they happen, each with the object it works on, how it ended and who performed it, rather than only the change from one task to the next.
- R9: The main area shows a code change as a diff; a diff larger than one page is drawn as at most one page with a visible marker stating how many changed lines are not shown and how to see the rest, the remaining part is reachable without the change being worked out again, and the main area keeps the history of work on the release, naming its stages and its tasks.
- A8: The declared real-terminal proof reports the concrete actions of the work shown individually and in succession, each with its object, outcome and attribution, rather than only the change from one task to the next. Judged by the real-terminal proof.
- A9: The declared real-terminal proof reports a change larger than one page drawn as one page with a visible marker stating how many changed lines are not shown, with the rest reached without the change being worked out again. Judged by the real-terminal proof.
- A10: The declared real-terminal proof reports the main area keeping the history of work on the release, naming its stages and its tasks and not only task transitions. Judged by the real-terminal proof.

### 5. The chat agent answers about the live state accurately and in ordinary words
- R10: Asked from the terminal about the state of the work at any moment — including while a chosen release is still being planned and while a task is at a concrete stage — the chat agent's answer names the current release and what is happening with it, the current task and its concrete stage, which agent is working and what it is doing, and what is recorded for later releases; the answer agrees with the state the engine holds at the moment of the answer, the state placed before the agent at that moment agrees with that live state, and a release that has been chosen and is being planned is never reported as no release in progress.
- R11: The answer is phrased in ordinary product words — stages and roles are named as the owner meets them on the screen — and carries no internal stage label, raw record field label or raw role identifier of the engine's own state record.
- A11: The declared real-terminal proof reports the chat agent, asked from the terminal while a task is at a concrete stage, answering with the current release and its stage, the current task and its concrete stage, the working agent and its action, and what is recorded for later releases, all agreeing with the engine's live state at that moment. Judged by the real-terminal proof.
- A12: The declared real-terminal proof reports that with a release chosen and its planning under way, the chat agent names that release and says planning is under way and never reports that no release is in progress. Judged by the real-terminal proof.
- A13: The answer read from the terminal carries no internal stage label, raw record field label or raw role identifier of the engine's state record and uses the ordinary words the owner meets on the screen. Judged by the real-terminal proof.

### 6. The owner-facing state, live reports, state answers and shared wording the screen and the answers rely on
- R12: The state and live reports the client reads carry, as the work stands at the moment of reading, the concrete stage of the current task (never a coarse state presented as a stage), the concrete stage of the current release together with the number of its finished tasks and its total number of tasks, and the identity of the project each report belongs to; a report never carries another project's work.
- R13: The engine's state queries are answered from the state as it stands at the moment of the read: they are never reported as actions of the work and never wait behind the work running for the project they read.
- R14: One ordinary wording of every concrete stage and every working role is shared by the screen and the answers, so the same stage reads the same way wherever the owner meets it, in ordinary words rather than internal identifiers, and the review stage reads as its own ordinary word rather than a label naming a stage the process no longer has.
- R15: Where a proof of R1–R11 shows these engine behaviours missing or misstated, this task delivers them inside this repository — the concrete stage and task counts in the state and live reports the client reads, the project's identity on live reports, state queries answered without being reported as work or queued behind running work, and the shared wording — with the reason each was needed recorded in the report of the work the task delivers and covered by the project's own checks.
- A14: The project's checks confirm the state and live reports the client reads carry the concrete task stage, the concrete release stage with its finished and total task counts, and the project's identity, and that a report never carries another project's work. Judged by the project's checks.
- A15: The project's checks confirm state queries are answered from the state as it stands, are never reported as actions of the work, and never wait behind the work running for the project they read. Judged by the project's checks.
- A16: The project's checks confirm one ordinary wording per stage and role, the same stage reading the same way on the screen and in the answers, with the review stage reading its own ordinary word and no stage or role reading as an internal identifier. Judged by the project's checks.

### 7. The proof is deterministic, resets state, fails loudly and keeps existing checks
- R16: Every scenario of the proof has an outcome read from the real screen and the real records that comes out the same on every run; a scenario whose outcome cannot be verified reliably has its criterion changed to one that can be, or is removed from the declared proof with the reason recorded, so nothing is dropped silently.
- R17: State is fully reset between the scenarios of the proof, or between related groups of scenarios, so the order in which they run cannot change any outcome, and the cost of that reset stays proportionate to what it serves.
- R18: The proof turns red, naming the property that broke and what it saw, whenever any of these behaviours regresses — a message that disappears, a message that waits for a handover or a task end, a block that stops following the work or loses its place, a diff that is not shortened or whose rest cannot be reached, an answer that contradicts the live state or carries internal labels; no unproven property counts as a pass and no unrun check is reported as success.
- R19: The real-terminal checks already in force for the client remain in force; a check changes only where it contradicts a recorded owner decision, and every such change is justified in the record of what was changed and why.
- A17: Each scenario of the proof settles an observable condition read from the screen and the records rather than a timing guess, and state is reset before each scenario or related group so execution order cannot change any outcome, at a cost proportionate to what it serves. Judged by review.
- A18: The declared real-terminal proof passes its whole set starting from reset state. Judged by the real-terminal proof.
- A19: Each scenario of the proof turns red, naming the broken property and what it observed, when the behaviour it proves regresses: a disappearing message, a message waiting for a handover or a task end, a block that stops following the work or loses its place, a diff not shortened or its rest unreachable, an answer contradicting the live state or carrying internal labels. Judged by review.
- A20: The real-terminal checks already in force remain in force; any changed check is one that contradicted a recorded owner decision and is justified in the record of what was changed and why. Judged by review.

### 8. What the task records and where the change stays
- R20: The record of what the task delivered names each engine-side change made for these proofs and the proof that required it.
- R21: The change stays within the owner-facing state, live reports, state answers and wording the block and the answers rely on; the stages, gates, owners and release policy of the work are unchanged, and the terminal client's own behaviour is not changed here.
- A21: The record of what the task delivered names each engine-side change made and the proof that required it. Judged by review.
- A22: The record of what the task delivered names every scenario removed from the declared proof together with its justification, and no scenario is dropped silently. Judged by review.
- A23: The change stays within the owner-facing state, live reports, state answers and wording, with the work's stages, gates, owners and release policy unchanged and the terminal client's own behaviour unchanged here. Judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Making the declared real-terminal proof of the five behaviours pass against the installed terminal client and the real engine, including the scenario definitions and their expectations held in this repository.
- The minimal engine-side support those proofs need, inside this repository: the concrete task stage, the concrete release stage with its finished and total task counts, and the project's identity in the state and live reports the client reads; state queries answered from the state as it stands without being reported as work and without waiting behind running work; and one ordinary wording of stages and roles shared by the screen and the answers.
- The project's own checks covering that owner-facing state, live-report, state-answer and wording behaviour.
- Deterministic, reliably verifiable outcomes for every scenario of the proof, full reset of state between scenarios or related groups at a proportionate cost, and a loud failure naming the broken property when any of it regresses.
- Rewriting the terminal client itself: its screen behaviour is delivered outside this task and is proven here as it stands, without weakening any expectation.
- Changing the work process itself — its stages, gates, owners or release policy; this task reports them truthfully and does not redesign them.
- Adding a new product surface, a new messaging channel or a new repository.
- Re-opening the typing-latency requirement for the input window; it stays in force and is not the subject of this task.
- Replacing the real-terminal proof with a stand-in: a stub, a fake screen, a recorded transcript, simulated input or any path that bypasses the terminal interface is never evidence here.
- A general rework of the engine beyond the owner-facing state, live reports, state answers and wording these proofs require.

## Risks

- The proof compares the stage wording shown on the screen with the wording the engine holds; if the engine's wording and the client's vocabulary drift apart again, the proof goes red on wording rather than on behaviour, so one ordinary wording must stay owned and checked on the engine side.
- A defect that is purely the terminal client's and outside the engine's owner-facing state, live reports, state answers and wording cannot be fixed here; it must be recorded as a named gap rather than met by narrowing an expectation.
- Screen-sampling scenarios can be timing-sensitive; determinism requires settled, observable conditions and a proportionate state reset, otherwise the proof flakes and stops being trustworthy.
- Answering state queries without queueing them behind running work increases concurrent reads; they must stay read-only and short so the records stay consistent.
- Changing the ordinary wording of stages and roles affects every surface that uses it, so other expectations in the repository that name the old wording must keep holding or be updated with the same justification.
- An earlier attempt kept the engine-side support out of this task and stalled in repeated rework; if that boundary is reintroduced, the block and the answers cannot be proven inside this repository.

## Open Questions

- None.

## Assumptions

- The terminal client's screen behaviours and the engine's owner-facing state, live reports, state answers and wording exist at their installed versions; the proof verifies them, and whatever the proof shows missing or misstated on the engine side is closed inside this task rather than left as an unmet criterion.
- What the owner reads as the stage of a task or of a release is one wording the engine itself holds, so the same stage reads the same way on the screen and in the chat agent's answers; aligning the engine's wording to ordinary words is part of this task's engine-side scope.
- One page of a diff means one visible page of the main area.
- The previously delivered real-terminal requirements for the client — screen regions and colours, bounded start-up history, clean redraw on resize, typing responsiveness, sending on Enter, slash commands and questions — stay in force and are exercised by the existing scenarios of the same run.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- AGENTS.md
- FORGEL.md
- docs/daemon-api.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification of the real-terminal proof.
- 2.0.0 — rewritten for the reported defect: dropped the prohibition on delivering the engine behaviour the proofs need and scoped into this task the minimal engine-side support (concrete task and release stage with finished and total counts in the state and live reports, the project's identity on live reports, state queries kept out of the work report and out of the running work's queue, and one shared ordinary wording with the review stage reading its own word), with the project's own checks and the reason for each change recorded.
- 3.0.0 — split into cohesive work packages each covering at most four acceptance criteria, with every requirement and acceptance index appearing once; removed every command, path, identifier and tool detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions; acceptance states plain judgement by the real-terminal proof, the project's checks or review.
- 3.1.0 — gave every work package a title and removed the remaining implementation wording from the records the task produces.


## Summary

Corrected the `status_answers` real-terminal scenario so its properties judge exactly what they state, addressing the reviewer feedback.

What this attempt changed:
- tests/e2e/run_client_terminal_e2e.py (scenario `status_answers`):
  - The property "the answer is written in ordinary words without unexplained internal stage labels" now judges only whether the answer carries internal stage/role labels or lacks the engine's ordinary wording (it no longer folds the "answer shown on the terminal" condition into that verdict). Since the committed fixture answer is plain product language, a property reporting no internal label and no missing ordinary wording is no longer reported as failed; when violated, the failure names the offending labels and the offending/missing ordinary wording alongside the answer text.
  - The "the chat agent's answer is the answer the owner reads on the terminal" condition is now its own named check, reporting the delivered answer, the answer block read from the screen and the screen itself.
  - The state-agreement check now also rejects an answer that contradicts the live state ("nobody is working", "no release is in progress", "no task is in progress", "no work is running" while the release, task and working agent exist) and requires the engine state to name the working agent and its action, so the accepted answer always names the current release and its stage, the current task and its concrete stage, the working agent and its action, and what is recorded for later releases.

All previously committed engine-side support and proof scenarios from the earlier attempts remain in place unchanged; no checks were weakened and no scenarios were removed.

Verification:
- Task unit test command: 183 tests, 0 failures (tests.test_live_work_reporting, tests.test_client_terminal_live_work, tests.test_client_terminal_verify, tests.test_daemon_event_stream, tests.test_command_forwarding, tests.test_client_terminal_behaviours, tests.test_supervisor_routing, tests.test_client_terminal_gate).
- Whole declared real-terminal set from reset state (installed Forgel Code client against the real daemon and engine, with only the external model service scripted): 59 of 59 scenarios passed, including status_answers, with state reset between scenarios and the reset share within its limit (54.45s of 887.8s run, limit 221.96s).

Scenario removals (A22): none.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `environment.yaml`
- `src/forgel/client_cli.py`
- `src/forgel/event_stream.py`
- `src/forgel/forwarding.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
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
- `tests/test_supervisor_routing.py`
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
- `["python3", "-m", "unittest", "tests.test_client_terminal_live_work"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate"]` → exit 0
- `["diff", "-u", "tmp/baseline/tests/test_client_terminal_behaviours.py", "tests/test_client_terminal_behaviours.py"]` → exit 1
- `["ls", "-1", "tmp"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate"]` → exit 0
- `["diff", "-rq", "tmp/baseline/src", "src"]` → exit 1
- `["diff", "-rq", "tmp/baseline/tests", "tests"]` → exit 1
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-25"]` → exit 0
- `["git", "diff", "--stat", "1c2bc156", "26ed76f6"]` → exit 0
- `["git", "log", "--oneline", "-8", "--", "src/forgel/work_state.py", "tests/test_client_terminal_live_work.py", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["git", "log", "--oneline", "--name-only", "-6"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_supervisor_routing"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_working_role_reads_in_ordinary_words"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_supervisor_routing"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate", "tests.test_work_state"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=live_progress,live_activity,work_state,work_block_live,status_answers,pickup_review,diff,release_history_actions,oversized_diff", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_client_terminal_work_state", "tests.test_client_terminal_decisions", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_remote", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_live_work", "tests.test_client_terminal_gate"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate"]` → exit 0
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["git", "log", "--oneline", "--date=iso", "--pretty=%h %ad %s", "-8"]` → exit 0
- `["git", "log", "--oneline", "-5", "--", "tests/e2e/run_client_terminal_e2e.py", "tests/test_live_work_reporting.py", "src/forgel/work_state.py"]` → exit 2
- `["git", "show", "--stat", "--oneline", "9b15c823"]` → exit 0
- `["git", "show", "9b15c823", "--", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py"]` → exit 2
- `["git", "log", "--oneline", "--pretty=%h %ad %s", "--date=iso", "-12", "--", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py", "tests/e2e/scripted_responder.py"]` → exit 2
- `["git", "log", "-3", "--stat", "--oneline", "--", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["ls", "-la", "docs/program/agent/"]` → exit 0
- `["ls", "-la", "docs/program/agent/", "docs/program/specs/", "--time-style=long-iso"]` → exit 1
- `["python3", "-c", "import json,os,glob\nfor p in sorted(glob.glob('docs/program/agent/20261227174240_prove*'))+sorted(glob.glob('docs/program/specs/20261227174240_prove*'))+['docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json']:\n    print(os.path.getmtime(p), p)"]` → exit 0
- `["ls", "-la", "tests/test_live_work_reporting.py", "tests/test_supervisor_routing.py", "src/forgel/work_state.py", "src/forgel/client_cli.py", "src/forgel/locales/en.json", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py", "docs/daemon-api.md"]` → exit 2
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "src/forgel/work_state.py", "src/forgel/locales/en.json", "src/forgel/locales/ru.json", "src/forgel/client_cli.py", "docs/daemon-api.md"]` → exit 0
- `["git", "log", "--oneline", "-12"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-3", "--", "src/forgel/locales/en.json", "src/forgel/client_cli.py", "src/forgel/work_state.py", "tests/test_live_work_reporting.py", "tests/test_supervisor_routing.py"]` → exit 0
- `["git", "show", "HEAD:src/forgel/locales/en.json"]` → exit 0
- `["git", "show", "--stat", "7da55251", "a76e4b7c", "fa9cbd15"]` → exit 0
- `["git", "diff", "docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json"]` → exit 0
- `["git", "show", "fa9cbd15", "--", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["env", "FORGEL_E2E_SCENARIOS=status_answers", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_live_work_reporting", "tests.test_client_terminal_live_work", "tests.test_client_terminal_verify", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_client_terminal_behaviours", "tests.test_supervisor_routing", "tests.test_client_terminal_gate"]` → exit 0

## Final Test Output

```
running tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live", "type": "test_start"}
passed tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live (0.228s)
FORGEL_TEST_EVENT {"duration": 0.227548, "status": "passed", "test": "tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ClientStatusStagesTest.test_a_working_task_reports_its_concrete_stage_and_an_idle_task_none", "type": "test_start"}
running tests.test_live_work_reporting.ClientStatusStagesTest.test_a_working_task_reports_its_concrete_stage_and_an_idle_task_none
passed tests.test_live_work_reporting.ClientStatusStagesTest.test_a_working_task_reports_its_concrete_stage_and_an_idle_task_none (0.027s)
running tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_each_concrete_stage_from_planning_to_finalization
FORGEL_TEST_EVENT {"duration": 0.02691, "status": "passed", "test": "tests.test_live_work_reporting.ClientStatusStagesTest.test_a_working_task_reports_its_concrete_stage_and_an_idle_task_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_each_concrete_stage_from_planning_to_finalization", "type": "test_start"}
passed tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_each_concrete_stage_from_planning_to_finalization (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022389, "status": "passed", "test": "tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_each_concrete_stage_from_planning_to_finalization", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_its_own_finished_and_total_task_counts", "type": "test_start"}
running tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_its_own_finished_and_total_task_counts
passed tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_its_own_finished_and_total_task_counts (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015372, "status": "passed", "test": "tests.test_live_work_reporting.ClientStatusStagesTest.test_the_release_reports_its_own_finished_and_total_task_counts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework", "type": "test_start"}
running tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework
passed tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework (0.155s)
FORGEL_TEST_EVENT {"duration": 0.154577, "status": "passed", "test": "tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life", "type": "test_start"}
running tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life
passed tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life (0.330s)
FORGEL_TEST_EVENT {"duration": 0.329563, "status": "passed", "test": "tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage", "type": "test_start"}
running tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage
passed tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage (0.044s)
FORGEL_TEST_EVENT {"duration": 0.044442, "status": "passed", "test": "tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_concrete_release_stage_reads_one_shared_ordinary_word", "type": "test_start"}
running tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_concrete_release_stage_reads_one_shared_ordinary_word
passed tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_concrete_release_stage_reads_one_shared_ordinary_word (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036703, "status": "passed", "test": "tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_concrete_release_stage_reads_one_shared_ordinary_word", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_concrete_task_stage_reads_one_shared_ordinary_word", "type": "test_start"}
running tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_concrete_task_stage_reads_one_shared_ordinary_word
passed tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_concrete_task_stage_reads_one_shared_ordinary_word (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037091, "status": "passed", "test": "tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_concrete_task_stage_reads_one_shared_ordinary_word", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_working_role_reads_in_ordinary_words", "type": "test_start"}
running tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_working_role_reads_in_ordinary_words
passed tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_working_role_reads_in_ordinary_words (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030571, "status": "passed", "test": "tests.test_live_work_reporting.SharedOrdinaryWordingTest.test_every_working_role_reads_in_ordinary_words", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history", "type": "test_start"}
running tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history
passed tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024337, "status": "passed", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history", "type": "test_start"}
running tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history
passed tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025427, "status": "passed", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history", "type": "test_finish"}
running tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work", "type": "test_start"}
passed tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030067, "status": "passed", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.StreamProjectNameTest.test_every_stream_frame_names_its_project", "type": "test_start"}
running tests.test_live_work_reporting.StreamProjectNameTest.test_every_stream_frame_names_its_project
passed tests.test_live_work_reporting.StreamProjectNameTest.test_every_stream_frame_names_its_project (0.010s)
FORGEL_TEST_EVENT {"duration": 0.00956, "status": "passed", "test": "tests.test_live_work_reporting.StreamProjectNameTest.test_every_stream_frame_names_its_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.AnswerReadingTest.test_no_answer_section_is_an_empty_answer", "type": "test_start"}
running tests.test_client_terminal_live_work.AnswerReadingTest.test_no_answer_section_is_an_empty_answer
passed tests.test_client_terminal_live_work.AnswerReadingTest.test_no_answer_section_is_an_empty_answer (0.000s)
running tests.test_client_terminal_live_work.AnswerReadingTest.test_the_answer_keeps_paragraphs_and_bullets_until_the_live_rows
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.AnswerReadingTest.test_no_answer_section_is_an_empty_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.AnswerReadingTest.test_the_answer_keeps_paragraphs_and_bullets_until_the_live_rows", "type": "test_start"}
passed tests.test_client_terminal_live_work.AnswerReadingTest.test_the_answer_keeps_paragraphs_and_bullets_until_the_live_rows (0.000s)
running tests.test_client_terminal_live_work.BlockParsingTest.test_a_block_without_a_release_or_task_is_read_plainly
passed tests.test_client_terminal_live_work.BlockParsingTest.test_a_block_without_a_release_or_task_is_read_plainly (0.000s)
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.AnswerReadingTest.test_the_answer_keeps_paragraphs_and_bullets_until_the_live_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_a_block_without_a_release_or_task_is_read_plainly", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_a_block_without_a_release_or_task_is_read_plainly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_a_missing_or_extra_row_below_the_frame_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_a_missing_or_extra_row_below_the_frame_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_reads_project_release_stage_counts_task_and_stage", "type": "test_start"}
running tests.test_client_terminal_live_work.BlockParsingTest.test_a_missing_or_extra_row_below_the_frame_is_refused
passed tests.test_client_terminal_live_work.BlockParsingTest.test_a_missing_or_extra_row_below_the_frame_is_refused (0.000s)
running tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_reads_project_release_stage_counts_task_and_stage
passed tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_reads_project_release_stage_counts_task_and_stage (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000203, "status": "passed", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_reads_project_release_stage_counts_task_and_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_sits_exactly_two_rows_below_the_input_frame", "type": "test_start"}
running tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_sits_exactly_two_rows_below_the_input_frame
passed tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_sits_exactly_two_rows_below_the_input_frame (0.000s)
running tests.test_client_terminal_live_work.DiffReadingTest.test_a_shortened_diff_reports_its_marker_and_hint
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.BlockParsingTest.test_the_block_sits_exactly_two_rows_below_the_input_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_a_shortened_diff_reports_its_marker_and_hint", "type": "test_start"}
passed tests.test_client_terminal_live_work.DiffReadingTest.test_a_shortened_diff_reports_its_marker_and_hint (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000108, "status": "passed", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_a_shortened_diff_reports_its_marker_and_hint", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_an_expanded_diff_has_no_shortening_marker", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.8e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_an_expanded_diff_has_no_shortening_marker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_the_latest_rendering_decides_the_diff_state", "type": "test_start"}
running tests.test_client_terminal_live_work.DiffReadingTest.test_an_expanded_diff_has_no_shortening_marker
passed tests.test_client_terminal_live_work.DiffReadingTest.test_an_expanded_diff_has_no_shortening_marker (0.000s)
running tests.test_client_terminal_live_work.DiffReadingTest.test_the_latest_rendering_decides_the_diff_state
passed tests.test_client_terminal_live_work.DiffReadingTest.test_the_latest_rendering_decides_the_diff_state (0.000s)
running tests.test_client_terminal_live_work.FrameBlockTest.test_a_clean_frame_carries_the_two_line_block_below_it
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.DiffReadingTest.test_the_latest_rendering_decides_the_diff_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.FrameBlockTest.test_a_clean_frame_carries_the_two_line_block_below_it", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "tests.test_client_terminal_live_work.FrameBlockTest.test_a_clean_frame_carries_the_two_line_block_below_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.FrameBlockTest.test_a_frame_without_the_block_is_not_clean", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.FrameBlockTest.test_a_frame_without_the_block_is_not_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.PassiveRefreshReadTest.test_state_refresh_reads_are_not_recorded_as_work_actions", "type": "test_start"}
passed tests.test_client_terminal_live_work.FrameBlockTest.test_a_clean_frame_carries_the_two_line_block_below_it (0.000s)
running tests.test_client_terminal_live_work.FrameBlockTest.test_a_frame_without_the_block_is_not_clean
passed tests.test_client_terminal_live_work.FrameBlockTest.test_a_frame_without_the_block_is_not_clean (0.000s)
running tests.test_client_terminal_live_work.PassiveRefreshReadTest.test_state_refresh_reads_are_not_recorded_as_work_actions
passed tests.test_client_terminal_live_work.PassiveRefreshReadTest.test_state_refresh_reads_are_not_recorded_as_work_actions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000953, "status": "passed", "test": "tests.test_client_terminal_live_work.PassiveRefreshReadTest.test_state_refresh_reads_are_not_recorded_as_work_actions", "type": "test_finish"}
running tests.test_client_terminal_live_work.PlainStateAnswerTest.test_internal_stage_and_role_labels_fail_the_plain_answer_check
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.PlainStateAnswerTest.test_internal_stage_and_role_labels_fail_the_plain_answer_check", "type": "test_start"}
passed tests.test_client_terminal_live_work.PlainStateAnswerTest.test_internal_stage_and_role_labels_fail_the_plain_answer_check (0.000s)
running tests.test_client_terminal_live_work.PlainStateAnswerTest.test_the_plain_answer_describes_the_state_in_ordinary_words
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.PlainStateAnswerTest.test_internal_stage_and_role_labels_fail_the_plain_answer_check", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.PlainStateAnswerTest.test_the_plain_answer_describes_the_state_in_ordinary_words", "type": "test_start"}
passed tests.test_client_terminal_live_work.PlainStateAnswerTest.test_the_plain_answer_describes_the_state_in_ordinary_words (0.000s)
running tests.test_client_terminal_live_work.ReleaseHistoryReadingTest.test_release_and_task_transitions_and_actions_are_history
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_client_terminal_live_work.PlainStateAnswerTest.test_the_plain_answer_describes_the_state_in_ordinary_words", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.ReleaseHistoryReadingTest.test_release_and_task_transitions_and_actions_are_history", "type": "test_start"}
passed tests.test_client_terminal_live_work.ReleaseHistoryReadingTest.test_release_and_task_transitions_and_actions_are_history (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000219, "status": "passed", "test": "tests.test_client_terminal_live_work.ReleaseHistoryReadingTest.test_release_and_task_transitions_and_actions_are_history", "type": "test_finish"}
running tests.test_client_terminal_live_work.StateAnswerTextTest.test_the_answer_text_is_the_live_state_block_the_engine_gave
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_live_work.StateAnswerTextTest.test_the_answer_text_is_the_live_state_block_the_engine_gave", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_client_terminal_live_work.StateAnswerTextTest.test_the_answer_text_is_the_live_state_block_the_engine_gave", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.EngineTaskPayloadTest.test_the_task_payload_carries_release_and_requirements", "type": "test_start"}
passed tests.test_client_terminal_live_work.StateAnswerTextTest.test_the_answer_text_is_the_live_state_block_the_engine_gave (0.000s)
running tests.test_client_terminal_verify.EngineTaskPayloadTest.test_the_task_payload_carries_release_and_requirements
passed tests.test_client_terminal_verify.EngineTaskPayloadTest.test_the_task_payload_carries_release_and_requirements (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00266, "status": "passed", "test": "tests.test_client_terminal_verify.EngineTaskPayloadTest.test_the_task_payload_carries_release_and_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_action_entries_hold_a_tool_and_its_result", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_action_entries_hold_a_tool_and_its_result", "type": "test_finish"}
running tests.test_client_terminal_verify.HelperTest.test_action_entries_hold_a_tool_and_its_result
passed tests.test_client_terminal_verify.HelperTest.test_action_entries_hold_a_tool_and_its_result (0.000s)
running tests.test_client_terminal_verify.HelperTest.test_detail_sections_read_one_task_only
passed tests.test_client_terminal_verify.HelperTest.test_detail_sections_read_one_task_only (0.000s)
running tests.test_client_terminal_verify.HelperTest.test_indicator_text_reads_the_current_action_and_absent_is_empty
passed tests.test_client_terminal_verify.HelperTest.test_indicator_text_reads_the_current_action_and_absent_is_empty (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_detail_sections_read_one_task_only", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_detail_sections_read_one_task_only", "type": "test_finish"}
running tests.test_client_terminal_verify.HelperTest.test_single_input_frame_rejects_a_second_border
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_indicator_text_reads_the_current_action_and_absent_is_empty", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_indicator_text_reads_the_current_action_and_absent_is_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_single_input_frame_rejects_a_second_border", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000183, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_single_input_frame_rejects_a_second_border", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_task_entries_parse_compact_list_rows", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_task_entries_parse_compact_list_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_transition_rows_keep_only_arrow_entries", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_transition_rows_keep_only_arrow_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.HelperTest.test_visible_history_bound_rejects_a_flooded_screen", "type": "test_start"}
passed tests.test_client_terminal_verify.HelperTest.test_single_input_frame_rejects_a_second_border (0.000s)
running tests.test_client_terminal_verify.HelperTest.test_task_entries_parse_compact_list_rows
passed tests.test_client_terminal_verify.HelperTest.test_task_entries_parse_compact_list_rows (0.000s)
running tests.test_client_terminal_verify.HelperTest.test_transition_rows_keep_only_arrow_entries
passed tests.test_client_terminal_verify.HelperTest.test_transition_rows_keep_only_arrow_entries (0.000s)
running tests.test_client_terminal_verify.HelperTest.test_visible_history_bound_rejects_a_flooded_screen
passed tests.test_client_terminal_verify.HelperTest.test_visible_history_bound_rejects_a_flooded_screen (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000254, "status": "passed", "test": "tests.test_client_terminal_verify.HelperTest.test_visible_history_bound_rejects_a_flooded_screen", "type": "test_finish"}
running tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_reader_never_breaks_a_step_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_reader_never_breaks_a_step_report", "type": "test_start"}
passed tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_reader_never_breaks_a_step_report (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000364, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_reader_never_breaks_a_step_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_step_observer_never_stops_the_work", "type": "test_start"}
running tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_step_observer_never_stops_the_work
passed tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_step_observer_never_stops_the_work (0.000s)
running tests.test_client_terminal_verify.RequestActivityTest.test_concurrent_sources_pair_each_step_with_its_own_start
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_a_failing_step_observer_never_stops_the_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_concurrent_sources_pair_each_step_with_its_own_start", "type": "test_start"}
passed tests.test_client_terminal_verify.RequestActivityTest.test_concurrent_sources_pair_each_step_with_its_own_start (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000487, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_concurrent_sources_pair_each_step_with_its_own_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_step_events_print_the_start_and_result_of_an_action", "type": "test_start"}
running tests.test_client_terminal_verify.RequestActivityTest.test_step_events_print_the_start_and_result_of_an_action
passed tests.test_client_terminal_verify.RequestActivityTest.test_step_events_print_the_start_and_result_of_an_action (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000172, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_step_events_print_the_start_and_result_of_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_reports_a_stage_change", "type": "test_start"}
running tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_reports_a_stage_change
passed tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_reports_a_stage_change (0.001s)
running tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_stop_event_keeps_thread_methods
FORGEL_TEST_EVENT {"duration": 0.001224, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_reports_a_stage_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_stop_event_keeps_thread_methods", "type": "test_start"}
passed tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_stop_event_keeps_thread_methods (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001141, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_stop_event_keeps_thread_methods", "type": "test_finish"}
running tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_survives_a_failing_read_and_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_survives_a_failing_read_and_report", "type": "test_start"}
passed tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_survives_a_failing_read_and_report (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002071, "status": "passed", "test": "tests.test_client_terminal_verify.RequestActivityTest.test_the_release_stage_watcher_survives_a_failing_read_and_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failed_runtime_operation_reports_failed", "type": "test_start"}
running tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failed_runtime_operation_reports_failed
passed tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failed_runtime_operation_reports_failed (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051903, "status": "passed", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failed_runtime_operation_reports_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failing_step_reporter_never_changes_the_work", "type": "test_start"}
running tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failing_step_reporter_never_changes_the_work
passed tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failing_step_reporter_never_changes_the_work (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049967, "status": "passed", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_a_failing_step_reporter_never_changes_the_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_each_runtime_operation_reports_running_then_completed", "type": "test_start"}
running tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_each_runtime_operation_reports_running_then_completed
passed tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_each_runtime_operation_reports_running_then_completed (0.126s)
FORGEL_TEST_EVENT {"duration": 0.126008, "status": "passed", "test": "tests.test_client_terminal_verify.RuntimeOperationReportingTest.test_each_runtime_operation_reports_running_then_completed", "type": "test_finish"}
running tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_new_and_previous_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_new_and_previous_scenarios_are_declared", "type": "test_start"}
passed tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_new_and_previous_scenarios_are_declared (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002154, "status": "passed", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_new_and_previous_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_removed_no_project_scenarios_are_not_declared", "type": "test_start"}
running tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_removed_no_project_scenarios_are_not_declared
passed tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_removed_no_project_scenarios_are_not_declared (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001384, "status": "passed", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_removed_no_project_scenarios_are_not_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_requirements_marker_names_the_task", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_requirements_marker_names_the_task", "type": "test_finish"}
running tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_requirements_marker_names_the_task
passed tests.test_client_terminal_verify.ScenarioDeclarationTest.test_the_requirements_marker_names_the_task (0.000s)
running tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_start"}
passed tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001264, "status": "passed", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_finish"}
running tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_start"}
passed tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031802, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_start"}
running tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang
passed tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015672, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_finish"}
running tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_start"}
passed tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion (0.488s)
FORGEL_TEST_EVENT {"duration": 0.488434, "status": "passed", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_finish"}
running tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_start"}
passed tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every (0.898s)
running tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events
FORGEL_TEST_EVENT {"duration": 0.898205, "status": "passed", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_start"}
passed tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events (0.308s)
FORGEL_TEST_EVENT {"duration": 0.307622, "status": "passed", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events (0.298s)
FORGEL_TEST_EVENT {"duration": 0.2982, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client (0.489s)
FORGEL_TEST_EVENT {"duration": 0.489194, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running (0.504s)
FORGEL_TEST_EVENT {"duration": 0.504129, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_finish"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_start"}
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly (0.167s)
FORGEL_TEST_EVENT {"duration": 0.167342, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_start"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream (0.712s)
FORGEL_TEST_EVENT {"duration": 0.712201, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (1.527s)
FORGEL_TEST_EVENT {"duration": 1.526999, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (1.579s)
FORGEL_TEST_EVENT {"duration": 1.579059, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (1.577s)
FORGEL_TEST_EVENT {"duration": 1.576755, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (3.213s)
FORGEL_TEST_EVENT {"duration": 3.212982, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (1.827s)
FORGEL_TEST_EVENT {"duration": 1.827089, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (3.384s)
FORGEL_TEST_EVENT {"duration": 3.383952, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (28.375s)
FORGEL_TEST_EVENT {"duration": 28.374896, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (2.199s)
FORGEL_TEST_EVENT {"duration": 2.199295, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001105, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.582s)
FORGEL_TEST_EVENT {"duration": 0.582192, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.555s)
FORGEL_TEST_EVENT {"duration": 0.555491, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.281s)
FORGEL_TEST_EVENT {"duration": 0.281092, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.784s)
FORGEL_TEST_EVENT {"duration": 2.783724, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.050s)
FORGEL_TEST_EVENT {"duration": 0.05018, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.029s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
FORGEL_TEST_EVENT {"duration": 0.028556, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019265, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (3.532s)
FORGEL_TEST_EVENT {"duration": 3.532161, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108381, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (2.399s)
FORGEL_TEST_EVENT {"duration": 2.398517, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.221s)
FORGEL_TEST_EVENT {"duration": 0.220664, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.077s)
FORGEL_TEST_EVENT {"duration": 0.076834, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.022s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
FORGEL_TEST_EVENT {"duration": 0.022149, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012369, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.401s)
FORGEL_TEST_EVENT {"duration": 0.401416, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_a_typing_marker_lands_where_the_caret_was", "type": "test_start"}
running tests.test_client_terminal_behaviours.ComposedTextTest.test_a_typing_marker_lands_where_the_caret_was
passed tests.test_client_terminal_behaviours.ComposedTextTest.test_a_typing_marker_lands_where_the_caret_was (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00017, "status": "passed", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_a_typing_marker_lands_where_the_caret_was", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_the_border_and_the_prompt_are_not_part_of_the_message", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000136, "status": "passed", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_the_border_and_the_prompt_are_not_part_of_the_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_the_wrapped_rows_are_the_message_the_owner_typed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000161, "status": "passed", "test": "tests.test_client_terminal_behaviours.ComposedTextTest.test_the_wrapped_rows_are_the_message_the_owner_typed", "type": "test_finish"}
running tests.test_client_terminal_behaviours.ComposedTextTest.test_the_border_and_the_prompt_are_not_part_of_the_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_every_project_is_drawn", "type": "test_start"}
passed tests.test_client_terminal_behaviours.ComposedTextTest.test_the_border_and_the_prompt_are_not_part_of_the_message (0.000s)
running tests.test_client_terminal_behaviours.ComposedTextTest.test_the_wrapped_rows_are_the_message_the_owner_typed
passed tests.test_client_terminal_behaviours.ComposedTextTest.test_the_wrapped_rows_are_the_message_the_owner_typed (0.000s)
running tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_every_project_is_drawn
passed tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_every_project_is_drawn (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_every_project_is_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_the_work_area_is_drawn", "type": "test_start"}
running tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_the_work_area_is_drawn
passed tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_the_work_area_is_drawn (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_first_screen_that_names_the_work_area_is_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_screen_before_the_work_is_drawn_is_not_the_first_screen", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_screen_before_the_work_is_drawn_is_not_the_first_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_statement_that_no_project_is_set_alone_is_not_drawn", "type": "test_start"}
running tests.test_client_terminal_behaviours.FirstFrameTest.test_a_screen_before_the_work_is_drawn_is_not_the_first_screen
passed tests.test_client_terminal_behaviours.FirstFrameTest.test_a_screen_before_the_work_is_drawn_is_not_the_first_screen (0.000s)
running tests.test_client_terminal_behaviours.FirstFrameTest.test_a_statement_that_no_project_is_set_alone_is_not_drawn
passed tests.test_client_terminal_behaviours.FirstFrameTest.test_a_statement_that_no_project_is_set_alone_is_not_drawn (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FirstFrameTest.test_a_statement_that_no_project_is_set_alone_is_not_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_finished_code_block_is_not_a_frame_fragment", "type": "test_start"}
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_finished_code_block_is_not_a_frame_fragment
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_finished_code_block_is_not_a_frame_fragment (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_finished_code_block_is_not_a_frame_fragment", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_missing_the_second_block_row_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_missing_the_second_block_row_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_with_no_row_for_the_block_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_with_no_row_for_the_block_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_labelled_state_rule_is_not_a_frame_fragment", "type": "test_start"}
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_missing_the_second_block_row_is_refused
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_missing_the_second_block_row_is_refused (0.000s)
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_with_no_row_for_the_block_is_refused
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_frame_with_no_row_for_the_block_is_refused (0.000s)
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_labelled_state_rule_is_not_a_frame_fragment
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_labelled_state_rule_is_not_a_frame_fragment (0.000s)
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_labelled_state_rule_is_not_a_frame_fragment", "type": "test_finish"}
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_leftover_rule_below_the_frame_is_stray
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_leftover_rule_below_the_frame_is_stray", "type": "test_start"}
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_leftover_rule_below_the_frame_is_stray (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_leftover_rule_below_the_frame_is_stray", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_missing_frame_fails", "type": "test_start"}
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_missing_frame_fails
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_missing_frame_fails (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_missing_frame_fails", "type": "test_finish"}
running tests.test_client_terminal_behaviours.FrameCleanTest.test_a_side_character_below_the_frame_is_stray
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_side_character_below_the_frame_is_stray", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_a_side_character_below_the_frame_is_stray", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_an_extra_row_below_the_block_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_an_extra_row_below_the_block_is_refused", "type": "test_finish"}
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_a_side_character_below_the_frame_is_stray (0.000s)
running tests.test_client_terminal_behaviours.FrameCleanTest.test_an_extra_row_below_the_block_is_refused
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_an_extra_row_below_the_block_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_an_intact_frame_with_the_two_line_block_below_passes", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.FrameCleanTest.test_an_intact_frame_with_the_two_line_block_below_passes", "type": "test_finish"}
running tests.test_client_terminal_behaviours.FrameCleanTest.test_an_intact_frame_with_the_two_line_block_below_passes
passed tests.test_client_terminal_behaviours.FrameCleanTest.test_an_intact_frame_with_the_two_line_block_below_passes (0.000s)
running tests.test_client_terminal_behaviours.LiveStateTest.test_a_screen_without_an_input_window_states_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_screen_without_an_input_window_states_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_screen_without_an_input_window_states_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_session_that_is_working_says_so_in_its_live_area", "type": "test_start"}
passed tests.test_client_terminal_behaviours.LiveStateTest.test_a_screen_without_an_input_window_states_nothing (0.000s)
running tests.test_client_terminal_behaviours.LiveStateTest.test_a_session_that_is_working_says_so_in_its_live_area
passed tests.test_client_terminal_behaviours.LiveStateTest.test_a_session_that_is_working_says_so_in_its_live_area (0.000s)
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_session_that_is_working_says_so_in_its_live_area", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_state_left_in_the_dialogue_is_not_the_live_state", "type": "test_start"}
running tests.test_client_terminal_behaviours.LiveStateTest.test_a_state_left_in_the_dialogue_is_not_the_live_state
passed tests.test_client_terminal_behaviours.LiveStateTest.test_a_state_left_in_the_dialogue_is_not_the_live_state (0.000s)
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_a_state_left_in_the_dialogue_is_not_the_live_state", "type": "test_finish"}
running tests.test_client_terminal_behaviours.LiveStateTest.test_the_live_area_state_is_the_one_the_session_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_the_live_area_state_is_the_one_the_session_holds", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.LiveStateTest.test_the_live_area_state_is_the_one_the_session_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_folder_derived_project_is_recognised", "type": "test_start"}
passed tests.test_client_terminal_behaviours.LiveStateTest.test_the_live_area_state_is_the_one_the_session_holds (0.000s)
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_folder_derived_project_is_recognised
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_folder_derived_project_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_folder_derived_project_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_row_that_states_no_source_states_none", "type": "test_start"}
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_row_that_states_no_source_states_none
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_row_that_states_no_source_states_none (0.000s)
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_row_that_states_no_source_states_none", "type": "test_finish"}
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_statement_of_no_project_is_not_an_origin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_statement_of_no_project_is_not_an_origin", "type": "test_start"}
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_statement_of_no_project_is_not_an_origin (0.000s)
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_a_statement_of_no_project_is_not_an_origin", "type": "test_finish"}
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_engine_source_is_still_read_so_the_gate_can_refuse_it
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_engine_source_is_still_read_so_the_gate_can_refuse_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_engine_source_is_still_read_so_the_gate_can_refuse_it", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_engine_source_is_still_read_so_the_gate_can_refuse_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_inherited_row_is_not_read_as_a_folder_row", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_inherited_row_is_not_read_as_a_folder_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_the_owner_s_own_selection_is_recognised", "type": "test_start"}
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_inherited_row_is_not_read_as_a_folder_row
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_an_inherited_row_is_not_read_as_a_folder_row (0.000s)
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ProjectOriginTest.test_the_owner_s_own_selection_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_plain_stage_is_read", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_plain_stage_is_read", "type": "test_finish"}
running tests.test_client_terminal_behaviours.ProjectOriginTest.test_the_owner_s_own_selection_is_recognised
passed tests.test_client_terminal_behaviours.ProjectOriginTest.test_the_owner_s_own_selection_is_recognised (0.000s)
running tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_plain_stage_is_read
passed tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_plain_stage_is_read (0.000s)
running tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_row_without_a_release_names_no_stage
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_row_without_a_release_names_no_stage", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_row_without_a_release_names_no_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_version_before_the_stage_is_left_out", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_version_before_the_stage_is_left_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_an_unknown_release_states_no_stage_of_the_record", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.ReleaseStageTest.test_an_unknown_release_states_no_stage_of_the_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_a_narrowed_list_holds_only_its_entry", "type": "test_start"}
passed tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_row_without_a_release_names_no_stage (0.000s)
running tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_version_before_the_stage_is_left_out
passed tests.test_client_terminal_behaviours.ReleaseStageTest.test_a_version_before_the_stage_is_left_out (0.000s)
running tests.test_client_terminal_behaviours.ReleaseStageTest.test_an_unknown_release_states_no_stage_of_the_record
passed tests.test_client_terminal_behaviours.ReleaseStageTest.test_an_unknown_release_states_no_stage_of_the_record (0.000s)
running tests.test_client_terminal_behaviours.SuggestionRowsTest.test_a_narrowed_list_holds_only_its_entry
passed tests.test_client_terminal_behaviours.SuggestionRowsTest.test_a_narrowed_list_holds_only_its_entry (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_a_narrowed_list_holds_only_its_entry", "type": "test_finish"}
running tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_list_is_read_without_the_work_rows
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_list_is_read_without_the_work_rows", "type": "test_start"}
passed tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_list_is_read_without_the_work_rows (0.000s)
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_list_is_read_without_the_work_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_live_indicator_row_is_not_part_of_the_suggestion_list", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_live_indicator_row_is_not_part_of_the_suggestion_list", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_prompt_row_is_the_row_the_prompt_stands_on", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_prompt_row_is_the_row_the_prompt_stands_on", "type": "test_finish"}
running tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_live_indicator_row_is_not_part_of_the_suggestion_list
passed tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_live_indicator_row_is_not_part_of_the_suggestion_list (0.000s)
running tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_prompt_row_is_the_row_the_prompt_stands_on
passed tests.test_client_terminal_behaviours.SuggestionRowsTest.test_the_prompt_row_is_the_row_the_prompt_stands_on (0.000s)
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_newer_list_states_where_each_project_stands_now
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_newer_list_states_where_each_project_stands_now", "type": "test_start"}
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_newer_list_states_where_each_project_stands_now (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000239, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_newer_list_states_where_each_project_stands_now", "type": "test_finish"}
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_that_is_not_listed_states_no_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_that_is_not_listed_states_no_state", "type": "test_start"}
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_that_is_not_listed_states_no_state (0.000s)
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_that_is_not_listed_states_no_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_the_wrap_split_is_read_back_whole", "type": "test_start"}
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_the_wrap_split_is_read_back_whole
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_the_wrap_split_is_read_back_whole", "type": "test_finish"}
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_project_the_wrap_split_is_read_back_whole (0.000s)
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_screen_without_a_list_states_no_state
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_screen_without_a_list_states_no_state (0.000s)
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_state_the_wrap_split_is_the_state_that_was_written
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_screen_without_a_list_states_no_state", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_screen_without_a_list_states_no_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_state_the_wrap_split_is_the_state_that_was_written", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_state_the_wrap_split_is_the_state_that_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_every_project_is_read_with_its_own_state", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.UnfilteredListTest.test_every_project_is_read_with_its_own_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_a_character_the_window_lost_is_visible", "type": "test_start"}
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_a_state_the_wrap_split_is_the_state_that_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_a_character_the_window_lost_is_visible", "type": "test_finish"}
running tests.test_client_terminal_behaviours.UnfilteredListTest.test_every_project_is_read_with_its_own_state
passed tests.test_client_terminal_behaviours.UnfilteredListTest.test_every_project_is_read_with_its_own_state (0.000s)
running tests.test_client_terminal_behaviours.WindowLinesTest.test_a_character_the_window_lost_is_visible
passed tests.test_client_terminal_behaviours.WindowLinesTest.test_a_character_the_window_lost_is_visible (0.000s)
running tests.test_client_terminal_behaviours.WindowLinesTest.test_a_space_the_window_lost_is_visible
passed tests.test_client_terminal_behaviours.WindowLinesTest.test_a_space_the_window_lost_is_visible (0.000s)
running tests.test_client_terminal_behaviours.WindowLinesTest.test_rows_that_carry_no_prompt_hold_no_message
passed tests.test_client_terminal_behaviours.WindowLinesTest.test_rows_that_carry_no_prompt_hold_no_message (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_a_space_the_window_lost_is_visible", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_a_space_the_window_lost_is_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_rows_that_carry_no_prompt_hold_no_message", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_rows_that_carry_no_prompt_hold_no_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_the_padding_up_to_the_border_is_not_the_message", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_the_padding_up_to_the_border_is_not_the_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_the_rows_hold_the_message_with_its_spaces", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_client_terminal_behaviours.WindowLinesTest.test_the_rows_hold_the_message_with_its_spaces", "type": "test_finish"}
running tests.test_client_terminal_behaviours.WindowLinesTest.test_the_padding_up_to_the_border_is_not_the_message
passed tests.test_client_terminal_behaviours.WindowLinesTest.test_the_padding_up_to_the_border_is_not_the_message (0.000s)
running tests.test_client_terminal_behaviours.WindowLinesTest.test_the_rows_hold_the_message_with_its_spaces
passed tests.test_client_terminal_behaviours.WindowLinesTest.test_the_rows_hold_the_message_with_its_spaces (0.000s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051526, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events (0.287s)
FORGEL_TEST_EVENT {"duration": 0.287095, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007696, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work (0.043s)
FORGEL_TEST_EVENT {"duration": 0.042585, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project (0.112s)
FORGEL_TEST_EVENT {"duration": 0.111959, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031137, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held (0.117s)
FORGEL_TEST_EVENT {"duration": 0.116525, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request (0.656s)
FORGEL_TEST_EVENT {"duration": 0.65647, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds (0.271s)
FORGEL_TEST_EVENT {"duration": 0.270724, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108312, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project (0.072s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held
FORGEL_TEST_EVENT {"duration": 0.071551, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053734, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007764, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007908, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events (0.268s)
FORGEL_TEST_EVENT {"duration": 0.268015, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_state_queries_answer_from_live_state_while_the_projects_work_is_held", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_state_queries_answer_from_live_state_while_the_projects_work_is_held
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_state_queries_answer_from_live_state_while_the_projects_work_is_held (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040365, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_state_queries_answer_from_live_state_while_the_projects_work_is_held", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers (0.078s)
FORGEL_TEST_EVENT {"duration": 0.077571, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062019, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work", "type": "test_finish"}
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000505, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_start"}
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000423, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_finish"}
running tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_finish"}
running tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_start"}
passed tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_finish"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001398, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready", "type": "test_finish"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001493, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said", "type": "test_finish"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget (0.402s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned
FORGEL_TEST_EVENT {"duration": 0.401935, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned (0.183s)
FORGEL_TEST_EVENT {"duration": 0.182673, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit (0.313s)
FORGEL_TEST_EVENT {"duration": 0.313321, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket (0.000s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe (0.074s)
FORGEL_TEST_EVENT {"duration": 0.073623, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty (0.000s)
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read
FORGEL_TEST_EVENT {"duration": 0.00036, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read (0.000s)
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read
FORGEL_TEST_EVENT {"duration": 0.000207, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_finish"}
running tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_start"}
passed tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository (0.288s)
FORGEL_TEST_EVENT {"duration": 0.287926, "status": "passed", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_start"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_start"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000935, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_finish"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000283, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_finish"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared (0.229s)
FORGEL_TEST_EVENT {"duration": 0.229118, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_start"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children (0.270s)
FORGEL_TEST_EVENT {"duration": 0.270251, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_finish"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000449, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_start"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining (0.000s)
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.8e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00049, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001729, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001366, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
running tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_start"}
passed tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005564, "status": "passed", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_start"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_start"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204899, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_finish"}

----------------------------------------------------------------------
Ran 183 tests in 64.199s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 183, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: docs/program/agent/20261227174240_prove-live-work-visibility-step-level-pi.review.md — Read the latest review feedback for this task.
- search_files: status_answers|_plain_answer|internal_label|missing ordinary|nobody is working|working agent @ tests/e2e/run_client_terminal_e2e.py — Locate the status_answers scenario to inspect its checks.
- read_file: docs/program/agent/20261227174240_prove-live-work-visibility-step-level-pi.review.md — Read the remaining review verdict details.
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect the status_answers scenario implementation.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the rest of the status_answers scenario checks.
- recall: from 1104 — See the last test runs and git status from the previous attempt.
- search_files: state_replies|status_answers|The current release is|Right now @ tests — Find the scripted state answer fixture used by status_answers.
- run: ['git', 'log', '--oneline', '-15'] — See recent commits to understand what is already committed.
- read_file: docs/program/agent/20261227174240_prove-live-work-visibility-step-level-pi.review.md — Read the review conclusion and non-blocking observations.
- run: ['git', 'log', '--oneline', '--date=iso', '--pretty=%h %ad %s', '-8'] — Inspect commit timestamps and order of recent commits.
- run: ['git', 'log', '--oneline', '-5', '--', 'tests/e2e/run_client_terminal_e2e.py', 'tests/test_live_work_reporting.py', 'src/forgel/work_state.py'] — Find the last commits touching the task's files.
- run: ['git', 'show', '--stat', '--oneline', '9b15c823'] — See which files the other task's last commit changed.
- run: ['git', 'show', '9b15c823', '--', 'tests/e2e/run_client_terminal_e2e.py', 'tests/e2e/terminal_driver.py'] — Inspect how the other task changed the e2e terminal scenarios.
- run: ['git', 'log', '--oneline', '--pretty=%h %ad %s', '--date=iso', '-12', '--', 'tests/e2e/run_client_terminal_e2e.py', 'tests/e2e/terminal_driver.py', 'tests/e2e/scripted_responder.py'] — List recent commits touching the terminal e2e files with timestamps.
- run: ['git', 'log', '-3', '--stat', '--oneline', '--', 'tests/e2e/run_client_terminal_e2e.py'] — See the recent changes to the terminal e2e scenario file.
- read_file: tests/e2e/terminal_driver.py — Inspect the scripted model bridge answer generation and internal answer label detection.
- read_file: tests/e2e/terminal_driver.py — Read the plain state answer builder and label detection.
- search_files: def internal_answer_labels|def drawn_text|def answer_block|def screen_lines @ tests/e2e — Locate helper functions used by status_answers.
- read_file: src/forgel/work_state.py — Inspect the live work state and its rendering to the screen and answers.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read drawn_text and screen helpers.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read answer_block and internal_answer_labels helpers.
- read_file: src/forgel/work_state.py — Read the middle of work_state to see state fields and rendering.
- search_files: ^def (state|render|_stage_words|stage_words|_answer_lines|_render_lines) @ src/forgel/work_state.py — Locate the state and render functions in work_state.
- read_file: src/forgel/work_state.py — Read the rest of work_state: state fields and render.
- read_file: src/forgel/work_state.py — Read the state dict and render function.
- run: ['python3', '-m', 'unittest', 'tests.test_live_work_reporting', 'tests.test_client_terminal_live_work', 'tests.test_client_terminal_verify', 'tests.test_daemon_event_stream', 'tests.test_command_forwarding', 'tests.test_client_terminal_behaviours', 'tests.test_supervisor_routing', 'tests.test_client_terminal_gate'] — Run the task's unit test command to check the current working tree state.
- run: ['env', 'FORGEL_E2E_SCENARIOS=status_answers', 'PYTHONPATH=src', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the status_answers real-terminal scenario to see whether it currently passes.
- run: ['ls', '-la', 'docs/program/agent/'] — List the task's process reports with timestamps to understand the latest state.
- read_file: docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json — Read the task record to see its latest status, review rounds and feedback.
- bash: ls -la docs/program/agent/20261227174240_prove-live-work-visibility-step-level-pi* docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json docs/program/specs/20261227174240_prove-live-work-visibility-step-level-pi.md 2>&1; date — Check the timestamps of this task's reports and current time.
- bash: python3 -c "
import json
d=json.load(open('docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json'))
print({k:v for k,v in d.items() if k not in ('requirements','acceptance','changes','events','history','decisions','attempts')})
" 2>&1 | head -60 — Print the task record's non-list fields to see status and review outcome.
- run: ['ls', '-la', 'docs/program/agent/', 'docs/program/specs/', '--time-style=long-iso'] — List docs directories to check timestamps.
- run: ['python3', '-c', "import json,os,glob\nfor p in sorted(glob.glob('docs/program/agent/20261227174240_prove*'))+sorted(glob.glob('docs/program/specs/20261227174240_prove*'))+['docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json']:\n    print(os.path.getmtime(p), p)"] — Print modification times of this task's process files.
- run: ['python3', '-c', "import json\nd=json.load(open('docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json'))\nprint(list(d.keys()))\nfor k in ('status','stage','review','qa','attempts','rework'):\n    if k in d: print(k, json.dumps(d[k])[:2000])"] — Inspect task record keys and current status fields.
- search_files: "status"|"stage"|review_notes|feedback|attempt|rework|verdict @ docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json — Find the task record's status, review feedback and attempt history.
- run: ['python3', '-c', "import json\nd=json.load(open('docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json'))\nprint(list(d.keys()))\nfor k,v in d.items():\n    s=json.dumps(v)\n    print(k, type(v).__name__, len(s))"] — List the keys and sizes of the task record.
- read_file: docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json — Read the end of the task record where the latest entries live.
- read_file: docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json — Read the last lines of the task record.
- run: ['ls', '-la', 'tests/test_live_work_reporting.py', 'tests/test_supervisor_routing.py', 'src/forgel/work_state.py', 'src/forgel/client_cli.py', 'src/forgel/locales/en.json', 'tests/e2e/run_client_terminal_e2e.py', 'tests/e2e/terminal_driver.py', 'docs/daemon-api.md'] — Check modification times of the task's changed files relative to the review.
- run: ['git', 'diff', '--stat'] — See the size of the uncommitted diff.
- run: ['git', 'diff', 'src/forgel/work_state.py', 'src/forgel/locales/en.json', 'src/forgel/locales/ru.json', 'src/forgel/client_cli.py', 'docs/daemon-api.md'] — Review the uncommitted product changes carried from the previous attempt.
- run: ['git', 'log', '--oneline', '-12'] — Check for a new commit carrying the previous attempt's changes.
- run: ['git', 'status', '--porcelain'] — See the current working tree state.
- run: ['git', 'log', '--oneline', '-3', '--', 'src/forgel/locales/en.json', 'src/forgel/client_cli.py', 'src/forgel/work_state.py', 'tests/test_live_work_reporting.py', 'tests/test_supervisor_routing.py'] — Find the last commit touching the previously changed files.
- search_files: live_activity_task_review|in independent review|independent review|в независимой проверке @ src/forgel — Check whether the review wording change is present in the current tree.
- search_files: SharedOrdinaryWordingTest|test_the_release_reports_its_own_finished_and_total_task_counts|test_state_queries_answer_from_live_state_while_the_projects_work_is_held @ tests — Check whether the previous attempt's tests are present in the current tree.
- run: ['git', 'show', 'HEAD:src/forgel/locales/en.json'] — Inspect the committed English locale to verify the review wording.
- run: ['git', 'show', '--stat', '7da55251', 'a76e4b7c', 'fa9cbd15'] — See what the task's previous commits changed.
- run: ['git', 'diff', 'docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json'] — See how the runtime changed the task record to understand why this retry runs.
- search_files: 2026-12-30 @ docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json — Find entries dated 12-30 in the task record explaining the re-queue.
- search_files: rework_count|13:41:04|14:14:32 @ docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json — Locate rework and state-history entries in the task record.
- read_file: docs/program/tasks/20261227174240_prove-live-work-visibility-step-level-pi.json — Read the task record's state history and rework entries.
- search_files: def begin|def owner_alive|def finish|def _owner|owner @ src/forgel/activity.py — Inspect activity.begin and owner_alive to see how an open action is considered live.
- read_file: src/forgel/activity.py — Read activity.begin and record fields.
- read_file: src/forgel/activity.py — Read owner_alive to see when an open action counts as live.
- run: ['git', 'show', 'fa9cbd15', '--', 'tests/e2e/run_client_terminal_e2e.py'] — Inspect the previous fix to the status_answers scenario.
- read_file: tests/test_client_terminal_live_work.py — Read the unit tests for the plain state answer fixture.
- read_file: tests/e2e/terminal_driver.py — Re-read the plain state answer builder to edit it if needed.
- read_file: tests/test_client_terminal_verify.py — See how the scenario list is verified by unit tests.
- read_file: tests/e2e/run_client_terminal_e2e.py — Re-read the status_answers scenario body to prepare exact edits.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Make the state-agreement property also reject contradictory statements and a missing working agent.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge the ordinary-words property only by internal labels and missing ordinary wording, and check terminal showing separately.
- run: ['env', 'FORGEL_E2E_SCENARIOS=status_answers', 'PYTHONPATH=src', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the corrected status_answers judgement passes against the real client and engine.
- search_files: run_client_terminal_e2e|FORGEL_E2E_SCENARIOS|scenarios: @ environment.yaml — Find the declared real-terminal e2e command and scenario list.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the whole declared real-terminal scenario set from reset state to confirm every scenario, including status_answers, passes.
- run: ['python3', '-m', 'unittest', 'tests.test_live_work_reporting', 'tests.test_client_terminal_live_work', 'tests.test_client_terminal_verify', 'tests.test_daemon_event_stream', 'tests.test_command_forwarding', 'tests.test_client_terminal_behaviours', 'tests.test_supervisor_routing', 'tests.test_client_terminal_gate'] — Re-run the task's unit test command after the status_answers judgement fix.
- run: ['git', 'diff', '--stat'] — See the change set produced by this attempt.
- read_file: tests/e2e/README.md — Check the scenario documentation for status_answers consistency.
- run: ['git', 'diff', 'tests/e2e/run_client_terminal_e2e.py'] — Review the exact change made to the status_answers scenario.
