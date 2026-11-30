# Task Spec: Report the agent's work while it answers

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report the agent's work while it answers |
| Project | — |
| Task | `20261130195813_report-the-agent-s-work-while-it-answers` |
| Plan | `20261130194202_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T19:58:13+00:00 |
| Source | Plan `20261130194202_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Today one free-text request produces nothing visible until all the work is finished: the caller receives a single reply at the end, so no client can show the agent's answer growing or the actions the agent performs while it works. Every live dialogue, visible action and readable result the owner asked for in Forgel Code depends on the engine reporting its work while the request runs.

**Outcome:** A caller that asks to follow the work receives, while the request runs, the answer text as it is produced and every action the agent performs with the target it works on and the outcome it reached, in the order it happened. The request still ends with exactly one closing answer containing the complete final answer. A caller that asks for nothing extra observes exactly what it observes today: one closing answer of the same content, no progress reports, no other output, and the same actions performed.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle, and every previous attempt failed by shipping a single-prompt ask-answer console instead. The owner must see the answer unfold while the agent works and must see the agent's actions and their results as they happen. The engine is the side that knows about the work, so the engine is where the work becomes reportable.

## User Experience

In the interactive session the owner writes a request and the agent's answer appears piece by piece instead of after a silent wait. Each action the agent takes — inspecting the repository, running a check, changing a file — appears in the session with what it acted on and what came back, in the order it happened, and the session keeps reading as a live dialogue. When the work ends, the answer the owner reads is the same complete answer the engine gives today to callers that asked for nothing extra.

## Roadmap

—

## Goals

- The engine reports the answer as it is produced and every agent action with its target and outcome, to a caller that asks to follow the work.
- The engine keeps exactly one closing answer per request, containing the complete final answer, for every caller.
- Callers that ask for nothing extra observe today's answer, today's actions and no new output.
- The live dialogue, visible actions, inline diffs and in-session confirmation the client must show become possible because the engine reports them while it works.

## Non-Goals

- Rendering or laying out the live session: the terminal input surface, screen composition, markdown and code rendering, diffs and in-session confirmation of changes belong to the client and are not built here.
- Saving, scrolling or continuing a dialog history; that is the client's context work.
- Changing the interactive chat mode, the console or the messaging surface; removing or replacing any existing surface.
- Changing which actions the agent performs, how it decides them, or which external model service it uses.
- Changing what a caller that asks for nothing extra receives, or requiring that caller to adopt following.
- Duplicating a decision the engine already asks for elsewhere; the session shows the engine's own decision, it does not invent a second one.
- Publishing, tagging or releasing anything; the runtime owns that.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks. Model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, D-002, 2026-11-16 18:31 |
| — | D-003: The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | User decision log, D-003, 2026-11-16 18:31 |
| — | D-006: Work happens in order — machine-readable engine commands first, then the client repository and the console move, then removal of the replaced chat mode from the engine. | User decision log, D-006, 2026-11-16 18:34 |
| — | D-007: The single free-text engine entry point is the free-text request; every client-facing operation is a parameterized command; the active project is an engine-side session. | User decision log, D-007, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: A caller can ask, as part of a free-text request, to follow the work while it runs; a caller that asks for nothing extra is a non-following caller.
- **FR-2**: For a following caller the engine reports answer text while the request is still running: each report carries the text produced since the previous report, and the text of the closing answer is exactly those reported portions joined in order.
- **FR-3**: A followed request ends with exactly one closing answer, which contains the complete final answer of that request.
- **FR-4**: The closing answer of a followed request is delivered when the work completes, as it is today, and no report belonging to that request arrives after its closing answer.
- **FR-5**: A non-following caller receives, for the same request, exactly one closing answer with the same content it receives today, no progress reports and no other output.
- **FR-6**: For the same request, a following and a non-following caller receive the same closing answer text and the same actions in the same order.
- **FR-7**: Following changes neither the request text that reaches the agent nor the actions the engine performs; a followed and a non-followed request perform the same work in the same order.
- **FR-8**: A request that fails ends, for both callers, with the failure answer a caller receives today; a follower additionally receives the reports produced before the failure, not instead of it.
- **FR-9**: Every action the agent performs during a followed request is reported in the order it happened: once when it begins, with the target it works on, and once when its outcome is known, with that outcome.
- **FR-10**: An action that fails is reported as failed with its failure described, and the request continues as it would have continued without following.
- **FR-11**: Nothing is reported that did not happen, and no executed action is dropped; a request with many actions and a very long answer reports all of them without loss of any portion or action.
- **FR-12**: Reports of one request are delivered in the order they occurred, and a follower that stops reading before the request ends does not stop, alter or truncate the request or its closing answer.

## User Stories

- As the Forgel Code client, I want the engine to tell me the answer as it grows and each action with its target and result while the request runs, so that I can show a live dialogue with visible actions instead of a single reply at the end.
- As the owner working in the session, I want to see what the agent is doing while it works, so that I can tell slow work from a stuck request and judge the result by what actually happened.
- As an existing automated caller, I want the same single closing answer I get today with no extra output, so that my automation keeps working unchanged.
- As a reviewer, I want a followed and a non-followed run of the same request to produce the same closing answer and the same work, so that I can trust the engine to have kept exactly one answer.

## Acceptance Criteria

- **AC-1**: In a followed request whose answer takes time, answer text arrives in more than one report while the request is still running, and the reported portions joined in order equal the closing answer text exactly — judged by the repository test gate.
- **AC-2**: A followed request produces exactly one closing answer, and it is delivered after every report of that request — judged by the repository test gate.
- **AC-3**: A followed request ends with a closing answer that states the same final answer a reader of the engine's own record of that request sees — judged by review.
- **AC-4**: The same request run once followed and once not followed yields the same closing answer text and performs the same actions in the same order — judged by the repository test gate.
- **AC-5**: A non-following request produces exactly one closing answer and no progress reports, and the behaviour existing callers rely on is unchanged — judged by the repository test gate.
- **AC-6**: A request that fails yields the same failure answer to both callers, and the follower also received the reports produced before the failure — judged by the repository test gate.
- **AC-7**: In a followed request that performs at least one action, that action appears first with its target and then with its outcome, in the order performed — judged by the repository test gate.
- **AC-8**: In a followed request in which an action fails, that action appears with the failure described and the request still ends with its closing answer — judged by the repository test gate.
- **AC-9**: In a followed request with many actions and a very long answer, every action and every answer portion is delivered — judged by the repository test gate.
- **AC-10**: A reader of a followed request's reports can tell what the agent did, in what order, with what result and what the final answer is, without reading the engine's internal record of that request — judged by review.

## Work Packages

### 1. Following the work and walking the answer to its single close
- A caller can ask, as part of a free-text request, to follow the work while it runs; a caller that asks for nothing extra is a non-following caller.
- For a following caller the engine reports answer text while the request is still running: each report carries the text produced since the previous report, and the text of the closing answer is exactly those reported portions joined in order.
- A followed request ends with exactly one closing answer, which contains the complete final answer of that request.
- The closing answer of a followed request is delivered when the work completes, as it is today, and no report belonging to that request arrives after its closing answer.
- In a followed request whose answer takes time, answer text arrives in more than one report while the request is still running, and the reported portions joined in order equal the closing answer text exactly — judged by the repository test gate.
- A followed request produces exactly one closing answer, and it is delivered after every report of that request — judged by the repository test gate.
- A followed request ends with a closing answer that states the same final answer a reader of the engine's own record of that request sees — judged by review.

### 2. Callers that ask for nothing extra keep today's answer and today's work
- A non-following caller receives, for the same request, exactly one closing answer with the same content it receives today, no progress reports and no other output.
- For the same request, a following and a non-following caller receive the same closing answer text and the same actions in the same order.
- Following changes neither the request text that reaches the agent nor the actions the engine performs; a followed and a non-followed request perform the same work in the same order.
- The same request run once followed and once not followed yields the same closing answer text and performs the same actions in the same order — judged by the repository test gate.
- A non-following request produces exactly one closing answer and no progress reports, and the behaviour existing callers rely on is unchanged — judged by the repository test gate.

### 3. Actions reported as they happen, with target and outcome
- Every action the agent performs during a followed request is reported in the order it happened: once when it begins, with the target it works on, and once when its outcome is known, with that outcome.
- An action that fails is reported as failed with its failure described, and the request continues as it would have continued without following.
- In a followed request that performs at least one action, that action appears first with its target and then with its outcome, in the order performed — judged by the repository test gate.
- In a followed request in which an action fails, that action appears with the failure described and the request still ends with its closing answer — judged by the repository test gate.

### 4. Failure, volume and a reader that walks away
- A request that fails ends, for both callers, with the failure answer a caller receives today; a follower additionally receives the reports produced before the failure, not instead of it.
- Nothing is reported that did not happen, and no executed action is dropped; a request with many actions and a very long answer reports all of them without loss of any portion or action.
- Reports of one request are delivered in the order they occurred, and a follower that stops reading before the request ends does not stop, alter or truncate the request or its closing answer.
- A request that fails yields the same failure answer to both callers, and the follower also received the reports produced before the failure — judged by the repository test gate.
- In a followed request with many actions and a very long answer, every action and every answer portion is delivered — judged by the repository test gate.
- A reader of a followed request's reports can tell what the agent did, in what order, with what result and what the final answer is, without reading the engine's internal record of that request — judged by review.

## Scope Boundaries

- Reporting, for a caller that asks to follow the work, the answer text while it is produced and before the request ends.
- Reporting, for such a caller, every action the agent performs, when it begins with the target it works on, and when its outcome is known with that outcome.
- Preserving exactly one closing answer per request, containing the complete final answer, for every caller.
- Preserving today's behaviour for callers that ask for nothing extra: one closing answer, same content, no progress reports, same actions performed.
- Keeping followed and non-followed requests equivalent in what the agent receives and what it does.
- Reporting failing actions with their failure, and keeping a failing request's closing answer the same as today.
- Rendering or laying out the live session: the terminal input surface, screen composition, markdown and code rendering, diffs and in-session confirmation of changes belong to the client and are not built here.
- Saving, scrolling or continuing a dialog history; that is the client's context work.
- Changing the interactive chat mode, the console or the messaging surface; removing or replacing any existing surface.
- Changing which actions the agent performs, how it decides them, or which external model service it uses.
- Changing what a caller that asks for nothing extra receives, or requiring that caller to adopt following.
- Duplicating a decision the engine already asks for elsewhere; the session shows the engine's own decision, it does not invent a second one.
- Publishing, tagging or releasing anything; the runtime owns that.

## Risks

- If the external model service delivers its output only when it is complete, the answer cannot be reported as it grows; reporting it once at the end would satisfy the closing-answer requirement while failing the growing-answer requirement, so real partial delivery is load-bearing for this task.
- It is not established in the current product description whether partial model output is available; if it is not, the central behaviour of this task needs that contract confirmed before acceptance.
- The reference product the owner named has conventions for showing activity that were never itemized; the writer fixed one interpretation — each action reported at its beginning with its target and at its outcome with its result — and a stricter or looser reading is a gap for research or one owner clarification, not a reason to substitute a smaller product.
- The answer for one request may be assembled from several exchanges with the model; reporting must follow the answer the caller finally receives, and any mismatch between what was reported and the closing answer breaks the equivalence the owner's acceptance relies on.
- A very long answer with many actions produces many reports; dropping or coalescing any of them for volume would violate the no-loss criterion, so delivery must hold under volume.
- Callers that ask for nothing extra share the same request path, so any accidental change to the closing answer breaks the compatibility the recorded decisions protect.
- The milestone's earlier attempts shipped the wrong product; this task is engine-side only and must not drift into client rendering, input handling, diffs or markdown.

## Open Questions

- Whether the external model service can deliver its output while it is generated is an unresolved research gap for the dependency investigation; the required behaviour itself is decided and is not waiting for an answer.

## Assumptions

- A report carries the answer text produced since the previous report, not the whole answer so far; the closing answer is the authoritative complete text.
- An action's outcome is the result the engine already records for that action; no new notion of success is invented.
- Actions are reported at two moments — when they begin and when their outcome is known — because the owner asked to see actions as they happen and their results readable.
- Following is a property of one request, not of a session or of the installation.
- A follower that walks away leaves the request running to completion, exactly as a non-following request runs.
- The no-truncation promise of the client concerns what the owner types and sees; the engine's side of it is that no size of request, answer or action count may silently drop a report.
- Answer text reported during the work is the same text the closing answer contains; the engine does not produce a second, differently worded summary for followers.
- Where the engine already asks a person to decide about a change, that decision appears as an action with its outcome; the reporting path does not create a parallel approval.

## Related Documents

- PLAN.md
- AGENTS.md
- FORGEL.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- docs/scenarios.md

## Revision History

- 1.0.0 — Initial specification of engine-side progress reporting for the live dialogue.
- 1.1.0 — Requirements and acceptance grouped into four cohesive work packages with integer indices; removed the document-verification constraint and every implementation, tool and provider reference from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions.
- 1.2.0 — Every work package carries a title; the reference product is no longer named outside the product intent statement; no other behaviour changed.
