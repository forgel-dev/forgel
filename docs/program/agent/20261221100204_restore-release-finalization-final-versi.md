# Agent Run: Restore release finalization: final version in product files and a clean, pushed control repository

- Task: `20261221100204_restore-release-finalization-final-versi`
- Status: `done`
- Repository: `main`
- Steps: 100
- Finished: 2026-12-21T13:37:17+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 100
- Estimated input tokens (all calls): 11336961
- Provider input/output tokens: 13931525 / 91149
- Provider cache hit/miss tokens: 13593344 / 338181
- Estimated prompt at the end: 134495 tokens
- State: not needed

## Specification (`docs/program/specs/20261221100204_restore-release-finalization-final-versi.md`)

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


## Summary

Addressed the reviewer feedback on release finalization. In `finalize_release`, `control_problem` is now initialized before the control finalizer block, and the post-push check starts from an empty `problem` supplied only by the `_push_repo` result and `_control_state_problem`, so publication is reported complete only with a clean, pushed control state. Strengthened the post-push unit tests to assert the completed release record (tagged, no detail, no retry time, cleared control push, clean worktree, remote tip equal, published release record complete) and the failed control push record (incomplete status, reason, retry time, failed control push record), and added a unit test covering the release-train control-push retry path for both the incomplete and completed outcomes. Verified with the task unit tests, the full `tests.test_release_train` module (142 tests), and the declared control end-to-end run (both scenarios pass).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/git_ops.py`
- `src/forgel/release_train.py`
- `tests/e2e/run_control_e2e.py`
- `tests/test_release_train.py`

## Commands

- `["ls", "-la", "tests"]` → exit 0
- `["ls", "-la", "tests/e2e"]` → exit 0
- `["python3", "tests/e2e/run_control_e2e.py"]` → exit 1
- `["python3", "-c", "import subprocess; p='/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-yrbs1cay/probe-program'; print(subprocess.run(['git','status','--porcelain','-uall'],cwd=p,capture_output=True,text=True).stdout); print(subprocess.run(['git','log','--oneline','-5'],cwd=p,capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_prerelease"]` → exit 0
- `["python3", "-c", "import subprocess; p='/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-yrbs1cay/probe-program'; print(subprocess.run(['git','ls-tree','-r','--name-only','HEAD','docs/program/releases'],cwd=p,capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess; p='/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-yrbs1cay/probe-program'; print(subprocess.run(['git','show','HEAD:docs/program/releases/20261221104906423516_add-a-greeting/release.json'],cwd=p,capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess; p='/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-yrbs1cay/probe-program'; print(subprocess.run(['git','diff','--','docs/program/releases'],cwd=p,capture_output=True,text=True).stdout)"]` → exit 0
- `["cat", "environment.yaml"]` → exit 0
- `["python3", "-c", "import re; from pathlib import Path; print('ok')"]` → exit 0
- `["python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_prerelease", "tests.test_git_ops"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "tests.test_release_version_timing"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_runtime_ops"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_e2e_layout"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication"]` → exit 0
- `["git", "status", "--porcelain", "-uall"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["git", "show", "--stat", "HEAD"]` → exit 0
- `["git", "log", "--oneline", "-5", "--", "src/forgel/release_train.py"]` → exit 0
- `["git", "diff", "HEAD", "--", "src/forgel/release_train.py", "src/forgel/git_ops.py", "tests/test_release_train.py", "tests/e2e/run_control_e2e.py"]` → exit 2
- `["git", "show", "--stat", "47242ec2"]` → exit 0
- `["git", "branch", "--contains", "47242ec2"]` → exit 0
- `["git", "show", "47242ec2", "--", "src/forgel/release_train.py"]` → exit 0
- `["git", "show", "47242ec2", "--", "tests/test_release_train.py"]` → exit 0
- `["git", "show", "47242ec2^:src/forgel/release_train.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete"]` → exit 0

## Final Test Output

```
running tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing (1.590s)
FORGEL_TEST_EVENT {"duration": 1.589737, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains (1.073s)
FORGEL_TEST_EVENT {"duration": 1.073178, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository (2.008s)
FORGEL_TEST_EVENT {"duration": 2.00755, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication (3.013s)
FORGEL_TEST_EVENT {"duration": 3.013027, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete (2.904s)
FORGEL_TEST_EVENT {"duration": 2.903565, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_finish"}

----------------------------------------------------------------------
Ran 5 tests in 10.589s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 5, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: def finalize_release|control_problem|_push_repo|_control_state_problem @ src/forgel/release_train.py — Inspect finalize_release and the control_problem reference from the reviewer feedback
- search_files: def test_publication_finishes_with_a_clean_pushed_control_repository|def test_a_failed_control_push_does_not_report_publication|def test_publication_replaces_internal_versions|def test_publication_is_refused @ tests/test_release_train.py — Locate the tests added by the previous attempt for the post-push path
- read_file: src/forgel/release_train.py — Read finalize_release to fix the undefined control_problem reference
- read_file: tests/test_release_train.py — Read the added tests to extend coverage for the post-push path
- read_file: src/forgel/release_train.py — Inspect the second release finalization path around lines 5934-5974
- bash: git diff --stat && git status --porcelain -uall — See which files the previous attempt changed and whether work is present
- run: ['git', 'status', '--porcelain', '-uall'] — Check which files the previous attempt changed
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing', 'tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains', 'tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository', 'tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication'] — Run the task's unit tests to see the current failure
- run: ['git', 'log', '--oneline', '-8'] — See recent commits to understand what the previous attempt already committed
- run: ['git', 'show', '--stat', 'HEAD'] — Check whether the previous attempt's changes are already committed
- run: ['git', 'log', '--oneline', '-5', '--', 'src/forgel/release_train.py'] — Find which commit contains the previous attempt's release_train changes
- run: ['git', 'diff', 'HEAD', '--', 'src/forgel/release_train.py', 'src/forgel/git_ops.py', 'tests/test_release_train.py', 'tests/e2e/run_control_e2e.py'] — Check whether previous attempt changes are uncommitted or already in HEAD
- run: ['git', 'show', '--stat', '47242ec2'] — Inspect what the previous attempt committed
- run: ['git', 'branch', '--contains', '47242ec2'] — Check whether the previous attempt commit is on the current branch
- search_files: control_problem @ . — Find every reference to control_problem across the repository
- run: ['git', 'show', '47242ec2', '--', 'src/forgel/release_train.py'] — Read the exact release_train diff the reviewer examined
- search_files: control_push|_finish_control_push|_retry_tagged_release @ tests/test_release_train.py — See existing coverage of the post-push control path in tests
- read_file: src/forgel/release_train.py — Read the process_releases retry path that runs after a failed control push
- search_files: def action @ src/forgel/activity.py — Check whether activity.action can suppress an exception from the control finalizer body
- run: ['git', 'show', '47242ec2', '--', 'tests/test_release_train.py'] — Check the exact tests added by the previous attempt
- run: ["git", "show", "47242ec2^:src/forgel/release_train.py"] — Inspect the parent version to check whether control_problem was defined there
- run: ['git', 'show', '47242ec2^:src/forgel/release_train.py'] — Check whether control_problem was defined before the previous attempt's change
- read_file: src/forgel/activity.py — Check whether activity.action can suppress exceptions and leave control_problem unbound
- read_file: tests/e2e/run_control_e2e.py — Review the current control e2e scenario assertions
- read_file: tests/test_release_train.py — Read test helpers _release and _audited before extending post-push coverage
- edit_file: src/forgel/release_train.py — Ensure control_problem is always defined before the control finalizer block
- edit_file: src/forgel/release_train.py — Start the post-push problem from empty and let the push result and control state check supply it
- edit_file: tests/test_release_train.py — Assert the completed post-push path records a clean, pushed, complete release
- edit_file: tests/test_release_train.py — Cover the train path that retries the control push after incomplete publication
- search_files: from forgel.release_train import|save_release @ tests/test_release_train.py — Check that save_release is imported in the test module
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing', 'tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains', 'tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository', 'tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication', 'tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete'] — Run the task tests including the new post-push retry path test
- search_files: def commit_control|def release_control_paths @ src/forgel/tasks.py — Check what commit_control commits so the retry test makes a real push
- search_files: def _audited|def _release\( @ tests/test_release_train.py — Read the _release and _audited helpers used by the new test
- read_file: src/forgel/tasks.py — Read commit_control and release_control_paths
- read_file: tests/test_release_train.py — Read the _release and _audited helpers
- edit_file: tests/test_release_train.py — Make the retry test exercise a real pending control commit and a completed push
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete'] — Run the new control push retry path test
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — Run the release train unit test module to check for regressions
- run: ['python3', 'tests/e2e/run_control_e2e.py'] — Verify the declared control end-to-end run still passes after the change
- read_file: src/forgel/release_train.py — Review the final edited finalize_release control path
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing', 'tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains', 'tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository', 'tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication', 'tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete'] — Verify the final task test command passes
