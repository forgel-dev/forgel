# Agent Run: Split oversized audit diffs among reviewer subagents and re-verify findings

- Task: `20261218041153_split-oversized-audit-diffs-among-review`
- Status: `done`
- Repository: `main`
- Steps: 34
- Finished: 2026-12-18T04:44:45+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The task specification was an empty blocked stub caused by a requirements-writer model failure; the implementation follows binding decision D-078 and the recorded plan summary.
- The diff is considered fitting when its token count plus the audit prompt fits within the usable context budget derived from the project model config or runtime settings context window.
- Reviewer subagent output is passed to the auditor as evidence with chunk scopes, and the auditor returns the final verdict and findings in the existing audit JSON format.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 34
- Estimated input tokens (all calls): 2289843
- Provider input/output tokens: 2861459 / 38795
- Provider cache hit/miss tokens: 2786944 / 74515
- Estimated prompt at the end: 87812 tokens
- State: not needed

## Specification (`docs/program/specs/20261218041153_split-oversized-audit-diffs-among-review.md`)

# Task Spec: Split oversized audit diffs among reviewer subagents and re-verify findings

## Document Information

| Field | Value |
|-------|-------|
| Feature | Split oversized audit diffs among reviewer subagents and re-verify findings |
| Project | — |
| Task | `20261218041153_split-oversized-audit-diffs-among-review` |
| Plan | `20261218040405_split-oversized-audit-diffs-among-review` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T04:11:53+00:00 |
| Source | Plan `20261218040405_split-oversized-audit-diffs-among-review` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release auditor measures the diff against the model's context limit and audits it directly in a paged window when it fits; otherwise it splits the diff into chunks with stated scopes, hands each chunk to a reviewer subagent with the same task and rules limited to that chunk (chunks may overlap, no once-only rule), aggregates the subagents' findings and re-verifies each concrete finding against the full diff through paged context before returning the audit result, treating subagent output as evidence and not a verdict, while preserving the existing audit prompt rules and audit result format.

**Outcome:** The owner decides this task's scope before it can be implemented.

## Product Intent

—

## User Experience

—

## Roadmap

—

## Goals

- None stated.

## Non-Goals

- None stated.

## User Decisions

| — | No explicit user decisions were recorded in this conversation. | — |

## Functional Requirements

- None stated.

## User Stories

- None stated.

## Acceptance Criteria

- None stated.

## Work Packages

- None stated.

## End-to-end Scope

—

## Scope Boundaries

- None stated.

## Risks

- the requirements writer failed on model call 2: model request failed after 1 attempt(s): HTTP 400; research: read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py

## Open Questions

- None.

## Assumptions

- None stated.

## Related Documents

- `docs/program/decisions.md`

## Revision History

- 1.0.0 — blocked: the specification needs a decision


## Summary

Implemented D-078 for the release audit: the runtime now measures the full diff against the resolved model context limit, keeps the direct paged-context audit when the diff fits, and otherwise splits the diff into chunks with stated scopes (per-file groups or line ranges, with one-line overlap allowed and no once-only restriction). Each chunk is handed to a reviewer subagent using the existing AUDIT_PROMPT rules limited to that chunk, its findings are aggregated as evidence in the auditor's context, and the auditor remains responsible for re-verifying each concrete finding against the full paged diff before returning the unchanged audit result format. Existing manual review_chunk delegation and all audit prompt rules are preserved.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/release_train.py`
- `tests/test_release_train.py`

## Commands

- `["ls", "-la"]` → exit 0
- `["ls", "-la", "src/forgel"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-S", "review_chunk", "--", "src/forgel/release_train.py"]` → exit 0
- `["git", "show", "--stat", "7fff8fc"]` → exit 0
- `["python3", "-c", "from forgel.release_train import AUDIT_PROMPT; from forgel.tokens import count_tokens; print(len(AUDIT_PROMPT), count_tokens(AUDIT_PROMPT), count_tokens(AUDIT_PROMPT, 'gpt-4o'))"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings"]` → exit 0

## Final Test Output

```
.....
----------------------------------------------------------------------
Ran 5 tests in 4.304s

OK

```

## Actions

- bash: git status --porcelain | head -50; echo ---; ls src/forgel | head -80 — Inspect working tree state and source layout
- search_files: D-078|subagent|context limit|split @ src/forgel/release_audit.py — Locate existing audit diff handling and any prior work
- list_files — Inspect repository root to find source layout
- list_files — List the engine source files
- search_files: release_audit @ . — Find the release audit implementation
- run: ['ls', '-la'] — List repository contents directly
- search_files: def .*audit|auditor|AUDIT_ @ src/forgel — Locate audit implementation and prompts
- run: ['ls', '-la', 'src/forgel'] — List engine module files
- read_file: src/forgel/release_train.py — Read imports and audit prompt
- read_file: src/forgel/release_train.py — Read audit prompt building and helpers
- read_file: src/forgel/release_train.py — Read audit_release and paged context handling
- read_file: src/forgel/context_window.py — Read ContextWindow implementation
- search_files: review_chunk|_run_review_subagent|_review_request|audit.*diff|reviewer subagent|context_limit|context limit|context window|max_context|model_context @ tests — Find existing audit delegation and context-limit tests
- search_files: context_limit|context window|context_window|max_tokens|model_context|window_size @ src/forgel — Find model context limit APIs and usage
- read_file: tests/test_release_train.py — Read existing audit delegation tests
- read_file: src/forgel/task_review.py — See how context window limit is resolved for a role
- search_files: def complete|context_window|class ModelClient|supports_tools|tokens @ src/forgel/model.py — Inspect ModelClient capabilities and context accounting
- search_files: def budget_for|class .*Budget|def usage @ src/forgel — Find context budget measurement utility
- search_files: budget_for|context_window @ tests/test_release_train.py — Check audit tests and budget usage
- read_file: src/forgel/session_context.py — Read ContextBudget measurement logic
- read_file: src/forgel/tokens.py — Read token counting helpers
- read_file: src/forgel/release_train.py — Read remainder of audit prompt and setup
- search_files: review_chunk|reviewer subagent|Split oversized|subagent @ docs/program — Check plan and prior task records for this feature
- run: ['git', 'log', '--oneline', '-8'] — Identify latest commits and whether prior code exists
- run: ['git', 'status', '--short'] — Check for uncommitted changes from prior attempt
- run: ['git', 'log', '--oneline', '-S', 'review_chunk', '--', 'src/forgel/release_train.py'] — Check whether subagent delegation was added by an earlier task
- run: ["git", "log", "--oneline", "-5", "--", "src/forgel/release_train.py"] — See recent changes to the audit module
- read_file: docs/program/plans/20261218040405_split-oversized-audit-diffs-among-review.md — Read plan note for intended scope
- run: ['git', 'show', '--stat', '7fff8fc'] — See what earlier delegation commit covered
- search_files: from \.project_config|load_project_config|budget_for|from \.session_context|from \.tokens @ src/forgel/task_review.py — See imports used for context window resolution
- search_files: count_tokens|budget_for|load_project_config|ConfigError @ src/forgel/release_train.py — Check existing imports in release_train
- read_file: tests/test_release_train.py — Read test setup and ScriptedModelClient usage
- read_file: tests/test_release_train.py — Read release test helpers and repository setup
- search_files: class ScriptedModelClient @ src/forgel/model.py — Find scripted client behavior
- read_file: src/forgel/model.py — Read ScriptedModelClient implementation
- read_file: src/forgel/config.py — Check settings context_window defaults
- run: ['python3', '-c', "from forgel.release_train import AUDIT_PROMPT; from forgel.tokens import count_tokens; print(len(AUDIT_PROMPT), count_tokens(AUDIT_PROMPT), count_tokens(AUDIT_PROMPT, 'gpt-4o'))"] — Measure audit prompt size in tokens for chunk budgeting
- search_files: forgel\.toml @ src/forgel/projects.py — Check whether project creation writes model config
- search_files: def load_project_config @ src/forgel/project_config.py — Check config loading behavior when file missing
- run: ["python3", "-c", "import tempfile, pathlib; from forgel.config import Settings; from forgel.projects import create_project; from forgel.ledger import Ledger; from forgel.layout import ProjectLayout; from forgel.project_config import load_project_config; from pathlib import Path; root=Path('.').resolve(); d=tempfile.mkdtemp(); s=Settings(home=Path(d), registry_path=root/'registry/recipes.json', templates_path=root/'src/forgel/templates', jurisdiction_path=root/'jurisdiction', qa_runtime='local'); l=Ledger(s.db_path); pid=create_project(s,l,'x','b',mode='brownfield'); p=l.get_project(pid); lay=ProjectLayout.detect(p['workspace']); print(lay.control); print((lay.control/'forgel.toml').exists()); print(load_project_config(lay.control)); l.close()"] — Verify test layout has no project model config
- read_file: src/forgel/project_config.py — Read config loader fallback behavior
- search_files: def create_project|render_project_config|write_config|forgel\.toml @ src/forgel/projects.py — See if project creation writes forge config
- search_files: create_project\( @ src/forgel/projects.py — Locate project creation implementation
- read_file: src/forgel/projects.py — Read project creation to confirm no model config file
- edit_file: src/forgel/release_train.py — Import context budget and token counting for measuring the audit diff
- edit_file: src/forgel/release_train.py — Add diff measurement, chunk splitting, subagent prompts and evidence aggregation
- read_file: src/forgel/release_train.py — Locate audit_release window and loop after edits
- edit_file: src/forgel/release_train.py — Measure the diff against the model context limit and run subagents when it does not fit
- search_files: project_model_name\(layout\.control\) @ src/forgel/release_train.py — Find model name calls in audit loop
- edit_file: src/forgel/release_train.py — Reuse the resolved model name in the audit loop
- search_files: DEFAULT_MODEL = @ src/forgel/model.py — Know default model name for token counting in tests
- search_files: def profile_for|DEFAULT_PROFILE|profile_id @ src/forgel/model_profiles.py — Check default profile tokenizer behavior
- edit_file: tests/test_release_train.py — Import dataclass replace for small context window tests
- edit_file: tests/test_release_train.py — Resolve the model name used for token counting in tests
- edit_file: tests/test_release_train.py — Import split helpers and token counter for audit splitting tests
- edit_file: tests/test_release_train.py — Add tests for automatic chunking, direct paged audit and overlapping line splits
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits', 'tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks', 'tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings'] — Run new audit splitting tests and existing delegation test
- read_file: Makefile — Check lint target and conventions
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint target
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — Run the changed release train test module
- search_files: review_chunk|reviewer subagent|context limit|paged @ docs — Check whether audit documentation needs alignment
- run: ['git', 'diff', '--stat'] — List product files changed in this task
