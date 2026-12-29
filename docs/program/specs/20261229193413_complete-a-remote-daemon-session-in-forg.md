# Task Spec: Complete a remote daemon session in Forgel Code and keep the client repository's checks green

## Document Information

| Field | Value |
|-------|-------|
| Feature | Complete a remote daemon session in Forgel Code and keep the client repository's checks green |
| Project | — |
| Task | `20261229193413_complete-a-remote-daemon-session-in-forg` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-29T20:57:01+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A Forgel Code session opened against a remote daemon must give the owner the same completed experience as a session against a daemon on the same machine: the answer the remote daemon produces has to arrive as it is written, the request has to stay visible as in flight while it runs, and a question raised by the remote daemon's work has to appear to the owner and be answerable so that work does not stall on an invisible question. At the same time the client repository's own set of checks must complete fully green — every check passing, none failing, erroring, skipped or hidden — so the result is proven by the repository's own gate and not by a suite that conceals gaps.

**Outcome:** A Forgel Code session opened against a remote daemon completes the owner's request exactly as a same-machine session does: a typed message reaches that remote daemon and yields its answer, the answer text is on screen while the request is still running, the session shows the request as in flight and keeps the sent message visible for the whole time, and a question raised by the remote daemon is displayed with its own words, its ready-made options and a typed-answer form, and the owner's answer takes effect there so the asking work continues. The client repository's own set of checks then runs to completion with every check passing and none failing, erroring, skipped, marked as an expected failure, removed or weakened, including checks that cover this remote-session behaviour.

## Product Intent

Forgel Code is the real interactive terminal client of the Forgel product: the owner works with a daemon on another machine over the protected remote channel exactly as on the same machine, while the repository's checks truthfully prove each delivered behaviour instead of turning green through skipped or relaxed checks.

## User Experience

The owner starts Forgel Code pointed at a daemon on another machine by an explicit protected address and access token and types a message. The message stays on screen the whole time; as the remote daemon works, the answer appears progressively on the terminal and the session shows that a request is running. When the answer ends, the running indication leaves and the terminal settles on the complete answer. If the work needs a decision, the question appears on the terminal with its own words, the ready-made answers it offers and a form for the owner's own text; the owner picks or types an answer, it reaches the remote daemon for that question, the question leaves the screen and the asking work continues. Nothing on the owner's machine serves the session: no local daemon is started and no local work is recorded for it.

## Roadmap

—

## Goals

- A message typed in a Forgel Code session against a remote daemon yields that daemon's answer, with the answer text appearing while the request is still running.
- While the request runs, the session shows it as in flight and keeps the sent message visible; when the request ends, the running indication clears.
- A question raised by the remote daemon is displayed with its words, its offered answers and a typed-answer form, and the owner's answer takes effect on that daemon so the asking work continues.
- A remote session starts no local daemon, uses no local access record and records no local work.
- The client repository's own checks complete fully green with none skipped, removed or weakened, and cover the remote-session behaviour this task delivers.

## Non-Goals

- Changing the engine, the daemon contract or any engine-side behaviour; this task's change is confined to the client repository.
- Changing how a remote target is supplied, how access tokens are issued or revoked, or the already delivered refusals and statements for an incomplete target, a wrong or revoked token, an unprotected channel, disabled remote access, an unreachable daemon or an incompatible interface version.
- Changing the already delivered terminal behaviour of a same-machine session: screen regions, the work block under the input, concrete work actions, diffs, release history, markup rendering, typing responsiveness, slash commands, project modes, task screens and question screens.
- Changing work stages, gates, release policy or version assignment.
- Adding a new repository, a new client surface, a new messaging channel or a new invocation surface for the client.
- Rewriting user documentation as the substance of this task; documentation correctness stays a matter of reading the text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin UI over the engine's operations; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent verification, review and release approval stay in the engine. | Recorded user decision log, D-002 |
| — | D-004 and D-119: Forgel Code is a Python client installed as forgel-code, follows a Pareto 20/80 scope, imports nothing from the engine, and lives in the public repository code in the organisation forgel-dev. | Recorded user decision log, D-004, D-119 |
| — | D-118 and D-127: Client operations go through the daemon's published interface and its client library; the command line keeps only the daemon's own life-cycle operations. | Recorded user decision log, D-118, D-127 |
| — | D-019, D-020, D-051 and D-071: Real-terminal end-to-end verification is mandatory, must fail on a regression, and no stub, fake screen, recorded transcript or simulated input counts as evidence. | Recorded user decision log, D-019, D-020, D-051, D-071 |
| — | D-122: Every end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Recorded user decision log, D-122 |
| — | D-123 and D-143: Automated checks that read documentation files are forbidden; documentation correctness is established by reading the text. | Recorded user decision log, D-123, D-143 |
| — | D-156: A message sent in Forgel Code stays continuously visible; it must not disappear while the engine accepts it or starts work on it. | Recorded user decision log, D-156 |
| — | D-157: Any user message is taken up at the next completed step of whatever agent is working — one model call, one tool call or one command — at every stage of every agent. | Recorded user decision log, D-157 |
| — | D-158 and D-159: The current project, release and task sit in a two-line block below the input window, updated in real time with the task's concrete stage and the release's stages and task counts. | Recorded user decision log, D-158, D-159 |
| — | D-162: Changes concern Forgel Code mainly, and engine changes are permitted where they are needed for the release's goal. | Recorded user decision log, D-162 |

## Functional Requirements

- **FR-1**: R0 Remote answer: in a session opened against a remote daemon, a message the owner types and sends is carried to that remote daemon, and the answer the remote daemon produces for it is shown as it is written — the answer text becomes visible on the screen while the request is still running, and the screen ends with the complete answer when the request completes.
- **FR-2**: R1 Remote in-flight visibility: from the moment the owner sends the message until the request ends, the session shows the request as in flight with the same running indication a same-machine session shows, and the sent message stays visible on the screen for that whole time; the running indication disappears when the request ends, whether it completed, failed or was interrupted.
- **FR-3**: R2 Remote question: when the work of the remote daemon needs a decision from the owner — either while the owner's own request is running or while the session is waiting at the prompt with nothing sent — the session displays that question with its own words, every ready-made answer it offers and the form for the owner's own text, with the same single-choice, several-choice and typed-answer behaviour as a question of a same-machine session; the answer or choice the owner gives is delivered to the remote daemon for exactly that question, the asking work continues with that decision, and the question leaves the screen.
- **FR-4**: R3 No local service for a remote target: a session opened against a remote daemon starts no local daemon, uses no local access record and records no local work or local state for the session.
- **FR-5**: R4 Fully green checks: every check that the client repository's own set of checks collects runs in the repository's gate and ends with a passing outcome; no check ends as failing, erroring, skipped or an expected failure.
- **FR-6**: R5 Nothing removed or weakened: no existing check of the client repository is deleted, disabled, skipped, marked as an expected failure or rewritten to prove less than it proved before.
- **FR-7**: R6 Remote-session coverage in the checks: the client repository's own checks cover the behaviour this task delivers — the answer written as it arrives in a remote session, the request shown as in flight with the sent message staying visible, and the display of a question raised by the remote daemon with delivery of the owner's answer to that daemon — so the checks fail when any of that behaviour is absent or regresses.

## User Stories

- As the owner working with a daemon on another machine, I want my typed message to be answered with the answer appearing as it is written, so that a remote session behaves like a same-machine session.
- As the owner, I want to see that my request is running and that my message has not vanished while I wait, so that I trust the remote daemon is working on it.
- As the owner, I want a question the remote daemon raises to appear on my terminal with its options and an answer form and my answer to take effect there, so that remote work does not stall on an invisible question.
- As a maintainer, I want the client repository's checks to run fully green with no skipped or weakened check, so that the repository's gate tells the truth about what works.

## Acceptance Criteria

- **AC-1**: A0 In a session opened against a remote daemon, a typed message produces that daemon's answer and part of the answer text is on the screen before the request has ended, with the complete answer present once it has ended.
- **AC-2**: A1 While a request runs in a session opened against a remote daemon, the session shows the request as in flight and the sent message remains on the screen from sending until the request ends; after the request ends the running indication is gone.
- **AC-3**: A2 A question raised by the remote daemon — while a request runs and while the session waits at the prompt — is displayed with its own words, its offered answers and a typed-answer form, its single-choice, several-choice and typed-answer behaviour matches that of a same-machine question, the owner's answer takes effect on the remote daemon for that question, the asking work continues, and the question leaves the screen.
- **AC-4**: A3 A session opened against a remote daemon yields no locally started daemon, no local access record used and no locally recorded work, while the remote daemon performs the work.
- **AC-5**: A4 The client repository's own set of checks runs to completion with every check passing and no check reported as failing, erroring, skipped or an expected failure.
- **AC-6**: A5 No existing check of the client repository has been deleted, disabled, skipped, marked as an expected failure or weakened, and the checks covering the remote-session behaviour fail against a remote session in which the answer is not shown as it arrives, the request is not shown as in flight with the sent message visible, or a raised question is not displayed or its answer not delivered.

## Work Packages

### 1. A remote-daemon session completes the owner's request exactly as a same-machine session does
- R0 Remote answer: in a session opened against a remote daemon, a message the owner types and sends is carried to that remote daemon, and the answer the remote daemon produces for it is shown as it is written — the answer text becomes visible on the screen while the request is still running, and the screen ends with the complete answer when the request completes.
- R1 Remote in-flight visibility: from the moment the owner sends the message until the request ends, the session shows the request as in flight with the same running indication a same-machine session shows, and the sent message stays visible on the screen for that whole time; the running indication disappears when the request ends, whether it completed, failed or was interrupted.
- R2 Remote question: when the work of the remote daemon needs a decision from the owner — either while the owner's own request is running or while the session is waiting at the prompt with nothing sent — the session displays that question with its own words, every ready-made answer it offers and the form for the owner's own text, with the same single-choice, several-choice and typed-answer behaviour as a question of a same-machine session; the answer or choice the owner gives is delivered to the remote daemon for exactly that question, the asking work continues with that decision, and the question leaves the screen.
- R3 No local service for a remote target: a session opened against a remote daemon starts no local daemon, uses no local access record and records no local work or local state for the session.
- A0 In a session opened against a remote daemon, a typed message produces that daemon's answer and part of the answer text is on the screen before the request has ended, with the complete answer present once it has ended.
- A1 While a request runs in a session opened against a remote daemon, the session shows the request as in flight and the sent message remains on the screen from sending until the request ends; after the request ends the running indication is gone.
- A2 A question raised by the remote daemon — while a request runs and while the session waits at the prompt — is displayed with its own words, its offered answers and a typed-answer form, its single-choice, several-choice and typed-answer behaviour matches that of a same-machine question, the owner's answer takes effect on the remote daemon for that question, the asking work continues, and the question leaves the screen.
- A3 A session opened against a remote daemon yields no locally started daemon, no local access record used and no locally recorded work, while the remote daemon performs the work.

### 2. The client repository's own checks run fully green with nothing skipped, removed or weakened
- R4 Fully green checks: every check that the client repository's own set of checks collects runs in the repository's gate and ends with a passing outcome; no check ends as failing, erroring, skipped or an expected failure.
- R5 Nothing removed or weakened: no existing check of the client repository is deleted, disabled, skipped, marked as an expected failure or rewritten to prove less than it proved before.
- R6 Remote-session coverage in the checks: the client repository's own checks cover the behaviour this task delivers — the answer written as it arrives in a remote session, the request shown as in flight with the sent message staying visible, and the display of a question raised by the remote daemon with delivery of the owner's answer to that daemon — so the checks fail when any of that behaviour is absent or regresses.
- A4 The client repository's own set of checks runs to completion with every check passing and no check reported as failing, erroring, skipped or an expected failure.
- A5 No existing check of the client repository has been deleted, disabled, skipped, marked as an expected failure or weakened, and the checks covering the remote-session behaviour fail against a remote session in which the answer is not shown as it arrives, the request is not shown as in flight with the sent message visible, or a raised question is not displayed or its answer not delivered.

## End-to-end Scope

—

## Scope Boundaries

- Completing the owner's request in a Forgel Code session opened against a remote daemon: the answer arriving as it is written, the request shown as in flight with the sent message staying visible, and a question raised by the remote daemon displayed and answerable with the owner's answer taking effect there.
- Keeping a remote-target session free of any local service, local access record or locally recorded work while it serves the remote daemon.
- Making the client repository's own set of checks run fully green with no check failing, erroring, skipped, marked as an expected failure, removed or weakened, and with checks covering the remote-session behaviour of this task.
- Changing the engine, the daemon contract or any engine-side behaviour; this task's change is confined to the client repository.
- Changing how a remote target is supplied, how access tokens are issued or revoked, or the already delivered refusals and statements for an incomplete target, a wrong or revoked token, an unprotected channel, disabled remote access, an unreachable daemon or an incompatible interface version.
- Changing the already delivered terminal behaviour of a same-machine session: screen regions, the work block under the input, concrete work actions, diffs, release history, markup rendering, typing responsiveness, slash commands, project modes, task screens and question screens.
- Changing work stages, gates, release policy or version assignment.
- Adding a new repository, a new client surface, a new messaging channel or a new invocation surface for the client.
- Rewriting user documentation as the substance of this task; documentation correctness stays a matter of reading the text.

## Risks

- The gap in the remote session may lie in shared session machinery, where a fix can regress same-machine behaviour that today's checks guard only as far as their assertions reach.
- The real-terminal remote-daemon scenario does not currently assert the running indication while the request is in flight or a question raised by the remote daemon; those two behaviours rest on the client repository's own checks against a daemon speaking the published contract, so their real-terminal evidence is weaker than for the answer itself.
- When a check's precondition is absent from the gate environment, the requirement of a fully green run cannot be met by leaving the skip in place, and it may not be met at all by checks that by design run the real engine; this must be resolved on the check's premise without weakening what it proves.
- Reading remote state repeatedly while waiting, several simultaneous open connections and reconnection after a lost connection can make checks of in-flight visibility and question display timing-dependent, which the deterministic-outcome rule forbids.
- A remote session that silently falls back to local service when the remote connection fails would still produce a passing answer while violating the remote-target behaviour, so the checks must observe the local side as well as the remote one.
- Making the repository's checks green can tempt a fix that skips or relaxes a check whose premise is outdated; the acceptance forbids it, so the underlying premise must be corrected instead.

## Open Questions

- None.

## Assumptions

- A session opened against a remote daemon is reached through the client's delivered explicit remote target — a protected address and an access token — and the remote daemon is a daemon of this project speaking the published contract.
- The remote daemon's side of the contract, including its question records and its streamed answer events, is the already delivered engine-side behaviour; this task changes only what the client does with them.
- The client repository's gate environment provides the preconditions its conditional checks rely on — an installed engine where a check runs the real engine, the shells a check exercises, the interpreter features it compares — so the requirement of no skipped check is attainable without weakening any check.
- 'The answer arrives as it is written' means answer text is visible on the screen before the request has completed, not only in the final settled screen.
- 'A question raised by the remote daemon' covers both a question reported while the owner's request streams and a question the daemon still holds as pending and reports in the state read while the session waits at the prompt.
- Displaying a question's options, its several-choice marking and its typed-answer form follows the already delivered same-machine question behaviour; this task makes the remote path behave the same way.
- The terminal machinery that shows the in-flight indication, keeps the sent message visible and renders and answers questions is shared between a same-machine and a remote session, so the scenarios that exercise it on a same-machine session also guard it against regression.
- The real-terminal remote-daemon scenario in the engine repository is exercised by the environment against the client installed from this repository; this task does not modify that scenario, and the remote-session behaviours named here are proven by the client repository's own checks against a daemon speaking the published contract.

## Related Documents

- README.md
- docs/engine-contract.md
- CHANGELOG.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — 2026-12-29 — Initial specification for the client repository task: complete a remote-daemon session in Forgel Code and keep the client repository's checks green.
- 1.0.1 — 2026-12-29 — Rewritten as functional requirements only, with titled work packages and integer indices.
