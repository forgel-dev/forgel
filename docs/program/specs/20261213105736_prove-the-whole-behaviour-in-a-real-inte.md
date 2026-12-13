# Task Spec: Prove the whole behaviour in a real interactive session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove the whole behaviour in a real interactive session |
| Project | — |
| Task | `20261213105736_prove-the-whole-behaviour-in-a-real-inte` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T17:12:31+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The sizing of a large request into releases, the living roadmap, and the chat agent's real-time answers and actions are specified for the engine but have never been shown end to end in a real interactive session; without that proof the behaviour can silently disappear again, as earlier runtime behaviour has.

**Outcome:** One real interactive session against the real engine demonstrates the sizing statement on a large request, the roadmap of later releases it records with only the first release planned, truthful answers about the running release and task, every requested action either performed or handed to the owning agent, and a message taken at the next iteration without cutting the running iteration short; the same verification fails when any of that stops holding.

## Product Intent

The owner wants Forgel to stop treating every request as one release: a request that genuinely needs several large iterations is cut into a sequence of releases held on a living roadmap, only the first release is planned now, and the chat agent becomes an operative channel that answers truthfully about the running work and identifies and performs or routes whatever change the owner asks for (D-053 … D-065).

## User Experience

The owner writes a large request as usual. Before any plan exists, Forgel states the sizing it took: either the request is one release and planning starts, or it is several releases, the first of which is planned and the rest appear as named later releases with the functionality each covers. While the release runs, the owner may speak at any moment: the message is kept whole and the running iteration is never interrupted — it completes on its own, and the message is taken at the next iteration of the main loop. The owner asks where the work stands and gets an answer about the roadmap, the current release and its stage, the current task and its stage, and how control passes between agents, an answer that matches the work in progress at the moment it is given. The owner asks to drop a task, change what a task must do, replan the release, stop the release or move an item on the roadmap, and each is carried out or handed to the owning agent, with the answer stating which.

## Roadmap

—

## Goals

- The whole behaviour — sizing, roadmap, truthful status answers, performed or handed-over actions, and a message taken without disturbing running work — is demonstrated once, end to end, in a real interactive session.
- The later releases of a split request stay available on a roadmap the owner edits and the chat agent reads.
- The owner can ask where the work stands at any moment and get an answer that matches the running work.
- The owner can change the work while it runs, and the change is performed or routed without disturbing the iteration in progress.
- A regression in any of this behaviour makes the session verification fail.

## Non-Goals

- Starting a later roadmap release automatically once the first one is published
- Letting an agent change the roadmap without an owner decision
- Replacing or changing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour
- Changing the release version or tag policy
- Changing how a release is audited, published or deployed
- Re-deciding the sizing rules themselves; this task proves the recorded behaviour

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Before planning, the product agent estimates the volume of work and decides whether the request goes to the planner as one release or is split into several. | D-053, owner message item 1 |
| — | The product agent has access to the full repository-reading toolset and to web search and web fetch so it can research when the volume estimate needs it. | D-054 |
| — | The split is decided by the volume of work and not by the number of independent work streams: a compact request stays one release, and one release may contain several unrelated features. | D-055 |
| — | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | D-056 |
| — | The agents that work with the owner's decisions, the planner and the auditor, must account for the bounded volume of one release instead of working from the owner's full request. | D-057 |
| — | The roadmap is living: the owner can add to it, remove from it, change items and move them from one release to another. | D-058 |
| — | The chat agent has access to the roadmap as an operative working tool. | D-059 |
| — | At any moment during a release the owner can ask for the current status and request any changes. | D-060 |
| — | An owner message is handled in the main loop on the nearest iteration, and the iteration in progress is not interrupted. | D-061 |
| — | The chat agent has access to the roadmap, the current release and its stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | D-062 |
| — | The chat agent determines the action a request needs and can call it directly or hand control to another agent. | D-063 |
| — | The owner may ask, while work runs, for actions related or unrelated to the current release: add or remove functionality, cancel or change a specific task, correct their own requirements, stop the work on a release, and change the plans for later releases. | D-064 |
| — | The chat agent needs the ability to cancel a task, change a task's requirements, replan a release, stop the work on a release and update the roadmap. | D-065 |
| — | Verification must be a full end-to-end run covering the main usage scenarios, and verification on stand-ins or simulated input does not count; the real behaviour must be exercised. | D-019, D-020, D-051 |
| — | End-to-end verification is the real user experience on the full product stack; an interactive console product is verified as a real interactive session, and a skipped or simulated check is never a pass. | D-112 |

## Functional Requirements

- **FR-1**: Before any plan exists, a large product request produces a stated sizing decision that says whether the request is one release or several.
- **FR-2**: When the sizing decision is several releases, the roadmap of later releases is visible, each later release is named with the functionality it covers, and only the first release proceeds to planning.
- **FR-3**: A request of compact volume, including one that combines several unrelated features, produces one release with no later release on the roadmap.
- **FR-4**: While a release runs, a question about the current status is answered with the roadmap, the current release and its stage, the current task and its stage, and the order in which control passes between agents.
- **FR-5**: A status answer describes the work in progress at the moment the answer is given, never an earlier or assumed state.
- **FR-6**: A question about how work moves between stages and agents is answered consistently with the process the project actually runs.
- **FR-7**: A request to cancel a task, to change a task's requirements, to replan the release, to stop the release or to change the roadmap is either performed or handed to the agent that owns it, and the answer states which.
- **FR-8**: A roadmap change — functionality added, removed, changed, or moved from one later release to another — is visible on the roadmap in a later status answer.
- **FR-9**: A message spoken while an iteration runs is kept whole, the iteration in progress completes on its own, and the message is acted on at the next iteration of the main loop.
- **FR-10**: All of the behaviour above is demonstrated in one real interactive session against the real engine, with the owner's input coming from the product's own interface.
- **FR-11**: The verification of that session fails when the sizing statement, the roadmap, the truthfulness of a status answer, a performed or handed-over action, or the untouched running iteration stops holding.

## User Stories

- As the owner, I want one real session to show the sizing of my large request so that I can see the split happening instead of taking it on trust.
- As the owner, I want the later releases of my request kept on a roadmap shown in the session so that I can see and reorder what comes next.
- As the owner, I want to ask where the work stands at any moment and get an answer that matches the running work so that I never have to guess the stage of the release or the task.
- As the owner, I want to change, stop or drop work from the session so that a mistake is corrected while the release runs.
- As the owner, I want my message to be taken at the next iteration without breaking the step in progress so that the running step is never wasted.
- As the owner, I want this verification to fail when the behaviour regresses so that it cannot silently dissolve as it has before.

## Acceptance Criteria

- **AC-1**: In the real session, a request whose volume needs several large iterations yields, before a plan exists, a sizing statement of several releases; every later release names the functionality it covers and only the first release reaches planning.
- **AC-2**: In the real session, a compact request — including one combining several unrelated features — becomes one release, and no later release appears on the roadmap.
- **AC-3**: While a release runs, a status question is answered with the roadmap, the current release and its stage, the current task and its stage, and the passing of control between agents, matching the work in progress at that moment.
- **AC-4**: A question about how work moves between stages is answered consistently with the process the project actually runs.
- **AC-5**: A request to cancel a task is performed or handed to the owning agent, the answer says which, and no further work happens on that task.
- **AC-6**: A request to change a task's requirements, to replan the release or to stop the release is performed or handed over, the answer says which, and the running work afterwards reflects it.
- **AC-7**: A roadmap change requested in the session — functionality added, removed, changed or moved between later releases — appears on the roadmap in a later status answer of the same session.
- **AC-8**: A message spoken while an iteration runs is kept whole, that iteration completes on its own, and the message is acted on at the next iteration.
- **AC-9**: The session is a real interactive session against the real engine, and the owner's behaviour comes from the product's own interface rather than from a stand-in.
- **AC-10**: When any of the demonstrated behaviour stops holding, the session verification fails instead of passing.

## Work Packages

### 1. Sizing a request into one release or a roadmap of releases
- Before any plan exists, a large product request produces a stated sizing decision that says whether the request is one release or several.
- When the sizing decision is several releases, the roadmap of later releases is visible, each later release is named with the functionality it covers, and only the first release proceeds to planning.
- A request of compact volume, including one that combines several unrelated features, produces one release with no later release on the roadmap.
- In the real session, a request whose volume needs several large iterations yields, before a plan exists, a sizing statement of several releases; every later release names the functionality it covers and only the first release reaches planning.
- In the real session, a compact request — including one combining several unrelated features — becomes one release, and no later release appears on the roadmap.

### 2. Truthful answers about the running work and the flow of control
- While a release runs, a question about the current status is answered with the roadmap, the current release and its stage, the current task and its stage, and the order in which control passes between agents.
- A status answer describes the work in progress at the moment the answer is given, never an earlier or assumed state.
- A question about how work moves between stages and agents is answered consistently with the process the project actually runs.
- While a release runs, a status question is answered with the roadmap, the current release and its stage, the current task and its stage, and the passing of control between agents, matching the work in progress at that moment.
- A question about how work moves between stages is answered consistently with the process the project actually runs.

### 3. Actions asked for while the work runs
- A request to cancel a task, to change a task's requirements, to replan the release, to stop the release or to change the roadmap is either performed or handed to the agent that owns it, and the answer states which.
- A roadmap change — functionality added, removed, changed, or moved from one later release to another — is visible on the roadmap in a later status answer.
- A request to cancel a task is performed or handed to the owning agent, the answer says which, and no further work happens on that task.
- A request to change a task's requirements, to replan the release or to stop the release is performed or handed over, the answer says which, and the running work afterwards reflects it.
- A roadmap change requested in the session — functionality added, removed, changed or moved between later releases — appears on the roadmap in a later status answer of the same session.

### 4. A message taken without disturbing the running iteration
- A message spoken while an iteration runs is kept whole, the iteration in progress completes on its own, and the message is acted on at the next iteration of the main loop.
- A message spoken while an iteration runs is kept whole, that iteration completes on its own, and the message is acted on at the next iteration.

### 5. The real interactive session and its failure on regression
- All of the behaviour above is demonstrated in one real interactive session against the real engine, with the owner's input coming from the product's own interface.
- The verification of that session fails when the sizing statement, the roadmap, the truthfulness of a status answer, a performed or handed-over action, or the untouched running iteration stops holding.
- The session is a real interactive session against the real engine, and the owner's behaviour comes from the product's own interface rather than from a stand-in.
- When any of the demonstrated behaviour stops holding, the session verification fails instead of passing.

## End-to-end Scope

—

## Scope Boundaries

- One real interactive session that exercises sizing, roadmap, status answers, requested actions and a message spoken during running work
- The sizing decision stated before any plan, and the roadmap of later releases recorded with only the first release planned
- Status answers about the running release, the running task and the flow of control between agents
- Actions requested from the session: cancel a task, change a task's requirements, replan the release, stop the release, change the roadmap
- A message that arrives while an iteration runs and is taken at the next iteration without interrupting the current one
- Verification of that session that fails when any of these behaviours regresses
- Starting a later roadmap release automatically once the first one is published
- Letting an agent change the roadmap without an owner decision
- Replacing or changing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour
- Changing the release version or tag policy
- Changing how a release is audited, published or deployed
- Re-deciding the sizing rules themselves; this task proves the recorded behaviour

## Risks

- The proof degrades into a replayed transcript or a stand-in interface and then no longer demonstrates the real interactive behaviour.
- Status answers built from stale state pass a weak verification and still tell the owner something untrue about the running work.
- Handling an owner message at the next iteration can be reported as an interruption, which contradicts D-061 and hides whether the running iteration was preserved.
- One session run that exercises several behaviours at once can mask which behaviour failed, so a failure has to be readable as a named behaviour.
- Sizing calibrated too aggressively inside the demonstrated scenario turns every request into a roadmap; calibrated too generously it never demonstrates a split at all.
- The real interactive session depends on a terminal capability being available; without it the proof cannot run and the task is blocked rather than passed.

## Open Questions

- None.

## Assumptions

- After the first release of a split request is published, the product stops and reports the roadmap; starting the next release remains the owner's decision.
- The roadmap is kept as part of the project's own history so that the owner and the chat agent read the same version.
- The sizing answer states the decision and, when the request is split, names the releases and what each covers.
- A roadmap change and a release replan are separate actions: moving an item into the current release is a replan, moving it between later releases is a roadmap change, and a request that does both performs both in that order.
- Answers about the flow of control come from the project's current process description rather than from the chat agent's memory.
- The interactive session used for this proof is the engine's own interactive session surface, which is where sizing, the roadmap, status answers and actions live.
- A message taken at the next iteration means: kept in full while the current iteration finishes on its own, then read by the main loop before it begins the following iteration.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of the real interactive session proof for sizing, roadmap, live status and in-flight actions.
- 1.1.0 — split the requirements and acceptance criteria into cohesive work packages of at most four acceptance criteria each.
- 1.2.0 — aligned the user experience description with the recorded rule that an owner message is taken at the next iteration while the running iteration completes untouched; removed the contradictory claim that nothing waits for the running iteration to end.
- 1.3.0 — gave every work package a title, and removed the carried test command so the document states behaviour only.
