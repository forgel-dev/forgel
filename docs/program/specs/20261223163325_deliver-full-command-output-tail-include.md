# Task Spec: Deliver full command output, tail included, to every role that reads it

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver full command output, tail included, to every role that reads it |
| Project | — |
| Task | `20261223163325_deliver-full-command-output-tail-include` |
| Plan | `20261223162001_user-messages-handled-inside-the-daemon-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T16:33:25+00:00 |
| Source | Plan `20261223162001_user-messages-handled-inside-the-daemon-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Long command output is cut at a fixed character limit. For example, a full unit-test run keeps only its leading characters, the tail holding the failure summary is lost, and the complete log is discarded. Independent QA and the release auditor therefore cannot see why a command failed, the coding agent is handed an incomplete failure context, and the reviewer judges on incomplete evidence. The same kind of fixed character cut exists in several other places where command output or an observation reaches a role, so the discarded part is unreachable even page by page.

**Outcome:** Every role that reads command output — independent QA, the release auditor, the reviewer, the coding agent and the builders of failure context — receives that output in full or as pages through which any part, including the tail with the failure summary, can be reached. The complete output of a failed command is preserved and stays readable by those roles, and its closing failure summary reaches the failure context built for the coding agent. No fixed character limit removes any part of command output or of the observations a role receives. Tests demonstrate that the tail of a long command output reaches independent QA, the release audit evidence and the failure context, and no test asserts truncation as expected behaviour.

## Product Intent

Forgel must never hide from its own quality, audit and development roles why a command failed. The release keeps its whole existing scope and adds one owner requirement: command output is delivered completely, or paginated with every part reachable including the tail, and a failed command's full output is preserved.

## User Experience

When a long test run fails inside a task, in independent QA or in the release audit, the owner and the engine's roles see the end of the output — the failure summary — rather than only its opening lines. Nothing has to be re-run to find out why a check failed: the complete output of the failed command is kept and can be read from start to end through pages, and the reader always knows how much more output exists.

## Roadmap

—

## Goals

- No fixed character-based truncation remains in command output or in observations delivered to any role.
- The complete output of every command is reachable in full or by pages, including its tail, by independent QA, the release auditor, the reviewer, the coding agent and the failure-context builders.
- The complete output of a failed command is preserved and stays readable by those roles.
- The failure context built for the coding agent carries the closing failure summary of a failed command.
- Tests prove the tail reaches independent QA, the release audit evidence and the failure context, and no test locks in truncation.

## Non-Goals

- Rewriting the daemon API, the client or any client surface: this task changes how command output is delivered inside the engine.
- Changing release, planning, review or audit process rules beyond removing the hard cuts in command output and observations.
- Correcting project documentation that describes character truncation of command output as normal behaviour: that correction is owned by a separate task of this release and is not part of this task's scope, requirements, acceptance or goals.
- Carrying the declared real-run proof that the tail of a long command output reaches the QA report and the release audit evidence: that proof is owned by a separate task of this release.
- Declaring any end-to-end command or scenario as this task's verification: this task is proven by the repository unit tests that cover its own change.
- Replacing the removed cut by another, smaller hidden cut, a summarisation or a model-based budget.
- Changing test-progress reporting, liveness supervision logic or other engine work belonging to other tasks of this release.
- Adding new external services, storage back-ends or third-party runtime libraries for delivering, paging or preserving command output.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current release is replanned in place keeping every existing requirement and task unchanged; exactly one new requirement is added — remove hard character-based truncation of command output. | D-154 in the user decision log; owner message «Перепланируй текущий релиз. Все существующие требования и задачи релиза оставь без изменений — только добавь новое требование…» |
| — | Hard character-based cuts of command output are removed: the complete output reaches every reading role in full or paginated with the tail reachable, the full output of a failed command is preserved as an artifact, tests prove the tail reaches audit, QA and failure context while never locking in truncation, documentation does not describe truncation as normal behaviour, and every other place where command output or observations are cut so the tail is unreachable even page by page is inspected and fixed. | D-155 in the user decision log; owner message adding the requirement to the replanned release |
| — | Tail truncation of failure contexts must be removed so full text reaches prompts, and long-context tests must verify the tail reaches the prompt. | D-080 in the user decision log |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-143 in the user decision log |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | D-142 in the user decision log |
| — | Replanning an existing release is confined to that release: no sizing, and no change to the roadmap, the product description or other releases. | D-153 in the user decision log |

## Functional Requirements

- **FR-1**: Command output produced by a role's own command, by independent QA, by the release audit or by an end-to-end run is delivered to the role that reads it in full; no fixed character limit removes any part of it.
- **FR-2**: When output is too large to be placed in one prompt or report, it is delivered as pages, and any part of it, including its final characters, is reachable by reading those pages.
- **FR-3**: Observations a role receives from its own actions are never cut by a fixed character limit; a long observation is delivered in full or as reachable pages.
- **FR-4**: A reader that receives one page of a longer text is told that more exists and how much exists, so it always knows the complete text is reachable.
- **FR-5**: Output of a command that succeeded is equally reachable in full or by pages for the roles that read it, not only the output of a failed command.
- **FR-6**: When a command finishes with a non-zero exit code, its complete output is preserved after the run as a record independent of any prompt, report or display limit.
- **FR-7**: The preserved output of a failed command stays readable by the roles that read that command's result — independent QA, the release auditor, the reviewer, the coding agent and the builders of failure context — in full or as pages through which any part, including the tail, is reachable.
- **FR-8**: The preserved output is reachable page by page for the whole time a task or a release audit that produced it still reads that evidence; it is not discarded once the command's immediate result has been consumed.
- **FR-9**: The failure context built for the coding agent after a failed check contains the tail of the failed command's output, including the closing failure summary, and not only its opening characters.
- **FR-10**: The release auditor's evidence for a failed recorded check contains that check's output including its tail, and the auditor can reach any other part of it.
- **FR-11**: The reviewer's materials contain the command outputs and QA results it judges, including the tail of any failed command, in full or through pages.
- **FR-12**: Every place where command output or an observation reaches a role is inspected; any limit that removes part of the text so that the removed part is unreachable even page by page is removed, and the text becomes fully deliverable or paged.
- **FR-13**: A limit may remain only as a paging boundary that keeps every character reachable; no place removes characters from command output or observations.
- **FR-14**: Tests demonstrate that the tail of a long command output reaches independent QA, the release audit evidence and the failure context built for the coding agent.
- **FR-15**: No test asserts a truncated command output or observation as the expected result; tests that encoded a character cut as expected behaviour are updated to the new behaviour instead of being weakened or deleted.
- **FR-16**: Tests demonstrate that the complete output of a failed command is preserved and that its tail stays reachable afterwards.

## User Stories

- As the owner, I want the release audit and independent QA to see the closing failure summary of a long test run, so that the reason a check failed is visible instead of guessed from the opening lines.
- As the coding agent, I want the failure context of a failed check to contain the tail of its output, so that I fix the real failure rather than the first error in the log.
- As the reviewer, I want the command outputs behind a task to be complete or reachable by pages, so that my verdict rests on the whole evidence.
- As the owner, I want the complete output of a failed command to be kept, so that nothing has to be re-run to find out why it failed.

## Acceptance Criteria

- **AC-1**: Output longer than each removed limit is delivered through the paths that feed independent QA, the release auditor, the reviewer, the coding agent and the failure-context builders, and the final characters are present in what the role receives.
- **AC-2**: Every page of a paged output, including the last page, is readable, the tail characters appear in the last page, and the reader is told how much more exists.
- **AC-3**: An observation longer than the former limits reaches the role with its closing characters intact.
- **AC-4**: The output of a successful long-running command is equally reachable in full or by pages.
- **AC-5**: A command whose output exceeds every removed limit and that finishes with a non-zero exit code has its complete output retrievable afterwards, including its final characters.
- **AC-6**: The preserved output of a failed command can be read by independent QA, the release auditor, the reviewer and the coding agent, with the tail reachable through pages.
- **AC-7**: The preserved output is still readable after the command's immediate result has been consumed.
- **AC-8**: The failure context built from a failed command with a long output whose closing lines carry a distinct failure summary contains that closing summary.
- **AC-9**: The release audit's evidence for a failed recorded check contains the failed command's tail, and other parts of that output are reachable.
- **AC-10**: The reviewer's materials for a task with a long failed command output contain or give access to the tail through pages.
- **AC-11**: Each formerly limited place keeps the text it previously discarded reachable to the role that reads it.
- **AC-12**: No remaining place discards characters from command output or observations so that the discarded part cannot be reached page by page.
- **AC-13**: No test asserts a truncated command output or observation as the expected result, and no existing test was deleted or weakened to obtain that.
- **AC-14**: The repository unit test suite passes, including the new tests that show the tail of a long command output reaching independent QA, the release audit evidence and the failure context.

## Work Packages

### 1. Command output delivered in full or by reachable pages
- Command output produced by a role's own command, by independent QA, by the release audit or by an end-to-end run is delivered to the role that reads it in full; no fixed character limit removes any part of it.
- When output is too large to be placed in one prompt or report, it is delivered as pages, and any part of it, including its final characters, is reachable by reading those pages.
- Observations a role receives from its own actions are never cut by a fixed character limit; a long observation is delivered in full or as reachable pages.
- A reader that receives one page of a longer text is told that more exists and how much exists, so it always knows the complete text is reachable.
- Output of a command that succeeded is equally reachable in full or by pages for the roles that read it, not only the output of a failed command.
- Output longer than each removed limit is delivered through the paths that feed independent QA, the release auditor, the reviewer, the coding agent and the failure-context builders, and the final characters are present in what the role receives.
- Every page of a paged output, including the last page, is readable, the tail characters appear in the last page, and the reader is told how much more exists.
- An observation longer than the former limits reaches the role with its closing characters intact.
- The output of a successful long-running command is equally reachable in full or by pages.

### 2. Complete output of a failed command preserved and readable
- When a command finishes with a non-zero exit code, its complete output is preserved after the run as a record independent of any prompt, report or display limit.
- The preserved output of a failed command stays readable by the roles that read that command's result — independent QA, the release auditor, the reviewer, the coding agent and the builders of failure context — in full or as pages through which any part, including the tail, is reachable.
- The preserved output is reachable page by page for the whole time a task or a release audit that produced it still reads that evidence; it is not discarded once the command's immediate result has been consumed.
- A command whose output exceeds every removed limit and that finishes with a non-zero exit code has its complete output retrievable afterwards, including its final characters.
- The preserved output of a failed command can be read by independent QA, the release auditor, the reviewer and the coding agent, with the tail reachable through pages.
- The preserved output is still readable after the command's immediate result has been consumed.

### 3. Failure context and role materials carry the tail
- The failure context built for the coding agent after a failed check contains the tail of the failed command's output, including the closing failure summary, and not only its opening characters.
- The release auditor's evidence for a failed recorded check contains that check's output including its tail, and the auditor can reach any other part of it.
- The reviewer's materials contain the command outputs and QA results it judges, including the tail of any failed command, in full or through pages.
- The failure context built from a failed command with a long output whose closing lines carry a distinct failure summary contains that closing summary.
- The release audit's evidence for a failed recorded check contains the failed command's tail, and other parts of that output are reachable.
- The reviewer's materials for a task with a long failed command output contain or give access to the tail through pages.

### 4. Sweep of remaining limits and tests that must not lock in truncation
- Every place where command output or an observation reaches a role is inspected; any limit that removes part of the text so that the removed part is unreachable even page by page is removed, and the text becomes fully deliverable or paged.
- A limit may remain only as a paging boundary that keeps every character reachable; no place removes characters from command output or observations.
- Tests demonstrate that the tail of a long command output reaches independent QA, the release audit evidence and the failure context built for the coding agent.
- No test asserts a truncated command output or observation as the expected result; tests that encoded a character cut as expected behaviour are updated to the new behaviour instead of being weakened or deleted.
- Tests demonstrate that the complete output of a failed command is preserved and that its tail stays reachable afterwards.
- Each formerly limited place keeps the text it previously discarded reachable to the role that reads it.
- No remaining place discards characters from command output or observations so that the discarded part cannot be reached page by page.
- No test asserts a truncated command output or observation as the expected result, and no existing test was deleted or weakened to obtain that.
- The repository unit test suite passes, including the new tests that show the tail of a long command output reaching independent QA, the release audit evidence and the failure context.

## End-to-end Scope

—

## Scope Boundaries

- Removal of every fixed character-based cut of command output between the moment a command runs and the roles that read its output.
- Delivery of command output in full, or as pages through which any part including the tail is reachable, to independent QA, the release auditor, the reviewer, the coding agent and the failure-context builders.
- Preservation of the complete output of a failed command so it remains readable by the reading roles.
- Sweep and repair of every other place where command output or an observation is cut by a limit so that the discarded part is unreachable even page by page.
- Tests proving the tail reaches independent QA, the release audit evidence and the failure context, and proving no test locks in truncation.
- Rewriting the daemon API, the client or any client surface: this task changes how command output is delivered inside the engine.
- Changing release, planning, review or audit process rules beyond removing the hard cuts in command output and observations.
- Correcting project documentation that describes character truncation of command output as normal behaviour: that correction is owned by a separate task of this release and is not part of this task's scope, requirements, acceptance or goals.
- Carrying the declared real-run proof that the tail of a long command output reaches the QA report and the release audit evidence: that proof is owned by a separate task of this release.
- Declaring any end-to-end command or scenario as this task's verification: this task is proven by the repository unit tests that cover its own change.
- Replacing the removed cut by another, smaller hidden cut, a summarisation or a model-based budget.
- Changing test-progress reporting, liveness supervision logic or other engine work belonging to other tasks of this release.
- Adding new external services, storage back-ends or third-party runtime libraries for delivering, paging or preserving command output.

## Risks

- Removing the cut can overflow a model's context; the mitigation is paging plus a preserved record of the complete output, and returning to a hidden character cut would contradict the owner's requirement.
- A role that reads output may have no way to request a further page; such a role must receive the output in full or gain access to the preserved record, otherwise its view still loses the tail.
- Output is cut in several distinct layers — where a command is run, where its output is carried into observations, where role materials are assembled and where reports summarise it; fixing only one leaves the tail unreachable on another path.
- Existing tests may encode the current cut as expected behaviour and will fail until updated, and updating them must not weaken coverage.
- Preserved output of failed commands accumulates; without a bounded lifetime and clear ownership the project's artifact set grows without limit.
- The release audit's recorded evidence grows with the full output; the paged audit view must keep the tail reachable without making the audit context unmanageable.
- Because this task declares no end-to-end entry, a regression in the real pipeline's output delivery would only be caught by the unit tests this task adds and by the separate task that carries the declared real-run proof.

## Open Questions

- None.

## Assumptions

- Command output means the standard output and standard error produced by tests and commands run for a task, in independent QA, in the release audit, in the end-to-end runs and by the coding agent's own actions.
- The tail means the closing lines of the output, where a failure summary normally appears.
- Paging is the accepted way to keep a prompt or report bounded: the removed character cut is replaced by page boundaries plus a preserved record holding the complete text, never by a smaller cut.
- The preserved complete output lives in the project's own artifact storage, which is the state of record for the project.
- The reading roles named by the owner are independent QA, the release auditor, the reviewer, the coding agent and the builders of failure context; other roles that read command output are covered by the sweep.
- The documentation correction and the declared real-run proof of the tail reaching QA and the release audit evidence are delivered by other tasks of this release, so nothing about them is claimed as this task's own outcome.

## Related Documents

- docs/agent-context.md
- docs/daemon-api.md
- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification of the added requirement to remove hard character-based truncation of command output and deliver the complete output, including the tail, to every reading role.
- 1.1.0 — requirements and acceptance regrouped into cohesive work packages, and implementation detail removed from the specification fields.
- 1.2.0 — each work package given an explicit title.
- 1.3.0 — the declared real-run proof removed from this task's scope, requirements, acceptance, goals and assumptions, and the end-to-end list left empty so the task is proven by its repository unit tests only.
- 1.4.0 — the documentation correction is confirmed to be owned by the later documentation task alone: it appears in this task only as an explicit non-goal and as the standing rule that documentation is judged by review, and no scope item, requirement, acceptance criterion or goal of this task asks for documentation wording to change. Scope, requirements and acceptance otherwise unchanged.
