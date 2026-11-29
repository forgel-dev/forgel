# Agent Run: Release audit: The release ships unreviewed changes to the engine's daemon, coding-agent, contr

- Task: `20261128234052_release-audit-the-release-ships-unreview`
- Status: `done`
- Repository: `main`
- Steps: 65
- Finished: 2026-11-29T03:20:11+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The release's change description is the project's existing change description file (CHANGELOG.md), following the Keep a Changelog convention already used there.
- The declared scope stays the installation and version-compatibility work; all other shipped behaviour is listed under separate explicitly admitted additional changes rather than widening the declared scope.
- Every additional change is described as behaviour a user observes by using the engine, without files, identifiers, timings or internal structure, per D-109.
- The process description presented to agents is the code-owned runtime process model delivered with every prompt; its stages, owners, gates, control points and release policy are described as they stand after this release.
- A behaviour the code does not perform was left out of the release description instead of changing behaviour, which the task's non-goals forbid.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 65
- Estimated input tokens (all calls): 19257208
- Provider input/output tokens: 17210789 / 575902
- Provider cache hit/miss tokens: 16760704 / 450085
- Estimated prompt at the end: 499093 tokens
- State: not needed

## Specification (`docs/program/specs/20261128234052_release-audit-the-release-ships-unreview.md`)

# Task Spec: Release audit: The release ships unreviewed changes to the engine's daemon, coding-agent, contr

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The release ships unreviewed changes to the engine's daemon, coding-agent, contr |
| Project | — |
| Task | `20261128234052_release-audit-the-release-ships-unreview` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-29T02:48:23+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Overview

The running release declares an install-and-version scope, but it also changes how tasks are run, how the engine behaves while running unattended, how it talks to the model, how a release advances, and what process description its agents receive. None of that behaviour is stated anywhere a user or an auditor can review it, and the release description still reads as if only installation and version compatibility changed. So behaviour a user depends on can change between releases without anyone stating it, reviewing it or agreeing to it.

**Outcome:** The release's change description lists every user-observable behaviour change it ships, each additional change admitted explicitly and stated in terms a user can verify by using the engine. The process description the engine presents to its agents matches the process the release actually performs. A reviewer can judge the whole release from its written description alone, and no shipped change remains hidden behind a narrower declared scope.

## Product Intent

A release must be reviewable as a whole: a user deciding whether to upgrade and an auditor judging the release must both be able to see every behaviour change it ships, and no behaviour may change between releases without a stated and reviewed expectation.

## User Experience

A user reading the release learns what changed for task runs, for the engine while it runs unattended, for model interaction and for release publication as well as for installation and version compatibility, in terms they can verify by using the engine. An agent working inside the engine receives a process description that matches how work actually advances, so it does not invent a process. A reviewer sees the whole release in one place instead of discovering extra changes afterwards.

## Roadmap

—

## Goals

- Every user-observable behaviour change the release ships is stated, reviewable and admitted into the release.
- The installation and version-compatibility scope stays the declared scope, with any additional shipped change visible instead of hidden.
- The process description agents receive matches the process the release performs, with no replaced stage, owner, gate or policy still presented.
- A reviewer can judge the whole release from its written description alone.

## Non-Goals

- Redesigning, improving or retuning task-run, unattended-run, model-interaction or release-advancement behaviour.
- Reverting the shipped changes outside the declared scope; this task brings them under review instead of removing them.
- Changing any behaviour of the installation and version-compatibility work the release already describes.
- Changing recorded product decisions about the engine, the client or the split between them.
- Choosing, promising or announcing a release version, tag or publication outcome.
- Reviewing or changing the separate client project.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Written statements describe behaviour and contracts and never volatile implementation detail — internal structure, timings, runtime bounds, durations, local environment; a divergence is fixed by removing the detail, not by changing behaviour or tuning a limit. | D-109, project decision log |
| — | Documentation is text and is verified by review; no test, guard, assertion or automated check may read a documentation file. | D-106, project decision log |
| — | A published tag is immutable; the release process computes the next version from the project's tags and change description and publishes it; agents do not assign, promise or rewrite versions or tags. | FORGEL.md, Releases |

## Functional Requirements

- **FR-1**: The release's change description lists every user-observable behaviour change the release ships, each item placed either inside the installation and version-compatibility scope or under an explicitly admitted additional change.
- **FR-2**: The release description contains no item describing behaviour the release does not ship, and nothing the release ships is missing from it.
- **FR-3**: Every admitted additional change states what a user of the engine observes differently after the release, in terms the user can verify by using the engine without reading the implementation.
- **FR-4**: The release description no longer presents installation and version compatibility as the whole scope of the release; the additional shipped changes are visible as part of the release rather than omitted.
- **FR-5**: The process description the engine presents to its agents describes the process the release actually performs for its stages, the owner of each stage, the human gates and the release policy.
- **FR-6**: Where the release changes a stage, an owner, a gate or the release policy, the presented process description states the new arrangement and no longer presents the replaced one.
- **FR-7**: The release description states, in user-observable terms, how a task run is started, interrupted, resumed, retried and completed, what the engine does while running unattended with queued work and with work that fails, and what is recorded about a run.
- **FR-8**: The release description states, in user-observable terms, how the engine interacts with the model — what it requests, what it accepts, and what it does when the model is unavailable or answers unusably — and how a release advances to a published version, including the compatibility size of the change it carries.
- **FR-9**: The statements about task runs, unattended runs, model interaction, release advancement and the presented process description agree with each other and contradict no recorded product decision.

## User Stories

- As a release auditor I want every user-observable behaviour change the release ships to be listed, so that I can judge the release as a whole instead of only its declared scope.
- As a user of the engine I want to read what changed for task runs, unattended runs, model interaction and release publication, so that I can decide whether to upgrade.
- As an agent working inside the engine I want the process description I receive to match how work actually advances, so that I do not invent a process.
- As a reviewer I want the statements to agree with each other and with recorded decisions, so that I do not have to discover contradictions later.

## Acceptance Criteria

- **AC-1**: Review: the change description lists every user-observable behaviour change the release ships, and the reviewer confirms each listed item is behaviour the release actually performs.
- **AC-2**: Review: nothing the release ships is missing from the change description, and no listed item describes behaviour the release does not ship.
- **AC-3**: Review: every listed change outside the installation and version-compatibility scope is admitted explicitly and says what a user observes differently, verifiable by using the engine without inspecting the implementation.
- **AC-4**: Review: the release description no longer presents the narrower scope as the whole scope, and the additional shipped changes appear as part of the release.
- **AC-5**: Review: the process description presented to agents agrees with the process the release performs; every stage, owner, gate and the release policy appears once and none of them is obsolete or replaced.
- **AC-6**: Review: the stated task-run and unattended-run behaviour matches what the release does when work is queued, started, interrupted, resumed, retried, completed or fails, and what the record of a run contains.
- **AC-7**: Review: the stated model-interaction behaviour matches what the release does when it requests from the model, accepts an answer, and receives no answer or an unusable one.
- **AC-8**: Review: the stated release-advancement behaviour matches how the release chooses the compatibility size of its change and when publication happens.
- **AC-9**: Review: the statements agree with each other and with the recorded product decisions, with no contradicting pair left in the release description or the presented process description.

## Work Packages

### 1. Release scope and admitted changes
- The release's change description lists every user-observable behaviour change the release ships, each item placed either inside the installation and version-compatibility scope or under an explicitly admitted additional change.
- The release description contains no item describing behaviour the release does not ship, and nothing the release ships is missing from it.
- Every admitted additional change states what a user of the engine observes differently after the release, in terms the user can verify by using the engine without reading the implementation.
- The release description no longer presents installation and version compatibility as the whole scope of the release; the additional shipped changes are visible as part of the release rather than omitted.
- Review: the change description lists every user-observable behaviour change the release ships, and the reviewer confirms each listed item is behaviour the release actually performs.
- Review: nothing the release ships is missing from the change description, and no listed item describes behaviour the release does not ship.
- Review: every listed change outside the installation and version-compatibility scope is admitted explicitly and says what a user observes differently, verifiable by using the engine without inspecting the implementation.
- Review: the release description no longer presents the narrower scope as the whole scope, and the additional shipped changes appear as part of the release.

### 2. Process description presented to agents
- The process description the engine presents to its agents describes the process the release actually performs for its stages, the owner of each stage, the human gates and the release policy.
- Where the release changes a stage, an owner, a gate or the release policy, the presented process description states the new arrangement and no longer presents the replaced one.
- Review: the process description presented to agents agrees with the process the release performs; every stage, owner, gate and the release policy appears once and none of them is obsolete or replaced.

### 3. Task-run and unattended-run behaviour stated
- The release description states, in user-observable terms, how a task run is started, interrupted, resumed, retried and completed, what the engine does while running unattended with queued work and with work that fails, and what is recorded about a run.
- Review: the stated task-run and unattended-run behaviour matches what the release does when work is queued, started, interrupted, resumed, retried, completed or fails, and what the record of a run contains.

### 4. Model interaction and release advancement stated
- The release description states, in user-observable terms, how the engine interacts with the model — what it requests, what it accepts, and what it does when the model is unavailable or answers unusably — and how a release advances to a published version, including the compatibility size of the change it carries.
- Review: the stated model-interaction behaviour matches what the release does when it requests from the model, accepts an answer, and receives no answer or an unusable one.
- Review: the stated release-advancement behaviour matches how the release chooses the compatibility size of its change and when publication happens.

### 5. Consistency of the written statements
- The statements about task runs, unattended runs, model interaction, release advancement and the presented process description agree with each other and contradict no recorded product decision.
- Review: the statements agree with each other and with the recorded product decisions, with no contradicting pair left in the release description or the presented process description.

## Scope Boundaries

- Stating in the release's change description every user-observable behaviour change the release ships, the install-and-version items included.
- Admitting each shipped change outside the declared install-and-version scope explicitly, with what a user observes differently.
- Removing from the release description the claim that the declared scope is the whole scope.
- Stating the shipped task-run and unattended-run behaviour in user-observable terms.
- Stating the shipped model-interaction and release-advancement behaviour in user-observable terms.
- Aligning the process description the engine presents to its agents with the process the release performs.
- Redesigning, improving or retuning task-run, unattended-run, model-interaction or release-advancement behaviour.
- Reverting the shipped changes outside the declared scope; this task brings them under review instead of removing them.
- Changing any behaviour of the installation and version-compatibility work the release already describes.
- Changing recorded product decisions about the engine, the client or the split between them.
- Choosing, promising or announcing a release version, tag or publication outcome.
- Reviewing or changing the separate client project.

## Risks

- A stated behaviour may turn out to be an unintended regression; stating it does not make it acceptable, so the reviewer may reject the statement and send the work back.
- The task can grow without bound if the changed areas are read as every internal path; the scope is only what a user or an agent working inside the engine observes.
- A statement that repeats code-level description instead of user-observable behaviour would satisfy the letter of the work and miss its purpose.
- If a shipped area turns out to be genuinely unusable as it stands, this textual task cannot make it acceptable, the finding stays open, and the audit will report it again.
- Review-only judgement is weaker than a mechanical check, so a later change can diverge from a stated behaviour without anything failing; the divergence surfaces at the next review.
- Admitting extra changes into a release described as an installation and version release may still read to a user as an unexpectedly large upgrade.

## Open Questions

- None.

## Assumptions

- The shipped changes outside the declared scope are kept and brought under review rather than reverted: reverting already integrated work would risk the installation and version work the release exists for, and the release audit returns the change set to work rather than discarding it.
- The intended behaviour of each changed area is read from what the release actually does and from the project's own planning material, because no earlier statement of that behaviour exists for this release.
- The behaviour that must be stated is bounded to what a user of the engine or an agent working inside it observes; internal reorganisation with no observable effect needs no statement.
- Where an area already behaves as a reviewer would expect, the statement records that behaviour instead of proposing new behaviour to make the statement easier.
- The release's change description is the description already kept with the project and follows the convention the project already uses for it.

## Related Documents

- CHANGELOG.md
- FORGEL.md
- AGENTS.md
- PLAN.md
- program.yaml

## Revision History

- 1.0 — initial specification written from the release audit finding that the release ships unreviewed changes to task-run, unattended-run, model-interaction, release-advancement and agent-facing process behaviour.
- 2.0 — respec: removed every requirement for automated coverage of written statements and every acceptance depending on the test suite, so the work is judged by review alone; split the single work package into cohesive packages of at most four acceptance criteria with integer indices; removed remaining implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 3.0 — respec: gave every work package an explicit title so each package is identified and addressable.


## Summary

Rewrote the project change description (CHANGELOG.md Unreleased) so the release is reviewable as a whole. The existing install-and-version items are now explicitly grouped as the release's declared scope, and the entry states that this declared scope is not the whole release. Five admitted additional changes were added, each stated as what a user of the engine observes and can verify by using it: (1) task runs — queued one at a time, the observable states, interrupt/cancel semantics with the cancelled requirements document refused and cancelled commits kept, resume/retry/restart in any state, recovery by the controlling agent from recorded evidence, completion through checks, review and acceptance, and what the run record, the durable ledger and the run transcript contain; (2) unattended runs — advancing one project at a time with idle-wait, consuming the queue while away, pause/resume, the peak-hour hold with its stated reason and override, scheduled retries with increasing waits, and a held task being blocked rather than dropped; (3) model interaction — the completion request and the text answer accepted, configurable compatible endpoint or a file bridge, retry on unavailable/unusable answers and the model failure handed to the controlling agent as an infrastructure interruption, state preserved across model failures and provider limits, and recorded call and token cost including cache share; (4) release advancement — acceptance of every task first, the audit gate, version computation from tags and change description with patch/minor/major semantics including 1.0.0, immutable published tags, non-blocking audit findings, and the release report naming the version; (5) the process description agents receive — the stages with their single owners, the human gates, the release policy, the role boundary and handoffs, and that replaced arrangements are no longer presented. The statements were checked against the current implementation (runtime process model, daemon, model client, release train, task records) and against the recorded decisions in FORGEL.md/AGENTS.md; one initially drafted statement about dependency waiting was removed because the code did not perform it. The repository test gate passed (871 tests). Foundational engine sources (release_train.py, runtime_model.py, daemon.py, model.py, tasks.py, state.py) and the release record were read only, not modified.

## Files Changed

- `CHANGELOG.md`

## Commands

- `["find", "src", "-maxdepth", "3", "-type", "d"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["grep", "-n", "def ", "src/forgel/release_train.py"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["ls", "-R", "docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o"]` → exit 0
- `["grep", "-n", "CHANGELOG_SECTION", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-n", "peak\\|pause\\|retry_moment\\|next_pending_task\\|awaiting\\|spawn\\|sandbox", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-n", "def retry_moment", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-n", "-A", "20", "def blocked_pending", "src/forgel/tasks.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
[agent] 20261129031658_inspect-and-finish: context handoff to session 2 (~8231/3072 tokens)
[agent] 20261129031705_record-the-handoff: context handoff to session 2 (~4475/3072 tokens)
[agent] 20261129031705_record-the-handoff: context handoff to session 3 (~8750/3072 tokens)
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
[github] demo-c101e696: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request
...........................................................................error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp25uu30hy/model-script.json does not exist
.....error: say needs text: --text "..." or a trailing argument
..................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 871 tests in 207.560s

OK

```

## Actions

- read_file: CHANGELOG.md
- list_files
- list_files
- search_files: Process model @ .
- list_files
- run: ['find', 'src', '-maxdepth', '3', '-type', 'd'] — list the source tree because list_files returns the repository root
- run: ['ls', 'src/forgel'] — enumerate engine modules
- read_file: src/forgel/runtime_model.py
- read_file: ...
- read_file: src/forgel/runtime_model.py — read the rest of the process model
- read_files: 2 file(s)
- run: ['grep', '-n', 'def ', 'src/forgel/release_train.py'] — outline the release train functions
- read_file: src/forgel/release_train.py — read how the changelog is rendered from task records
- read_file: src/forgel/model.py — learn the model interaction contract
- read_file: src/forgel/model.py — see retry and invalid-answer handling
- read_files: 2 file(s) — understand unattended scheduling and task record
- run: ['ls', 'docs/program'] — list program artifacts to locate the release records
- run: ['ls', 'docs/program/releases'] — list release records
- run: ['ls', '-R', 'docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o'] — inspect the running release record
- read_file: docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o/release.json — read the running release record
- read_files: 3 file(s) — read changelog section regex, version selection and runtime-model tests
- read_file: src/forgel/state.py — read stage names
- run: ['grep', '-n', 'CHANGELOG_SECTION', 'src/forgel/release_train.py'] — check the changelog section regex
- run: ['grep', '-n', 'peak\\|pause\\|retry_moment\\|next_pending_task\\|awaiting\\|spawn\\|sandbox', 'src/forgel/daemon.py'] — confirm unattended-run behaviour: queued work, peak hold, retry
- edit_file: CHANGELOG.md — scope the existing items explicitly
- read_file: CHANGELOG.md — see the current changelog state before writing the release description
- write_file: CHANGELOG.md — write the release description
- read_file: src/forgel/dependencies.py — verify that unfinished dependencies hold a task instead of failing it
- run: ['grep', '-n', 'def retry_moment', 'src/forgel/tasks.py'] — check retry scheduling helper
- read_file: src/forgel/tasks.py — read retry scheduling logic
- run: ['grep', '-n', '-A', '20', 'def blocked_pending', 'src/forgel/tasks.py'] — verify the dependency-blocked claim
- edit_file: CHANGELOG.md — replace an unsupported dependency claim with the actual held-task behaviour
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — run the repository test gate
- read_file: CHANGELOG.md — verify the edited task-run and unattended-run section
- read_file: CHANGELOG.md — check the unattended section after the edit
