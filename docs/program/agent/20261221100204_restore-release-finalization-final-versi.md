# Agent Run: Restore release finalization: final version in product files and a clean, pushed control repository

- Task: `20261221100204_restore-release-finalization-final-versi`
- Status: `done`
- Repository: `main`
- Steps: 74
- Finished: 2026-12-21T11:00:00+00:00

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
- Model calls: 74
- Estimated input tokens (all calls): 9301865
- Provider input/output tokens: 11516837 / 68250
- Provider cache hit/miss tokens: 11306496 / 210341
- Estimated prompt at the end: 213574 tokens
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

Restored release finalization so publication replaces internal alpha versions with the final version and finishes only with a clean, fully published control state. finalize_release now runs version finalization before publishing (covering direct finalize operations too), refuses publication while any internal alpha remains, verifies the control worktree has no pending change and matches its published branch tip after push, and marks a publication with an incomplete control push as not complete/retryable instead of reporting it as published. Also added the published-branch lookup helper and repaired control push retry paths so they do not leave pending control changes. Strengthened the declared control end-to-end scenario with the missing audit-gate and control-finalizer answers and with assertions for exact final tags, no alpha in product files, one consistent final version, clean control state, published copy matching local control state, and a release record showing complete finalized publication. Added four unit tests for direct version finalization, refusal on remaining alpha, clean/pushed control completion, and failed control push reporting/retry.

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

## Final Test Output

```
running tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing (1.401s)
FORGEL_TEST_EVENT {"duration": 1.400989, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains (0.910s)
FORGEL_TEST_EVENT {"duration": 0.910421, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository (2.257s)
FORGEL_TEST_EVENT {"duration": 2.257175, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication (2.987s)
FORGEL_TEST_EVENT {"duration": 2.987299, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_finish"}

----------------------------------------------------------------------
Ran 4 tests in 7.558s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 4, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: alpha\.|finaliz|internal alpha|final_version|alpha_version @ src/forgel
- list_files — Find declared control end-to-end tests
- bash: ls -la tests; ls -la tests/e2e 2>/dev/null; cat .forgelpaths — Inspect test and e2e layout
- read_file: src/forgel/prerelease.py
- run: ['ls', '-la', 'tests'] — List tests directory
- run: ['ls', '-la', 'tests/e2e'] — List e2e tests directory
- read_file: src/forgel/release_train.py
- search_files: finaliz|alpha|publish|control_path|push @ tests/e2e/run_control_e2e.py
- read_file: tests/e2e/run_control_e2e.py
- read_file: src/forgel/release_train.py
- search_files: finalize_versions|versions_finalized|version_replacements @ src/forgel
- read_file: src/forgel/release_train.py
- read_file: tests/e2e/run_control_e2e.py
- run: ['python3', 'tests/e2e/run_control_e2e.py'] — Reproduce current control e2e failures
- read_file: src/forgel/prerelease.py
- run: ['python3', '-c', "from pathlib import Path; p=Path('/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-yrbs1cay'); print((p/'code'/'pyproject.toml').read_text()); print('---control status'); import subprocess; print(subprocess.run(['git','status','--porcelain','-uall'],cwd=p/'probe-program',capture_output=True,text=True).stdout); print('---control log'); print(subprocess.run(['git','log','--oneline','-5'],cwd=p/'probe-program',capture_output=True,text=True).stdout); print('---origin log'); print(subprocess.run(['git','log','--oneline','-5','main'],cwd=p/'program-origin.git',capture_output=True,text=True).stdout)"] — Inspect fixture state after failed e2e scenario
- run: ['python3', '-c', "from pathlib import Path; p=Path('/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-yrbs1cay'); import re; [print(f.relative_to(p), f.read_text()[:2000]) for f in sorted((p/'probe-program').rglob('*.json')) if 'release' in str(f).lower() or 'release' in f.name]"] — Find release record in fixture
- read_file: tests/test_prerelease.py
- search_files: process_releases|finalize_versions|finalize_release @ src/forgel/daemon.py
- search_files: def run_once|process_releases\( @ src/forgel
- read_file: src/forgel/daemon.py
- read_file: tests/test_release_version_timing.py
- search_files: versions_finalized|finalize_versions|final_version @ tests
- search_files: def audit_release|verdict_gate|audit verdict @ src/forgel
- read_file: src/forgel/release_train.py
- run: ['python3', '-c', "import subprocess; p='/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-yrbs1cay/probe-program'; print(subprocess.run(['git','status','--porcelain','-uall'],cwd=p,capture_output=True,text=True).stdout); print(subprocess.run(['git','log','--oneline','-5'],cwd=p,capture_output=True,text=True).stdout)"] — Check control repo status in failed fixture
- run: ['python3', '-m', 'unittest', 'tests.test_prerelease'] — Run prerelease unit tests
- run: ['python3', '-c', "import subprocess; p='/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-yrbs1cay/probe-program'; print(subprocess.run(['git','ls-tree','-r','--name-only','HEAD','docs/program/releases'],cwd=p,capture_output=True,text=True).stdout)"] — List release control files in fixture
- run: ['python3', '-c', "import subprocess; p='/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-yrbs1cay/probe-program'; print(subprocess.run(['git','show','HEAD:docs/program/releases/20261221104906423516_add-a-greeting/release.json'],cwd=p,capture_output=True,text=True).stdout)"] — Read committed release record from fixture
- run: ['python3', '-c', "import subprocess; p='/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-yrbs1cay/probe-program'; print(subprocess.run(['git','diff','--','docs/program/releases'],cwd=p,capture_output=True,text=True).stdout)"] — Inspect pending release record changes in fixture
- search_files: class ScriptedModelClient @ src/forgel/model.py
- search_files: no response left|answers_local|ScriptedModelClient @ src/forgel/model.py
- read_file: src/forgel/model.py
- read_file: src/forgel/release_train.py
- search_files: the audit could not run @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: finalize_release|_finalize_control_repo|control finalizer|uncommitted control|control_push @ tests/test_release_train.py
- search_files: def release_control_paths|def commit_control @ src/forgel/tasks.py
- read_file: tests/test_release_train.py
- read_file: src/forgel/tasks.py
- read_file: src/forgel/daemon.py
- read_file: tests/test_release_train.py
- search_files: release_finalize @ src/forgel
- search_files: finalize_versions|versions_finalized @ src/forgel/runtime_ops.py
- search_files: finalize_release\( @ src/forgel
- read_file: src/forgel/runtime_ops.py
- search_files: control_push @ src/forgel
- search_files: def _push_repo|def push\(|def push_tag|def status_paths|def is_clean|def head_sha @ src/forgel
- search_files: def push|def status_paths|def head_sha|def current_branch|def origin_url @ src/forgel/git_ops.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/git_ops.py
- read_file: src/forgel/git_ops.py
- search_files: ls-remote|rev-parse|remote|tracking|origin/ @ src/forgel/git_ops.py
- search_files: is_dirty|status_paths\(control\)|control_push|ls-remote @ src/forgel
- read_file: src/forgel/layout.py
- search_files: def create_project @ src/forgel/projects.py
- read_file: src/forgel/projects.py
- search_files: def commit_all @ src/forgel/git_ops.py
- read_file: src/forgel/git_ops.py
- search_files: commit_control\( @ src/forgel
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/coding_agent.py
- search_files: def _repo_path|def _task_path @ src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- search_files: control @ tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: src/forgel/git_ops.py
- run: ['cat', 'environment.yaml'] — Inspect declared e2e commands and scenarios
- search_files: run_control_e2e|control_extraction|acceptance_e2e @ .
- read_file: tests/test_e2e.py
- search_files: FINALIZER|GATE_AGREE|replacements|versions_finalized|alpha\. @ tests/e2e/run_release_session_e2e.py
- search_files: finalize_release|finalize_versions|versions_finalized @ tests
- search_files: def write_version|def read_version|def write_paths|def tag_ref_paths @ src/forgel/presets.py
- read_file: src/forgel/presets.py
- read_file: src/forgel/presets.py
- read_file: tests/e2e/run_control_e2e.py
- run: ['python3', '-c', "import re; from pathlib import Path; print('ok')"] — Check ability to run simple python invocation
- read_file: src/forgel/release_train.py
- edit_file: src/forgel/git_ops.py — Add helper to read the published branch commit for control-state verification
- edit_file: src/forgel/release_train.py — Verify the control worktree is clean and its published branch matches local
- read_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py — Finalize product versions and refuse publication while internal alphas remain
- edit_file: src/forgel/release_train.py — Report publication complete only after the control state is clean and pushed
- read_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py — Keep the control clean and published after a provider release retry
- read_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py — Share the retry of a failed control push without leaving the control dirty
- edit_file: src/forgel/release_train.py — Retry a failed control push through the clean, verified helper
- edit_file: src/forgel/release_train.py — Leave no pending control change after a provider release retry
- edit_file: src/forgel/release_train.py — Simplify the incomplete-publication status assignment
- edit_file: tests/e2e/run_control_e2e.py — Use a version pattern for the consistent-final-version check
- edit_file: tests/e2e/run_control_e2e.py — Read the planned release id for the control finalizer answer and checks
- edit_file: tests/e2e/run_control_e2e.py — Supply the audit verdict gate answer and the control-record finalizer decision
- read_file: tests/e2e/run_control_e2e.py
- edit_file: tests/e2e/run_control_e2e.py — Use the gate answer and dynamic control-finalizer decision in the scenario
- edit_file: tests/e2e/run_control_e2e.py — Assert final version consistency and a clean, published control state
- run: ['python3', 'tests/e2e/run_control_e2e.py'] — Run the control e2e after restoring finalization
- search_files: def _prepend_changelog @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- edit_file: tests/test_release_train.py — Add unit tests for version finalization and control-state completion at publication
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing', 'tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains', 'tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository', 'tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication'] — Run the new release finalization unit tests
- edit_file: tests/test_release_train.py — Show the release failure detail in the test assertion
- edit_file: tests/test_release_train.py — Show the retry failure detail in the test assertion
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository'] — See why the control finalization failed
- edit_file: tests/test_release_train.py — Let the control finalizer test decide exactly the dirty control files
- edit_file: tests/test_release_train.py — Use the shared control finalizer decision client in the clean control test
- edit_file: tests/test_release_train.py — Use the shared control finalizer decision client in the push failure test
- edit_file: tests/test_release_train.py — Use the shared control finalizer decision client on the retry
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing', 'tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains', 'tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository', 'tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication'] — Verify the new release finalization tests pass
- search_files: linked|combined|is_combined @ tests/test_release_train.py
- search_files: combined|linked @ tests/test_release_version_timing.py
- run: ['python3', '-m', 'unittest', 'tests.test_prerelease', 'tests.test_git_ops'] — Check prerelease and git helper tests still pass
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository', 'tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files', 'tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation', 'tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes', 'tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both', 'tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release', 'tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused'] — Check existing publication behaviour remains intact
- run: ['python3', '-m', 'unittest', 'tests.test_e2e', 'tests.test_release_version_timing'] — Check e2e driver tests and release version timing still pass
- run: ['python3', '-m', 'unittest', 'tests.test_runtime_ops'] — Check runtime release finalize operation remains compatible
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', 'tests.test_e2e_layout'] — Check the e2e driver changes keep the test-environment and layout gates green
- search_files: _push_repo|control_push|remote_branch_sha|_control_state_problem @ tests
- search_files: finalize_release\( @ tests
- read_file: tests/test_release_train.py
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — Check the whole release-train suite after the finalization changes
