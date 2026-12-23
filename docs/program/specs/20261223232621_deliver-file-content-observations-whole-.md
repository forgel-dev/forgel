# Task Spec: Deliver file-content observations whole and page-reachable with no character cut

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver file-content observations whole and page-reachable with no character cut |
| Project | — |
| Task | `20261223232621_deliver-file-content-observations-whole-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T23:56:00+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Reading a file whose line is longer than one page currently loses the end of that line: the content is cut at a fixed character budget and marked as cut, and no route exists to request the missing remainder. Every role that reads file content through the engine therefore sees only the beginning of an overlong line, the project's own checks assert that cut as expected behaviour, and the documentation presents a truncated line as normal.

**Outcome:** Reading a file delivers its content whole when it fits one page and page by page when it does not, so that every character of every line — including the end of a line longer than a page — is obtainable. A file-content observation longer than one page reaches the role doing the work as its first page, its tail page and a summary naming the full size, the page count and how to request any page, and any page can be requested without repeating the read. All pages together equal the complete content. No check in the repository asserts a cut line as expected behaviour, and the documentation describes whole, page-reachable file-content delivery.

## Product Intent

The engine must not lose the tail of content that reaches a model: full content reaches the roles that read it whole when it fits one page, or page by page with the tail reachable, and neither the project's checks nor its documentation present a cut as normal.

## User Experience

A role reading a file longer than one page receives its first page, its tail page and a summary that states the full size, the page count and how to request any page, and can obtain any page — including the remaining part of a line that spans pages — without reading the file again. A file that fits one page arrives whole. A reader never meets a marker saying a line was cut with no way to fetch the missing characters, and nothing in the project tells a maintainer that a cut line is expected.

## Roadmap

—

## Goals

- Guarantee that no part of a file's content is unreachable when any role reads it, including the end of a line longer than one page.
- Deliver a file-content observation longer than one page with its first page, its tail page and a summary naming the full size, the page count and how to request any page.
- Remove the cut-line expectation from the repository's checks and from the project documentation.

## Non-Goals

- Changing command execution, command-output retention or command-output delivery, which belong to sibling work of the same release.
- Changing search-result excerpts, repository-listing caps or the number of files returned by a multi-file read; those are not file-content reads.
- Introducing a new pagination mechanism or a new paged surface; the pagination the product already uses is reused.
- Changing the interactive client, the client-facing daemon surface or any other part of the product outside file-content reading, its checks and its documentation.
- Delivering unbounded content in a single read: a read stays bounded per call to one page.
- Adding or changing declared end-to-end scenarios for this change.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-155: Hard character truncation of command output and observations is removed; full content reaches the roles that read it whole or page by page with the tail reachable; on failure the full output is kept as an artifact; checks verify that the tail reaches audit, QA and context instead of fixing truncation; documentation does not describe truncation as normal; other places whose limit hides the tail even page-wise are found and fixed. | Owner message, latest replan request for the current release |
| — | D-154: The current release is replanned keeping every existing requirement and task unchanged, adding only the requirement to remove hard character truncation of command output. | Owner message, latest replan request |
| — | D-143 (and D-123): Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | Owner messages recorded earlier in the project decision log |
| — | D-142 (and D-122): End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and release audit — a deterministic verifiable outcome per scenario and full state reset between scenarios or groups with proportionate cost. | Owner message recorded earlier in the project decision log |
| — | D-141 (and D-121): The engine may be changed when that is required to achieve the goal. | Owner message recorded earlier in the project decision log |
| — | D-080: Tail truncation of failure contexts must be removed so full text reaches prompts, and long-context checks must verify that the tail reaches the prompt. | Owner message, deferred follow-up item 5d |
| — | D-132 (and D-147): All existing tasks of the current release are kept; additions do not replace already accepted work. | Owner message, replan request with the watchdog fix |

## Functional Requirements

- **FR-1**: Package A (complete, page-reachable file content) — A1: Reading a file delivers its content whole when it fits one page; when content does not fit, the result states that more exists and how to obtain it, and following that continuation repeatedly makes every character of the file obtainable, including the last character of a line longer than one page. A cut marker whose remainder cannot be requested is never produced.
- **FR-2**: Package A — A2: A single read stays bounded to at most one page of content, while successive pages together cover the complete file; a page boundary may fall inside a line, and the numbering and stated extent of the lines returned remain correct for the part delivered.
- **FR-3**: Package A — A3: The same complete, page-reachable delivery holds for every role that reads file content, whether it is carrying out work or inspecting the repository read-only, so no reading role loses text of a file in a way that the lost part cannot be requested.
- **FR-4**: Package B (paged file-content observations) — B1: A file-content observation longer than one page is delivered to the role doing the work as its first page, its tail page and a summary naming the full size, the page count and how to request any page, through the pagination the product already uses; any page is obtained by requesting it, without repeating the read or the step that produced it.
- **FR-5**: Package B — B2: All pages of a file-content observation together equal the complete file content, and reading an unchanged file always yields the same result, which identifies the version of the file it read.
- **FR-6**: Package C (checks and documentation) — C1: No check in the repository asserts a cut file line or an unreachable remainder as expected behaviour; any such check is replaced by checks proving completeness and page reachability, and no unrelated check or coverage is removed or weakened.
- **FR-7**: Package C — C2: The project documentation states that file content is delivered whole when it fits one page and page-reachable otherwise, with every part including the end of a long line obtainable, and contains no statement that a line or an observation is cut at a character limit with the rest lost.

## User Stories

- As the role doing the work, I want the whole content of a file when it fits one page and its first page, tail page and access to every other page when it does not, so that I act on the exact text.
- As a role that reads repository files, I want every character of a line longer than a page to be obtainable, so that no decision is made on a silently shortened line.
- As a maintainer, I want the repository's checks and documentation to state whole, page-reachable file-content delivery, so that a cut line is never treated as expected behaviour.

## Acceptance Criteria

- **AC-1**: Package A — AC1: Reading a file made of one line far longer than a page, every character from the first to the last of that line is obtainable page by page, including its end, and no cut marker hides text that cannot be requested; judged by the repository test gate.
- **AC-2**: Package A — AC2: Following the continuation a file read reports reaches the last character of the file, no result states that the remaining part of a line is unavailable, and the numbering and stated extent stay correct across pages that split a line; judged by the repository test gate.
- **AC-3**: Package A — AC3: A read-only inspection role reading the same file obtains the same complete, page-reachable content as the role doing the work, including the end of an overlong line; judged by the repository test gate.
- **AC-4**: Package B — AC4: For a file-content observation longer than one page, the first page, the tail page and a summary naming the full size, the page count and how to request any page are delivered, and requesting every page in turn yields, in order, exactly the complete file content; judged by the repository test gate.
- **AC-5**: Package B — AC5: Requesting a page of a file-content observation does not execute the read again, and repeated reads of an unchanged file return identical results that identify the same file version; judged by the repository test gate.
- **AC-6**: Package C — AC6: No check in the repository asserts a cut file line or an unreachable remainder as expected behaviour, and the repository's checks pass; judged by the repository test gate.
- **AC-7**: Package C — AC7: Review of the documentation finds file-content delivery described as whole or page-reachable with the end obtainable, and finds no statement presenting a line or an observation cut at a character limit as normal; judged by review of the documentation text.

## Work Packages

### 1. Complete, page-reachable file content for every reading role
- Package A (complete, page-reachable file content) — A1: Reading a file delivers its content whole when it fits one page; when content does not fit, the result states that more exists and how to obtain it, and following that continuation repeatedly makes every character of the file obtainable, including the last character of a line longer than one page. A cut marker whose remainder cannot be requested is never produced.
- Package A — A2: A single read stays bounded to at most one page of content, while successive pages together cover the complete file; a page boundary may fall inside a line, and the numbering and stated extent of the lines returned remain correct for the part delivered.
- Package A — A3: The same complete, page-reachable delivery holds for every role that reads file content, whether it is carrying out work or inspecting the repository read-only, so no reading role loses text of a file in a way that the lost part cannot be requested.
- Package A — AC1: Reading a file made of one line far longer than a page, every character from the first to the last of that line is obtainable page by page, including its end, and no cut marker hides text that cannot be requested; judged by the repository test gate.
- Package A — AC2: Following the continuation a file read reports reaches the last character of the file, no result states that the remaining part of a line is unavailable, and the numbering and stated extent stay correct across pages that split a line; judged by the repository test gate.
- Package A — AC3: A read-only inspection role reading the same file obtains the same complete, page-reachable content as the role doing the work, including the end of an overlong line; judged by the repository test gate.

### 2. Paged delivery of a long file-content observation
- Package B (paged file-content observations) — B1: A file-content observation longer than one page is delivered to the role doing the work as its first page, its tail page and a summary naming the full size, the page count and how to request any page, through the pagination the product already uses; any page is obtained by requesting it, without repeating the read or the step that produced it.
- Package B — B2: All pages of a file-content observation together equal the complete file content, and reading an unchanged file always yields the same result, which identifies the version of the file it read.
- Package B — AC4: For a file-content observation longer than one page, the first page, the tail page and a summary naming the full size, the page count and how to request any page are delivered, and requesting every page in turn yields, in order, exactly the complete file content; judged by the repository test gate.
- Package B — AC5: Requesting a page of a file-content observation does not execute the read again, and repeated reads of an unchanged file return identical results that identify the same file version; judged by the repository test gate.

### 3. Checks and documentation state the complete file-content behaviour
- Package C (checks and documentation) — C1: No check in the repository asserts a cut file line or an unreachable remainder as expected behaviour; any such check is replaced by checks proving completeness and page reachability, and no unrelated check or coverage is removed or weakened.
- Package C — C2: The project documentation states that file content is delivered whole when it fits one page and page-reachable otherwise, with every part including the end of a long line obtainable, and contains no statement that a line or an observation is cut at a character limit with the rest lost.
- Package C — AC6: No check in the repository asserts a cut file line or an unreachable remainder as expected behaviour, and the repository's checks pass; judged by the repository test gate.
- Package C — AC7: Review of the documentation finds file-content delivery described as whole or page-reachable with the end obtainable, and finds no statement presenting a line or an observation cut at a character limit as normal; judged by review of the documentation text.

## End-to-end Scope

—

## Scope Boundaries

- File-content reading: whole content when it fits one page, and successive pages covering the complete file otherwise.
- A single line longer than one page: every character from its first to its last is obtainable, including its end.
- A file-content observation longer than one page: first page, tail page and a summary naming the full size, page count and how to request any page, delivered through the pagination the product already uses.
- Every role that reads file content: the role doing the work and the read-only inspection roles.
- Repository checks: replace any check that asserts a cut file line as expected behaviour with checks proving completeness and page reachability.
- Project documentation: state whole, page-reachable file-content delivery and remove any statement presenting a cut line or observation at a character limit as normal.
- Changing command execution, command-output retention or command-output delivery, which belong to sibling work of the same release.
- Changing search-result excerpts, repository-listing caps or the number of files returned by a multi-file read; those are not file-content reads.
- Introducing a new pagination mechanism or a new paged surface; the pagination the product already uses is reused.
- Changing the interactive client, the client-facing daemon surface or any other part of the product outside file-content reading, its checks and its documentation.
- Delivering unbounded content in a single read: a read stays bounded per call to one page.
- Adding or changing declared end-to-end scenarios for this change.

## Risks

- A character cap applied after the read on the file-content path would still make the tail of an overlong line unreachable for that role even after the read itself is fixed; the whole path must be swept, not only the read.
- The existing check asserting the cut line must be replaced by an at-least-as-strong completeness check; deleting it without replacement is a weakening that review rejects.
- A page boundary falling inside a line can corrupt the returned line numbering or the continuity of the content, which would in turn corrupt later edits based on that text.
- Documentation rewrites can slip into describing volatile internals such as a page size or a character budget; the text must state the behaviour only.
- Delivering an overlong line whole in one result instead of page-wise would exceed what a model can receive and reintroduce the failure this change removes.
- The declared end-to-end scenarios do not exercise file-content reading end to end, so a regression could pass them unnoticed; the proof rests on the repository's checks and on review.
- Roles that do not page their observations may still see a large result in one piece; if their continuation is not honoured, the tail stays unreachable on those routes.

## Open Questions

- None.

## Assumptions

- The page used for paged contexts in the product is the unit meant by one page; the task reuses it rather than introducing a new page size or a new paging surface.
- The whole-content and page-reachability guarantee applies wherever a role reads a file through the engine's read-only file access, which covers both the role doing the work and the inspection roles.
- A single read remains bounded to one page; completeness is achieved by successive pages, never by returning an unbounded read in one result.
- The boundary of a page is defined by the read result and its continuation, not by a model context budget; any limit applied later on the file-content path must not make the remainder unreachable again.
- The documentation passage that presents a truncated line as normal is the file-reading description of the agent-context documentation; it is corrected together with the observation-delivery passages that describe whole delivery.
- The existing repository check that asserts a truncated line is the check that must be replaced by a completeness check of at least equal strength.
- The declared end-to-end scenarios exercise command output and client surfaces rather than file-content reading, so this task is proven by the repository's own checks together with review of the documentation text.

## Related Documents

- docs/agent-context.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of the file-content observation task: whole content when it fits one page, page-reachable delivery including the end of an overlong line, paged delivery with first page, tail page and summary, removal of the cut-line expectation from checks and documentation.
- 1.1.0 — requirements and acceptance grouped into three work packages with integer indices, at most four acceptance criteria per package; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package given a title; requirement and acceptance indices kept as integers and each index appearing in exactly one package.
