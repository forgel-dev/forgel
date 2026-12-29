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
