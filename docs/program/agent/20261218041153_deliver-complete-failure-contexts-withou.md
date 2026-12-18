# Agent Run: Deliver complete failure contexts without tail truncation

- Task: `20261218041153_deliver-complete-failure-contexts-withou`
- Status: `done`
- Repository: `main`
- Steps: 105
- Finished: 2026-12-18T04:23:32+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The QA failure message keeps its existing whitespace normalization while removing the length cut; failure contexts of ordinary size therefore keep the same content as before.
- The QA and review report artifact paths in the controlling agent context were corrected so those already-declared report items are actually delivered; the agent report path is unchanged.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 105
- Estimated input tokens (all calls): 33016920
- Provider input/output tokens: 36925724 / 71383
- Provider cache hit/miss tokens: 36302976 / 622748
- Estimated prompt at the end: 611835 tokens
- State: not needed

## Specification (`docs/program/specs/20261218041153_deliver-complete-failure-contexts-withou.md`)

# Task Spec: Deliver complete failure contexts without tail truncation

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver complete failure contexts without tail truncation |
| Project | — |
| Task | `20261218041153_deliver-complete-failure-contexts-withou` |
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

Failure contexts passed to the roles that reason about a failed piece of work are shortened at their end: the QA output, the output of a failed test run and the text of a respec issue each arrive with their tail cut off. A role therefore reasons from a partial picture and can miss the very end of a failure, which is usually where the decisive message sits.

**Outcome:** Every failure context that reaches a role carries the whole QA output, the whole output of the failed test run and the whole respec issue, with nothing removed from their ends and with no length bound shortening them while the failure context is assembled. Long texts arrive with their final characters intact, and a return of the tail shortening is reported by the studio's own verification instead of passing silently. Failure contexts of ordinary size and the roles that receive them behave as before.

## Product Intent

The owner identified tail truncation of failure contexts as a defect that hides the end of a failure. The studio's working roles must reason from the complete failure picture: full text reaches them, and a long-context proof keeps it that way. The deferred follow-up recorded as a binding decision is now handed to work as recorded.

## User Experience

When work fails and the roles that reason about the failure look at it, they see the whole QA output, the whole failed test output and the whole respec issue, including the last lines. A regression that cuts those endings is reported by the studio's verification rather than being read silently as a partial failure.

## Roadmap

—

## Goals

- No part of a QA output, a failed test output or a respec issue is cut off at its end when a failure context is assembled.
- The ending of a long failure text demonstrably arrives at the role that reads it.
- A return of the tail cut is reported by the studio's own verification rather than passing silently.
- Failure contexts of ordinary size, and the roles that receive them, behave as before.

## Non-Goals

- Changing the audit prompt rules or the audit result format
- Changing which roles receive failure contexts or when they receive them
- Changing what a role does with a failure once the complete text is present
- Changing how very large contexts are handled beyond removing the tail cuts on failure texts
- Adding new failure-context surfaces beyond the three named texts
- Changing the interactive client or any declared end-to-end scenario

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Tail truncation of failure contexts — QA output, failed test output and respec issue — must be removed so full text reaches the roles that read it, and long-context proofs must verify that the tail reaches them. | Product decision log D-080 (owner's follow-up list, item 5d) |
| — | The four items under item 5, including the removal of failure-context tail truncation, are deferred follow-ups now handed to work as recorded. | Product decision log D-081 |

## Functional Requirements

- **FR-1**: When a failure context is assembled for a role that reasons about a failure, the QA output it carries arrives complete: no characters are removed from its end.
- **FR-2**: When a failure context is assembled, the output of the failed test run arrives complete: no characters are removed from its end.
- **FR-3**: When a failure context is assembled from a respec issue, the text of that issue arrives complete: no characters are removed from its end.
- **FR-4**: No length bound applied while a failure context is assembled shortens any of the three texts, including when a single failure context carries all three at once.
- **FR-5**: A failure text long enough that its ending lies far beyond any bound that used to cut it still arrives in full to the role that reads it: the last characters of the text are present in what that role receives.
- **FR-6**: A return of tail shortening on any of the three texts before it reaches the reading role is reported by the studio's verification, not passed over silently.
- **FR-7**: Failure contexts of ordinary size deliver the same content to the reading roles as before, in the same situations, with the same surrounding context.

## User Stories

- As the owner, I want the roles that reason about a failure to read the whole QA output so that the decisive last lines are never hidden from them.
- As the owner, I want the whole output of a failed test run to reach the reading role so that a failure message at the end of a long log is visible.
- As the owner, I want the whole respec issue to reach the reading role so that a reworked task is understood from the complete correction, not a clipped one.
- As the owner, I want a long failure text to arrive with its ending visible to the reading role so that the defect cannot quietly return.

## Acceptance Criteria

- **AC-1**: A failure context built from a QA output of at least twelve thousand characters delivers every character to the role that reads it, with the final characters present and unchanged.
- **AC-2**: A failure context built from a failed test output of at least twelve thousand characters delivers every character to the role that reads it, with the final characters present and unchanged.
- **AC-3**: A failure context built from a respec issue of at least twelve thousand characters delivers every character of that issue to the role that reads it, with the final characters present and unchanged.
- **AC-4**: A failure context carrying a long QA output, a long failed test output and a long respec issue at the same time delivers all three in full, with the ending of each one present.
- **AC-5**: A long failure text whose ending carries a distinct marker arrives at the reading role with that marker present, proving the tail arrives rather than being cut.
- **AC-6**: When the ending of a QA output, a failed test output or a respec issue is removed before delivery, the studio's verification reports the defect instead of passing.
- **AC-7**: Failure contexts of ordinary size deliver content identical to what was delivered before this change, in the same situations and with the same surrounding context.
- **AC-8**: The instruction text of the roles that read failure contexts gains no concrete failure scenario, incident or named example from this change; this point is judged by review.

## Work Packages

### 1. Complete failure texts delivered to the reading roles
- When a failure context is assembled for a role that reasons about a failure, the QA output it carries arrives complete: no characters are removed from its end.
- When a failure context is assembled, the output of the failed test run arrives complete: no characters are removed from its end.
- When a failure context is assembled from a respec issue, the text of that issue arrives complete: no characters are removed from its end.
- No length bound applied while a failure context is assembled shortens any of the three texts, including when a single failure context carries all three at once.
- A failure context built from a QA output of at least twelve thousand characters delivers every character to the role that reads it, with the final characters present and unchanged.
- A failure context built from a failed test output of at least twelve thousand characters delivers every character to the role that reads it, with the final characters present and unchanged.
- A failure context built from a respec issue of at least twelve thousand characters delivers every character of that issue to the role that reads it, with the final characters present and unchanged.
- A failure context carrying a long QA output, a long failed test output and a long respec issue at the same time delivers all three in full, with the ending of each one present.

### 2. Long-context proof of the tail and unchanged ordinary behaviour
- A failure text long enough that its ending lies far beyond any bound that used to cut it still arrives in full to the role that reads it: the last characters of the text are present in what that role receives.
- A return of tail shortening on any of the three texts before it reaches the reading role is reported by the studio's verification, not passed over silently.
- Failure contexts of ordinary size deliver the same content to the reading roles as before, in the same situations, with the same surrounding context.
- A long failure text whose ending carries a distinct marker arrives at the reading role with that marker present, proving the tail arrives rather than being cut.
- When the ending of a QA output, a failed test output or a respec issue is removed before delivery, the studio's verification reports the defect instead of passing.
- Failure contexts of ordinary size deliver content identical to what was delivered before this change, in the same situations and with the same surrounding context.
- The instruction text of the roles that read failure contexts gains no concrete failure scenario, incident or named example from this change; this point is judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Failure contexts assembled for roles that reason about a failure: the QA output, the output of the failed test run and the text of a respec issue
- Removal of any length-driven cut applied at the end of those texts while a failure context is assembled
- A long-context proof that the ending of a long failure text arrives at the role that reads it, and that a return of the cut is reported
- Keeping failure contexts of ordinary size and the situations in which roles receive them unchanged
- Changing the audit prompt rules or the audit result format
- Changing which roles receive failure contexts or when they receive them
- Changing what a role does with a failure once the complete text is present
- Changing how very large contexts are handled beyond removing the tail cuts on failure texts
- Adding new failure-context surfaces beyond the three named texts
- Changing the interactive client or any declared end-to-end scenario

## Risks

- Failure contexts may be assembled in more than one situation; a missed situation would keep the tail cut while ordinary cases look correct.
- Removing the cuts makes failure contexts noticeably larger, so full delivery must still succeed when a long failure text is handed to a model with limited capacity.
- Existing expectations may encode the shortened form of a failure text; their premise must be corrected rather than weakened, since weakening verification is forbidden.
- A long-text sample that is not real failure output would make the proof hollow and would be rejected at review.

## Open Questions

- None.

## Assumptions

- The roles that receive failure contexts are the same ones that already receive the QA output, the failed test output and the respec issue; none is added or removed.
- Complete text means the content of the text is preserved exactly; any removal of characters at the end counts as a truncation.
- What arrives for the respec issue is the issue text as recorded when the rework was requested.
- The long-context proof uses real failure output, not documentation text, because automated checks that read documentation text are forbidden by the studio's recorded rules.
- Where a failure context grows very large, the existing handling of large contexts continues to apply; removing the tail cut does not introduce a new shortening of failure texts.
- The three texts keep their existing order and surrounding context inside the failure context.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification of the complete failure context task
- 1.1.0 — work packages grouped with integer indices; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions
- 1.2.0 — remaining implementation wording removed from constraints and risks


## Summary

Removed remaining tail truncation on the three failure-context texts and added long-context regression tests.

Changes:
- QA failure messages no longer cut the failing check's output at 1,200 characters (both ordinary and skipped-e2e branches).
- The coding agent stores the final test output without the stale 6,000-character cap.
- The outcome-explainer context now carries the complete QA report and complete failed test output, and the release explanation keeps the recorded failure message whole.
- The controlling agent's task context now resolves the QA and review report artifacts under their real names (the previous suffix construction looked for `.qa.md.md` / `.review.md.md`), and transcript evidence in the failure context is no longer clipped per field.
- Added unit tests with 12,000-character texts and distinct tail markers covering QA output, failed test output, respec issue, all three together across context pages, and ordinary-size behavior.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/coding_agent.py`
- `src/forgel/console.py`
- `src/forgel/controller.py`
- `src/forgel/task_qa.py`
- `tests/test_console.py`
- `tests/test_controller.py`
- `tests/test_runtime_ops.py`
- `tests/test_task_qa.py`

## Commands

- `["grep", "-rnE", "\\[-[0-9_]+:\\]|\\[:[0-9_]+\\]|\\[:1_?[0-9]{3}\\]|text\\[|output\\[", "src/forgel"]` → exit 0
- `["grep", "-rn", "MAX_OUTPUT", "src/forgel"]` → exit 0
- `["grep", "-rn", "requested_changes\\|current_spec\\|qa_report\\|\\.qa\\.md\\|qa\\b", "src/forgel/specs.py", "src/forgel/planner.py", "src/forgel/release_train.py", "src/forgel/task_qa.py"]` → exit 0
- `["grep", "-rn", "D-080\\|tail trunc\\|failure context\\|respec issue", "docs", "PLAN.md", "CHANGELOG.md"]` → exit 0
- `["grep", "-rn", "QA output\\|failed test\\|respec issue\\|-3000\\|-4000\\|\\[-2_000:\\]\\|\\[-4_000:\\]", "src", "tests"]` → exit 0
- `["grep", "-rn", "failure", "src/forgel/release_audit.py"]` → exit 2
- `["grep", "-rn", "\\.qa\\.md\\|qa_report\\|respec\\|failure", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-rn", "\\.qa\\.md\\|qa_report\\|test_output\\|respec_issue\\|requested_changes", "src/forgel"]` → exit 0
- `["grep", "-rn", "QA output\\|qa output\\|Failed test\\|failed test output\\|test output\\|Test output\\|respec issue\\|Respec issue", "src/forgel"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_beyond_its_bound_says_so", "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "-v"]` → exit 0
- `["grep", "-rn", "tail", "src/forgel"]` → exit 0
- `["grep", "-rn", "MAX_.*CHARS\\|MAX_.*OUTPUT\\|MAX_.*OBSERVATION", "src/forgel"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["grep", "-rn", "failure context\\|failure_context\\|failed test\\|qa output\\|respec issue", "src/forgel"]` → exit 0
- `["grep", "-rn", "_cap_output\\|_cap_observation\\|_prompt_observation\\|output truncated\\|truncated\\|failure context\\|respec issue\\|long-context\\|long context", "tests/test_coding_agent.py", "tests/test_controller.py", "tests/test_task_review.py", "tests/test_task_qa.py", "tests/test_specs.py", "tests/test_planner.py"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["grep", "-rn", "12000\\|12_000\\|MARKER\\|marker\\|tail\\|complete", "tests/test_task_qa.py", "tests/test_task_review.py", "tests/test_specs.py", "tests/test_controller.py", "tests/test_protocol.py"]` → exit 0
- `["grep", "-rn", "retry\\|previous attempt\\|failure", "tests/test_coding_agent.py"]` → exit 0
- `["grep", "-rn", "qa\\|test_output\\|respec\\|issue\\|failure", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-rn", "tail truncation\\|QA output\\|respec issue\\|failed test output", "docs/program", "--include=*.md"]` → exit 0
- `["grep", "-rn", "failure_tail\\|EVIDENCE_TAIL\\|output_tail\\|tail_text", "src/forgel"]` → exit 0
- `["grep", "-rn", "Failed QA\\|QA failed\\|failed test\\|Failing\\|Failure:\\|failure:\\|qa_output\\|qa output\\|respec_issue\\|Respec", "src/forgel"]` → exit 0
- `["grep", "-rni", "truncat\\|failure context\\|complete text\\|whole observation", "CHANGELOG.md", "PLAN.md", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-rn", "qa_output\\|qa.report\\|qa_report\\|result.qa\\|qa.get", "src/forgel"]` → exit 0
- `["grep", "-rn", "test_output\\|respec_issue\\|requested_changes\\|respec", "src/forgel"]` → exit 0
- `["grep", "-rn", "def process_task_result\\|qa.output\\|\\.output\\|feedback", "src/forgel/task_review.py", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-rn", "\\[-\\(\\)\\w_ .:+]*\\]", "src/forgel"]` → exit 1
- `["grep", "-rn", "_cap_observation\\|_cap_output\\|_prompt_observation\\|delivered whole\\|delivered in full\\|not cut", "tests"]` → exit 0
- `["grep", "-rn", "qa\\|QA\\|test_output\\|respec", "src/forgel/context.py", "src/forgel/documents.py", "src/forgel/instructions.py", "src/forgel/requirements.py"]` → exit 1
- `["grep", "-rn", "12_000\\|12000\\|failure context\\|complete failure\\|tail", "tests"]` → exit 0
- `["grep", "-rn", "MAX_QA_CHARS\\|ReviewResult\\|result\\.output\\|review\\.output\\|\\.output", "src/forgel/task_review.py", "tests/test_task_review.py"]` → exit 0
- `["grep", "-rn", "Kept for callers\\|delivered whole\\|never cut\\|failure context\\|Kept for", "src/forgel"]` → exit 0
- `["grep", "-rn", "output", "tests/test_task_review.py"]` → exit 0
- `["grep", "-rn", "QA\\|qa", "tests/test_controller.py", "tests/test_coding_agent.py", "tests/test_daemon.py", "tests/test_protocol.py"]` → exit 0
- `["grep", "-rni", "qa-output\\|qa_output\\|test-output\\|test_output\\|respec-issue\\|respec_issue\\|LONG-QA\\|LONG-TEST\\|LONG-RESPEC", "tests"]` → exit 0
- `["grep", "-rn", "def test_.*failure\\|def test_.*retry\\|def test_.*spec", "tests/test_daemon.py", "tests/test_controller.py", "tests/test_coding_agent.py", "tests/test_specs.py", "tests/test_protocol.py"]` → exit 0
- `["grep", "-rn", "unbounded\\|whole\\|truncat\\|delivered whole\\|observation", "CHANGELOG.md"]` → exit 0
- `["grep", "-rn", "failure context\\|failure-context\\|failure_context", "src", "tests"]` → exit 1
- `["grep", "-rn", "QA output\\|failed test output\\|respec issue", "src", "tests"]` → exit 0
- `["grep", "-rn", "_cap(\\|_tail_text\\|MAX_QA_CHARS\\|failure context\\|tail truncation", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "git show 7fff8fc.*task_qa\\|7fff8fc.*daemon", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "7fff8fc", "docs/program/agent", "docs/program/releases", "docs/program/specs"]` → exit 0
- `["git", "show", "7fff8fc", "--", "src/forgel/task_qa.py", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-rn", "\\[truncated\\]\\|\\.\\.\\. \\[truncated\\|truncated,", "src/forgel"]` → exit 0
- `["grep", "-rn", "_tail_text\\|_reachable\\|tail=True\\|\\[-\\(limit\\)", "src/forgel"]` → exit 0
- `["grep", "-rn", "respec\\|issue\\|changes", "src/forgel/console.py", "src/forgel/client_cli.py", "src/forgel/live.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_qa", "tests.test_console", "tests.test_controller", "tests.test_runtime_ops", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_task_qa", "tests.test_console", "tests.test_controller", "tests.test_runtime_ops", "tests.test_coding_agent", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_protocol", "tests.test_specs", "tests.test_context_window", "tests.test_planner", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_qa", "tests.test_console", "tests.test_controller", "tests.test_runtime_ops", "tests.test_coding_agent"]` → exit 0

## Final Test Output

```
.................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 209 tests in 64.491s

OK
[agent] 20261218042253_inspect-and-finish: context handoff to session 2 (~9504/3072 tokens)
[agent] 20261218042302_record-the-handoff: context handoff to session 2 (~5751/3072 tokens)
[agent] 20261218042302_record-the-handoff: context handoff to session 3 (~10008/3072 tokens)

```

## Actions

- bash: grep -rn "truncat" src/forgel --include=*.py | head -80 — Find tail truncation sites in product code
- bash: ls docs/program/specs | tail -5; cat docs/program/specs/20261218041153_deliver-complete-failure-contexts-withou.md | head -5 — Check repository state
- search_files: truncat @ src/forgel *.py — Find truncation sites in product code
- list_files — List product modules
- search_files: qa_output|test_output|respec_issue|\[-\d+:|\[:\d+\] @ src/forgel *.py — Find failure-context fields and slicing
- search_files: respec @ src/forgel *.py — Locate respec handling
- search_files: _cap|_tail|\[-\d+|6000|8000|4000 @ src/forgel *.py — Find caps and tail cuts used in failure contexts
- read_file: src/forgel/coding_agent.py — Read failure context assembly in coding agent
- read_file: src/forgel/coding_agent.py — Read cap helpers
- read_file: src/forgel/coding_agent.py — Read task prompt/preamble context assembly
- read_file: src/forgel/coding_agent.py — Read failure context building
- read_file: src/forgel/coding_agent.py — Read agent loop failure and rework handling
- search_files: qa_report|qa output|qa_output|last_test_output|test_output|previous_result|\[\-\d+|\[:\s*\d+|_tail|truncat @ src/forgel *.py — Locate all failure-context assembly and cuts
- read_file: src/forgel/controller.py — Read controller failure context helpers
- read_file: src/forgel/controller.py — Read controller observation cap and context assembly
- search_files: failure context|fail_context|_cap_output|_cap_observation|respec|qa output|test output|tail @ tests *.py — Find tests related to failure contexts
- search_files: def _context|_prompt|rework|previous|QA output|qa report|respec issue|issue @ src/forgel/coding_agent.py — Find role prompt building in coding agent
- read_file: src/forgel/coding_agent.py — Read previous attempt and task prompt
- read_file: src/forgel/task_review.py — Read QA output handling in task review
- read_file: src/forgel/controller.py — Read controller window item assembly
- search_files: respec_issue|respec issue|issue_text|task\.get\("issue"|previous.*qa|qa.*output|last_failure|failure_context|rework_issue|"issue" @ src/forgel *.py — Find respec issue and QA failure text surfaces
- search_files: QA output|qa_output|qa output|fail.*context|failure context|test_output|respec @ tests test_*.py — Find relevant existing unit tests
- read_file: tests/test_coding_agent.py — Read existing output cap test
- read_file: src/forgel/daemon.py — Read issue text assembly in daemon
- read_file: src/forgel/daemon.py — Read respec handling in daemon
- read_file: src/forgel/coding_agent.py — Read coding agent context and control loop
- search_files: \[:\s*\d|\[-\s*\d|max_|_cap|limit|truncat|tail @ src/forgel/specs.py — Find respec issue cuts in specs writer
- search_files: \[:\s*\d|\[-\s*\d|_cap|MAX_QA|MAX_.*CHARS|output|tail|truncat @ src/forgel/task_review.py — Find QA and test output cuts in review prompt
- search_files: \[:\s*\d|\[-\s*\d|_cap|truncat|tail|qa|test_output|issue @ src/forgel/runtime_ops.py — Find failure context assembly in runtime ops respec
- read_file: src/forgel/task_review.py — Read QA execution and output capping in review
- read_file: src/forgel/task_review.py — Read review prompt assembly
- read_file: src/forgel/runtime_ops.py — Read respec rewrite flow
- search_files: def rewrite_task_spec|requested_changes|issue|\[:\s*\d|tail|truncat @ src/forgel/specs.py — Find respec issue handling in specs
- list_files — List src/forgel files only
- search_files: qa_report|qa_result|qa_output|respec|issue_text|test_output|failure_context|failed test @ src/forgel *.py — Search failure text fields across product code
- search_files: def run_task_qa|qa\.md|qa report|QA report|qa_output|output|_cap|\[:|truncat @ src/forgel/task_qa.py — Inspect QA runner output handling
- read_file: src/forgel/sandbox.py — Inspect sandbox output cap
- search_files: _cap\(|_cap_output\(|_cap_observation\(|MAX_QA_CHARS|MAX_OBSERVATION|MAX_OUTPUT @ src/forgel *.py — Find callers of cap helpers
- run: ['grep', '-rnE', '\\[-[0-9_]+:\\]|\\[:[0-9_]+\\]|\\[:1_?[0-9]{3}\\]|text\\[|output\\[', 'src/forgel'] — Find all slicing on text outputs
- run: ['grep', '-rn', 'MAX_OUTPUT', 'src/forgel'] — Find output bounds usage
- run: ['grep', '-rn', 'requested_changes\\|current_spec\\|qa_report\\|\\.qa\\.md\\|qa\\b', 'src/forgel/specs.py', 'src/forgel/planner.py', 'src/forgel/release_train.py', 'src/forgel/task_qa.py'] — Locate failure text usage in specs, planner, release train, QA
- read_file: src/forgel/task_qa.py — Read QA report and evidence assembly
- read_file: src/forgel/task_qa.py — Read QA test command output handling
- run: ['grep', '-rn', 'D-080\\|tail trunc\\|failure context\\|respec issue', 'docs', 'PLAN.md', 'CHANGELOG.md'] — Read context on D-080 and failure-context tail truncation
- run: ['grep', '-rn', 'QA output\\|failed test\\|respec issue\\|-3000\\|-4000\\|\\[-2_000:\\]\\|\\[-4_000:\\]', 'src', 'tests'] — Search for tail-cut clues
- read_file: docs/program/tasks/20261218041153_deliver-complete-failure-contexts-withou.json — Inspect task record and state
- read_file: src/forgel/context_window.py — Inspect context window paging and truncation
- read_file: docs/program/releases/20261218040346283490_split-oversized-audit-diffs-among-reviewer-subag/plan.md — Read release plan and task context
- search_files: \[:|\[-|truncat|cap|tail|qa|test_output|respec|issue @ src/forgel/release_audit.py — Inspect release audit failure context assembly
- run: ['grep', '-rn', 'failure', 'src/forgel/release_audit.py'] — List failure handling in release audit
- run: ['grep', '-rn', '\\.qa\\.md\\|qa_report\\|respec\\|failure', 'src/forgel/release_train.py'] — Find QA/test/respec failure texts in release train
- run: ['grep', '-rn', '\\.qa\\.md\\|qa_report\\|test_output\\|respec_issue\\|requested_changes', 'src/forgel'] — Find all references to the three failure texts
- read_file: src/forgel/console.py — Read console failure context and tail truncation helpers
- run: ['grep', '-rn', 'QA output\\|qa output\\|Failed test\\|failed test output\\|test output\\|Test output\\|respec issue\\|Respec issue', 'src/forgel'] — Find prompt labels for the three failure texts
- run: ["grep", "-rn", "qa", "src/forgel/controller.py", "src/forgel/planner.py", "src/forgel/task_review.py", "src/forgel/coding_agent.py"] — Find QA references in prompt builders
- search_files: QA|qa @ src/forgel/controller.py — Find QA references in controller
- search_files: QA|qa @ src/forgel/planner.py — Find QA references in planner
- search_files: QA|qa @ src/forgel/coding_agent.py — Find QA references in coding agent
- search_files: respec|requested_changes|changes @ src/forgel/specs.py — Inspect respec issue handling in spec writer
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent.CodingAgentTest.test_a_command_output_beyond_its_bound_says_so', 'tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary', '-v'] — Check current behavior of output cap tests
- read_file: src/forgel/coding_agent.py — Read coding agent command execution truncation
- read_file: src/forgel/coding_agent.py — Read runner output truncation
- read_file: src/forgel/coding_agent.py — Read transcript/observation handling in loop
- read_file: src/forgel/specs.py — Read spec writer prompt assembly including requested changes
- search_files: report|output|respec|qa|test|issue @ src/forgel/task_review.py — Find all failure context inputs in task review
- search_files: _cap\(|truncat|\[:\d|\[[0-9_]+\]|tail @ src/forgel/agent.py — Check project agent failure context assembly
- run: ['grep', '-rn', 'tail', 'src/forgel'] — Find all tail-related helpers in product code
- run: ['grep', '-rn', 'MAX_.*CHARS\\|MAX_.*OUTPUT\\|MAX_.*OBSERVATION', 'src/forgel'] — List all length bounds in product code
- run: ['ls', 'src/forgel'] — List product modules directly
- search_files: failure|failure context|qa|test_output|respec|issue @ src/forgel/protocol.py — Inspect protocol failure context assembly
- search_files: _tail|\[:|truncat|failure context|qa|respec @ src/forgel/prompts.py — Inspect prompt helpers for failure text cuts
- search_files: failure|qa|respec|test output|issue @ src/forgel/prompts.py — Inspect prompt helpers for failure context
- run: ['grep', '-rn', 'failure context\\|failure_context\\|failed test\\|qa output\\|respec issue', 'src/forgel'] — Find named failure context surfaces in product code
- read_file: src/forgel/protocol.py — Read protocol failure context assembly
- read_file: src/forgel/protocol.py — Read spec issue and spec rewrite flows
- read_file: src/forgel/task_review.py — Read review task failure context build
- read_file: src/forgel/controller.py — Read controller context items and truncation
- search_files: Qa|QA|qa_report|failure|respec|issue|previous|history @ src/forgel/agent.py — Inspect agent context for failure context assembly
- search_files: _context|failure|previous|feedback|qa|respec|issue @ src/forgel/planner.py — Inspect planner context for failure text
- read_file: src/forgel/agent.py — Read build_context and failure/report context assembly
- read_file: src/forgel/agent.py — Read context cap helper in agent
- read_file: src/forgel/planner.py — Read planner cap helper and context
- read_file: src/forgel/session_context.py — Inspect session context assembly for failure texts
- read_file: src/forgel/planner.py — Read planner respec issue assembly
- read_file: src/forgel/planner.py — Read release review respec issue handling
- run: ['grep', '-rn', '_cap_output\\|_cap_observation\\|_prompt_observation\\|output truncated\\|truncated\\|failure context\\|respec issue\\|long-context\\|long context', 'tests/test_coding_agent.py', 'tests/test_controller.py', 'tests/test_task_review.py', 'tests/test_task_qa.py', 'tests/test_specs.py', 'tests/test_planner.py'] — Find existing tests about failure-context truncation
- run: ['ls', 'tests'] — List test modules
- read_file: tests/test_coding_agent.py — Read delivered observation test
- run: ['grep', '-rn', '12000\\|12_000\\|MARKER\\|marker\\|tail\\|complete', 'tests/test_task_qa.py', 'tests/test_task_review.py', 'tests/test_specs.py', 'tests/test_controller.py', 'tests/test_protocol.py'] — Find long-context or failure-context tests
- run: ["grep", "-rn", "retry\\|previous attempt\\|failure", "tests/test_coding_agent.py"] — Find retry/failure context tests in coding agent
- read_file: tests/test_controller.py — Read controller failure-context tests
- run: ['grep', '-rn', 'retry\\|previous attempt\\|failure', 'tests/test_coding_agent.py'] — Find retry/failure context tests in coding agent
- read_file: tests/test_coding_agent.py — Read retry prompt tests
- run: ["grep", "-rn", "long\\|10000\\|10_000\\|12000\\|12_000\\|truncated\\|failure", "tests/test_task_review.py", "tests/test_task_qa.py", "tests/test_specs.py", "tests/test_protocol.py"] — Find long-context tests in QA, review, specs
- search_files: long|10_000|12_000|truncated|failure|tail|marker @ tests/test_task_review.py — Find long-context tests in review
- search_files: long|10_000|12_000|truncated|failure|tail|marker|QA output|respec @ tests/test_task_qa.py — Find long-context tests in QA
- search_files: long|10_000|12_000|truncated|failure|tail|marker|respec|requested_changes @ tests/test_specs.py — Find long-context tests in specs
- search_files: long|10_000|12_000|truncated|failure|tail|marker|respec|issue @ tests/test_protocol.py — Find respec issue tests in protocol
- read_file: tests/test_task_qa.py — Read QA failure feedback test
- search_files: feedback|qa_output|failed test|test_output|respec|issue @ src/forgel/daemon.py — Inspect daemon failure feedback and failure context
- read_file: src/forgel/daemon.py — Read daemon failure handling and retry context
- read_file: src/forgel/daemon.py — Read failure feedback builder
- read_file: src/forgel/daemon.py — Read daemon failure handling around spec and controller decisions
- read_file: src/forgel/daemon.py — Read daemon task failure retry path
- read_file: src/forgel/release_train.py — Read release train task snapshot with test output
- run: ['grep', '-rn', 'qa\\|test_output\\|respec\\|issue\\|failure', 'src/forgel/release_train.py'] — List release train failure context uses
- run: ['grep', '-rn', 'tail truncation\\|QA output\\|respec issue\\|failed test output', 'docs/program', '--include=*.md'] — Find owner wording about failure context truncation
- read_file: docs/program/agent/20261215165428_re-invoke-the-auditor-when-a-test-exited.md — Read earlier agent research on failure-context tail truncation
- run: ['grep', '-rn', 'failure_tail\\|EVIDENCE_TAIL\\|output_tail\\|tail_text', 'src/forgel'] — Search named tail helpers in product code
- run: ['grep', '-rn', 'Failed QA\\|QA failed\\|failed test\\|Failing\\|Failure:\\|failure:\\|qa_output\\|qa output\\|respec_issue\\|Respec', 'src/forgel'] — Find prompt labels of failure context components
- run: ["grep", "-rn", "build_context\\|_context\\|_prompt", "src/forgel/planner.py", "src/forgel/specs.py", "src/forgel/controller.py", "src/forgel/task_review.py", "src/forgel/coding_agent.py"] — Enumerate prompt context builders
- run: ['grep', '-rni', 'truncat\\|failure context\\|complete text\\|whole observation', 'CHANGELOG.md', 'PLAN.md', 'docs/engine-behaviour.md'] — Check documented history of failure-context truncation
- read_file: src/forgel/task_review.py — Read review prompt inputs around QA checks
- run: ['grep', '-rn', 'qa_output\\|qa.report\\|qa_report\\|result.qa\\|qa.get', 'src/forgel'] — List all QA output read sites
- run: ['grep', '-rn', 'test_output\\|respec_issue\\|requested_changes\\|respec', 'src/forgel'] — List all failed-test and respec text read sites
- run: ['grep', '-rn', 'def process_task_result\\|qa.output\\|\\.output\\|feedback', 'src/forgel/task_review.py', 'src/forgel/daemon.py'] — Find QA output consumers
- read_file: src/forgel/task_review.py — Read task review pipeline QA failure handling
- read_file: src/forgel/daemon.py — Read process_task_result definition
- read_file: src/forgel/task_review.py — Read review result recording and feedback
- run: ["grep", "-rn", "failure", "src/forgel/task_qa.py", "src/forgel/protocol.py", "src/forgel/context_window.py", "src/forgel/dependencies.py", "src/forgel/task_review.py", "src/forgel/planner.py"] — Look for failure-context builders across modules
- run: ['grep', '-rn', '\\[-\\(\\)\\w_ .:+]*\\]', 'src/forgel'] — Find all negative slices across product code
- run: ['grep', '-rn', '_cap_observation\\|_cap_output\\|_prompt_observation\\|delivered whole\\|delivered in full\\|not cut', 'tests'] — Find tests covering already-completed cap removals
- search_files: [-]\d+: @ src/forgel *.py — Find negative slicing in product code
- search_files: failure @ src/forgel/task_qa.py — Inspect failure contexts in QA
- read_file: CHANGELOG.md — Read recent changelog entries
- read_file: CHANGELOG.md — Read latest changelog entries
- run: ["grep", "-rn", "failure context\\|QA output\\|test output\\|respec issue\\|truncat", "docs/engine-behaviour.md", "docs/agent-context.md", "docs/prompts.md"] — Check engine behaviour documentation for failure contexts
- run: ['grep', '-rn', 'qa\\|QA\\|test_output\\|respec', 'src/forgel/context.py', 'src/forgel/documents.py', 'src/forgel/instructions.py', 'src/forgel/requirements.py'] — Check auxiliary context modules for failure text cuts
- run: ['grep', '-rn', '12_000\\|12000\\|failure context\\|complete failure\\|tail', 'tests'] — Search all tests for failure-context long tests
- read_file: tests/test_instructions.py — Read long-context marker test pattern
- read_file: tests/test_context_window.py — Read context window tests for paging behavior
- run: ['grep', '-rn', 'MAX_QA_CHARS\\|ReviewResult\\|result\\.output\\|review\\.output\\|\\.output', 'src/forgel/task_review.py', 'tests/test_task_review.py'] — Trace ReviewResult output usage
- run: ["grep", "-rn", "MAX_FILE_CHARS\\|MAX_DIFF_CHARS\\|_reference_text\\|_review_prompt", "src/forgel/task_review.py", "tests/test_task_review.py"] — Trace review caps usage
- read_file: src/forgel/task_qa.py — Read task QA result structures and failure helpers
- read_file: src/forgel/task_qa.py — Read task QA failure paths
- read_file: src/forgel/specs.py — Read spec writer observation truncation
- read_file: src/forgel/agent.py — Read failure explanation context
- search_files: failure|output|report @ src/forgel/outcome.py — Inspect outcome explanation context
- search_files: failure|qa|test_output|respec|cap|tail @ src/forgel/capabilities.py — Check capabilities failure messages
- read_file: src/forgel/release_train.py — Read audit prompt and failure context assembly
- read_file: src/forgel/release_train.py — Read failing recorded checks message formatting
- read_file: src/forgel/release_train.py — Read audit review chunk request handling
- run: ['grep', '-rn', 'Kept for callers\\|delivered whole\\|never cut\\|failure context\\|Kept for', 'src/forgel'] — Find partial changes already made for failure contexts
- run: ['grep', '-rn', 'output', 'tests/test_task_review.py'] — Check review output expectations
- run: ['grep', '-rn', 'QA\\|qa', 'tests/test_controller.py', 'tests/test_coding_agent.py', 'tests/test_daemon.py', 'tests/test_protocol.py'] — Find existing QA context tests
- run: ['grep', '-rni', 'qa-output\\|qa_output\\|test-output\\|test_output\\|respec-issue\\|respec_issue\\|LONG-QA\\|LONG-TEST\\|LONG-RESPEC', 'tests'] — Find any existing long failure context tests
- run: ['grep', '-rn', 'def test_.*failure\\|def test_.*retry\\|def test_.*spec', 'tests/test_daemon.py', 'tests/test_controller.py', 'tests/test_coding_agent.py', 'tests/test_specs.py', 'tests/test_protocol.py'] — List failure-related tests
- run: ["grep", "-rn", "6000\\|6_000\\|4000\\|4_000\\|3000\\|3_000\\|2000\\|2_000\\|8000\\|8_000", "src/forgel"] — Find numeric bounds potentially used for failure texts
- search_files: 6_?000|4_?000|3_?000|2_?000|8_?000 @ src/forgel *.py — Find numeric length bounds in product code
- read_file: src/forgel/runtime_ops.py — Read requested changes extraction
- read_file: tests/test_daemon.py — Read QA feedback test in daemon
- read_file: src/forgel/daemon.py — Read daemon failure helpers
- run: ['grep', '-rn', 'unbounded\\|whole\\|truncat\\|delivered whole\\|observation', 'CHANGELOG.md'] — Find changelog entries for earlier context truncation removals
- read_file: src/forgel/release_train.py — Read release train controller decision handling for respec
- search_files: requested_changes|review_issue|issue @ tests/test_specs.py — Check spec tests for issue prompt expectations
- search_files: qa|test_output|issue|1200|12_000 @ tests/test_task_qa.py — Check QA tests for failure message assertions
- run: ['grep', '-rn', 'failure context\\|failure-context\\|failure_context', 'src', 'tests'] — Search code and tests for failure context term
- run: ['grep', '-rn', 'QA output\\|failed test output\\|respec issue', 'src', 'tests'] — Search code and tests for the three named texts
- run: ['grep', '-rn', '_cap(\\|_tail_text\\|MAX_QA_CHARS\\|failure context\\|tail truncation', 'docs/program/agent'] — Look for prior agent notes identifying truncation sites
- run: ['grep', '-rn', 'git show 7fff8fc.*task_qa\\|7fff8fc.*daemon', 'docs/program/agent'] — Find owner commit details for failure-context fix
- run: ['grep', '-rn', '7fff8fc', 'docs/program/agent', 'docs/program/releases', 'docs/program/specs'] — Locate references to the owner commit
- search_files: whole|truncat|tail|character|cap|limit @ src/forgel/task_qa.py — Find the owner-commit truncation removals in QA
- search_files: whole|truncat|tail|character|cap|limit @ src/forgel/daemon.py — Find the owner-commit truncation removals in daemon
- read_file: src/forgel/task_qa.py — Read QA check execution including output handling
- read_file: src/forgel/context.py — Inspect context module for failure context assembly
- read_file: src/forgel/dependencies.py — Inspect dependency failure context
- read_file: src/forgel/documents.py — Inspect document helpers
- run: ['git', 'show', '7fff8fc', '--', 'src/forgel/task_qa.py', 'src/forgel/daemon.py'] — Inspect the owner commit that already removed some failure-context tails
- run: ['grep', '-rn', '\\[truncated\\]\\|\\.\\.\\. \\[truncated\\|truncated,', 'src/forgel'] — Find remaining tail-truncation markers
- run: ['grep', '-rn', '_tail_text\\|_reachable\\|tail=True\\|\\[-\\(limit\\)', 'src/forgel'] — Find remaining tail helpers
- read_file: src/forgel/console.py — Read console explanation context and respec command handling
- run: ['grep', '-rn', 'respec\\|issue\\|changes', 'src/forgel/console.py', 'src/forgel/client_cli.py', 'src/forgel/live.py'] — Find respec issue paths in engine surfaces
- run: ["grep", "-rn", "final_test_output\\|qa.*report\\|truncat\\|tail\\|failure\\|respec", "tests/test_console.py"] — Check console tests for failure observation expectations
- read_file: tests/test_console.py — Read console failure observation test area
- search_files: final_test_output|qa.*report|_task_observation|_tail_text|_report_text @ tests — Find tests for console failure observation
- search_files: MAX_SPEC_CHARS|review_issue|requested_changes|write_task_spec @ tests — Find spec writer prompt tests
- search_files: evidence\[:1200\]|task QA failed @ tests — Find QA failure message tests
- read_file: tests/test_console.py — Read task observation test
- read_file: tests/test_specs.py — Read spec tests and helpers
- read_file: tests/test_runtime_ops.py — Read requested changes test
- edit_file: src/forgel/task_qa.py — Keep the complete QA output in the failure message
- edit_file: src/forgel/task_qa.py — Keep the complete QA output in a skipped-check failure message
- edit_file: src/forgel/coding_agent.py — Store the failed test output without a length bound
- edit_file: src/forgel/console.py — Remove the tail truncation helper used by the failure observation
- edit_file: src/forgel/console.py — Allow a report for a failure context to be delivered whole
- edit_file: src/forgel/console.py — Deliver the complete failed test output to the outcome explainer
- edit_file: src/forgel/console.py — Deliver the complete QA output to the outcome explainer
- edit_file: src/forgel/console.py — Keep the recorded failure message whole in the release explanation context
- edit_file: src/forgel/controller.py — Deliver the transcript failure evidence to the controlling agent without cutting its fields
- run: ["grep", "-rn", "_window(", "tests"] — Find tests using the controller context window
- read_file: tests/test_specs.py — Read spec writer test fixture
- run: ["grep", "-rn", "RESTART_SPEC\\|_rewrite_spec_from_failure\\|handle_failure", "tests/test_runtime_ops.py", "tests/test_daemon.py", "tests/test_protocol.py"] — Find existing failure and respec tests to extend
- read_file: tests/test_planner.py — Read write_task_spec test fixture
- read_file: tests/test_daemon.py — Read spec rewrite failure path tests
- search_files: RESTART_SPEC|_rewrite_spec_from_failure|handle_failure|_previous_attempt @ tests — Find existing failure path test helpers
- run: ["grep", "-rn", "class .*Test\\|def setUp\\|def _settings", "tests/test_specs.py", "tests/test_console.py", "tests/test_task_qa.py", "tests/test_controller.py"] — Locate test fixtures for adding failure-context tests
- read_file: tests/test_task_qa.py — Read QA test fixture
- read_file: tests/test_console.py — Read console test fixture
- read_file: tests/test_controller.py — Read controller test fixture
- search_files: ^class |def setUp|def _project @ tests/test_console.py — Find console test class fixtures
- search_files: ^class |def setUp @ tests/test_controller.py — Find controller test class boundaries
- search_files: ^class |def setUp|RESTART_SPEC = @ tests/test_runtime_ops.py — Find runtime ops respec test fixture
- search_files: def _spec_for|^def |^class  @ tests/test_planner.py — Find planner spec test helpers
- edit_file: tests/test_task_qa.py — Add the long QA output failure-context test
- edit_file: tests/test_console.py — Import the helper for writing the QA report artifact
- edit_file: tests/test_console.py — Add long and ordinary failure-context tests for the explainer
- edit_file: tests/test_controller.py — Import the context window builder for the combined failure-context test
- edit_file: tests/test_controller.py — Add the combined long failure-context test for the controller
- edit_file: tests/test_runtime_ops.py — Add the long respec issue test for the requirements writer prompt
- run: ['python3', '-m', 'unittest', 'tests.test_task_qa', 'tests.test_console', 'tests.test_controller', 'tests.test_runtime_ops', '-v'] — Run the failure-context unit tests
- edit_file: tests/test_controller.py — Verify each long failure text across all its context pages
- run: ['python3', '-m', 'unittest', 'tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole', '-v'] — Run the corrected combined failure-context test
- search_files: def artifact|def control_ref @ src/forgel/layout.py — Check artifact path resolution
- read_file: src/forgel/controller.py — Check task items report path reading
- read_file: src/forgel/layout.py — Check artifact path resolution
- search_files: def _read\( @ src/forgel/controller.py — Inspect controller read helper
- read_file: src/forgel/controller.py — Read _read helper
- search_files: def write_text @ src/forgel/artifacts.py — Check artifact writer behavior
- read_file: src/forgel/artifacts.py — Read artifact writer
- read_file: src/forgel/controller.py — Recheck task item inclusion in controller window
- run: ['python3', '-c', 'import tempfile; from pathlib import Path; from forgel.config import Settings; from forgel.ledger import Ledger; from forgel.projects import create_project; from forgel.layout import ProjectLayout; from forgel.tasks import create_task; from forgel.artifacts import write_text; d=tempfile.mkdtemp(); s=Settings(home=Path(d), registry_path=Path(\'registry/recipes.json\'), templates_path=Path(\'src/forgel/templates\'), jurisdiction_path=Path(\'jurisdiction\')); l=Ledger(s.db_path); p=l.get_project(create_project(s,l,\'x\',\'b\')); lay=ProjectLayout.detect(p[\'workspace\']); t=create_task(lay,\'t\',[\'a\'],[\'b\'],repo_id=\'main\'); ref=f\'docs/program/agent/{t["id"]}.qa.md\'; path=lay.artifact(ref); write_text(path,\'x\'); print(path, path.exists(), lay.is_combined, lay.control, lay.root, lay.control_dir, [str(lay.artifact(f\'docs/program/agent/{t["id"]}.qa.md\'))])'] — Debug artifact path resolution in the controller test setup
- edit_file: tests/test_controller.py — Locate why the QA report item is missing from the context
- run: ['python3', '-m', 'unittest', 'tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole', '-v'] — Run the diagnostic failure-context test
- search_files: def _task_items @ src/forgel/controller.py — Check for duplicate task-items builder
- read_file: src/forgel/controller.py — Inspect task items builder parameters
- search_files: def _window @ src/forgel/controller.py — Check for duplicate window builder
- read_file: src/forgel/controller.py — Check controller window signature and task inclusion
- read_file: tests/test_controller.py — Inspect the new controller test call
- read_file: tests/test_controller.py — Read the setup of the combined context test
- edit_file: tests/test_controller.py — Pinpoint why the QA report is absent from the controller context
- run: ['python3', '-m', 'unittest', 'tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole', '-v'] — Diagnose the missing QA report item
- edit_file: src/forgel/controller.py — Deliver the QA and review reports under their actual artifact paths
- edit_file: tests/test_controller.py — Remove the temporary diagnostic assertions
- run: ['python3', '-m', 'unittest', 'tests.test_task_qa', 'tests.test_console', 'tests.test_controller', 'tests.test_runtime_ops', 'tests.test_coding_agent', '-v'] — Run all unit tests affected by the failure-context change
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_protocol', 'tests.test_specs', 'tests.test_context_window', 'tests.test_planner', '-v'] — Verify surrounding failure-context and planning surfaces
