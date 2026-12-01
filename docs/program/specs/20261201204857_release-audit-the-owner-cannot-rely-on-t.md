# Task Spec: Release audit: The owner cannot rely on the delivered client to show a streaming answer, accept

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner cannot rely on the delivered client to show a streaming answer, accept |
| Project | — |
| Task | `20261201204857_release-audit-the-owner-cannot-rely-on-t` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T20:51:42+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release claims a terminal client that behaves as an interactive agent environment over the engine, but the delivery evidence demonstrates only the engine's own event stream: nothing shows that one continuous session really delivers an answer while the reader keeps reading and typing, shows the agent's actions in order, presents each file change for a decision taken in the same place, and comes back after a restart with its dialog and its undecided change intact. The owner therefore cannot rely on the delivered product, and the release audit cannot judge it without an open-ended inspection of the change set — the failure that has stopped earlier releases.

**Outcome:** One continuous session over a real project — a streaming answer with input accepted during the run, actions shown in order, file changes proposed and decided inside the session, an interruption, a reopened session continuing the same dialog with an undecided change still waiting, and a model failure that keeps the session open — is exercised end to end as part of the project's own verification, the release's evidence records that run with one bounded observation per behaviour, and the behaviour statement states accurately what is proven here and what remains the client's own proof.

## Product Intent

The client must be a genuine interactive agent environment over the engine, functionally comparable to the reference product the owner named (Claude Code) by the 20/80 principle, rather than a console wrapper around line-based request/response. The client stays a thin view over the engine; the engine owns the model, the sandbox, independent QA, review and release. In this release the engine may be changed where that is required to deliver the environment.

## User Experience

The owner opens one session in a project and stays in it: the answer appears while it is still being produced, the owner reads, scrolls and keeps typing, and a message sent during the run is answered after that work instead of being lost. Actions the agent takes appear in the order they happened with what they act on and how they ended. A change to a file appears with the lines it adds and removes and is confirmed or rejected in the same place. After restarting, the earlier dialog is there, an undecided change is offered again, and a new message continues the same conversation. A broken connection to the model does not end the session: it says what happened and what to do next.

## Roadmap

—

## Goals

- Show that one continuous session delivers an answer while the reader keeps reading and typing, interruption included.
- Show that the same session reports every action in order and presents every file change as a diff decided in the same place.
- Show that the same session survives a restart with its dialog and its undecided change restored and continues the same conversation.
- Show that the same session stays open and explains a model failure with the next step.
- Exercise that one run as part of the project's own verification so a regression is caught.
- Record bounded evidence per behaviour and state accurately what is proven here and what remains the client's own proof.
- Extend the engine only where the run shows the behaviour cannot otherwise be produced.

## Non-Goals

- The client's own screen, keyboard handling, marked-up rendering, installer and release, which belong to the separate client project and cannot be demonstrated here.
- A pixel-identical reproduction of the reference product; the requirement is behavioural comparability on the agreed core loop.
- A minimal one-line console or a single ask-answer flow, which the owner explicitly rejected and which fails acceptance.
- Moving model access, sandbox execution, independent QA, review or release control out of the engine.
- Removing or altering the script-facing parameterized command surface.
- Full parity with the reference product beyond the agreed 20/80 core loop.
- Rebuilding the engine where no behaviour requires it.
- The cancelled machine-readable-failures work and any requirement invented outside the owner's feature document.
- Replacing the existing delivery audit; it is reconciled with the newly recorded evidence instead.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is reworked into a full interactive agent environment like the owner's reference product; the console utility with one input-output stream is explicitly rejected. | D-008 — owner message recorded in the request |
| — | The original 20/80 requirement means a real slice of the reference product's functionality, not the roughly one percent delivered by earlier console iterations. | D-009 — owner message recorded in the request |
| — | The client must provide non-linear input and output, keyboard handling such as arrows, unlimited input length and marked-up replies. | D-010 — owner message recorded in the request |
| — | The agent dialog must show tool calls and actions, diffs, highlighted replies and context and history, and must not be a single-threaded input-output loop. | D-011 — owner message recorded in the request |
| — | The client is a thin view over the engine; the parameterized command surface stays in the engine and it is the chat mode that is replaced. | D-012 — owner message recorded in the request |
| — | The engine may be changed in this release if that is required to deliver the interactive environment. | D-017 — owner message recorded in the request |
| — | The blocked release must be replanned into ordered, independently verifiable tasks rather than left as one oversized task. | D-016 — owner message recorded in the request |
| — | The previously invented machine-readable-failures work is cancelled; the owner's feature document is the source of truth. | D-015 — owner messages recorded in the request |
| — | Model access, the sandbox, independent QA, review and release approval stay in the engine; the client only uses the engine's operations. | D-002 — user decision log |
| — | The interactive client replaces the engine's chat mode and lives in a separate public project in the same organization. | D-001, D-003, D-005 — user decision log |

## Functional Requirements

- **FR-1**: In an open session the answer to a message reaches the reader in readable pieces while the request is still in progress, each piece readable before the next is produced.
- **FR-2**: A message sent while a request is running is accepted into the same session and answered after that request's outcome; nothing sent is dropped, moved ahead of the running work or merged into it.
- **FR-3**: An answer in progress can be interrupted from the same session: it stops, the part already delivered is kept, it is recorded as interrupted, and the session remains usable for the next message.
- **FR-4**: Every action the agent takes appears in the session in the order it happened, naming what it acts on and whether it is running, completed or failed, with the reason when it failed.
- **FR-5**: A request that would change the project's files writes nothing by itself: it states each change as its own proposal naming the file and the lines it adds and removes, and waits for a decision.
- **FR-6**: Each proposal is confirmed or rejected inside the same session; only a confirmation applies exactly what that proposal showed, a rejection applies nothing, and the request's outcome names every change of it with its decision and state.
- **FR-7**: A change left undecided when the session ends is offered again on reopening and can still be decided; an already decided change reports its recorded outcome instead of being applied a second time; a message sent while a decision is outstanding is held and answered once that decision is settled.
- **FR-8**: Reopening a session for the same project restores the dialog it already had — messages, answers, actions and decision outcomes in the order they happened, with an interrupted answer marked — and a new message continues in the same context.
- **FR-9**: When the model cannot be reached, refuses, times out or answers nothing usable, the session stays open, the cause is recorded with that request's outcome rather than as a fault of the change, and the person is told what happened and what to do next.
- **FR-10**: One continuous session, driven the way a terminal client drives it — reading each piece as it arrives, sending input during a run, deciding changes, interrupting, reopening and meeting a model failure — is exercised over a real project from start to end in a single run covering every behaviour of this specification.
- **FR-11**: That single run is exercised as part of the project's own verification, so a missing demonstrated behaviour is a failure of that verification rather than an unchecked claim.
- **FR-12**: The release's delivery evidence records the single run and names, once per demonstrated behaviour, one bounded observation that proves it, so a reader judges the behaviour from the evidence rather than from an open-ended inspection of the change set.
- **FR-13**: The release's behaviour statement describes the session behaviour as delivered and how it is accepted, agrees with the recorded evidence and with the existing delivery audit, and the evidence states what it proves here and what remains the client's own proof; where the single run cannot produce one of these behaviours, the session behaviour is extended until it can.
- **FR-14**: The parameterized command surface that scripts use keeps its behaviour unchanged, and the project's existing verification passes after the change.

## User Stories

- As the owner, I want one continuous session where the answer streams while I keep reading and typing, so that I use an agent environment rather than a prompt loop.
- As the owner, I want to see every action and every file change with its added and removed lines and to decide it where I see it, so that I stay in control of what touches my project.
- As the owner, I want to reopen the client and continue the same conversation with an undecided change still waiting, so that a restart does not lose my work.
- As the owner, I want a broken connection to the model to explain itself inside the session instead of ending it, so that I know what to do next.
- As the release auditor, I want bounded evidence per behaviour from one real session, so that I can judge the release without inspecting the whole change set.

## Acceptance Criteria

- **AC-1**: With a request running, more than one piece of its answer is read before the request's own outcome; judged by running one session and reading the order of what it shows.
- **AC-2**: A message sent during a running request appears as its own request, is answered only after that request's outcome, and its text arrives exactly as sent; judged by running one session and reading what it shows.
- **AC-3**: An interrupted answer ends marked as interrupted with the part already delivered kept, and the next message is answered in the same session; judged by running one session and reading what it shows.
- **AC-4**: While a request runs, its actions are read in the order they happened with what they act on and their state, and a failed action states its reason; judged by reading the session's own record.
- **AC-5**: A file-changing request reaches no file before a decision and states one proposal per file with the lines it adds and removes; judged by reading the session's record together with the project's files.
- **AC-6**: Confirming one proposal applies exactly its shown content, rejecting another applies nothing, and the request's outcome names both with their decisions; judged by reading the project's files and the session's record.
- **AC-7**: After reopening, an undecided change is offered again and can be decided, a decided change reports its recorded outcome without a second application, and a message held by an outstanding decision is answered once it is settled; judged by reading the reopened session's record.
- **AC-8**: After reopening, the earlier dialog is read in the order it happened with the interrupted answer marked, and a new message is answered in that same context; judged by reading the reopened session's record.
- **AC-9**: An unreachable, refused, timed-out or unusable answer leaves the session open, records the cause with that request's outcome rather than as a fault of the change, and states what happened and what to do next; judged by reading the session's record.
- **AC-10**: The recorded evidence shows one continuous session in a single run over a real project, covering a streaming answer with input accepted during the run, its actions, a decided change together with a rejected one, an interruption, a reopened session continuing the dialog and a model failure kept open; judged by reading the recorded evidence.
- **AC-11**: The demonstration is exercised as part of the project's own verification, and a demonstrated behaviour that is missing is reported as a failure of that verification; judged by reading the verification result.
- **AC-12**: The recorded evidence names each demonstrated behaviour once with one bounded observation, and no proof depends on reading the whole change set; judged by reading.
- **AC-13**: The behaviour statement, the recorded evidence and the existing delivery audit show no contradiction and no missing statement of what is proven here and what remains the client's own proof; judged by reading.
- **AC-14**: The script-facing command surface reports the same results as before and the project's existing verification passes; judged by the verification result and by reading.

## Work Packages

### 1. Streaming answer with input during the run
- In an open session the answer to a message reaches the reader in readable pieces while the request is still in progress, each piece readable before the next is produced.
- A message sent while a request is running is accepted into the same session and answered after that request's outcome; nothing sent is dropped, moved ahead of the running work or merged into it.
- An answer in progress can be interrupted from the same session: it stops, the part already delivered is kept, it is recorded as interrupted, and the session remains usable for the next message.
- With a request running, more than one piece of its answer is read before the request's own outcome; judged by running one session and reading the order of what it shows.
- A message sent during a running request appears as its own request, is answered only after that request's outcome, and its text arrives exactly as sent; judged by running one session and reading what it shows.
- An interrupted answer ends marked as interrupted with the part already delivered kept, and the next message is answered in the same session; judged by running one session and reading what it shows.

### 2. Actions and file changes decided inside the session
- Every action the agent takes appears in the session in the order it happened, naming what it acts on and whether it is running, completed or failed, with the reason when it failed.
- A request that would change the project's files writes nothing by itself: it states each change as its own proposal naming the file and the lines it adds and removes, and waits for a decision.
- Each proposal is confirmed or rejected inside the same session; only a confirmation applies exactly what that proposal showed, a rejection applies nothing, and the request's outcome names every change of it with its decision and state.
- While a request runs, its actions are read in the order they happened with what they act on and their state, and a failed action states its reason; judged by reading the session's own record.
- A file-changing request reaches no file before a decision and states one proposal per file with the lines it adds and removes; judged by reading the session's record together with the project's files.
- Confirming one proposal applies exactly its shown content, rejecting another applies nothing, and the request's outcome names both with their decisions; judged by reading the project's files and the session's record.

### 3. Continuity across reopening and a model failure
- A change left undecided when the session ends is offered again on reopening and can still be decided; an already decided change reports its recorded outcome instead of being applied a second time; a message sent while a decision is outstanding is held and answered once that decision is settled.
- Reopening a session for the same project restores the dialog it already had — messages, answers, actions and decision outcomes in the order they happened, with an interrupted answer marked — and a new message continues in the same context.
- When the model cannot be reached, refuses, times out or answers nothing usable, the session stays open, the cause is recorded with that request's outcome rather than as a fault of the change, and the person is told what happened and what to do next.
- After reopening, an undecided change is offered again and can be decided, a decided change reports its recorded outcome without a second application, and a message held by an outstanding decision is answered once it is settled; judged by reading the reopened session's record.
- After reopening, the earlier dialog is read in the order it happened with the interrupted answer marked, and a new message is answered in that same context; judged by reading the reopened session's record.
- An unreachable, refused, timed-out or unusable answer leaves the session open, records the cause with that request's outcome rather than as a fault of the change, and states what happened and what to do next; judged by reading the session's record.

### 4. One continuous run exercised by the project's verification
- One continuous session, driven the way a terminal client drives it — reading each piece as it arrives, sending input during a run, deciding changes, interrupting, reopening and meeting a model failure — is exercised over a real project from start to end in a single run covering every behaviour of this specification.
- That single run is exercised as part of the project's own verification, so a missing demonstrated behaviour is a failure of that verification rather than an unchecked claim.
- The recorded evidence shows one continuous session in a single run over a real project, covering a streaming answer with input accepted during the run, its actions, a decided change together with a rejected one, an interruption, a reopened session continuing the dialog and a model failure kept open; judged by reading the recorded evidence.
- The demonstration is exercised as part of the project's own verification, and a demonstrated behaviour that is missing is reported as a failure of that verification; judged by reading the verification result.

### 5. Bounded recorded evidence and the reconciled behaviour statement
- The release's delivery evidence records the single run and names, once per demonstrated behaviour, one bounded observation that proves it, so a reader judges the behaviour from the evidence rather than from an open-ended inspection of the change set.
- The release's behaviour statement describes the session behaviour as delivered and how it is accepted, agrees with the recorded evidence and with the existing delivery audit, and the evidence states what it proves here and what remains the client's own proof; where the single run cannot produce one of these behaviours, the session behaviour is extended until it can.
- The recorded evidence names each demonstrated behaviour once with one bounded observation, and no proof depends on reading the whole change set; judged by reading.
- The behaviour statement, the recorded evidence and the existing delivery audit show no contradiction and no missing statement of what is proven here and what remains the client's own proof; judged by reading.

### 6. Unchanged script-facing surface
- The parameterized command surface that scripts use keeps its behaviour unchanged, and the project's existing verification passes after the change.
- The script-facing command surface reports the same results as before and the project's existing verification passes; judged by the verification result and by reading.

## Scope Boundaries

- The engine side of one continuous session over a real project: live answer pieces, input accepted during a run, interruption, actions, file-change proposals and decisions, reopening and continuation, and a failure that leaves the session open.
- Engine extensions only where the single run shows a required behaviour cannot otherwise be produced.
- One continuous end-to-end run exercised as part of the project's own verification.
- Bounded recorded release evidence naming one observation per demonstrated behaviour.
- A behaviour statement that describes the delivered session behaviour and how it is accepted, and is reconciled with the existing delivery audit.
- Preserving the script-facing parameterized command surface and keeping the project's existing verification green.
- The client's own screen, keyboard handling, marked-up rendering, installer and release, which belong to the separate client project and cannot be demonstrated here.
- A pixel-identical reproduction of the reference product; the requirement is behavioural comparability on the agreed core loop.
- A minimal one-line console or a single ask-answer flow, which the owner explicitly rejected and which fails acceptance.
- Moving model access, sandbox execution, independent QA, review or release control out of the engine.
- Removing or altering the script-facing parameterized command surface.
- Full parity with the reference product beyond the agreed 20/80 core loop.
- Rebuilding the engine where no behaviour requires it.
- The cancelled machine-readable-failures work and any requirement invented outside the owner's feature document.
- Replacing the existing delivery audit; it is reconciled with the newly recorded evidence instead.

## Risks

- The central risk is repeating the previous failure: a run that exercises each behaviour separately, or through structure-only checks, again proves nothing about one real session and must fail acceptance.
- The client's own screen, keyboard and rendering work belongs to another project; if the evidence does not say plainly what remains unproven there, the release audit can again find the owner unable to rely on the delivered client.
- Engine extensions permitted by the owner's decision widen the change set and can disturb the script-facing command surface that must stay unchanged.
- A run that delivers the answer in one block while still claiming streaming would satisfy the letter of the criterion and miss its purpose; the pieces must be observable in the run itself.
- The session may already produce most behaviours, making this a demonstration and recording task; thin recording leaves the audit's finding standing.
- The existing delivery audit already describes the interactive session as delivered; if the new evidence contradicts it, the release's own records disagree and the audit must be reconciled rather than quietened.
- Session behaviour is hard to make deterministic, so a flaky run can fail the project's verification for reasons unrelated to the behaviour and stall the release.
- Very long answers, many actions and large input may slow the single run and make bounded evidence hard to produce.
- Release work left blocked or looping from earlier iterations can still keep the release from publishing after the behaviour is delivered.

## Open Questions

- None.

## Assumptions

- This project can prove only the engine side of the interactive session; the client's own screen and keyboard behaviour is proven by the client project and is recorded here as such rather than claimed.
- Bounded evidence means one observation per behaviour that a reader can check quickly, not an open-ended transcript.
- The single run is driven the way a terminal client drives the session: reading each piece as it arrives, sending input during the run, deciding changes, interrupting, reopening and meeting a failure.
- Where the session already produces a required behaviour, no engine change is made and the run with its recording is the deliverable.
- A model answer for the run may be supplied from outside the engine without a paid provider call, as the existing delivery audit already does.
- The behaviour statement is the agreed account of the delivered session behaviour and is judged by reading.
- The existing delivery audit is reconciled in favour of the behaviour actually delivered rather than rewritten to describe something else.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- PLAN.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification for the release-audit follow-up in this project: the engine side of one continuous interactive session, the single run exercised by the project's own verification, the bounded recorded evidence and the reconciled behaviour statement.
- 1.1.0 — rewritten after the first validation issue: requirements and acceptance grouped into cohesive work packages of at most four acceptance criteria each, and implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package now carries an explicit title, so all package indices are titled and each index appears exactly once.
