# Agent Run: Release audit: User-observable behaviour changes are delivered without a reviewed specification

- Task: `20261129032428_release-audit-user-observable-behaviour-`
- Status: `done`
- Repository: `main`
- Steps: 29
- Finished: 2026-11-29T05:09:50+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A documentation task gets review-only verification, so no test was added or changed.
- The specification lives as a user-facing document under docs/ rather than under the task-specification directory, because it is the sustained baseline a reviewer judges later changes against and because the task's own requirements document must stay functional only.
- Reachability is provided by one entry in README's documentation list; no new documentation index or navigation structure was introduced.
- The release's agent process-description change is named as outside the specification's coverage rather than described, since the release audit named four areas and the original wording did not claim to cover that change.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 29
- Estimated input tokens (all calls): 6717486
- Provider input/output tokens: 4949492 / 204776
- Provider cache hit/miss tokens: 4715392 / 234100
- Estimated prompt at the end: 324760 tokens
- State: not needed

## Specification (`docs/program/specs/20261129032428_release-audit-user-observable-behaviour-.md`)

# Task Spec: Release audit: User-observable behaviour changes are delivered without a reviewed specification

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: User-observable behaviour changes are delivered without a reviewed specification |
| Project | — |
| Task | `20261129032428_release-audit-user-observable-behaviour-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-29T04:52:25+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Overview

The release admits four groups of user-observable behaviour changes — how a task run is started, interrupted, resumed, retried and completed; how the engine behaves while running unattended; how it talks to the model; and how a release advances — but no reviewed statement of the required behaviour and no acceptance for them exists in the repository. The release audit therefore cannot judge whether what shipped is what was agreed, a reviewer cannot accept those behaviours against anything, and the next change in these areas has no baseline to compare against. This is a missing written agreement, not missing behaviour: the engine already behaves as described.

**Outcome:** The repository carries one reviewed specification in English that states the required user-observable behaviour of the four named areas together with the acceptance by which each area is judged, is reached from the place where the repository's documentation begins, names the release's user-observable change set it covers, leaves no choice open and prescribes no implementation. How the engine runs is unchanged.

## Product Intent

Shipped user-observable behaviour must be traceable to an agreed, reviewed specification and acceptance before a release counts as audited, so that reviewers, auditors and future maintainers judge changes against a written baseline instead of against remembered behaviour.

## User Experience

A maintainer or reviewer opens the repository's documentation, finds the specification, and reads for each of the four areas what the engine is expected to do and how delivery is judged. They can accept the release's behavioural changes against it, and they can point a future change at the same text. A person operating the engine notices no difference in how the engine runs.

## Roadmap

—

## Goals

- Close the release-audit finding by giving the four named behaviour areas a reviewed specification with stated acceptance in this repository
- State the required behaviour of those areas as the release delivers it, with no open choices and nothing that prescribes how it is produced
- Make the specification findable and traceable to the release's behavioural change set so reviewers and auditors can judge against it
- Leave the engine's runtime behaviour and the project's process unchanged

## Non-Goals

- Changing any engine behaviour described by the specification
- Covering the milestone's installation and version-compatibility work
- Rewriting, extending or correcting the published release description beyond what consistency requires
- Adding machinery that inspects the specification instead of reading it
- Producing or replacing the release audit report
- Documenting the separate client repository or any behaviour that lives outside this repository
- Introducing a new process step, gate or approval for future releases

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, D-002 (user, 2026-11-16 18:31) |
| — | The single free-text engine entry point and the parameterized client-facing operations, with the active project held as an engine-side session under the default key `local`. | User decision log, D-007 (user accepted the proposal, 2026-11-16 18:34) |
| — | A specification states behaviour, never an implementation file list; the change is judged as a whole, including that unrelated, temporary, debug or generated material is excluded. | Recorded project decision D-104 |
| — | Documentation is text and is verified by review; nothing that inspects a documentation file may be added, required or accepted. | Recorded project decision D-106 |
| — | Documentation states behaviour and contracts but never volatile implementation details; a divergence is fixed by removing the detail, not by changing code. | Recorded project decision D-109 |
| — | A requirements document is stricter: it states functional requirements only, with no technical detail at all; the stable-interface permission applies to user documentation, never to a requirements document. | Recorded project decision D-110 |

## Functional Requirements

- **FR-1**: The specification states, in user terms, how a task run is started, which observable states a task passes through from waiting to a final state, that a finished or cancelled task does not hold a later task back, and that a task completes only after its own checks, an independent review and then acceptance, which is automatic or taken by the person.
- **FR-2**: The specification states what interrupting a running task does — it stops, leaves the working task list, is marked as cancelled at the top of its own requirements document, is refused on every later work path, and any work it already produced is kept and still counts when the release is audited — and that a task can be resumed, retried or restarted from its requirements in any state, including running, in review and finished.
- **FR-3**: The specification states how the engine behaves while running unattended: it takes the projects that have pending work, advances one step at a time and then waits; a project with nothing left is not picked up again until new work arrives; it keeps taking queued work until the queue is empty; pausing stops new work from starting; held paid work carries a stated reason, the time the window closes and how to override the policy; a failed task is retried on a schedule with increasing waits and the next attempt is visible; and work the engine cannot place is held as blocked awaiting a decision, with the project state saying so.
- **FR-4**: The specification states how the engine talks to the model in user terms: it asks for one answer and works from that answer as text; a deployment chooses where the model is reached and with which credentials, while a local run can be served by a driver outside the engine that supplies the answer so no paid model budget is spent; an unavailable or unusable answer is asked for again before the engine gives up; giving up ends the run as an infrastructure interruption handed to the controlling agent rather than blamed on the task; the recorded state still says where the run stopped so recovery is decided from it; and what the run cost is recorded as the number of model calls and the tokens reported, including the share served from cache.
- **FR-5**: The specification states how a release advances: only after every task in it is accepted, its change set is audited as a whole before anything is published and a release without its audit is not published; the next version is computed by the engine from the repository's release history and the change description, with a release carrying only fixes advancing the patch position, new behaviour advancing the minor position, and a major release starting at 1.0.0 and afterwards opening a new major line; a published version never moves, so a later change is a new version; an audit finding does not stop the train, a critical or major finding sends the change set back to the owner of the affected stage, and an audit that fails without a blocking finding still publishes with its findings kept in the audit report; and the published version is the one the release report names, with neither a person nor an agent choosing it in advance.
- **FR-6**: The specification is one document that a reader reaches from the place where the repository's documentation begins, and it names the user-observable change set of the current release that it covers, so its coverage is verifiable rather than implied.
- **FR-7**: For each of the four covered areas the specification states the acceptance criterion by which delivery of that behaviour is judged, in terms a reader can decide by reading, and the document contains no open choice, placeholder, unanswered question or alternative left to a later decision.
- **FR-8**: The specification describes behaviour and outcomes as a person or another program observes them, leaves out details that change with the implementation and any instruction about how the behaviour is produced, and describes the behaviour the release delivers rather than a proposal, so it contradicts neither the release's own account of that behaviour nor the recorded decisions, in particular that model access, independent QA, review and release approval stay in the engine.

## User Stories

- As a release auditor I want the release's user-observable behaviour changes to carry a reviewed specification and stated acceptance so that the audit can judge that what shipped is what was agreed.
- As a reviewer of a later change in these areas I want one written baseline of the required behaviour so that I compare the change against an agreed text instead of against remembered behaviour.
- As a maintainer I want the specification reachable from where the repository's documentation begins so that I find it without being told where it is.
- As a person operating the engine I want the written description to match what the engine actually does so that I can rely on it while the engine runs unattended.

## Acceptance Criteria

- **AC-1**: A reader finds the specification stating the observable states of a task from submission to a final state, that a finished or cancelled task does not hold a later task back, and that completion requires the task's checks, an independent review and then acceptance. Judged by review.
- **AC-2**: A reader finds the specification stating the effect of interrupting a running task (stopped, out of the working list, marked as cancelled at the top of its own requirements document, refused on every later work path, produced work kept and counted for the release audit) and that resume, retry and restart are available from its requirements in any state. Judged by review.
- **AC-3**: A reader finds the specification stating unattended progress, dormancy when nothing is pending, continuation through the queue, the effect of pausing, the stated reason for held work, retries on a schedule with a visible next attempt, and blocked work awaiting a decision. Judged by review.
- **AC-4**: A reader finds the specification stating the one-answer request worked from as text, the choice of where the model is reached including a local run served without paid model budget, retry before giving up, give-up as an infrastructure interruption recovered from recorded state, and the recorded cost including the share served from cache. Judged by review.
- **AC-5**: A reader finds the specification stating that nothing publishes without the whole change set being audited after every task is accepted, that the version is computed and published versions never move, including the patch, minor and major rules and the start at 1.0.0, and that only a critical or major finding sends the change set back while a failing audit without a blocking finding still publishes with its findings kept. Judged by review.
- **AC-6**: A reader starting from the place where the repository's documentation begins reaches the specification, and the specification names the release's user-observable change set that it covers. Judged by review.
- **AC-7**: A reader finds a stated acceptance criterion for each of the four covered areas and finds no open choice, placeholder, unanswered question or deferred alternative anywhere in the document. Judged by review.
- **AC-8**: A reader finds no instruction about how the behaviour is produced and no detail that changes with the implementation, and finds the described behaviour consistent with the release's own account of it and with the recorded decisions that model access, independent QA, review and release approval stay in the engine. Judged by review.

## Work Packages

### 1. Task run lifecycle
- The specification states, in user terms, how a task run is started, which observable states a task passes through from waiting to a final state, that a finished or cancelled task does not hold a later task back, and that a task completes only after its own checks, an independent review and then acceptance, which is automatic or taken by the person.
- The specification states what interrupting a running task does — it stops, leaves the working task list, is marked as cancelled at the top of its own requirements document, is refused on every later work path, and any work it already produced is kept and still counts when the release is audited — and that a task can be resumed, retried or restarted from its requirements in any state, including running, in review and finished.
- A reader finds the specification stating the observable states of a task from submission to a final state, that a finished or cancelled task does not hold a later task back, and that completion requires the task's checks, an independent review and then acceptance. Judged by review.
- A reader finds the specification stating the effect of interrupting a running task (stopped, out of the working list, marked as cancelled at the top of its own requirements document, refused on every later work path, produced work kept and counted for the release audit) and that resume, retry and restart are available from its requirements in any state. Judged by review.

### 2. Unattended engine behaviour
- The specification states how the engine behaves while running unattended: it takes the projects that have pending work, advances one step at a time and then waits; a project with nothing left is not picked up again until new work arrives; it keeps taking queued work until the queue is empty; pausing stops new work from starting; held paid work carries a stated reason, the time the window closes and how to override the policy; a failed task is retried on a schedule with increasing waits and the next attempt is visible; and work the engine cannot place is held as blocked awaiting a decision, with the project state saying so.
- A reader finds the specification stating unattended progress, dormancy when nothing is pending, continuation through the queue, the effect of pausing, the stated reason for held work, retries on a schedule with a visible next attempt, and blocked work awaiting a decision. Judged by review.

### 3. Model communication
- The specification states how the engine talks to the model in user terms: it asks for one answer and works from that answer as text; a deployment chooses where the model is reached and with which credentials, while a local run can be served by a driver outside the engine that supplies the answer so no paid model budget is spent; an unavailable or unusable answer is asked for again before the engine gives up; giving up ends the run as an infrastructure interruption handed to the controlling agent rather than blamed on the task; the recorded state still says where the run stopped so recovery is decided from it; and what the run cost is recorded as the number of model calls and the tokens reported, including the share served from cache.
- A reader finds the specification stating the one-answer request worked from as text, the choice of where the model is reached including a local run served without paid model budget, retry before giving up, give-up as an infrastructure interruption recovered from recorded state, and the recorded cost including the share served from cache. Judged by review.

### 4. Release advance
- The specification states how a release advances: only after every task in it is accepted, its change set is audited as a whole before anything is published and a release without its audit is not published; the next version is computed by the engine from the repository's release history and the change description, with a release carrying only fixes advancing the patch position, new behaviour advancing the minor position, and a major release starting at 1.0.0 and afterwards opening a new major line; a published version never moves, so a later change is a new version; an audit finding does not stop the train, a critical or major finding sends the change set back to the owner of the affected stage, and an audit that fails without a blocking finding still publishes with its findings kept in the audit report; and the published version is the one the release report names, with neither a person nor an agent choosing it in advance.
- A reader finds the specification stating that nothing publishes without the whole change set being audited after every task is accepted, that the version is computed and published versions never move, including the patch, minor and major rules and the start at 1.0.0, and that only a critical or major finding sends the change set back while a failing audit without a blocking finding still publishes with its findings kept. Judged by review.

### 5. Traceability and form of the specification
- The specification is one document that a reader reaches from the place where the repository's documentation begins, and it names the user-observable change set of the current release that it covers, so its coverage is verifiable rather than implied.
- For each of the four covered areas the specification states the acceptance criterion by which delivery of that behaviour is judged, in terms a reader can decide by reading, and the document contains no open choice, placeholder, unanswered question or alternative left to a later decision.
- The specification describes behaviour and outcomes as a person or another program observes them, leaves out details that change with the implementation and any instruction about how the behaviour is produced, and describes the behaviour the release delivers rather than a proposal, so it contradicts neither the release's own account of that behaviour nor the recorded decisions, in particular that model access, independent QA, review and release approval stay in the engine.
- A reader starting from the place where the repository's documentation begins reaches the specification, and the specification names the release's user-observable change set that it covers. Judged by review.
- A reader finds a stated acceptance criterion for each of the four covered areas and finds no open choice, placeholder, unanswered question or deferred alternative anywhere in the document. Judged by review.
- A reader finds no instruction about how the behaviour is produced and no detail that changes with the implementation, and finds the described behaviour consistent with the release's own account of it and with the recorded decisions that model access, independent QA, review and release approval stay in the engine. Judged by review.

## Scope Boundaries

- One reviewed specification in the repository covering the four behavioural areas the audit named
- The task run lifecycle: start, interruption, resume, retry and completion
- Unattended engine behaviour: progress, dormancy, pause, held work, scheduled retry, blocked work
- Model communication: request and answer, retry and give-up, recovery from recorded state, recorded cost
- Release advance: audit before publication, version computation, immutable published versions, audit findings
- Stated acceptance for each covered area, and reachability of the specification from where the repository's documentation begins
- Changing any engine behaviour described by the specification
- Covering the milestone's installation and version-compatibility work
- Rewriting, extending or correcting the published release description beyond what consistency requires
- Adding machinery that inspects the specification instead of reading it
- Producing or replacing the release audit report
- Documenting the separate client repository or any behaviour that lives outside this repository
- Introducing a new process step, gate or approval for future releases

## Risks

- The finding is a process finding — the specification should have existed before the behaviour was delivered — so a specification written after delivery may be judged insufficient by the audit even when it is complete and consistent.
- Because the four areas are already shipped, the specification can degrade into a restatement of the published release description, adding no baseline a reviewer can hold a future change against.
- A second description of the same behaviour can drift from the published release description or the user documentation, producing two statements that contradict each other.
- Keeping the text free of implementation detail while covering model communication and version advance can over-correct into vagueness that a reader cannot judge.
- Coverage may be read as applying to the milestone's installation and version-compatibility work, which is deliberately outside this task and is specified elsewhere.
- Acceptance rests on reading alone, so an acceptor expecting other evidence may treat the work as unverified.

## Open Questions

- None.

## Assumptions

- The finding is about a missing written agreement rather than missing behaviour, so writing and reviewing the specification for the delivered behaviour closes it.
- One specification covering all four named areas is preferable to four separate documents, because the audit named them as one change set.
- The release's own account of the delivered behaviour is the authoritative record of what shipped; the specification may restate it but must not add new claims.
- Being reachable from the place where the repository's documentation begins is enough; no new documentation index or navigation structure is required.
- A criterion a reader can decide is sufficient acceptance for a piece of text; no additional machinery is placed over it.
- The milestone's installation and version-compatibility work is specified and delivered by other tasks and is deliberately outside this one.

## Related Documents

- README.md
- CHANGELOG.md
- PLAN.md

## Revision History

- v1 — initial specification for the release-audit finding covering the task run lifecycle, unattended engine behaviour, model communication and release advance.
- v2 — split the document into five cohesive work packages with integer indices and at most four acceptance criteria each, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- v3 — gave every work package an explicit title and removed the remaining references to specific repository artifacts from non-goals and risks.


## Summary

Added one reviewed specification in English, docs/engine-behaviour.md, covering the release's four user-observable behaviour changes, and linked it from README's documentation list so a reader reaches it from where the repository documentation begins.

The document:
- opens by naming the release's own change set it covers (what a task run does, unattended engine behaviour, model communication, release advance) and states explicitly that installation/version-compatibility work, the release's separate agent process-description change and out-of-repository behaviour are outside coverage;
- states that model access, the sandbox, independent QA, review and release approval stay in the engine, and that a client is a view over the engine;
- Section 1 covers how a run starts, the observable states (waiting, running, review, blocked; accepted, failed, cancelled final), that a finished or cancelled task does not hold a later task back, completion after the task's own checks, an independent review and then acceptance (automatic by default or taken by the person), the effect of interruption (stopped, out of the working list, marked cancelled at the top of its own requirements document, refused on every later work path, produced work kept and counted for the release audit) and resume/retry/restart from the requirements in any state;
- Section 2 covers unattended progress, dormancy, continuation through the queue, pausing, the stated reason/time/override of held paid work, retries with increasing waits and a visible next attempt, and blocked work awaiting a decision;
- Section 3 covers the one-answer request worked from as text, the choice of where the model is reached including a local driver with no paid model budget, retry before giving up, give-up as an infrastructure interruption handed to the controlling agent with recorded state saying where the run stopped, and the recorded cost including the cache share;
- Section 4 covers audit-before-publication, the computed version with patch/minor/major rules and the start at 1.0.0, immutable published versions, audit findings (only critical/major sends work back; a failing audit without a blocking finding publishes with findings kept) and the release report naming the published version with no advance choice by person or agent;
- closes with 'No open questions', stating that every remaining choice is decided in the text.

Each of the four areas ends with its own acceptance list that a reader can decide by reading. The text contains no implementation instruction, file path, command, provider name, environment variable, timing or runtime bound; the behaviour matches the release's own account of these changes and the recorded decisions that model access, independent QA, review and release approval stay in the engine. No engine behaviour changed and no automated check reads the document.

Tested by reading (documentation task); the repository test gate was run unchanged and passed.

## Files Changed

- `README.md`
- `docs/engine-behaviour.md`

## Commands

- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "-la", "docs"]` → exit 0
- `["sed", "-n", "1,120p", "CHANGELOG.md"]` → exit 0
- `["grep", "-n", "docs/", "README.md"]` → exit 0
- `["grep", "-rn", "D-109\\|D-106\\|D-104\\|D-110", "PLAN.md"]` → exit 0
- `["sed", "-n", "160,280p", "README.md"]` → exit 0
- `["grep", "-n", "^#", "README.md"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "docs/\\|\\.py\\|backoff\\|seconds\\|interval\\|tiktoken\\|deepseek\\|FORGEL_", "docs/engine-behaviour.md"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
[agent] 20261129050613_inspect-and-finish: context handoff to session 2 (~8234/3072 tokens)
[agent] 20261129050621_record-the-handoff: context handoff to session 2 (~4484/3072 tokens)
[agent] 20261129050621_record-the-handoff: context handoff to session 3 (~8759/3072 tokens)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-c6a5c129: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request
...........................................................................error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpw3ivz3vn/model-script.json does not exist
.....error: say needs text: --text "..." or a trailing argument
..................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 871 tests in 228.886s

OK

```

## Actions

- read_file: README.md
- list_files
- list_files
- run: ['ls', 'docs/program/specs'] — list the specs directory
- run: ['ls', '-la', 'docs'] — list docs root entries
- run: ['sed', '-n', '1,120p', 'CHANGELOG.md'] — read the current release change description
- run: ['grep', '-n', 'docs/', 'README.md'] — find documentation links in README
- run: ['grep', '-rn', 'D-109\\|D-106\\|D-104\\|D-110', 'PLAN.md'] — find recorded decisions
- read_file: README.md
- run: ['sed', '-n', '160,280p', 'README.md'] — read README middle section to find documentation entry point
- read_file: CHANGELOG.md
- run: ['grep', '-n', '^#', 'README.md'] — list README headings to choose where the specification link belongs
- read_file: README.md — read Releases and Coding Agent sections for consistency with the specification
- write_file: docs/engine-behaviour.md
- edit_file: README.md — make the specification reachable from the documentation entry point
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — verify the repository test gate still passes
- edit_file: docs/engine-behaviour.md — tie the declared coverage to the release's own change titles
- edit_file: docs/engine-behaviour.md — state coverage precisely without claiming to cover the release's process-description change
- read_file: docs/engine-behaviour.md — review the document end to end
- read_file: docs/engine-behaviour.md — review the release section and closing
- edit_file: docs/engine-behaviour.md — state the document's status without claiming a review that has not happened yet
- edit_file: docs/engine-behaviour.md — state the effect of pausing plainly
- run: ['grep', '-n', 'docs/\\|\\.py\\|backoff\\|seconds\\|interval\\|tiktoken\\|deepseek\\|FORGEL_', 'docs/engine-behaviour.md'] — check the document carries no volatile implementation detail
