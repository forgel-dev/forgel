# Task Spec: Stream the live progress of the running task and release from the engine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream the live progress of the running task and release from the engine |
| Project | — |
| Task | `20261207111152_stream-the-live-progress-of-the-running-` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-07T11:11:52+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When the owner sends work to the engine, the engine accepts it and then reports nothing until the whole job is done. A caller that follows the session's work learns only the closing answer, never which stage the work reached or what happened on the way there, so a client has nothing to show while the engine works and the owner sits in front of a silent wait (D-039). The engine therefore has to report the progress of the task it is working on, and of a release while one runs, as ordered updating reports that accompany the work itself.

**Outcome:** While a task or a release is worked on for the session's active project, anyone following the session's work receives ordered, updating progress: the stage the work is in, what the work is doing there, every move into the next stage, and one report of the recorded final state. A reader is told plainly when nothing is running and again when the last work stops. A reader that attaches after the work has begun is first shown the stage already reached. Stopping to read neither stalls the work nor changes its recorded result, and no other project's work is ever reported as this session's progress.

## Product Intent

Forgel Code should feel like a normal session in the right project, and while work runs the owner must see it progressing rather than a silent wait. This task delivers the engine side of that: true, ordered progress that a client can display while the engine works, without inventing a second source of truth or a second notification channel.

## User Experience

The owner sends a task and, while the engine works on it, watches the stage the work is in and what is happening there appear and update, instead of an empty screen until the answer arrives. When the run moves on to a release, the release and its stages appear in the same place in the same order, and when everything has finished the owner is told that the work has stopped. Nothing the owner sees during the work contradicts the result that is finally recorded.

## Roadmap

—

## Goals

- Remove the silent wait: the engine reports what it is doing while the work happens, not only when it is done.
- Make the current task's and release's stage and activity visible to anyone following the session.
- Keep a single source of truth, so reported progress never contradicts the recorded result.
- Let a reader that attaches late, or stalls, still see the true current state without stalling the work.

## Non-Goals

- Changing the engine's own project selection rules
- Changing the stage order, gates, approvals, review or acceptance rules of task and release work
- Rendering, layout, colours or keyboard behaviour of the terminal client — the client's own change owns that
- A second notification channel outside the session the work belongs to
- Streaming the agent's own output token by token, or a transcript of the work as it runs
- Prescribing how a client must draw the progress it receives

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | D-039, owner's remark 3 of the current remarks |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | D-041, the conversation about the client screen plus this message |
| — | The client is a thin UI over the engine's operations; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent quality review, code review and release approval stay in the engine. | D-002 |
| — | The base parameterized command surface stays in the engine; the separate client replaces the interactive chat mode. | D-003 |
| — | Every client-facing operation is an engine operation, and the active project is an engine-side session with the default local key. | D-007 |
| — | The engine may be changed when that is required to reach the agreed experience. | D-017, D-022, D-026 |
| — | Verification on stubs or simulated input does not count; the client's real terminal handling must be exercised. | D-019, D-020 |

## Functional Requirements

- **FR-1**: Task progress: while the engine works a task for the session's active project, a caller following the session's work receives progress reports before the work finishes, rather than only a closing answer at the end.
- **FR-2**: Task progress: each report names the stage the task work is in and what the work is doing in that stage, using the states the project already records for tasks.
- **FR-3**: Task progress: every move into a new stage produces a new report, and the reports keep the order in which the work happened relative to the session's other events.
- **FR-4**: Task progress: a caller that starts following while a task is already in progress is first told the stage already reached, then the following transitions.
- **FR-5**: Task progress: when the task reaches its recorded final state — accepted, failed, cancelled or blocked — that state is reported once and no further stage for that task follows.
- **FR-6**: Release progress: while a release runs for the session's active project, the release and the stage it is in are reported, and every stage change is reported as it happens.
- **FR-7**: Release progress: the release's recorded final state — published, or not published — is reported once, and no further release stage follows it.
- **FR-8**: Release progress: task reports and release reports share one order that matches the work, so a reader can tell that a task finished and a release started, or the reverse.
- **FR-9**: Faithfulness: a reported stage or state is always one actually recorded for that task or release at the moment it is reported; nothing is reported before it begins and no final state before it is recorded.
- **FR-10**: Faithfulness: following progress, or not following it, never changes the recorded outcome — the same work ends in the same recorded state and with the same evidence either way.
- **FR-11**: Idleness: when a caller starts following the work and nothing is running for the session's active project, it is told plainly that the work is idle.
- **FR-12**: Idleness: when the last running work finishes, idleness is stated again so a reader knows the work has stopped.
- **FR-13**: Independence: a caller that stops following progress does not stall or fail the work; the work reaches the same recorded end state and evidence.
- **FR-14**: Independence: a message sent while work runs is accepted, starts after the running work's outcome, and does not reorder the running work's progress reports.
- **FR-15**: Independence: progress concerns only the session's active project; another project's work is never reported as this session's progress.

## User Stories

- As the owner, I want the engine to report the stage and activity of the task it is working on while it works, so that I see movement instead of a silent wait.
- As the owner, I want the running release's stages reported alongside the task's, so that I can follow the run through to publication without losing track between task work and release work.
- As a client author, I want to be told plainly when nothing is running, so that I can show idleness rather than an empty screen.
- As a client author, I want the current stage delivered when I start following mid-work, so that I can show the true state after a restart.

## Acceptance Criteria

- **AC-1**: Task progress: in a run that works a task, the task's stage reports arrive before the run finishes, and each of them names the stage and the activity.
- **AC-2**: Task progress: a caller that starts following after a task has begun is first told the stage already reached, then the later transitions.
- **AC-3**: Task progress: the task's recorded final state is reported exactly once, and no later stage for that task follows it.
- **AC-4**: Task progress: the task's reports and the session's other events appear in the order in which the work actually happened.
- **AC-5**: Release progress: a running release's stages are reported while it runs, and its recorded final state is reported exactly once.
- **AC-6**: Release progress: task reports and release reports share one order across the changeover from task work to release work.
- **AC-7**: Release progress: no release stage is reported for a project that has no release running.
- **AC-8**: Faithfulness: every reported stage matches the state recorded for that task or release at that moment, as the recorded evidence shows.
- **AC-9**: Faithfulness: the same work ends with identical recorded task and release states and evidence whether or not a caller followed the progress.
- **AC-10**: Idleness: a caller that starts with nothing running is told the work is idle, and is told so again after the last work ends.
- **AC-11**: Independence: a run in which the caller stops following mid-work still finishes and records the same final state and evidence as one in which it kept following.
- **AC-12**: Independence: a message sent while work runs is accepted, starts after the running work's outcome, and does not reorder the running work's reports.
- **AC-13**: Independence: no report carries a task or a release of a project other than the session's active project.

## Work Packages

### 1. Task lifecycle progress
- Task progress: while the engine works a task for the session's active project, a caller following the session's work receives progress reports before the work finishes, rather than only a closing answer at the end.
- Task progress: each report names the stage the task work is in and what the work is doing in that stage, using the states the project already records for tasks.
- Task progress: every move into a new stage produces a new report, and the reports keep the order in which the work happened relative to the session's other events.
- Task progress: a caller that starts following while a task is already in progress is first told the stage already reached, then the following transitions.
- Task progress: when the task reaches its recorded final state — accepted, failed, cancelled or blocked — that state is reported once and no further stage for that task follows.
- Task progress: in a run that works a task, the task's stage reports arrive before the run finishes, and each of them names the stage and the activity.
- Task progress: a caller that starts following after a task has begun is first told the stage already reached, then the later transitions.
- Task progress: the task's recorded final state is reported exactly once, and no later stage for that task follows it.
- Task progress: the task's reports and the session's other events appear in the order in which the work actually happened.

### 2. Release progress and the changeover from task work
- Release progress: while a release runs for the session's active project, the release and the stage it is in are reported, and every stage change is reported as it happens.
- Release progress: the release's recorded final state — published, or not published — is reported once, and no further release stage follows it.
- Release progress: task reports and release reports share one order that matches the work, so a reader can tell that a task finished and a release started, or the reverse.
- Release progress: a running release's stages are reported while it runs, and its recorded final state is reported exactly once.
- Release progress: task reports and release reports share one order across the changeover from task work to release work.
- Release progress: no release stage is reported for a project that has no release running.

### 3. Faithful reporting with no side effects on the work
- Faithfulness: a reported stage or state is always one actually recorded for that task or release at the moment it is reported; nothing is reported before it begins and no final state before it is recorded.
- Faithfulness: following progress, or not following it, never changes the recorded outcome — the same work ends in the same recorded state and with the same evidence either way.
- Faithfulness: every reported stage matches the state recorded for that task or release at that moment, as the recorded evidence shows.
- Faithfulness: the same work ends with identical recorded task and release states and evidence whether or not a caller followed the progress.

### 4. Idle state
- Idleness: when a caller starts following the work and nothing is running for the session's active project, it is told plainly that the work is idle.
- Idleness: when the last running work finishes, idleness is stated again so a reader knows the work has stopped.
- Idleness: a caller that starts with nothing running is told the work is idle, and is told so again after the last work ends.

### 5. Reader independence and project scope
- Independence: a caller that stops following progress does not stall or fail the work; the work reaches the same recorded end state and evidence.
- Independence: a message sent while work runs is accepted, starts after the running work's outcome, and does not reorder the running work's progress reports.
- Independence: progress concerns only the session's active project; another project's work is never reported as this session's progress.
- Independence: a run in which the caller stops following mid-work still finishes and records the same final state and evidence as one in which it kept following.
- Independence: a message sent while work runs is accepted, starts after the running work's outcome, and does not reorder the running work's reports.
- Independence: no report carries a task or a release of a project other than the session's active project.

## End-to-end Scope

—

## Scope Boundaries

- Progress for the lifecycle of the task the engine is working on for the session's active project, delivered while the work happens
- Progress for a running release of the same project, including the changeover between task work and release work
- The stage, the activity within the stage, every transition, and one report of the recorded final state for both the task and the release
- The current stage delivered to a reader that starts following after the work has already begun
- A plain statement of idleness when nothing is running, and its return once the last work stops
- Reported stages that always match what has been recorded for the work, with no change to the work's outcome or evidence
- Progress limited to the session's active project
- A message sent while work runs being accepted and started after the running work's outcome, without reordering the running work's reports
- Changing the engine's own project selection rules
- Changing the stage order, gates, approvals, review or acceptance rules of task and release work
- Rendering, layout, colours or keyboard behaviour of the terminal client — the client's own change owns that
- A second notification channel outside the session the work belongs to
- Streaming the agent's own output token by token, or a transcript of the work as it runs
- Prescribing how a client must draw the progress it receives

## Risks

- Progress that forces a client to reprint its screen could reintroduce the repeated-output and lost-selection defects the owner reported (D-018); the client change owns that, and the engine must not require it.
- If the engine waits for its reader before continuing, a stalled reader could hang the work indefinitely.
- Release work runs separately from task work, so the changeover could report a release before it has actually started, or lose the order between the two.
- Reading progress from state that is still being written risks reporting a stage or a final state that is not yet true.
- An imprecise project determination could report another project's work as this session's progress.
- If reported progress drifts from the recorded states, a client would show progress that contradicts the work's own evidence.
- The owner's expectation of visible progress end to end is met only together with the client change that displays it and its real-terminal verification; this task alone cannot satisfy that whole experience, and the gap must not be papered over here.

## Open Questions

- None.

## Assumptions

- 'Live progress' means stage-level reporting — the stage, the activity within it, every transition and one final report — not token-level streaming of the agent's output.
- Progress covers the task the engine is currently working on for the session's active project, whether that work was started from this session or in the background for the same project.
- The final states named in the reports are the states already recorded for tasks and for releases; no new state vocabulary is invented.
- Progress accompanies the work inside the session the work belongs to, so its order relative to the conversation's own events is meaningful.
- The real-terminal proof that a client displays this progress belongs to the client change; this task's evidence is the progress the engine reports.
- The existing behaviour of a caller that does not follow progress is unchanged, including the answer it receives at the end.

## Related Documents

- PLAN.md
- AGENTS.md
- FORGEL.md
- docs/engine-behaviour.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of engine-side live progress for the running task and release
- 1.1.0 — grouped requirements and acceptance criteria into cohesive work packages, restated the behaviour without implementation detail, and removed the documentation check
- 1.2.0 — gave every work package an explicit title
- 1.3.0 — removed the remaining implementation detail from the non-goals
- 2.0.0 — rewrote the document from a clean source and restored the complete requirement and acceptance set for the live progress of the running task and release
- 2.1.0 — grouped every requirement and acceptance criterion into five titled work packages with integer indices, removed the end-to-end declaration so the task is proven by unit tests only, and stripped the remaining non-behavioural wording from risks and assumptions
