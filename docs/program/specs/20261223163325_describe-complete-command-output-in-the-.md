# Task Spec: Describe complete command output in the project documentation

## Document Information

| Field | Value |
|-------|-------|
| Feature | Describe complete command output in the project documentation |
| Project | — |
| Task | `20261223163325_describe-complete-command-output-in-the-` |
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

The product's written statement of what the agent that works a task is shown and what it may write currently presents command output as bounded and says that a longer output is cut at a fixed character count with only the leading part kept. That text records a hard character truncation as the product's normal behaviour, whereas this release removes character-based truncation of command output and observations, delivers long output completely or page by page with every part including the tail reachable, and keeps the full output of a failed command for the roles that read it. Left uncorrected, the documentation contradicts the delivered product and preserves the rejected behaviour as a stated contract.

**Outcome:** The product documentation describes the delivered command-output behaviour: output reaches every role that reads it completely, or page by page with every part including the tail reachable; the exit code is always reported; the full output of a failed command is retained and available to the roles that read it; and no statement anywhere presents command output or the recorded observation of a command as cut at a fixed character limit whose remainder is lost. The text agrees with the delivered behaviour and is accepted by reading it; the change contains documentation text only.

## Product Intent

Forgel's documentation is the binding statement of its behaviour: a reader must be able to trust it as what the product actually does. The owner requires that documentation never presents truncation of command output as normal behaviour, because the product now delivers the full output (or paged access to every part, including the tail) to each role that reads it and keeps the full output of a failed command. This task closes the gap between that delivered behaviour and the written statement of it, without touching the product itself.

## User Experience

A reader of the product documentation — the owner, a contributor or a client author — reads the account of what an agent observes of command output and learns that a long command output reaches the reader whole or page by page with the end reachable, that a failed command's full output is kept and can be read, and that the exit code is always reported. The reader finds no passage anywhere that says command output is cut at a character count and the rest is lost, and no passage claiming a limit that the product no longer applies.

## Roadmap

—

## Goals

- Remove from the product documentation every statement that command output is bounded and cut at a fixed character count with the remainder lost.
- State the delivered behaviour: complete or page-by-page delivery with every part including the tail reachable, the exit code always reported, and the same result for the same command on the same repository state.
- State that the full output of a failed command is retained and available to the roles that read it, for every reading role: working agent, QA, release auditor, reviewer and failure-context builders.
- Ensure no observation of a command is documented as cut with its remainder unreachable.
- Keep the rest of the statement accurate: no boundary is claimed that the product does not apply, and no passage contradicts the corrected section.
- Keep the change documentation-only and accurate to the product.

## Non-Goals

- Changing the product's command-output behaviour or its implementation; the behaviour is delivered by the other tasks of this release.
- Changing the product itself in any way; the correction is text only and is accepted by reading it.
- Describing internal structure, layout, algorithm steps, timings, runtime bounds, measurements or local environment specifics beyond the behaviour boundary the statement itself declares.
- Rewriting recorded decisions, process rules or project instruction texts; those are not edited by this task.
- Rewriting documentation of behaviours this release does not change, such as per-call paging of file reads and bounded listings, except where a passage there claims a command-output truncation that no longer applies.
- Any change to the separate client product, which does not read command output.
- Other scope of this release — the daemon interface, removal of the legacy bot, test-progress reporting, watchdog behaviour — which belongs to other tasks.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-155: hard character-based truncation of command output is removed — the full output reaches every reading role whole or page by page with the tail reachable, the full output of a failed command is preserved as an artifact for the reading roles, the tail must be proven to reach audit, QA and failure context while truncation is never locked in, documentation must not describe truncation as normal behaviour, and every other place where command output or observations are cut so the tail is unreachable is inspected and fixed. | Owner's latest message requesting the replan of the current release with the added requirement (D-155). |
| — | D-154: the current release keeps every existing requirement and task unchanged and gains only the new requirement removing hard character truncation of command output; correcting the documentation is part of that requirement. | Owner's latest message: «Перепланируй текущий релиз. Все существующие требования и задачи релиза оставь без изменений — только добавь новое требование…» (D-154). |
| — | D-143 together with D-123: documentation is text and its correctness is established by reading it. | Recorded owner messages introducing the rule that documentation correctness is established by reading the text (D-123, D-143). |
| — | D-080: tail truncation of failure contexts is removed so the complete text reaches the roles that read them, and the tail of a long failure context must arrive. | Earlier owner message, item 5d (D-080). |

## Functional Requirements

- **FR-1**: R1. The product documentation that states what an agent working a task is shown describes command output as delivered completely, or delivered page by page with access to every part of it including the tail, and no longer states that a longer output is cut at a fixed character count with the remainder unavailable.
- **FR-2**: R2. The same statement keeps reporting that the exit code of a command is always reported, and that the same command on the same repository state gives the reader the same result on every run.
- **FR-3**: R3. The documentation states that the full output of a command that fails is retained and made available to the roles that read it, and that the retained output can be read in full or part by part including its end.
- **FR-4**: R4. Every place in the product documentation that describes the boundary reached for command output — including any summary of areas and any closing note — agrees with the corrected account, and no statement anywhere still presents command output as shortened to a fixed number of characters with its remainder lost.
- **FR-5**: R5. The product documentation as a whole describes the delivered command-output behaviour for every role that reads command output — the working agent, independent QA, the release auditor, the reviewer and the builders of a failure context — namely complete or paged delivery with the tail reachable and the retained full output of a failed command.
- **FR-6**: R6. No statement describes the recorded observation of a command as cut at a character count whose remainder cannot be obtained; where a later session's carry-over is described, the text says what the reader receives and how the remainder is reached.
- **FR-7**: R7. Every figure or boundary the documentation gives about command output is one the product actually applies: no figure the product no longer applies remains, and no boundary is described that the product does not apply.
- **FR-8**: R8. The document's declaration of which behaviours and which roles it covers, and its statement of how it is kept in agreement with the product, remain consistent with the corrected content.
- **FR-9**: R9. The change contains documentation text only: the product's behaviour is unchanged, and the corrected wording is accurate to what the product does.

## User Stories

- As the owner reading the product documentation, I want the account of command output to match what the product really does so that I can trust the statement instead of discovering that a documented limit no longer exists.
- As a contributor reading what an agent is shown, I want to read that a long command output arrives whole or page by page with its end reachable and that a failed command's full output is kept, so that I know where to look when a command fails.
- As a client author or reviewer, I want the reading roles' command-output behaviour documented without any claim of lossy truncation, so that the contract I rely on is the delivered one.

## Acceptance Criteria

- **AC-1**: A1. Reading the text: the account of command output states complete delivery or page-by-page delivery with every part including the tail reachable, and contains no statement that a longer output is cut at a fixed character count with the rest lost.
- **AC-2**: A2. Reading the text: the exit code is still documented as always reported, and the result of the same command on the same repository state is still documented as identical on every run.
- **AC-3**: A3. Reading the text: the documentation states that the full output of a failed command is retained and available to the roles that read it, and that it can be read completely or part by part including its end.
- **AC-4**: A4. Reading the whole product documentation: no passage, including any summary of areas and any closing note, still presents command output as truncated at a character limit.
- **AC-5**: A5. Reading the product documentation: the delivered behaviour is stated for all roles that read command output — working agent, QA, release auditor, reviewer and the builders of a failure context — covering tail reachability and the retained full output of a failed command.
- **AC-6**: A6. Reading the text: no passage describes the observation of a command as cut with its remainder unreachable, and where carry-over into a later session is described the text says what the reader receives and how the remainder is reached.
- **AC-7**: A7. Reading the text against the delivered behaviour: every figure and boundary the documentation gives for command output matches what the product applies, and no figure the product no longer applies remains.
- **AC-8**: A8. Reading the text: the scope declaration and the statement of how the document is kept in agreement with the product agree with the corrected section, and no internal contradiction remains.
- **AC-9**: A9. Reading the change: it carries documentation text only and the product's behaviour is unchanged.

## Work Packages

### 1. The corrected account of command output
- R1. The product documentation that states what an agent working a task is shown describes command output as delivered completely, or delivered page by page with access to every part of it including the tail, and no longer states that a longer output is cut at a fixed character count with the remainder unavailable.
- R2. The same statement keeps reporting that the exit code of a command is always reported, and that the same command on the same repository state gives the reader the same result on every run.
- R3. The documentation states that the full output of a command that fails is retained and made available to the roles that read it, and that the retained output can be read in full or part by part including its end.
- R4. Every place in the product documentation that describes the boundary reached for command output — including any summary of areas and any closing note — agrees with the corrected account, and no statement anywhere still presents command output as shortened to a fixed number of characters with its remainder lost.
- A1. Reading the text: the account of command output states complete delivery or page-by-page delivery with every part including the tail reachable, and contains no statement that a longer output is cut at a fixed character count with the rest lost.
- A2. Reading the text: the exit code is still documented as always reported, and the result of the same command on the same repository state is still documented as identical on every run.
- A3. Reading the text: the documentation states that the full output of a failed command is retained and available to the roles that read it, and that it can be read completely or part by part including its end.
- A4. Reading the whole product documentation: no passage, including any summary of areas and any closing note, still presents command output as truncated at a character limit.

### 2. Every role that reads command output and the recorded observation
- R5. The product documentation as a whole describes the delivered command-output behaviour for every role that reads command output — the working agent, independent QA, the release auditor, the reviewer and the builders of a failure context — namely complete or paged delivery with the tail reachable and the retained full output of a failed command.
- R6. No statement describes the recorded observation of a command as cut at a character count whose remainder cannot be obtained; where a later session's carry-over is described, the text says what the reader receives and how the remainder is reached.
- A5. Reading the product documentation: the delivered behaviour is stated for all roles that read command output — working agent, QA, release auditor, reviewer and the builders of a failure context — covering tail reachability and the retained full output of a failed command.
- A6. Reading the text: no passage describes the observation of a command as cut with its remainder unreachable, and where carry-over into a later session is described the text says what the reader receives and how the remainder is reached.

### 3. Accuracy of the statement and the limits of the change
- R7. Every figure or boundary the documentation gives about command output is one the product actually applies: no figure the product no longer applies remains, and no boundary is described that the product does not apply.
- R8. The document's declaration of which behaviours and which roles it covers, and its statement of how it is kept in agreement with the product, remain consistent with the corrected content.
- R9. The change contains documentation text only: the product's behaviour is unchanged, and the corrected wording is accurate to what the product does.
- A7. Reading the text against the delivered behaviour: every figure and boundary the documentation gives for command output matches what the product applies, and no figure the product no longer applies remains.
- A8. Reading the text: the scope declaration and the statement of how the document is kept in agreement with the product agree with the corrected section, and no internal contradiction remains.
- A9. Reading the change: it carries documentation text only and the product's behaviour is unchanged.

## End-to-end Scope

—

## Scope Boundaries

- Correct the product documentation that states what the agent that works a task is shown and what it may write, so that its account of command output matches the delivered behaviour.
- Correct every other statement in the product documentation that presents command output or the recorded observation of a command as truncated at a fixed character limit with the remainder unavailable.
- State the delivered behaviour for every role that reads command output — the working agent, independent QA, the release auditor, the reviewer and the builders of a failure context — complete or paged delivery with the tail reachable, and the retained full output of a failed command.
- Keep the summary of areas, the scope declaration and the closing note of that statement consistent with the corrected section.
- Keep every boundary and figure the statement gives accurate: one the product actually applies.
- Changing the product's command-output behaviour or its implementation; the behaviour is delivered by the other tasks of this release.
- Changing the product itself in any way; the correction is text only and is accepted by reading it.
- Describing internal structure, layout, algorithm steps, timings, runtime bounds, measurements or local environment specifics beyond the behaviour boundary the statement itself declares.
- Rewriting recorded decisions, process rules or project instruction texts; those are not edited by this task.
- Rewriting documentation of behaviours this release does not change, such as per-call paging of file reads and bounded listings, except where a passage there claims a command-output truncation that no longer applies.
- Any change to the separate client product, which does not read command output.
- Other scope of this release — the daemon interface, removal of the legacy bot, test-progress reporting, watchdog behaviour — which belongs to other tasks.

## Risks

- The implementation tasks earlier in this release may deliver paging whose details differ from what the writer describes; any figure must be checked against the delivered product or left out.
- A partial correction leaves a contradiction: the summary of areas, the scope declaration, the closing note or another product document may still say command output is bounded and cut.
- Restating exact limits can reintroduce volatile detail that drifts from the product; a figure the product does not apply is a documentation defect.
- Because the text is verified by reading it, an inaccurate statement can pass if the reader of the change does not compare it with delivered behaviour.
- Behaviour of the other reading roles may be left undocumented if the correction is confined to the working agent's account.
- If this task is judged before the behaviour tasks of this release are done, the text would describe behaviour that does not exist yet; it depends on them.

## Open Questions

- None.

## Assumptions

- The behaviour this text must describe is delivered by the earlier tasks of this release before this correction is judged; this task changes only the text.
- The authoritative statement for command output as seen by the working agent is the product's behaviour statement of what that agent is shown and what it may write; other product documents list per-call file reads and bounded listings and are outside the correction except where they repeat a command-output truncation.
- That statement declares its own boundaries and claims that every limit it gives is one the product applies, so it may name the boundary the product actually applies for command output; any figure follows the delivered behaviour rather than the previous text.
- That statement currently scopes other roles out of its own account; the requirement is met either by widening it or by describing the reading roles' behaviour elsewhere in the product documentation, as long as the documentation as a whole states the delivered behaviour for every reading role.
- Because documentation is verified by reading it, the reader of the change compares the corrected text with the delivered behaviour of the product.

## Related Documents

- docs/agent-context.md
- docs/engine-behaviour.md
- docs/daemon-api.md
- PLAN.md
- README.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for the documentation-correction task of the current release.
- 1.1.0 — requirements and acceptance grouped into three cohesive work packages of at most four acceptance criteria each; implementation wording removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — each work package given a title and description; indices stated as JSON integers; the change confined to documentation text.
- 1.3.0 — the wording of all fields states that documentation is verified by reading it; the change is confined to documentation text and the product's behaviour is unchanged.
