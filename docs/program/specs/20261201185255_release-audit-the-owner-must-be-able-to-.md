# Task Spec: Release audit: The owner must be able to rely on the delivered session to stream answers, accep

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner must be able to rely on the delivered session to stream answers, accep |
| Project | — |
| Task | `20261201185255_release-audit-the-owner-must-be-able-to-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T19:36:02+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release that delivers an interactive Forgel Code environment over the engine admits five engine behaviour changes and one continuous session through which the environment is used, yet it cannot show end to end that the delivered session streams answers, takes typing while the agent works, reports every action and every proposed file change, and continues the same conversation after a restart. Without that demonstration a regression in the installed engine-and-client pair would ship unnoticed. The recorded statement of the file-change area also left it open whether one answer's changes are decided one by one or as one proposal, which contradicts the agreed baseline the release must not weaken.

**Outcome:** One continuous session, exercised by the project's own verification over a real project without external services or paid model budget, is observed to produce an answer in pieces, take a message typed while that answer is still arriving, interrupt an answer, carry a large multi-line request unchanged, report every action at its start and at its end with one of them failing, raise exactly one pending proposal per request that names every file it touches with its added and removed content, take one whole-proposal decision that reports each file's outcome, leave the project unchanged on rejection, read the recorded conversation back, and continue the same conversation after a restart. The release's behaviour statement says exactly that about proposed file changes, its delivery record states what was observed for every announced behaviour and which check exercises it, and a regression in any recorded behaviour turns the project's verification red.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, comparable to Claude Code at the 20/80 level — a working slice of that interaction, not a one-stream ask-answer console. Forgel Code stays a thin view over the engine; model access, the sandbox, independent checks, review and acceptance stay in the engine; the scripted, non-interactive way of using the engine stays available for scripts.

## User Experience

The owner opens one continuous session in a project instead of a prompt loop. The answer grows on screen while it is being produced, and the owner reads, keeps typing the next message and can interrupt without waiting. Earlier conversation stays readable while the agent works and the input line stays usable. Every action the agent performs appears as it starts and as it ends, with what it targets and how it turned out. When an answer changes files, the owner sees one proposal listing every file with its added and removed content, decides once for that proposal, and sees the outcome for each file; a rejected proposal changes nothing. A failing engine keeps the session open with an explanation and the next request is answered normally. After a restart the earlier conversation is there and the owner continues it in the same context.

## Roadmap

—

## Goals

- Prove end to end, through the project's own verification, that the delivered session streams answers, accepts input while the agent works, interrupts, carries large requests unchanged, reports actions and file-change proposals, and continues the conversation after a restart.
- Fix the file-change contract as one pending proposal per request decided as a whole with a per-file outcome, and state it so no reading of the recorded behaviour allows per-change decisions.
- Record in the delivery record what was observed for every announced behaviour and which check exercises it, so the demonstration is verifiable by reading.
- Keep the scripted, non-interactive use of the engine and the thin-client boundary intact while doing so.
- Make a regression in any announced behaviour fail the project's own verification instead of passing unnoticed.

## Non-Goals

- A pixel-identical reproduction of another product's screen; the requirement is behavioural comparability on the agreed core loop.
- A minimal console or single ask-answer flow, which is explicitly rejected and would fail acceptance.
- The client's own screen composition, key handling and Markdown rendering, which live outside this task.
- Moving model access, sandbox execution, independent checks, review or acceptance out of the engine.
- Removing or changing the scripted, non-interactive way scripts use the engine.
- Advanced agent-environment features beyond the agreed core loop.
- Engine changes that are not needed to deliver the behaviours specified here.
- The cancelled machine-readable-failure work, which is not part of this release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin view over the engine's parameterized commands; model access, the sandbox, independent checks, review and release approval stay in the engine. | D-002, owner 2026-11-16 18:31 |
| — | The base parameterized command line stays in the engine; the separate client replaces only the interactive chat mode. | D-003, owner 2026-11-16 18:31 |
| — | Forgel Code is reworked into a full interactive agent environment like Claude Code; the console utility with one input-output stream is explicitly rejected. | D-008, owner statement recorded in the decision log |
| — | The 20/80 requirement means a real slice of Claude Code functionality, not the roughly 1% delivered by earlier console iterations. | D-009, owner statement recorded in the decision log |
| — | The client must provide non-linear input-output, keyboard handling such as arrows, no limit on input length, and Markdown highlighting in replies. | D-010, owner statement recorded in the decision log |
| — | The agent dialog shows tool calls and actions, diffs, Markdown-highlighted replies and context/history, and is not a single-threaded input-output loop. | D-011, owner statement recorded in the decision log |
| — | The previously invented machine-readable-failures requirement is cancelled and the owner's feature document is the source of truth. | D-015, owner statements recorded in the decision log |
| — | The blocked Forgel Code release is replanned, repeatedly if necessary, instead of remaining one oversized task. | D-016, owner repeated request recorded in the decision log |
| — | The Forgel engine may be changed in this release where that is required to deliver the Claude Code-level environment. | D-017, owner statement recorded in the decision log |

## Functional Requirements

- **FR-1**: The engine's continuous session produces the answer to a submitted request in pieces while that answer is still being produced, so it is readable before it is complete.
- **FR-2**: While an answer is still being produced, a message the person types is accepted and becomes the next turn once that answer ends, with nothing lost, merged into the current answer or reordered.
- **FR-3**: An answer still being produced can be interrupted; it stops, remains in the recorded conversation marked as interrupted, and the session accepts the next message.
- **FR-4**: A large multi-line request or a pasted block of several thousand characters reaches the agent unchanged and is answered, with no truncation and no practical limit on request length.
- **FR-5**: While the agent is working, the earlier recorded conversation can be read back and the input line stays available for typing.
- **FR-6**: An unreachable engine, a refusal, a timeout and an unusable reply each leave the session open, state what happened and what to do next, and let the following request be answered normally.
- **FR-7**: The conversation is recorded durably, so after a restart the earlier conversation is readable and a new message continues the same conversation with its context.
- **FR-8**: Every action the agent performs is reported to the session when it begins and when it ends, in the order it happened, naming what it targets and its outcome, including an action that fails.
- **FR-9**: One request whose answer changes files raises exactly one pending proposal naming every file it touches and showing each file's added and removed content as distinguishable, and no change reaches the project's files before a decision is recorded.
- **FR-10**: That proposal is decided once, as a whole, inside the session: the decision reports the outcome for each file, an accepted proposal applies exactly the shown changes, a rejected proposal leaves the project's files unchanged, and no second proposal is raised for that session while one is pending.
- **FR-11**: The project's end-to-end verification observes one continuous session over a real project and confirms each of: an answer produced in pieces, a message sent while an answer is still arriving, an interruption, a large multi-line request, actions reported at their start and at their end with one of them failing, one proposal accepted and another rejected, the recorded conversation read back, a restart with a continuation, and a request that fails followed by one answered normally; a regression in any of these turns that verification red.
- **FR-12**: The release's behaviour statement of the file-change area says that one request raises at most one pending proposal, that the proposal names every file it touches with its added and removed content, and that one decision covers the proposal and reports each file's outcome, and it contradicts no other behaviour announced for this release.
- **FR-13**: The release's delivery record states, for every behaviour announced for this release, what was observed and which check exercises it, and leaves no announced behaviour removed or weakened.
- **FR-14**: The scripted, non-interactive way of submitting work to the engine and reading its result keeps behaving exactly as it did before the interactive behaviours were delivered.

## User Stories

- As the owner, I want an answer to appear while it is still being produced, so that I can read along and decide what to say next without waiting for the whole answer.
- As the owner, I want to type my next message while the agent is still answering and to interrupt it, so that the conversation feels like a live session rather than a turn-by-turn request.
- As the owner, I want the conversation to survive a restart, so that I can come back and continue in the same context.
- As the owner, I want a failing engine to keep the session open with an explanation, so that a transient problem does not end my work.
- As the owner, I want to see every action the agent performs as it starts and ends, so that I know what it did and how it turned out.
- As the owner, I want one proposal listing every file an answer changes, with its added and removed content, so that I can accept or reject the whole change knowingly and see what happened to each file.
- As a project maintainer, I want a regression in any announced session behaviour to fail the project's own verification, so that a broken engine-and-client pair cannot ship unnoticed.

## Acceptance Criteria

- **AC-1**: Submitting a request in a session makes the answer appear in pieces while it is still being produced, readable before it ends.
- **AC-2**: With an answer still arriving, a message typed by the person is accepted and becomes the next turn after that answer ends, with nothing lost or reordered.
- **AC-3**: An answer still arriving can be interrupted: it stops, stays in the recorded conversation marked as interrupted, and the session accepts the next message.
- **AC-4**: A multi-line request of several thousand characters reaches the agent unchanged and is answered with no truncation.
- **AC-5**: While the agent works, the earlier conversation can be read back and the input line still accepts typing.
- **AC-6**: Each of an unreachable engine, a refusal, a timeout and an unusable reply leaves the session open with an explanation and a next step, and the following request is answered normally.
- **AC-7**: After a restart the earlier conversation is readable and a new message continues it in the same context.
- **AC-8**: Every action appears in the session as it begins and as it ends, in order, with its target and its outcome, including one that fails.
- **AC-9**: A request whose answer changes several files shows exactly one pending proposal naming every file it touches, with added and removed content distinguishable, and nothing reaches the project's files before a decision is recorded.
- **AC-10**: One decision on that proposal is taken as a whole and reports every file's outcome, an accepted proposal applies exactly the shown changes, and a rejected proposal leaves the project's files unchanged with no second proposal raised while one is pending.
- **AC-11**: The project's end-to-end verification observes one continuous session over a real project and confirms every behaviour listed for the session, and a regression in any of them turns that verification red.
- **AC-12**: The release's behaviour statement states the one-pending-proposal-per-request rule with every file's added and removed content and one whole-proposal decision reporting each file's outcome, and contradicts no other announced behaviour; judged by reading.
- **AC-13**: The release's delivery record names, for every announced behaviour, what was observed and which check exercises it, with nothing removed or weakened; judged by reading.
- **AC-14**: The scripted, non-interactive way of submitting work to the engine and reading its result behaves exactly as it did before the interactive behaviours were delivered.

## Work Packages

### 1. Answer streaming, concurrent input and interruption
- The engine's continuous session produces the answer to a submitted request in pieces while that answer is still being produced, so it is readable before it is complete.
- While an answer is still being produced, a message the person types is accepted and becomes the next turn once that answer ends, with nothing lost, merged into the current answer or reordered.
- An answer still being produced can be interrupted; it stops, remains in the recorded conversation marked as interrupted, and the session accepts the next message.
- A large multi-line request or a pasted block of several thousand characters reaches the agent unchanged and is answered, with no truncation and no practical limit on request length.
- Submitting a request in a session makes the answer appear in pieces while it is still being produced, readable before it ends.
- With an answer still arriving, a message typed by the person is accepted and becomes the next turn after that answer ends, with nothing lost or reordered.
- An answer still arriving can be interrupted: it stops, stays in the recorded conversation marked as interrupted, and the session accepts the next message.
- A multi-line request of several thousand characters reaches the agent unchanged and is answered with no truncation.

### 2. Readable history, failure recovery and conversation continuity
- While the agent is working, the earlier recorded conversation can be read back and the input line stays available for typing.
- An unreachable engine, a refusal, a timeout and an unusable reply each leave the session open, state what happened and what to do next, and let the following request be answered normally.
- The conversation is recorded durably, so after a restart the earlier conversation is readable and a new message continues the same conversation with its context.
- While the agent works, the earlier conversation can be read back and the input line still accepts typing.
- Each of an unreachable engine, a refusal, a timeout and an unusable reply leaves the session open with an explanation and a next step, and the following request is answered normally.
- After a restart the earlier conversation is readable and a new message continues it in the same context.

### 3. Visible agent actions and the single file-change proposal
- Every action the agent performs is reported to the session when it begins and when it ends, in the order it happened, naming what it targets and its outcome, including an action that fails.
- One request whose answer changes files raises exactly one pending proposal naming every file it touches and showing each file's added and removed content as distinguishable, and no change reaches the project's files before a decision is recorded.
- That proposal is decided once, as a whole, inside the session: the decision reports the outcome for each file, an accepted proposal applies exactly the shown changes, a rejected proposal leaves the project's files unchanged, and no second proposal is raised for that session while one is pending.
- Every action appears in the session as it begins and as it ends, in order, with its target and its outcome, including one that fails.
- A request whose answer changes several files shows exactly one pending proposal naming every file it touches, with added and removed content distinguishable, and nothing reaches the project's files before a decision is recorded.
- One decision on that proposal is taken as a whole and reports every file's outcome, an accepted proposal applies exactly the shown changes, and a rejected proposal leaves the project's files unchanged with no second proposal raised while one is pending.

### 4. End-to-end session evidence and release records
- The project's end-to-end verification observes one continuous session over a real project and confirms each of: an answer produced in pieces, a message sent while an answer is still arriving, an interruption, a large multi-line request, actions reported at their start and at their end with one of them failing, one proposal accepted and another rejected, the recorded conversation read back, a restart with a continuation, and a request that fails followed by one answered normally; a regression in any of these turns that verification red.
- The release's behaviour statement of the file-change area says that one request raises at most one pending proposal, that the proposal names every file it touches with its added and removed content, and that one decision covers the proposal and reports each file's outcome, and it contradicts no other behaviour announced for this release.
- The release's delivery record states, for every behaviour announced for this release, what was observed and which check exercises it, and leaves no announced behaviour removed or weakened.
- The project's end-to-end verification observes one continuous session over a real project and confirms every behaviour listed for the session, and a regression in any of them turns that verification red.
- The release's behaviour statement states the one-pending-proposal-per-request rule with every file's added and removed content and one whole-proposal decision reporting each file's outcome, and contradicts no other announced behaviour; judged by reading.

### 5. Unchanged scripted, non-interactive use of the engine
- The scripted, non-interactive way of submitting work to the engine and reading its result keeps behaving exactly as it did before the interactive behaviours were delivered.
- The release's delivery record names, for every announced behaviour, what was observed and which check exercises it, with nothing removed or weakened; judged by reading.
- The scripted, non-interactive way of submitting work to the engine and reading its result behaves exactly as it did before the interactive behaviours were delivered.

## Scope Boundaries

- The engine side of one continuous session: an answer produced in pieces, a message taken while an answer is still being produced, interruption, and a large multi-line request carried unchanged.
- Reading the earlier conversation back while the agent works and keeping the input line available.
- Failure handling that keeps the session open and explains what happened and what to do next.
- Reporting every agent action at its start and at its end, in order, with its target and its outcome, including a failing action.
- One pending proposal per request, naming every file it touches with added and removed content, decided once as a whole with each file's outcome reported, nothing applied before the decision, a rejection leaving the project unchanged, and no second proposal while one is pending.
- Durable recording of the conversation so a restart reads the earlier conversation and continues it in the same context.
- A project verification that observes one continuous session over a real project, confirms every announced session behaviour and turns red on any regression.
- The release's behaviour statement of the file-change area and its delivery record, brought into agreement with the delivered and demonstrated behaviour.
- A pixel-identical reproduction of another product's screen; the requirement is behavioural comparability on the agreed core loop.
- A minimal console or single ask-answer flow, which is explicitly rejected and would fail acceptance.
- The client's own screen composition, key handling and Markdown rendering, which live outside this task.
- Moving model access, sandbox execution, independent checks, review or acceptance out of the engine.
- Removing or changing the scripted, non-interactive way scripts use the engine.
- Advanced agent-environment features beyond the agreed core loop.
- Engine changes that are not needed to deliver the behaviours specified here.
- The cancelled machine-readable-failure work, which is not part of this release.

## Risks

- The central risk is repeating the previous failure — shipping another console wrapper or a minimal surface; the acceptance above explicitly rejects it.
- Live session behaviour is hard to accept automatically, so evidence must be concrete and bounded per behaviour rather than spread across a large change set.
- A mismatch between the behaviour statement, the delivery record and the engine re-opens the same defect and returns the release to work again.
- Accepting a per-change reading of the file-change area would contradict the recorded baseline, while keeping the one-proposal wording over an engine that decides per change would be equally inconsistent.
- Delivering answers in pieces, concurrent input and action reporting may require engine changes that the scripted, non-interactive use must survive, and the engine and client must stay compatible.
- Terminal edge cases — pasted blocks, Unicode width, resizing, scrollback — can regress even when the recorded behaviours pass.
- Long sessions, very long answers and many actions in one answer can degrade the session to the point of being unusable.
- The client's own rendering work lives outside this task; if that side is not aligned with the engine's behaviour, the owner still does not see the intended product even though this side is complete.
- Auditing the release and previously blocked work can keep looping and block publication after the product work is done.
- Installation and version-compatibility of the installed pair can remain broken, so the owner cannot run the delivered environment as a stable installed copy.

## Open Questions

- None.

## Assumptions

- The agreed behaviour statement for this release already fixes the file-change baseline, so the specification reconciles the delivered reading instead of redefining it: one proposal per request, every file named inside it, one decision for the whole proposal, each file's outcome reported.
- The engine already offers a continuous session over which the project's verification can observe the behaviours specified here.
- The verification the project already performs end to end can carry these observations, so a regression is caught by the project's own verification without new tooling.
- Recording the conversation durably is the engine's responsibility for the session it runs; the client only displays and continues it.
- Where an arrangement of the interface would otherwise be ambiguous, the delivered reading stands: the proposal is one unit for the decision and per file for the reported outcome.
- Advanced agent-environment features not needed for the described core loop are deferred and not required here.
- The already-agreed installation and version-compatibility work is not re-opened by this task.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- PLAN.md

## Revision History

- 1.0.0 — Initial specification of the release audit task covering end-to-end demonstration of the interactive session.
- 2.0.0 — Reconciled the file-change area with the recorded baseline: one pending proposal per request, every file named with its own added and removed content, one whole-proposal decision reporting each file's outcome; removed the per-change decision reading.
- 3.0.0 — Split the specification into cohesive work packages of at most four acceptance criteria each and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 4.0.0 — Gave every work package a title, bound every requirement and acceptance index to exactly one package, removed remaining interface wording about the scripted use of the engine, and kept the documentation parts review-only.
