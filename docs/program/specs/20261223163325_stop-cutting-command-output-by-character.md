# Task Spec: Stop cutting command output by character limit and keep full output of a failed command

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stop cutting command output by character limit and keep full output of a failed command |
| Project | — |
| Task | `20261223163325_stop-cutting-command-output-by-character` |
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

The engine runs commands for every role and returns only the leading characters of their output: runs made locally, inside the project's sandbox and through the project's test-running path each cut the output at a fixed character budget, and the captured text beyond that budget is discarded when the run ends. A long run such as a full unit-test suite therefore loses its tail — the part holding the failure summary — so the roles that read the output (independent quality check, the coding agent, the failure-context builders, the task reviewer and the release auditor) cannot see why the command failed, and the complete log no longer exists anywhere.

**Outcome:** Every command the engine runs returns its complete output; no execution path cuts captured characters down to a leading part or a trailing part. A caller receiving very long output can obtain the whole text directly or page by page, reaching any part of it including the tail, without running the command again. When a command fails — non-zero exit, stopped because it was judged hung, or refused by the sandbox — its complete output is preserved as a durable artifact that any role reading command output can open and page through. The repository test gate proves the tail is reachable on every execution path and fails if it is dropped, and no test asserts a cut output as expected behaviour.

## Product Intent

The owner's added requirement for this release: long command output must reach every role that reads it in full or paginated with access to any part of it, including the tail; the full output of a failed command is preserved as an accessible artifact; no hard character truncation exists in command output or observations; documentation must not describe truncation as normal behaviour; every other place where command output or observations are cut so the tail is unreachable even page by page must be inspected and fixed. This task delivers the execution layer that every role reads from, so no downstream role can lose the tail at the source.

## User Experience

When a long run fails, the end of its output — the summary that names the failure — is still there. The owner and every role that asks for the output can read the beginning, the middle and the end, directly or by paging through it, and the complete log of a failed command can be opened later as a preserved record instead of having been discarded when the run ended.

## Roadmap

—

## Goals

- Make every command execution path return the complete output of the command, with no leading-only or trailing-only character cut.
- Make very long output obtainable in full or page by page, including the tail, without running the command again.
- Preserve the complete output of every failed command as a durable artifact readable through the engine by the roles that read command output.
- Let the repository test gate prove the tail is reachable on every execution path, and let nothing in the suite lock in a cut.

## Non-Goals

- Rewiring how individual roles (independent quality check, coding agent, task reviewer, release auditor, failure-context builders) assemble their prompts and reports from command output — that is the consumer-facing work in the other tasks of this release.
- Sweeping cuts outside command execution — file-read previews, search and listing results, fetched web pages, repository adoption and product-block summaries.
- Documentation wording about cutting output — corrected in the later documentation task of this release; nothing here may add an automated check that reads documentation.
- Changing the bound applied to the sample of output that informs the judgement of whether a long-running command is alive; that sample is input to a decision, not output delivered to a reading role.
- Timeouts, retry counters or any other hard limit that interrupts the development loop.
- Any change to the interactive terminal client, or to the release, planning and review process.
- Running a command again to recover output that was lost; recovery by re-execution is not an acceptable substitute for delivery.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current release is replanned with every existing requirement and task unchanged; one requirement is added — remove hard character-based truncation of command output. | Owner's replan message recorded in the request (D-154). |
| — | Hard character truncation of command output is removed: the complete output reaches every reading role in full or paginated with access to any part including the tail; the full output of a failed command is preserved as an artifact available to those roles; no hard character truncation remains in command output or observations; tests verify the tail reaches audit, quality check and failure context and must not lock in truncation; documentation must not describe truncation as normal behaviour; every other place where command output or observations are cut so the tail is unreachable even page by page is inspected and fixed. | Owner's replan message, new requirement added to the replanned release (D-155). |
| — | Tail truncation of failure contexts (quality-check output, failed test output, respec issue) is removed so full text reaches prompts, and long-context tests verify the tail reaches the prompt. | Owner's earlier message, item 5d (D-080). |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by reviewing the text. | Owner's earlier messages on the rule prohibiting documentation tests (D-023, D-143). |

## Functional Requirements

- **FR-1**: Every command the engine runs — locally, inside the project sandbox, or as a test command through the project's test-running path — returns its complete captured output to the caller: no leading-only cut, no trailing cut, and no fixed character budget that drops any character.
- **FR-2**: A command that fails by exiting non-zero, a command stopped because it was judged hung, and a command the sandbox refuses to start each carry the complete captured output alongside the failure, in addition to any accompanying diagnostic text about the failure; the accompanying text never stands in the place of the command output.
- **FR-3**: No step of running a command silently discards what was captured while it ran: that captured output remains obtainable after the run, whether the command succeeded, failed or was stopped.
- **FR-4**: Very long command output is obtainable in full — directly or as pages whose concatenation is the complete text — and the caller can request any page, including the last one carrying the tail, without running the command again.
- **FR-5**: A caller shown only a shortened view of a command's output is told that more output exists and can obtain the remainder, including the tail, through the engine; the output is never presented as ended before the tail has been delivered.
- **FR-6**: When a command fails — non-zero exit, stopped because it was judged hung, or refused by the sandbox — its complete output is preserved as a durable artifact of the project that outlives the command run and the process that ran it, with no limit that hides any part of it.
- **FR-7**: The preserved artifact of a failed command is readable through the engine by every role that reads command output, in full or page by page, so the tail of the failed command is reachable from it.
- **FR-8**: Repository tests prove that the tail of a long command output is reachable through the engine's command execution on every execution path the engine offers, and that the complete output is returned, so the tests fail if any character is dropped.

## User Stories

- As the owner reading why a long command failed, I want the end of its output to be available, so that the failure summary is not lost.
- As a role that reads command output, I want the complete text of a failed command, directly or page by page and including the tail, so that I can judge the real cause instead of guessing from the first lines.

## Acceptance Criteria

- **AC-1**: A command whose output far exceeds any per-command character budget applied before holds the complete text on every execution path the engine offers, with identifying markers at the beginning, the middle and the end all present — judged by the repository test gate.
- **AC-2**: A command stopped because it was judged hung and a command the sandbox refuses to start each return the complete output captured up to that point, not only its leading part — judged by the repository test gate.
- **AC-3**: Review of the command execution paths finds no leading-only or trailing-only cut noted in delivered output, no fixed character budget applied to returned output, and no captured output discarded before the caller can reach it — judged by review.
- **AC-4**: For an output longer than one page, the last page carries the tail and all pages taken together equal the complete output, with the command not run again — judged by the repository test gate.
- **AC-5**: Review confirms a caller shown a shortened view is told that more output exists and can reach any part of it, including the tail, through the engine — judged by review.
- **AC-6**: After a failing command that produced very long output, the preserved artifact exists independently of the run and holds the complete output including the tail — judged by the repository test gate.
- **AC-7**: The preserved output of a failed command can be read through the engine far enough to reach the tail, on every execution path the engine offers — judged by the repository test gate.
- **AC-8**: Review confirms the preserved output outlives the running process, is produced for every failing command on every execution path, and is not capped in a way that hides any part of it — judged by review.
- **AC-9**: The repository tests fail when the tail of a long command output is dropped on any execution path, and assert the tail is present instead of asserting a cut result — judged by the repository test gate.
- **AC-10**: Review of the test suite finds no test that asserts a cut command output as expected behaviour — judged by review.

## Work Packages

### 1. Complete command output on every execution path
- Every command the engine runs — locally, inside the project sandbox, or as a test command through the project's test-running path — returns its complete captured output to the caller: no leading-only cut, no trailing cut, and no fixed character budget that drops any character.
- A command that fails by exiting non-zero, a command stopped because it was judged hung, and a command the sandbox refuses to start each carry the complete captured output alongside the failure, in addition to any accompanying diagnostic text about the failure; the accompanying text never stands in the place of the command output.
- No step of running a command silently discards what was captured while it ran: that captured output remains obtainable after the run, whether the command succeeded, failed or was stopped.
- A command whose output far exceeds any per-command character budget applied before holds the complete text on every execution path the engine offers, with identifying markers at the beginning, the middle and the end all present — judged by the repository test gate.
- A command stopped because it was judged hung and a command the sandbox refuses to start each return the complete output captured up to that point, not only its leading part — judged by the repository test gate.
- Review of the command execution paths finds no leading-only or trailing-only cut noted in delivered output, no fixed character budget applied to returned output, and no captured output discarded before the caller can reach it — judged by review.

### 2. Page-by-page access to very long output
- Very long command output is obtainable in full — directly or as pages whose concatenation is the complete text — and the caller can request any page, including the last one carrying the tail, without running the command again.
- A caller shown only a shortened view of a command's output is told that more output exists and can obtain the remainder, including the tail, through the engine; the output is never presented as ended before the tail has been delivered.
- For an output longer than one page, the last page carries the tail and all pages taken together equal the complete output, with the command not run again — judged by the repository test gate.
- Review confirms a caller shown a shortened view is told that more output exists and can reach any part of it, including the tail, through the engine — judged by review.

### 3. Preserved artifact of a failed command
- When a command fails — non-zero exit, stopped because it was judged hung, or refused by the sandbox — its complete output is preserved as a durable artifact of the project that outlives the command run and the process that ran it, with no limit that hides any part of it.
- The preserved artifact of a failed command is readable through the engine by every role that reads command output, in full or page by page, so the tail of the failed command is reachable from it.
- After a failing command that produced very long output, the preserved artifact exists independently of the run and holds the complete output including the tail — judged by the repository test gate.
- The preserved output of a failed command can be read through the engine far enough to reach the tail, on every execution path the engine offers — judged by the repository test gate.
- Review confirms the preserved output outlives the running process, is produced for every failing command on every execution path, and is not capped in a way that hides any part of it — judged by review.

### 4. Tests that prove the tail survives
- Repository tests prove that the tail of a long command output is reachable through the engine's command execution on every execution path the engine offers, and that the complete output is returned, so the tests fail if any character is dropped.
- The repository tests fail when the tail of a long command output is dropped on any execution path, and assert the tail is present instead of asserting a cut result — judged by the repository test gate.
- Review of the test suite finds no test that asserts a cut command output as expected behaviour — judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Complete output returned for every command the engine runs: locally, inside the project sandbox, and as test commands through the project's test-running path.
- Output of a command that exits non-zero, that is stopped because it was judged hung, or that the sandbox refuses to start — complete, not a leading-only part.
- Page-by-page access to very long output so any part of it, including the final page carrying the tail, can be obtained without running the command again.
- Durability of the complete output of a failed command as an artifact that outlives the run and the process that produced it, readable through the engine by the roles that read command output.
- Repository tests that verify tail reachability on every execution path and that no longer assert a cut command output.
- Rewiring how individual roles (independent quality check, coding agent, task reviewer, release auditor, failure-context builders) assemble their prompts and reports from command output — that is the consumer-facing work in the other tasks of this release.
- Sweeping cuts outside command execution — file-read previews, search and listing results, fetched web pages, repository adoption and product-block summaries.
- Documentation wording about cutting output — corrected in the later documentation task of this release; nothing here may add an automated check that reads documentation.
- Changing the bound applied to the sample of output that informs the judgement of whether a long-running command is alive; that sample is input to a decision, not output delivered to a reading role.
- Timeouts, retry counters or any other hard limit that interrupts the development loop.
- Any change to the interactive terminal client, or to the release, planning and review process.
- Running a command again to recover output that was lost; recovery by re-execution is not an acceptable substitute for delivery.

## Risks

- Removing the character limit can make very large output reach a model's context; it must be resolved by paging and preserved artifacts, never by reintroducing a hidden character cut.
- Existing tests currently assert the cut behaviour (a long sandbox run reported as cut, a very long local run reported as cut, a command output beyond its bound reported as cut); they must be rewritten to assert the complete output and the tail, not weakened or deleted.
- Captured output is currently bounded and discarded once the run ends; preserving the output of failed commands durably needs a size and cleanup policy, or stored data grows without bound.
- If the preserved artifact is written but not reachable through the engine, roles still see only what their own builders place in their prompts, and the owner's requirement about the tail reaching audit, quality check and failure context would still fail in the release-level real run.
- The requirement covers command output, while any shortened text a role derives from a command is delivered by the other tasks of this release; a partial delivery across those tasks could leave one role reading a cut text.
- Documentation still describes cutting as normal until the later documentation task of this release republishes it, so review of this task must not treat that text as evidence about this change.
- A reviewer may read the bounded sample used by the liveness judgement as a surviving cut; the assumption that it is a judgement input must be understood, and the complete output must stay reachable through the delivery path.

## Open Questions

- None.

## Assumptions

- The bounded sample of a running command's output that informs the judgement of whether it is still alive stays as it is: it is input to that judgement, not output delivered to a reading role, and the complete output is still delivered to callers and preserved on failure.
- Paging may build on how the engine already gives roles access to oversized material, and preserved artifacts may live where the project already keeps its generated records, so no new storage subsystem is needed; page size, placement and retention are implementation choices.
- The diagnostic detail a stopped or refused command carries about itself is not command output; the command output carried with it is still complete.
- Every role that reads command output already has a way to ask the engine for it, so making the complete output and its preserved artifact reachable at the execution layer is enough for the later tasks to deliver the tail to the audit, quality check and failure context.
- The recorded owner decisions settle every policy question this task touches; no owner question was needed and none is asked.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification for the execution-layer task of the added requirement on removing hard character truncation of command output (D-154, D-155).
- 1.1.0 — requirements and acceptance grouped into four cohesive work packages of at most four acceptance criteria each; implementation wording removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package given a title; indices kept as whole numbers with each index appearing once.
- 1.3.0 — reworded a risk that used implementation vocabulary.
