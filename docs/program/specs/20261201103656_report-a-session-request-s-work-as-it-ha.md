# Task Spec: Report a session request's work as it happens

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report a session request's work as it happens |
| Project | — |
| Task | `20261201103656_report-a-session-request-s-work-as-it-ha` |
| Plan | `20261201100841_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T10:36:56+00:00 |
| Source | Plan `20261201100841_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A request made to the engine answers only when all of its work is already finished. A caller therefore cannot show an answer while it is being produced, cannot show the actions the agent performed, cannot show files changing as they change, and cannot show a decision the person must make at the moment it arises. Because nothing is reported until the end, no interactive environment can be built over the engine, which is why earlier attempts produced another ask-answer console.

**Outcome:** One request is reported item by item while its work happens: the agent's output text as it is produced, every action with what it acted on and what came of it, every changed file with its added and removed content, and every decision the person must make. Each item carries its kind and belongs to the request that produced it, the report ends with exactly one closing answer, a request that cannot continue still reports what happened and still ends, and a caller that asks for nothing new keeps exactly the reply it gets today.

## Product Intent

Forgel Code must become a genuine interactive agent environment over the Forgel engine, functionally comparable to a modern terminal coding agent by the 20/80 principle, instead of a console wrapper around line-based request and response. The engine remains the harness that owns the answer, the workspace where work happens, the checks, the independent review and the release decision, while the client stays a thin view over it. This task delivers the engine half that makes any such view possible: work reported while it happens.

## User Experience

A person working in the terminal asks for something and the screen fills while the work happens instead of after it: the answer arrives in pieces, the actions the agent takes are listed as they occur with what each one touched and what it produced, the files that change appear with their additions and removals distinguishable, and a decision the person must make is surfaced when it arises rather than after an answer that pretends nothing was asked. The reply closes once, clearly, and the session stays open. If the work cannot go on, the person is told what happened and is not left waiting for an end that never comes. Nothing changes about the person's own words, the project the work belongs to, or the way the engine does its work.

## Roadmap

—

## Goals

- Report one request's work item by item while it happens, not only when it is finished.
- Report output text, actions with what they touched and what came of them, changed files with added and removed content, and decisions for the person.
- End every request with exactly one closing answer, including a request that cannot continue.
- Make every item classifiable and attributable to its request, and keep requests in flight at the same time apart.
- Leave the complete reply and the human wording unchanged for callers that ask for nothing new.
- Keep the engine the sole owner of the work: the report describes it and never delegates it.

## Non-Goals

- Taking the person's decision back on the same request, and stopping a request in progress; those belong to a following task.
- Any terminal screen, keyboard handling, layout, scrolling back or markdown rendering; those belong to the client.
- Changing what the work does: the answer, the workspace where it runs, the checks, the independent review and the release decision stay where they are and move nowhere.
- Removing the engine's interactive conversational mode.
- Changing the task lifecycle, the queue, retries, the release train or any rule of acceptance.
- Describing an interactive session in public documentation.
- Reporting progress to anything other than the caller of the request.
- Replacing the complete reply that existing callers already receive.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin view over the engine's parameterized operations; it does not obtain the answer itself, read project files or run checks. The answer, the workspace, independent checks, review and release approval stay in the engine. | User, 2026-11-16 18:31 (project decision log) |
| — | D-003: The base parameterized way of using the engine stays; the separate client replaces the interactive conversational mode. | User, 2026-11-16 18:31 (project decision log) |
| — | D-006: The work happens in order — the engine's machine-readable operations first, then the client project and the move of the interactive console, then removal of the replaced conversational mode from the engine. | User accepted the proposal, 2026-11-16 18:34 (project decision log) |
| — | D-007: Every client-facing operation is a parameterized engine operation answered in a machine-readable form, with the single free-text entry point and the active project held on the engine side. | User accepted the proposal, 2026-11-16 18:34 (project decision log) |
| — | D-008: Forgel Code is reworked into a full interactive agent environment comparable to a modern terminal coding agent; a console utility with one input-output stream is explicitly rejected. | Owner statement recorded in the change request |
| — | D-010 and D-011: The environment must provide non-linear input and output, keyboard handling, no limit on input length, marked-up replies, visible tool calls and actions, diffs, and saved context and history; the dialog with the agent must not be a single-threaded loop. | Owner statements recorded in the change request |
| — | D-012: The parameterized way of using the engine stays; the conversational mode is what gets replaced. | Owner statement recorded in the project decision log |
| — | D-016: The blocked release must be replanned into ordered, independently verifiable tasks rather than one oversized task. | Owner, repeated requests to replan the release (project decision log) |
| — | D-017: The engine may be changed in this release where that is required to deliver the interactive environment. | Owner statement recorded in the project decision log |
| — | D-106: Documentation is text and is judged by review; no test or automated check may read a documentation file. | Project instructions |
| — | D-110: A requirements document states functional requirements only, with no technical detail at all. | Project instructions |

## Functional Requirements

- **FR-1**: When a caller asks for the live report of a request it submits, the engine reports that request's work item by item while the work is happening, so an item is readable before the request finishes.
- **FR-2**: Each piece of output text the agent produces is reported as its own item, in the order produced, and no piece is kept back for the closing answer.
- **FR-3**: A request ends with exactly one closing answer, which is the last item of its report, and nothing follows that answer.
- **FR-4**: A request that produces no output text at all still ends with exactly one closing answer and reports nothing after it.
- **FR-5**: Each action the agent performs while working on the request is reported as its own item naming what the action was taken on, the result it produced and whether it succeeded, in the order the actions happened.
- **FR-6**: Each file the request's work changes is reported as its own item showing what the change adds and what it removes, the two distinguishable from each other, before the request ends.
- **FR-7**: When the work reaches a point where the person's decision is required, that decision is reported as its own item stating what is being decided and which choices exist, and nothing is reported as decided until the person decides.
- **FR-8**: A request that needs no decision from the person reports no decision item.
- **FR-9**: Every item of the report states which kind of work it describes — output text, an action, a change to files, a decision for the person, or the closing answer — and states which request it belongs to.
- **FR-10**: The items of one request are reported in the order the work happened, and the reports of two requests in flight at the same time never mix into one another.
- **FR-11**: When the work cannot continue, the report states what happened as its own item, and the request still ends with exactly one closing answer, so no caller is left without an end.
- **FR-12**: A caller that asks for nothing new receives the same single complete reply and the same human wording as before this change, still applies the project the session is working on, and still has the answer, the workspace, the checks, the independent review and the release decision performed by the engine.
- **FR-13**: The live report is readable by any caller that submits a request, not only by an interactive terminal, and reading it never requires a terminal or an interactive screen.
- **FR-14**: The report describes only work the engine itself performed; no item asks the caller to obtain the answer, run the checks, perform the independent review or make the release decision.

## User Stories

- As the person working in a terminal, I want the answer to reach me while it is being produced, so that I can read and react instead of waiting for a finished reply.
- As the person working in a terminal, I want every action the agent takes to be listed with what it touched and what came of it, so that I see the work rather than trust a summary.
- As the person working in a terminal, I want the files a request changes to appear with their added and removed content, so that I can tell what is changing before I judge the result.
- As the person deciding, I want a decision that needs me to be surfaced when it arises, so that the work never silently assumes my answer.
- As someone who automates work, I want the reply I get today to stay as it is, so that an interactive path does not break what already runs.

## Acceptance Criteria

- **AC-1**: A submitted request produces a readable item before its work finishes and ends with exactly one closing answer as its last item, with nothing following that answer. Judged by the repository test gate.
- **AC-2**: Output text produced in several parts arrives as several separate items in the order produced, with no part lost, folded into the closing answer or repeated. Judged by the repository test gate.
- **AC-3**: A request that produces no output text still reports exactly one closing answer and ends there. Judged by the repository test gate.
- **AC-4**: A request that performs several actions reports each action with what it acted on, its result and its outcome state, in the order the actions happened. Judged by the repository test gate.
- **AC-5**: A request whose work changes files reports every changed file with its added content and its removed content, the two clearly distinguishable to a reader. Judged by the repository test gate.
- **AC-6**: A request that needs the person's decision reports that decision with its subject and the available choices and reports nothing as decided, while a request that needs no decision reports no decision item. Judged by the repository test gate.
- **AC-7**: Every reported item can be placed by its reader into exactly one kind and tied to the request that produced it, and two requests in flight at the same time keep their items in their own reports. Judged by the repository test gate.
- **AC-8**: A request that cannot continue reports what happened as its own item and still ends with exactly one closing answer. Judged by the repository test gate.
- **AC-9**: A caller that asks for nothing new receives, unchanged in what it sees, the single complete reply and the human wording it received before, with the project the session is working on applied. Judged by the repository test gate, including the checks that existed before this change.
- **AC-10**: Reading a report shows that every item describes work the engine performed and that no item hands obtaining the answer, running the checks, the independent review or the release decision to the caller. Judged by review.
- **AC-11**: Reading a report shows it was obtained by a caller of the request, without a terminal or an interactive screen being involved. Judged by review.

## Work Packages

### 1. The answer arrives while it is produced
- When a caller asks for the live report of a request it submits, the engine reports that request's work item by item while the work is happening, so an item is readable before the request finishes.
- Each piece of output text the agent produces is reported as its own item, in the order produced, and no piece is kept back for the closing answer.
- A request ends with exactly one closing answer, which is the last item of its report, and nothing follows that answer.
- A request that produces no output text at all still ends with exactly one closing answer and reports nothing after it.
- A submitted request produces a readable item before its work finishes and ends with exactly one closing answer as its last item, with nothing following that answer. Judged by the repository test gate.
- Output text produced in several parts arrives as several separate items in the order produced, with no part lost, folded into the closing answer or repeated. Judged by the repository test gate.
- A request that produces no output text still reports exactly one closing answer and ends there. Judged by the repository test gate.

### 2. Actions and file changes are shown as they occur
- Each action the agent performs while working on the request is reported as its own item naming what the action was taken on, the result it produced and whether it succeeded, in the order the actions happened.
- Each file the request's work changes is reported as its own item showing what the change adds and what it removes, the two distinguishable from each other, before the request ends.
- A request that performs several actions reports each action with what it acted on, its result and its outcome state, in the order the actions happened. Judged by the repository test gate.
- A request whose work changes files reports every changed file with its added content and its removed content, the two clearly distinguishable to a reader. Judged by the repository test gate.

### 3. Decisions are surfaced when they arise
- When the work reaches a point where the person's decision is required, that decision is reported as its own item stating what is being decided and which choices exist, and nothing is reported as decided until the person decides.
- A request that needs no decision from the person reports no decision item.
- A request that needs the person's decision reports that decision with its subject and the available choices and reports nothing as decided, while a request that needs no decision reports no decision item. Judged by the repository test gate.

### 4. One readable report, in order and kept apart per request
- Every item of the report states which kind of work it describes — output text, an action, a change to files, a decision for the person, or the closing answer — and states which request it belongs to.
- The items of one request are reported in the order the work happened, and the reports of two requests in flight at the same time never mix into one another.
- The live report is readable by any caller that submits a request, not only by an interactive terminal, and reading it never requires a terminal or an interactive screen.
- Every reported item can be placed by its reader into exactly one kind and tied to the request that produced it, and two requests in flight at the same time keep their items in their own reports. Judged by the repository test gate.
- Reading a report shows it was obtained by a caller of the request, without a terminal or an interactive screen being involved. Judged by review.

### 5. Honest failures and nothing changed for existing callers
- When the work cannot continue, the report states what happened as its own item, and the request still ends with exactly one closing answer, so no caller is left without an end.
- A caller that asks for nothing new receives the same single complete reply and the same human wording as before this change, still applies the project the session is working on, and still has the answer, the workspace, the checks, the independent review and the release decision performed by the engine.
- The report describes only work the engine itself performed; no item asks the caller to obtain the answer, run the checks, perform the independent review or make the release decision.
- A request that cannot continue reports what happened as its own item and still ends with exactly one closing answer. Judged by the repository test gate.
- A caller that asks for nothing new receives, unchanged in what it sees, the single complete reply and the human wording it received before, with the project the session is working on applied. Judged by the repository test gate, including the checks that existed before this change.
- Reading a report shows that every item describes work the engine performed and that no item hands obtaining the answer, running the checks, the independent review or the release decision to the caller. Judged by review.

## Scope Boundaries

- Reporting a request's work item by item while it happens: output text, actions, file changes, decisions for the person, and one closing answer.
- Giving every reported item a kind and tying it to the request that produced it.
- Keeping one request's report ordered and separate from another request's report.
- Reporting a request that cannot continue as a reported problem that still ends once.
- Making the live report readable by any caller that submits a request, without a terminal.
- Leaving the existing complete reply, its human wording and the applied project unchanged for callers that ask for nothing new.
- Taking the person's decision back on the same request, and stopping a request in progress; those belong to a following task.
- Any terminal screen, keyboard handling, layout, scrolling back or markdown rendering; those belong to the client.
- Changing what the work does: the answer, the workspace where it runs, the checks, the independent review and the release decision stay where they are and move nowhere.
- Removing the engine's interactive conversational mode.
- Changing the task lifecycle, the queue, retries, the release train or any rule of acceptance.
- Describing an interactive session in public documentation.
- Reporting progress to anything other than the caller of the request.
- Replacing the complete reply that existing callers already receive.

## Risks

- The central risk is repeating the previous failure: shipping something that is, in practice, one closing reply in disguise, which would again leave no basis for an interactive environment. The acceptance that an item is readable before the request finishes exists to catch exactly that.
- The engine may currently obtain its answer as one whole piece, so genuinely incremental text may require the way the answer is obtained to change; if that cannot be done in this task, the report must still deliver actions, changes, decisions and the closing answer while they happen, and the gap must be stated rather than hidden.
- An earlier version of this specification was rejected because it named a paid hosted answer service as a dependency that has no usable description and cannot be imitated. This version depends on no such service: judging rests on the project's own answer path, which the project already describes and exercises.
- Callers that read the reply today may assume a single answer; adding a live report beside it is safe only if the reply those callers see stays unchanged in what it is and what it says.
- Announcing a decision as an item while the engine cannot yet take the answer back on the same request risks showing a person a decision that cannot be acted on; that is accepted for this one task and must not become a dead end.
- Changing how work is reported can quietly change what the work does, which would break the boundary that the answer, the workspace, the checks, the independent review and the release decision stay put.
- Long answers, many actions and many changed files in one request can make a report unwieldy; the report must stay truthful rather than be trimmed to look tidy.
- Judging live behaviour can tempt a documentary proof instead of a behavioural one; the evidence must be the project's own checks plus a bounded review, never an open-ended inspection of a change.
- The release this task belongs to has repeatedly failed to start; this task must be finishable on its own, so the client and the later engine tasks build on it rather than wait for a wider design.

## Open Questions

- None.

## Assumptions

- The live report is asked for in addition to today's reply, so a caller that asks for nothing new is untouched.
- An item is the unit of the report: one piece of output text, one action, one changed file, one decision, one reported problem, or the closing answer.
- A decision is announced as an item, the report then ends with a closing answer saying the decision is awaited, and taking that answer back on the same request is a following task.
- Output text is reported as the engine produces it; where the engine receives an answer as one whole piece, that piece is a single item rather than an invented subdivision.
- A changed file is reported once the work has actually produced the change, never before the change exists.
- The report is addressed to whoever submitted the request, so an interactive terminal is one caller among others and has no privileged path.
- A request that ends badly still has a closing answer, because a caller's session must always have an end.
- Order means the order in which the engine performed the work, which is the only ordering the engine can report truthfully.

## Related Documents

- PLAN.md
- FORGEL.md
- AGENTS.md
- CHANGELOG.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification of the engine reporting one request's work as it happens.
- 2.0.0 — Rewritten after a rejection about an external dependency: the paid hosted answer service was removed from the dependency list and from every requirement and check, because it has no usable description and cannot be imitated. Judging now rests on the project's own answer path and the gap is recorded as a risk.
- 3.0.0 — Rewritten after a rejection about packaging and about technical detail. Requirements and acceptance criteria are grouped into five cohesive work packages of at most three acceptance criteria each, and every command, path, identifier, format and runtime step was removed from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 4.0.0 — Rewritten after a rejection that the first work package had no title: every work package now carries an explicit title together with its integer requirement and acceptance indices.
- 5.0.0 — Rewritten after a rejection that a constraint carried an implementation detail: the wording about project artifacts no longer names any repository housekeeping step, and the constraint about the change being one finishable change was dropped as process rather than product behavior. Product scope is unchanged.
