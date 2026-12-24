# Task Spec: Prove long command output, tail included, reaches the release auditor and the reviewer

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove long command output, tail included, reaches the release auditor and the reviewer |
| Project | — |
| Task | `20261223232621_prove-long-command-output-tail-included-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-24T10:37:23+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A long failed command loses its closing failure summary before it reaches the two roles that judge the result. The release auditor and the task reviewer judge a change on the evidence of the checks that ran, yet an output far longer than one page can reach them without its tail: the reviewer learns only the outcome and exit code of a failed check, and an audit or review whose material cannot reach the end of a failing command can still be treated as verified. The product documentation does not state how long command output reaches these two roles, so a verification that loses the tail has nothing to be held against.

**Outcome:** The release auditor and the task reviewer receive the complete output of a long command, or a paginated view through which every part of it, including the closing failure summary, is obtainable without running the command again; when the tail is withheld from either role's material, the result is reported as failed and names the missing tail instead of passing; and the documentation describes that long command output reaches the audit and the reviewer whole or page by page with every part reachable.

## Product Intent

Forgel must not treat a release or a task as verified on evidence that lost the tail of a long failed command: the auditor and the reviewer judge from material that makes the failure visible end to end, page by page where needed, and the product states this behaviour so it cannot silently regress to a character cut.

## User Experience

When a long check fails, the release auditor and the task reviewer see the failure itself — the closing summary at the end of a long output — either directly because the output fits one page, or by asking for the page that carries the end, without anyone running the command again. A role that cannot see that end reports the result as failed and names the missing tail instead of approving. In the documentation a reader finds the rule stated plainly: long command output reaches the audit and the reviewer whole or page by page, and every part of it, including the end, is obtainable.

## Roadmap

—

## Goals

- Make the closing failure summary of a long failed command reachable by the release auditor and by the task reviewer, whole or page by page, without running the command again.
- Make a withheld tail a reported failure that names what is missing, never a pass or a skip.
- Prove the behaviour in the product's own checks and in a real run of the audit and review path.
- State the behaviour in the project documentation.

## Non-Goals

- Changing the working agent's page-by-page delivery of its own step observations, which is already delivered
- Changing the standard page size, the shape of the pagination mechanism, or the bounded lists that are not command output (repository listing, search matches, previous-attempt lists)
- The liveness judge's bounded evidence slice, which is a separate statement
- Re-running a command to obtain a page of its earlier output
- Any automated check that reads documentation
- Changing the release policy, finding routing, versioning or publication
- Rewriting the client, the SDK, the Telegram bot or a web surface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-155: Hard character cuts of command output are removed; complete output reaches every reading role whole or page by page with the tail reachable; a failed command's complete output is kept as an artifact; checks verify the tail reaches the audit, QA and the error context instead of pinning a cut; documentation does not describe cutting as normal; other places where the tail is unreachable even page by page are checked and fixed. | Owner's message recorded as D-155 in the project decision log |
| — | Owner respec decision (2026-12-23): delivering a single step observation larger than one page whole into the model context is rejected; every such observation is delivered page by page through the standard pagination mechanism, with the first page, the tail page and a manifest, any page requested without repeating the action, earlier observations read page by page, and a carried-over session state that never holds an oversized observation. | Owner's respec message in this conversation, applied to the long-command-output tasks of the current release |
| — | D-080: Tail truncation of failure contexts (QA output, failed test output, respec issue) is removed so full text reaches the model, and long-context checks verify the tail reaches the prompt. | D-080 in the project decision log |
| — | D-154: All existing requirements and tasks of the current release are kept unchanged and only the complete-command-output requirement is added. | D-154 in the project decision log |
| — | D-142: Every scenario exercised in a real run has a deterministic, verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-142 in the project decision log |
| — | D-143 (and D-123): Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | D-143 and D-123 in the project decision log |
| — | D-121 (and D-141): The engine may be changed where that is required to achieve the goal. | D-121 and D-141 in the project decision log |

## Functional Requirements

- **FR-1**: WP1 — R1: The release auditor's material carries the complete output of a command recorded for the audit when that output fits one page; when it is longer, the auditor receives a paginated view — the first page and the tail page together with a statement of the output's full size, its page count and how to request any page — and an output longer than one page is never presented to the auditor as one undivided block.
- **FR-2**: WP1 — R2: Every part of that output, including the closing failure summary at its end, is obtainable by the auditor by requesting pages, and reading a page never runs the command again; the complete output of a failed command stays retained after the run and remains page-reachable on a later audit pass over the same change set.
- **FR-3**: WP1 — R3: For a failing command recorded in the audit material, the record itself points to the page carrying the end of its output, so the auditor reaches the failure without paging through the whole output first.
- **FR-4**: WP2 — R4: The task reviewer's material carries the output of the task's failed check when it fits one page; when it is longer, it is delivered page by page with the first page, the tail page and a statement of the full size, the page count and how to request any page, so the closing part of the output is present in the reviewer's material and an output longer than one page is never presented to the reviewer as one undivided block.
- **FR-5**: WP2 — R5: Any page of that output is obtainable by the reviewer by requesting it, without the command being run again, and the requested page is served from the stored output.
- **FR-6**: WP2 — R6: The complete output of a failed command the reviewer relies on stays retained, so a later review attempt of the same task still reaches its tail without the command being run again.
- **FR-7**: WP3 — R7: When the tail of a long failed command's output is withheld from the release audit's material or from the reviewer's material, the outcome is not treated as verified: it is reported as failed and the report names the missing tail instead of passing or skipping.
- **FR-8**: WP3 — R8: The product's own checks and a real run of the audit and review path prove that a long failed command's output reaches the release auditor and the reviewer, including its closing failure summary, and report failure naming the missing tail when either role loses it.
- **FR-9**: WP3 — R9: That proof exercises the real audit and the real review path with a real command producing the long output; a stand-in for the role or for the command is not accepted as evidence, and the proof starts from a fully reset state so the order of other runs cannot change its outcome.
- **FR-10**: WP4 — R10: The project documentation states that long command output reaches the release auditor and the reviewer whole when it fits one page or page by page otherwise, with the first page, the tail page and a statement of the full size, the page count and how to request any page; that every part including the closing failure summary is reachable; that reading a page never runs the command again; and that a withheld tail is reported as failed naming what is missing.
- **FR-11**: WP4 — R11: The documentation does not describe cutting command output at a character count, or losing the end of it, as normal behaviour.

## User Stories

- As the release auditor I want the end of a long failing command's output to be reachable from the audit material, whole or by pages, so that I judge the failure rather than guess it.
- As the task reviewer I want the closing failure summary of a long failed check in my material or one page request away, so that a long failure cannot pass the review unseen.
- As the owner I want a result whose evidence lost the tail to be reported as failed and to name what is missing, so that a release is never called verified on partial output.
- As a reader of the documentation I want the whole-or-page-by-page rule for long command output reaching the audit and the reviewer stated plainly, so that the behaviour is a contract and not an accident.

## Acceptance Criteria

- **AC-1**: WP1 — A1: For a failed command whose output is far longer than one page, the release audit's evidence contains the closing failure summary or gives access to it through pages, and the command ran once.
- **AC-2**: WP1 — A2: An output longer than one page reaches the auditor as its first page, its tail page and a statement of its full size, its page count and how to request any page; the undivided oversized output is not presented to the auditor.
- **AC-3**: WP2 — A3: For a task whose long failed command output exceeds one page, the reviewer's materials contain the tail or give access to it through pages, and the command ran once.
- **AC-4**: WP3 — A4: When the tail is withheld from the release audit's evidence, the verification outcome is reported as failed and names the missing tail, never as pass or skip.
- **AC-5**: WP3 — A5: When the tail is withheld from the reviewer's materials, the verification outcome is reported as failed and names the missing tail, never as pass or skip.
- **AC-6**: WP3 — A6: The real run and the product's own checks exercise the real audit and review path, record the reachable tail, and report failure with the missing tail named when it is withheld.
- **AC-7**: WP4 — A7: The documentation text describes that long command output reaches the audit and the reviewer whole or page by page with every part reachable, and is accepted or returned by review of the text alone.

## Work Packages

### 1. Complete command output in the release audit's material
- WP1 — R1: The release auditor's material carries the complete output of a command recorded for the audit when that output fits one page; when it is longer, the auditor receives a paginated view — the first page and the tail page together with a statement of the output's full size, its page count and how to request any page — and an output longer than one page is never presented to the auditor as one undivided block.
- WP1 — R2: Every part of that output, including the closing failure summary at its end, is obtainable by the auditor by requesting pages, and reading a page never runs the command again; the complete output of a failed command stays retained after the run and remains page-reachable on a later audit pass over the same change set.
- WP1 — R3: For a failing command recorded in the audit material, the record itself points to the page carrying the end of its output, so the auditor reaches the failure without paging through the whole output first.
- WP1 — A1: For a failed command whose output is far longer than one page, the release audit's evidence contains the closing failure summary or gives access to it through pages, and the command ran once.
- WP1 — A2: An output longer than one page reaches the auditor as its first page, its tail page and a statement of its full size, its page count and how to request any page; the undivided oversized output is not presented to the auditor.

### 2. Complete command output in the task reviewer's material
- WP2 — R4: The task reviewer's material carries the output of the task's failed check when it fits one page; when it is longer, it is delivered page by page with the first page, the tail page and a statement of the full size, the page count and how to request any page, so the closing part of the output is present in the reviewer's material and an output longer than one page is never presented to the reviewer as one undivided block.
- WP2 — R5: Any page of that output is obtainable by the reviewer by requesting it, without the command being run again, and the requested page is served from the stored output.
- WP2 — R6: The complete output of a failed command the reviewer relies on stays retained, so a later review attempt of the same task still reaches its tail without the command being run again.
- WP2 — A3: For a task whose long failed command output exceeds one page, the reviewer's materials contain the tail or give access to it through pages, and the command ran once.

### 3. A withheld tail is reported as failed and proven in a real run
- WP3 — R7: When the tail of a long failed command's output is withheld from the release audit's material or from the reviewer's material, the outcome is not treated as verified: it is reported as failed and the report names the missing tail instead of passing or skipping.
- WP3 — R8: The product's own checks and a real run of the audit and review path prove that a long failed command's output reaches the release auditor and the reviewer, including its closing failure summary, and report failure naming the missing tail when either role loses it.
- WP3 — R9: That proof exercises the real audit and the real review path with a real command producing the long output; a stand-in for the role or for the command is not accepted as evidence, and the proof starts from a fully reset state so the order of other runs cannot change its outcome.
- WP3 — A4: When the tail is withheld from the release audit's evidence, the verification outcome is reported as failed and names the missing tail, never as pass or skip.
- WP3 — A5: When the tail is withheld from the reviewer's materials, the verification outcome is reported as failed and names the missing tail, never as pass or skip.
- WP3 — A6: The real run and the product's own checks exercise the real audit and review path, record the reachable tail, and report failure with the missing tail named when it is withheld.

### 4. Documentation states the whole-or-page-by-page rule
- WP4 — R10: The project documentation states that long command output reaches the release auditor and the reviewer whole when it fits one page or page by page otherwise, with the first page, the tail page and a statement of the full size, the page count and how to request any page; that every part including the closing failure summary is reachable; that reading a page never runs the command again; and that a withheld tail is reported as failed naming what is missing.
- WP4 — R11: The documentation does not describe cutting command output at a character count, or losing the end of it, as normal behaviour.
- WP4 — A7: The documentation text describes that long command output reaches the audit and the reviewer whole or page by page with every part reachable, and is accepted or returned by review of the text alone.

## End-to-end Scope

—

## Scope Boundaries

- Delivery of a long command's output into the release audit's material: whole when it fits one page, page by page otherwise, with the first page, the tail page and a statement of the full size, the page count and how to request any page
- Reachability of every part of that output, including the closing failure summary, by requesting pages without running the command again, also on a later audit pass over the same change set
- Direct access from the recorded result of a failing command to the page carrying the end of its output
- Delivery of the output of a task's failed check into the task reviewer's material on the same whole-or-page-by-page terms, with page requests served from the stored output
- Retention of the complete output of a failed command so a later review attempt still reaches its tail without re-running it
- Reporting a withheld tail from either role's material as a failed outcome that names the missing tail instead of a pass or a skip
- Real-run proof that the tail reaches the release auditor and the reviewer, naming the missing tail when it does not
- Documentation text describing that long command output reaches the audit and the reviewer whole or page by page with every part reachable
- Changing the working agent's page-by-page delivery of its own step observations, which is already delivered
- Changing the standard page size, the shape of the pagination mechanism, or the bounded lists that are not command output (repository listing, search matches, previous-attempt lists)
- The liveness judge's bounded evidence slice, which is a separate statement
- Re-running a command to obtain a page of its earlier output
- Any automated check that reads documentation
- Changing the release policy, finding routing, versioning or publication
- Rewriting the client, the SDK, the Telegram bot or a web surface

## Risks

- Presenting a long failed output to the auditor or the reviewer undivided would overflow the context and contradicts the binding respec decision; the requirements therefore fix page-by-page delivery.
- The review path does not page its material today, so serving page requests to the reviewer adds that capability; doing it differently from the audit's established pagination form would give two behaviours for one product.
- Existing checks may assert the earlier cut behaviour; they must be rewritten to assert tail reachability without lowering coverage.
- The proof must fail naming the missing tail; a check that merely asserts some text is present would pass on a truncated output.
- The real run must start from a fully reset state and stay proportionate in cost, otherwise its outcome depends on run order and slows the release audit.
- A failing command's full output also travels with the follow-up request that carries a returned result back to the auditor; keeping the total within the model's context window while the main view stays page by page needs care.
- Documentation is judged only by review, so a divergence between text and behaviour is caught by the reviewer and the release audit rather than by an automated check.

## Open Questions

- None.

## Assumptions

- The release auditor already receives the recorded outcomes of the unit and end-to-end runs in paged form and can request any page of them; this work completes that guarantee to the closing failure summary and extends the same whole-or-page-by-page delivery to the task reviewer's material.
- A page is the product's existing standard page, and the statement that accompanies a paged output already reports its full size, its page count and how to request any page.
- The complete output of a failed command is already retained in the project after the run, so the work is to make it reach both roles and to prove the tail is reachable rather than to introduce a new place to keep it.
- The task reviewer can already inspect the repository read-only during review, so serving page requests to it fits what it is able to do.
- The control real-run gate already carries the long-output case and is the right place to extend the proof to the auditor and the reviewer.

## Related Documents

- docs/agent-context.md
- docs/engine-behaviour.md
- docs/prompts.md

## Revision History

- 1.0.0 — 2026-12-23 — Initial specification: long command output, tail included, reaches the release auditor and the reviewer, with a withheld tail reported as failed naming what is missing, and the behaviour stated in the documentation.
- 1.1.0 — 2026-12-23 — Grouped requirements and acceptance into four cohesive work packages with integer indices, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — 2026-12-23 — Titled each work package and reworded the pagination statement so no implementation term appears in requirements, acceptance, constraints, goals, user stories, risks or assumptions.
