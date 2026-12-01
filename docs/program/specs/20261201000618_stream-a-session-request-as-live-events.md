# Task Spec: Stream a session request as live events

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream a session request as live events |
| Project | — |
| Task | `20261201000618_stream-a-session-request-as-live-events` |
| Plan | `20261130234209_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:06:18+00:00 |
| Source | Plan `20261130234209_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A session request made to the engine over its program-facing surface is answered only when the whole answer is finished: while the work runs, another program sees nothing. As a result no client can display an answer as it is written, cannot show the actions the agent performs as they happen, and cannot ask the owner to confirm a change before it is applied. Until the engine reports this progress while a request runs, every client can only print one finished block, which is exactly the console-wrapper behaviour the milestone rejects.

**Outcome:** A program that follows a session request observes it while it runs: the answer in the parts the run produces, every action of the agent at its start with what it operates on and at its end with its result, in the order the work happened, and a pending confirmation before a change is applied together with the owner's decision recorded back in the same session. The finished answer is the same answer the follower observed, a request that is not followed behaves exactly as it does today, and following a request never causes it to run twice.

## Product Intent

Forgel Code must become a real interactive agent environment over the Forgel engine, functionally comparable to the workflow of the reference terminal agent named in the milestone, instead of a single-prompt console wrapper. That product lives in the client, but it cannot exist while the engine answers only when it is finished: the answer, the agent's actions and a confirmation request must reach a client while the work is running. The engine keeps model access, the sandbox, independent checks, review and release decisions; the client stays a thin view over the engine's parameterized surface, and nothing of that surface changes for a request that is not followed.

## User Experience

The person works in one continuous session. Their answer starts appearing while the work is still going on instead of arriving silently at the end; each thing the agent does appears as it starts and as it finishes, so the person can see what is being touched and what came of it; a change that touches files stops and asks for their decision right there, and the decision is theirs to accept or reject before anything is applied. When something goes wrong the person sees what went wrong rather than a stream that simply stops, and the session is ready for the next message. The finished answer is exactly what was shown while it ran, and nothing the person wrote is altered on the way to the work.

## Roadmap

—

## Goals

- A program over the engine can show an answer being produced, the agent's actions as they happen and a pending confirmation, while the request is still running.
- The finished answer is the same answer that was shown while it ran, and it is reached exactly once per request.
- Every request that is not followed while it runs keeps today's answer, wording, language and outcome.
- The engine alone provides this; the client gains no model access, no file reading and no checks of its own.

## Non-Goals

- The client's terminal screen, keyboard editing, multiline input, markdown rendering, diff presentation and saved dialog history (separate client work)
- Interrupting a running answer
- Accepting and handling a message the owner sends while an answer is still running
- Removing the engine's existing chat mode
- Moving model access, the sandbox, independent checks, review or release decisions out of the engine
- Assigning versions, tagging or publishing anything in any repository
- Automated checks that read documentation

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks, and model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, user decision log, 2026-11-16 |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | D-003, user decision log, 2026-11-16 |
| — | Every client-facing engine operation is a parameterized command with an optional single machine-readable object, the active project is an engine-side session with the default key local, and free text has one entry point. | D-007, user decision log, 2026-11-16 |

## Functional Requirements

- **FR-1**: While a request is being answered, a program that follows that request observes the answer in the parts the run produces, and for any request whose work goes through more than one step at least one such part is observed before the finished answer is complete.
- **FR-2**: Every part of the answer and every action observed while a request runs belongs to that request and arrives in the order the work happened.
- **FR-3**: The parts observed while a request runs, taken together, are the finished answer: the finished answer carries nothing that was not observed, and every observed part appears in it.
- **FR-4**: Every action the agent performs during a request is observed at its start, naming what the action operates on, before that action's result exists.
- **FR-5**: Each action's end is observed with its outcome — what it produced, or why it did not succeed — and the end of one action is observed before the start of the action that follows it.
- **FR-6**: When a change the agent wants to make needs the owner's decision before it is applied, the pending confirmation is observed while the answer runs and states what would change.
- **FR-7**: The answer waits for that decision, the decision taken in the session is observed back in the same session, and a change whose decision is a rejection is not applied.
- **FR-8**: When the work cannot be completed, what went wrong is observed with its cause instead of the reports simply stopping, and the session is ready for the next request.
- **FR-9**: A request that is not followed while it runs gives exactly the answer and the outcome it gives today, and following a request never starts it a second time, so one request produces one run and one answer.
- **FR-10**: The owner's message reaches the work unaltered, and the answer keeps the owner's language in the engine's own wording, whether or not the request is followed while it runs.
- **FR-11**: A program that stops following a request does not stop the work: the run finishes and its answer is recorded as usual.

## User Stories

- As the person using the interactive client, I want the agent's answer and its actions to appear while it works, so that I can read, follow and decide instead of waiting through a silent pause.
- As the owner of a change that touches files, I want the pending confirmation to reach me while the answer is still running, so that I decide before anything is applied.
- As the maintainer of tools built on the engine, I want a request that nobody follows to behave exactly as before, so that existing scripts and integrations keep working.

## Acceptance Criteria

- **AC-1**: A request whose work performs at least one action is followed while it runs; the action and at least one part of the answer are observed before the finished answer is available.
- **AC-2**: Everything observed while one request runs is attributed to that request and appears in the order the work happened.
- **AC-3**: The observed parts of a request, taken together, equal its finished answer: nothing in the finished answer was unobserved and nothing observed is missing from it.
- **AC-4**: Each action is observed twice — at its start with what it operates on, and at its end with its result — and an action that follows another never starts before the previous one ends.
- **AC-5**: An action that does not succeed is observed as ended with its cause, and the session remains usable afterwards.
- **AC-6**: A change that needs the owner's decision is observed as a pending confirmation stating what would change, before the change is applied.
- **AC-7**: The decision taken in the session is observed in that same session, and a change rejected by that decision is not applied.
- **AC-8**: A request that cannot be completed reports its cause among the observed reports, and the session is ready for the next request.
- **AC-9**: A request that is not followed while it runs gives the same answer and the same outcome as today, and a followed request is not run twice.
- **AC-10**: The owner's message reaches the work unchanged, the answer is in the owner's language, and a program that stops following a request does not stop the run, which finishes and records its answer as usual.

## Work Packages

### 1. Live answer produced while the request runs
- While a request is being answered, a program that follows that request observes the answer in the parts the run produces, and for any request whose work goes through more than one step at least one such part is observed before the finished answer is complete.
- Every part of the answer and every action observed while a request runs belongs to that request and arrives in the order the work happened.
- The parts observed while a request runs, taken together, are the finished answer: the finished answer carries nothing that was not observed, and every observed part appears in it.
- A request whose work performs at least one action is followed while it runs; the action and at least one part of the answer are observed before the finished answer is available.
- Everything observed while one request runs is attributed to that request and appears in the order the work happened.
- The observed parts of a request, taken together, equal its finished answer: nothing in the finished answer was unobserved and nothing observed is missing from it.

### 2. Agent actions reported as they start and as they end
- Every action the agent performs during a request is observed at its start, naming what the action operates on, before that action's result exists.
- Each action's end is observed with its outcome — what it produced, or why it did not succeed — and the end of one action is observed before the start of the action that follows it.
- Each action is observed twice — at its start with what it operates on, and at its end with its result — and an action that follows another never starts before the previous one ends.
- An action that does not succeed is observed as ended with its cause, and the session remains usable afterwards.

### 3. Confirmation of a change inside the running answer
- When a change the agent wants to make needs the owner's decision before it is applied, the pending confirmation is observed while the answer runs and states what would change.
- The answer waits for that decision, the decision taken in the session is observed back in the same session, and a change whose decision is a rejection is not applied.
- A change that needs the owner's decision is observed as a pending confirmation stating what would change, before the change is applied.
- The decision taken in the session is observed in that same session, and a change rejected by that decision is not applied.

### 4. Failure reported while the session stays usable
- When the work cannot be completed, what went wrong is observed with its cause instead of the reports simply stopping, and the session is ready for the next request.
- A request that cannot be completed reports its cause among the observed reports, and the session is ready for the next request.

### 5. Unfollowed and abandoned requests keep today's outcome and wording
- A request that is not followed while it runs gives exactly the answer and the outcome it gives today, and following a request never starts it a second time, so one request produces one run and one answer.
- The owner's message reaches the work unaltered, and the answer keeps the owner's language in the engine's own wording, whether or not the request is followed while it runs.
- A program that stops following a request does not stop the work: the run finishes and its answer is recorded as usual.
- A request that is not followed while it runs gives the same answer and the same outcome as today, and a followed request is not run twice.
- The owner's message reaches the work unchanged, the answer is in the owner's language, and a program that stops following a request does not stop the run, which finishes and records its answer as usual.

## Scope Boundaries

- Reporting a running session request's answer in the parts the run produces as it produces them
- Reporting every action of the agent at its start with what it operates on and at its end with its result, in the order the work happened
- Reporting a pending confirmation while an answer runs when a change needs the owner's decision, and reporting that decision back in the same session
- Reporting a failed request with its cause while the session stays usable
- Keeping today's answer, wording, language and outcome for a request that is not followed while it runs
- Keeping the owner's message unaltered on its way to the work and the answer in the owner's language
- The client's terminal screen, keyboard editing, multiline input, markdown rendering, diff presentation and saved dialog history (separate client work)
- Interrupting a running answer
- Accepting and handling a message the owner sends while an answer is still running
- Removing the engine's existing chat mode
- Moving model access, the sandbox, independent checks, review or release decisions out of the engine
- Assigning versions, tagging or publishing anything in any repository
- Automated checks that read documentation

## Risks

- The milestone names a reference terminal agent as the look-and-behaviour target, but the recorded request describes only the client-side behaviours it must have and does not describe that product's capabilities in detail; the engine-side behaviour demanded here is derived from that list, not from the reference product's own documentation.
- The engine asks the model for one answer per request and works from it as text, so smaller pieces of text may not exist before a part of the answer completes; if so, the smallest observable part is a completed part of the answer and there is no character-by-character progress.
- Adding progress beside the single finished answer risks breaking the surface the client and existing scripts rely on: a caller that expects one answer must still receive exactly one, or the surface is no longer stable.
- Reporting must not start a second run of the same request; a follow that re-enters the work would double model cost and duplicate the agent's actions, and would be indistinguishable from a genuine second request.
- If what the agent does becomes known only after the work finishes, the “as it happens” expectation cannot be met and the client would show actions only at the end.
- Interrupting a running answer, and accepting a message the owner sends while an answer is still running, are not delivered here; the milestone's client criteria that depend on them cannot be met until they are covered.
- Existing limits on how much of a conversation is retained may shorten a very long answer, so a follower could observe fewer parts than the answer ultimately holds and the two would then disagree.
- A failure in the middle of a run could end the observed reports silently, which reads to the person exactly like a slow answer; the session would then appear hung rather than failed.

## Open Questions

- None.

## Assumptions

- “The parts the run produces” means the parts the run makes available as it advances; the engine is not required to show text in smaller pieces than its own work produces.
- The confirmation for a change is the decision point the engine already has; the progress reports show it and its outcome rather than introducing a second confirmation mechanism.
- Following a request while it runs is an explicit choice of the program that wants it; the single answer at the end stays the default.
- A follower that goes away before the answer ends leaves the run intact; the answer is still produced and recorded.
- Progress for one request is never reused for another request; each request has its own observed reports from start to end.
- The same behaviour applies to every interface a program uses to submit a request and to read what happened, so no interface keeps a separate behaviour.

## Related Documents

- docs/engine-behaviour.md
- PLAN.md
- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification of live reporting for a running session request over the engine, with actions as they happen and an inline confirmation.
- 1.1.0 — 2026-11-30 — Grouped requirements and acceptance into cohesive work packages, each covering at most four acceptance criteria, with every index used exactly once.
- 1.2.0 — 2026-11-30 — Gave every work package a title.
