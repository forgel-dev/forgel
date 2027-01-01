# Task Spec: Keep every model request inside the model's context window, including carried-over work context and long role sessions

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep every model request inside the model's context window, including carried-over work context and long role sessions |
| Project | — |
| Task | `20270101172353_keep-every-model-request-inside-the-mode` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T17:23:53+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine builds model requests for a role without checking them against the context window of the model they address. A replanned task that carries over work from superseded tasks is started with the whole carried-over material pasted into its first request — every earlier diff, recorded state, specification, command output and transcript of the superseded tasks — which for the carried-over record of this release measured about 10.7 million tokens against a one-million-token window. The model service rejected the request and the task failed without a single model answer. The requirements writer failed the same way after a long correction session once its conversation had grown past the window. Condensing exists today only inside the coding loop, the task review and the auditor's splitting of a large change set; every other role, and the building of a carried-over task's first request, has no fitting at all, and no request is measured against the window before it is sent.

**Outcome:** No model request built by any role of the engine is sent when it exceeds the context window of the model it addresses: material that is too large is condensed before sending so the request fits and the role continues its work from the condensed material. A task continuing work carried over from superseded tasks reaches that role with a usable summary — which earlier tasks were superseded, which files changed, what state was reached, which actions were taken and what work remains — including for records that already exist and are as large as the one in this release. Everything condensed away remains stored and reachable in full by the roles that read it, tail included. A role session that grows past the window is compacted or resumed from durable recorded state so it reaches its result instead of ending in a rejected request, for every role that uses a model. If a request still cannot be fitted, the failure names the oversized part and its size instead of surfacing a bare rejection from the model service. No duration or time budget, no retry limit and no retry counter that interrupts the development loop is introduced, and the repository unit suite and the declared end-to-end checks stay green with new checks covering condensed carried-over context and long role sessions.

## Product Intent

Forgel is an autonomous studio in which the runtime, not the model, owns the context window: a role must never die because its material outgrew the model, and carried-over work must arrive as a usable account of what was already done rather than as a dump of past output. The owner's standing rules also prohibit any artificial duration or retry limit on the development loop, so the only duration protection stays the existing liveness watchdog.

## User Experience

The owner and the runtime no longer lose work to a rejected oversized request: a replanned task that continues superseded work starts and finishes instead of failing at its first model call, a role correcting a specification or auditing a long change set keeps working to a result instead of ending in a failure, and any part of the material that was condensed away can still be read in full by the role that needs it, including the end of a long text.

## Roadmap

—

## Goals

- No model request built by any engine role is sent when it exceeds the context window of the model it addresses; oversized material is condensed before sending and the role continues from the condensed material.
- A task continuing work carried over from superseded tasks reaches its role with a usable summary of what was already done, for already recorded tasks as well as for later ones.
- Everything condensed away stays reachable in full by the roles that read it, with the tail of long text never lost.
- A role session that grows beyond the window is compacted or resumed from durable recorded state and continues to its result, for every role that uses a model.
- A request that still cannot be fitted names the oversized part and its size instead of a bare rejection from the model service.
- No duration or time budget, no retry limit and no retry counter interrupting the development loop is introduced, and the unit suite and declared end-to-end checks stay green with new checks covering condensed carried-over context and long role sessions.

## Non-Goals

- Changing which models or model services the engine supports, or changing the configured or default context window of a model.
- Migrating, re-recording or rewriting already stored carried-over task records, or re-planning the release they belong to.
- Changing how work is carried over when a release is replanned, other than how it is condensed when a request is built.
- Changing the auditor's use of sub-reviewers for a large change set beyond them continuing to work under the new fitting.
- Any change to the interactive terminal client or to the client library: both keep their present behaviour.
- Introducing any duration budget, time limit, retry limit or retry counter that interrupts the development loop, or a new deterministic gate.
- Removing or weakening any end-to-end scenario, or changing the rules on how end-to-end state is reset and outcomes are verified.
- Automated checks that read documentation files; documentation correctness is judged by review.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | User decision log D-085 (also D-087, D-094) |
| — | No duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, tests, gates or code; duration protection is already covered by the liveness watchdog and any new duration limit is redundant and harmful. | Owner replan request recorded on 2027-01-01, item 3 ('Record a new product decision') and the resulting replan of the active release |
| — | A reply without a valid verdict is asked again; only calls with no answer at all count toward the existing stopping counter after five unanswered calls; the liveness watchdog behaves identically on the command path and the model path. | User decision log D-133, D-134, D-135 |
| — | Tail truncation of failure contexts must be removed so full text reaches prompts, and long-context checks must verify that the tail reaches the prompt. | User decision log D-080 |
| — | No hard character truncation of command output: the full output reaches every reading role whole or page by page with the tail reachable, checks verify the tail arrives, and documentation does not describe truncation as normal. | User decision log D-155 |
| — | The auditor measures the change set against the model's context limit and splits it among reviewer subagents when it does not fit, re-verifying each finding against the full change set. | User decision log D-078 |
| — | Binding end-to-end rules: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or related groups with a cost proportionate to the goal. | User decision log D-122 (also D-142) |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log D-123 (also D-143) |
| — | Any test at any stage runs through one internal wrapper through an adapter that streams structured progress in real time; no ready-made presets are offered. | User decision log D-129, D-130, D-131 |

## Functional Requirements

- **FR-1**: Before a model request is sent, the runtime measures it against the context window of the model it addresses, keeping room for the reply, and a request larger than that window is never sent as built.
- **FR-2**: When the material for a request is larger than the window, it is condensed before the request is sent so the request fits, and the role continues its work from the condensed material: the work does not stop, does not fail and never asks the owner to continue.
- **FR-3**: A condensed request keeps what the role needs to act — its instructions, the task or request it works on, the decisions and constraints in force, the progress reached, and an account of what exists, how large it is and how the rest is reached — and shortens oversized material such as diffs, command output, transcripts, observations and specifications.
- **FR-4**: This holds for every role that uses a model — coding, planning, requirements writing, controlling and chat, task review, release audit, quality check, completeness decision, release train, selection and every other role that turns a model answer into work — not only the coding role.
- **FR-5**: If a request still cannot be fitted, the failure states which part is oversized and how large it is, instead of surfacing a bare rejection from the model service.
- **FR-6**: A task that continues work carried over from superseded tasks reaches the role working on it with a usable summary — which earlier tasks were superseded, which files changed, what state was reached, which actions were taken and what work remains — instead of every earlier diff, transcript and command output pasted whole.
- **FR-7**: The summary is produced when the request for that role is built, so a carried-over task already recorded with material as large as the record of this release reaches its first model answer and completes its work, without its record being rewritten, migrated or re-planned.
- **FR-8**: The summary is derived from what is recorded for the superseded tasks and for the work in progress, and it never loses a carried file from the continuing task's change set.
- **FR-9**: Whatever is condensed away stays stored and reachable in full by the roles that read it: the complete earlier diffs, transcripts, command output, observations and specifications can be read in full, by page or requested part, and asking for a part never repeats the step that produced it.
- **FR-10**: The end of a long text is never lost: a shortened delivery still shows the tail or makes it reachable, and no fixed cut removes it.
- **FR-11**: A role's working session whose conversation grows beyond the window is compacted or resumed from durable recorded state so the session continues to a result instead of ending in a rejected request.
- **FR-12**: A compacted or resumed session keeps the role's obligations — its task or request, the decisions and constraints in force, the progress reached and the work still outstanding — and continues from where it stopped without repeating completed steps.
- **FR-13**: The same holds for every role that uses a model, including the role that writes and corrects task requirements across a long correction session.
- **FR-14**: No duration or time budget or limit, no retry limit and no retry counter that interrupts the development loop is introduced by this work; duration protection stays solely the existing liveness watchdog, which behaves identically wherever a command or a model call is guarded.
- **FR-15**: Existing checks are not weakened or removed, and no end-to-end scenario is removed or weakened by this work.

## User Stories

- As the owner, I want a replanned task that continues superseded work to start and finish, so that a carried-over record far larger than the model window no longer kills the task at its first model call.
- As the owner, I want a role that has been working for a long time to reach its result instead of failing with a rejected request, so that long corrections and long audits are not lost.
- As a role that reads the project's recorded artifacts, I want everything that was condensed away to stay readable in full, including the end of a long text, so that I can still see the actual cause of a failure.
- As the auditor, I want the material a role received to name what was shortened and how large it is, so that I can tell a condensed account from missing data.
- As the owner, I want no artificial time or retry limit introduced by this change, so that the development loop is never cut short by anything other than the existing liveness watchdog.

## Acceptance Criteria

- **AC-1**: A request whose material exceeds the window is never sent as built; the receiving role gets condensed material and produces its next step.
- **AC-2**: For every role that uses a model, a request whose material exceeds the window is condensed and sent inside the window, and the role's work continues from it without stopping and without asking the owner to continue.
- **AC-3**: A request that still cannot be fitted reports which part is oversized and how large it is, not a bare rejection from the model service.
- **AC-4**: A carried-over task recorded with material far larger than the model window — at least as large as the record described in this request — reaches its first model answer and completes its work inside the window, without its record being rewritten first.
- **AC-5**: The material reaching the continuing role names the superseded tasks, the changed files, the state reached, the actions taken and the work that remains, and does not paste the earlier diffs, transcripts and command output whole.
- **AC-6**: A carried-over task created by a later replan receives the same usable summary as one recorded before this change.
- **AC-7**: The full text of material condensed away is retrievable in full by the role that reads it, including the last part of a long text.
- **AC-8**: Asking for a part of condensed material returns that part without repeating the command or step that produced it.
- **AC-9**: No check accepts or asserts the dropping of the tail of a long output.
- **AC-10**: A role session spanning several hundred model calls returns its result instead of ending in a rejected request.
- **AC-11**: A requirements-writing session whose conversation grows beyond the window over many corrections still produces its specification.
- **AC-12**: After compaction the role still holds its task or request, the decisions in force and its progress, and material removed from the conversation remains retrievable in full.
- **AC-13**: No duration or time budget, time limit, retry limit or retry counter interrupting the development loop appears in requirements, acceptance criteria, checks, gates or code as a result of this work.
- **AC-14**: The repository's unit suite and the declared end-to-end checks stay green, with no existing check weakened or removed.
- **AC-15**: New checks cover condensed carried-over context and long role sessions, and they fail on the behaviour as it is before this change.

## Work Packages

### 1. Every model request fits the context window of the model it addresses
- Before a model request is sent, the runtime measures it against the context window of the model it addresses, keeping room for the reply, and a request larger than that window is never sent as built.
- When the material for a request is larger than the window, it is condensed before the request is sent so the request fits, and the role continues its work from the condensed material: the work does not stop, does not fail and never asks the owner to continue.
- A condensed request keeps what the role needs to act — its instructions, the task or request it works on, the decisions and constraints in force, the progress reached, and an account of what exists, how large it is and how the rest is reached — and shortens oversized material such as diffs, command output, transcripts, observations and specifications.
- This holds for every role that uses a model — coding, planning, requirements writing, controlling and chat, task review, release audit, quality check, completeness decision, release train, selection and every other role that turns a model answer into work — not only the coding role.
- If a request still cannot be fitted, the failure states which part is oversized and how large it is, instead of surfacing a bare rejection from the model service.
- A request whose material exceeds the window is never sent as built; the receiving role gets condensed material and produces its next step.
- For every role that uses a model, a request whose material exceeds the window is condensed and sent inside the window, and the role's work continues from it without stopping and without asking the owner to continue.
- A request that still cannot be fitted reports which part is oversized and how large it is, not a bare rejection from the model service.

### 2. Carried-over work reaches the continuing role as a usable summary
- A task that continues work carried over from superseded tasks reaches the role working on it with a usable summary — which earlier tasks were superseded, which files changed, what state was reached, which actions were taken and what work remains — instead of every earlier diff, transcript and command output pasted whole.
- The summary is produced when the request for that role is built, so a carried-over task already recorded with material as large as the record of this release reaches its first model answer and completes its work, without its record being rewritten, migrated or re-planned.
- The summary is derived from what is recorded for the superseded tasks and for the work in progress, and it never loses a carried file from the continuing task's change set.
- A carried-over task recorded with material far larger than the model window — at least as large as the record described in this request — reaches its first model answer and completes its work inside the window, without its record being rewritten first.
- The material reaching the continuing role names the superseded tasks, the changed files, the state reached, the actions taken and the work that remains, and does not paste the earlier diffs, transcripts and command output whole.
- A carried-over task created by a later replan receives the same usable summary as one recorded before this change.

### 3. Nothing condensed away is lost and every tail stays reachable
- Whatever is condensed away stays stored and reachable in full by the roles that read it: the complete earlier diffs, transcripts, command output, observations and specifications can be read in full, by page or requested part, and asking for a part never repeats the step that produced it.
- The end of a long text is never lost: a shortened delivery still shows the tail or makes it reachable, and no fixed cut removes it.
- The full text of material condensed away is retrievable in full by the role that reads it, including the last part of a long text.
- Asking for a part of condensed material returns that part without repeating the command or step that produced it.
- No check accepts or asserts the dropping of the tail of a long output.

### 4. Long role sessions continue to a result
- A role's working session whose conversation grows beyond the window is compacted or resumed from durable recorded state so the session continues to a result instead of ending in a rejected request.
- A compacted or resumed session keeps the role's obligations — its task or request, the decisions and constraints in force, the progress reached and the work still outstanding — and continues from where it stopped without repeating completed steps.
- The same holds for every role that uses a model, including the role that writes and corrects task requirements across a long correction session.
- A role session spanning several hundred model calls returns its result instead of ending in a rejected request.
- A requirements-writing session whose conversation grows beyond the window over many corrections still produces its specification.
- After compaction the role still holds its task or request, the decisions in force and its progress, and material removed from the conversation remains retrievable in full.

### 5. No new limits and no weakened checks
- No duration or time budget or limit, no retry limit and no retry counter that interrupts the development loop is introduced by this work; duration protection stays solely the existing liveness watchdog, which behaves identically wherever a command or a model call is guarded.
- Existing checks are not weakened or removed, and no end-to-end scenario is removed or weakened by this work.
- No duration or time budget, time limit, retry limit or retry counter interrupting the development loop appears in requirements, acceptance criteria, checks, gates or code as a result of this work.
- The repository's unit suite and the declared end-to-end checks stay green, with no existing check weakened or removed.
- New checks cover condensed carried-over context and long role sessions, and they fail on the behaviour as it is before this change.

## End-to-end Scope

—

## Scope Boundaries

- Fitting every model request built by any engine role inside the context window of the model it addresses, by condensing oversized material before the request is sent.
- Replacing carried-over material from superseded tasks with a usable summary of what was already done, produced when the request is built so already recorded carried-over tasks are covered without migration.
- Keeping everything condensed away stored and reachable in full, tail included, for every role that reads it.
- Compacting or resuming long role sessions from durable recorded state so a session that outgrows the window continues to a result.
- Covering every role that uses a model, not only the role that writes code.
- Reporting the oversized part and its measured size when a request still cannot be fitted.
- New checks proving condensed carried-over context and long role sessions, with the unit suite and the declared end-to-end checks green.
- Changing which models or model services the engine supports, or changing the configured or default context window of a model.
- Migrating, re-recording or rewriting already stored carried-over task records, or re-planning the release they belong to.
- Changing how work is carried over when a release is replanned, other than how it is condensed when a request is built.
- Changing the auditor's use of sub-reviewers for a large change set beyond them continuing to work under the new fitting.
- Any change to the interactive terminal client or to the client library: both keep their present behaviour.
- Introducing any duration budget, time limit, retry limit or retry counter that interrupts the development loop, or a new deterministic gate.
- Removing or weakening any end-to-end scenario, or changing the rules on how end-to-end state is reset and outcomes are verified.
- Automated checks that read documentation files; documentation correctness is judged by review.

## Risks

- A measurement of request size that is too optimistic leaves a request larger than the window, so the measurement must be conservative and the oversized-part failure must exist and be proven.
- Condensing carried-over material only when it is written would look correct for new tasks and still fail on the carried-over task already recorded in this release.
- A summary of carried-over work could lose a carried file from the continuing task's change set or an obligation already recorded, changing what the continuing task delivers.
- Compacting a long role session could lose the decisions, constraints or requirements in force, so the role resumes work that contradicts them.
- Fitting applied to every role touches all model-using paths at once and can disturb existing role behaviour and the declared end-to-end checks unless nothing is weakened to keep them green.
- Shrinking and re-asking could be mistaken for, or implemented as, a retry counter or a duration budget that the owner forbids; fitting must succeed by condensation and add no limit or counter.
- One indivisible element of material may still exceed the window even after condensing, so the explicit oversized-part failure must be proven rather than assumed unreachable.

## Open Questions

- None.

## Assumptions

- The engine already knows the context window of the model each project addresses and can reserve room for the reply; today most roles consider request size not at all, so fitting has to be added for them.
- The engine already delivers oversized context page by page with an account of what exists, the tail visible and any page reachable on request; the fitting reuses that established way of delivering context rather than inventing a second one.
- The oversized carried-over record of this release arose because a release replan pasted every superseded task's specification, recorded state and current repository diff together into one carried-over record, which is then placed whole into the first request of the task that continues the work.
- Carried-over records already exist in the recorded project state, so condensing only when such a record is written would not satisfy the acceptance.
- The model service rejects an over-window request with a client-error rejection; the engine's own fitting should make that unreachable for the requests it builds, while the explicit oversized-part failure exists for cases the fitting cannot resolve.
- The declared self-hosting end-to-end check drives the engine's role pipeline with externally supplied model answers and is the end-to-end surface this change touches, so it is declared as a whole command with no separate named scenarios.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification for the task 'Keep every model request inside the model's context window, including carried-over work context and long role sessions'.
- 1.1.0 — rewritten into five cohesive work packages with integer indices and at most three acceptance criteria per package, and stripped of implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package given an explicit title; constraints restated as observable behaviour without naming internal machinery.
- 1.3.0 — removed remaining implementation detail from the constraints and non-goals: scope of change is now stated as behaviour of the engine, the interactive terminal client and the client library.
