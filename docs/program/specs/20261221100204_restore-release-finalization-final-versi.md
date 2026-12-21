# Task Spec: Restore release finalization: final version in product files and a clean, pushed control repository

## Document Information

| Field | Value |
|-------|-------|
| Feature | Restore release finalization: final version in product files and a clean, pushed control repository |
| Project | — |
| Task | `20261221100204_restore-release-finalization-final-versi` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-21T10:48:42+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Release publication can leave the release's product files showing the internal alpha version instead of the published final version, and can leave the project's control state with a pending local change or a change missing from its published copy. A published release must instead carry one consistent final version and a control state with no pending change, and the declared control end-to-end run must protect this behaviour against regression.

**Outcome:** When a release is published, the final version replaces the release's internal alpha version everywhere the release's product files carry it, and the project's control state has no pending local change and matches its published copy. The declared control end-to-end run exits successfully with both of its scenarios passing, and it fails if either post-publication outcome regresses.

## Product Intent

A published release is a single consistent artifact: its product files show the final version, and the project's control state has no pending change and is fully reflected in its published copy. Release finalization must again produce that state at publication, and the declared control end-to-end verification must exercise and guard it.

## User Experience

The owner sees a published release whose product files carry the final version instead of the internal alpha version, and whose control state has no pending local change and matches its published copy. The control end-to-end run passes both of its scenarios and detects a regression if either final version replacement or a complete, pending-free control state is missing.

## Roadmap

—

## Goals

- A published release carries one consistent final version in its product files.
- The project's control state has no pending local change and matches its published copy after publication.
- The declared control end-to-end run passes both of its scenarios and fails if either post-publication outcome regresses.
- Existing control extraction and acceptance behaviour remains intact.

## Non-Goals

- Changing release version assignment, version numbering policy or the release audit stage
- Changing publication destination features beyond restoring the post-publication state
- Reworking control extraction or the acceptance launch contract beyond restoring finalization behaviour
- Introducing a new client, SDK, Telegram bot or any new product component
- Adding automated checks that read documentation text
- Changing behaviour of the client side of the product or any sibling component
- Adding a new user-facing feature beyond restoring release finalization and its end-to-end protection

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | On control extraction, the end-to-end launch declaration must follow the scenarios into the acceptance repository; end-to-end commands must run from there against an installed engine version rather than the working repository's engine sources; the QA stage logic stays in the engine; the current code must be checked before the change. | Owner decision log, D-077 |
| — | e2e rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and release audit: every scenario has a deterministic verifiable outcome (change the criterion or delete the scenario with justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner decision log, D-122 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Owner decision log, D-123 |

## Functional Requirements

- **FR-1**: Version replacement at publication: When a release is published, every product file of that release that carries the release's internal alpha version carries the final version instead; the final version is the version under which the release is published.
- **FR-2**: Consistent final version: After publication, the release's product files contain no remaining occurrence of the internal alpha version and all carry the same final version; no product file of the release displays a different version.
- **FR-3**: Clean and complete control state: After a release is published, the project's control state has no pending local change and no control change absent from its published copy; the published copy contains the published control state.
- **FR-4**: Publication completes only after finalization: A release is reported as successfully published only when its product files carry the final version and its control state has no pending local change and matches its published copy; a publication that cannot reach both conditions is not reported as complete.
- **FR-5**: Control end-to-end protection: The declared control end-to-end run exercises and asserts both post-publication outcomes — final version replacement in the release's product files and a control state with no pending change that matches its published copy — passes both of its scenarios, and fails when either outcome regresses.

## User Stories

- As the release owner, I want a published release's product files to show the final version everywhere they previously showed the internal alpha version, so that the release is consistent and ready to use.
- As the release owner, I want the control state to have no pending local change and to match its published copy after publication, so that the published release and control state do not diverge.
- As the release owner, I want the declared control end-to-end run to fail when final version replacement or complete control publication regresses, so that this defect cannot return unnoticed.

## Acceptance Criteria

- **AC-1**: Version replacement at publication: In the declared control end-to-end run, after publication every product file of the release that carried the internal alpha version carries the final version instead, and no internal alpha occurrence remains in those product files.
- **AC-2**: Consistent final version: In the same run, all the release's product files show one and the same final version, and no product file of the release shows a different version.
- **AC-3**: Clean and complete control state: In the same run, after publication the control state has no pending local control change and no control change absent from its published copy, and the published copy contains the published control state.
- **AC-4**: Control end-to-end protection: The declared control end-to-end run exits successfully with both of its scenarios passing, and it fails when the final version replacement or a pending-free, complete control state is missing or broken.
- **AC-5**: Publication completes only after finalization: A publication that cannot produce the final version in the release's product files and a control state with no pending local change and matching its published copy is not reported as successfully completed.

## Work Packages

### 1. Published final version in product files
- Version replacement at publication: When a release is published, every product file of that release that carries the release's internal alpha version carries the final version instead; the final version is the version under which the release is published.
- Consistent final version: After publication, the release's product files contain no remaining occurrence of the internal alpha version and all carry the same final version; no product file of the release displays a different version.
- Version replacement at publication: In the declared control end-to-end run, after publication every product file of the release that carried the internal alpha version carries the final version instead, and no internal alpha occurrence remains in those product files.
- Consistent final version: In the same run, all the release's product files show one and the same final version, and no product file of the release shows a different version.

### 2. Complete control state at publication
- Clean and complete control state: After a release is published, the project's control state has no pending local change and no control change absent from its published copy; the published copy contains the published control state.
- Publication completes only after finalization: A release is reported as successfully published only when its product files carry the final version and its control state has no pending local change and matches its published copy; a publication that cannot reach both conditions is not reported as complete.
- Clean and complete control state: In the same run, after publication the control state has no pending local control change and no control change absent from its published copy, and the published copy contains the published control state.
- Publication completes only after finalization: A publication that cannot produce the final version in the release's product files and a control state with no pending local change and matching its published copy is not reported as successfully completed.

### 3. Control end-to-end regression protection
- Control end-to-end protection: The declared control end-to-end run exercises and asserts both post-publication outcomes — final version replacement in the release's product files and a control state with no pending change that matches its published copy — passes both of its scenarios, and fails when either outcome regresses.
- Control end-to-end protection: The declared control end-to-end run exits successfully with both of its scenarios passing, and it fails when the final version replacement or a pending-free, complete control state is missing or broken.

## End-to-end Scope

—

## Scope Boundaries

- Restore release finalization so the published release's product files carry the final version
- Replace the release's internal alpha version with the final version at publication
- Leave the project's control state with no pending local change and matching its published copy after publication
- Restore the declared control end-to-end coverage for the post-publication version and control state
- Keep both declared control end-to-end scenarios passing
- Changing release version assignment, version numbering policy or the release audit stage
- Changing publication destination features beyond restoring the post-publication state
- Reworking control extraction or the acceptance launch contract beyond restoring finalization behaviour
- Introducing a new client, SDK, Telegram bot or any new product component
- Adding automated checks that read documentation text
- Changing behaviour of the client side of the product or any sibling component
- Adding a new user-facing feature beyond restoring release finalization and its end-to-end protection

## Risks

- If finalization is corrected only for a separate control layer and not for a combined layout, one project layout can still publish with a pending control change.
- If the control end-to-end scenario asserts only successful exit and not the post-publication product versions and control state, the regression can pass unnoticed.
- Verification against an isolated published copy may not expose a defect that occurs only with the project's real published destination.
- Replacing the pre-publication version across too broad a set of files may alter unrelated product files or conflict with concurrent release work.
- Concurrent release work may leave unrelated pending changes in the control state; finalization must still leave the control state without pending change and fully published without losing unrelated work.
- Documentation text may carry version labels; adding an automated reader for documentation would violate the project rule.
- Both control scenarios sharing state without reset could make their outcome depend on order.
- This change touches the shared release publication path, so it could regress audit-before-publication ordering or version assignment.

## Open Questions

- None.

## Assumptions

- The release's internal alpha version is its pre-publication version label, and the final version is the version label assigned when the release is published.
- Product files are product code and product metadata in the release's change set; control records and control-layer artifacts are not product files.
- The project's control layer may live separately from product code or together with it; the requirement that its control state has no pending local change and matches its published copy applies in either layout.
- The published copy is the destination the project uses to share its control state; no pending local change means the control state shown locally matches what the published copy contains.
- A release with no product file carrying the internal alpha version still requires the control state to have no pending local change and to match its published copy after publication.
- The declared control end-to-end run can verify the published copy using an isolated local destination without external network access.
- The final version is absent from the release's product files before publication and appears there only through publication finalization.
- The existing release finalization behaviour worked before the regression restored by this task.

## Related Documents

- FORGEL.md
- AGENTS.md
- environment.yaml
- docs/program/decisions.md
- docs/program/state.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — Initial specification for restoring release finalization after the daemon API release.
- 1.1.0 — Added titled work packages and kept requirements and acceptance consistent with the post-publication outcomes.
