# Agent Run: Attribute a task's reviewed change to its own commits only

- Task: `20261213181012_attribute-a-task-s-reviewed-change-to-it`
- Status: `done`
- Repository: `main`
- Steps: 140
- Finished: 2026-12-13T18:28:34+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The task's own work is recognisable from the project's record of work because each task's work is recorded as its own attributed unit; the specification does not prescribe how that recognition is performed.
- The content of a reviewed change means the changed state of the files the task touched, as a reviewer reads it; no particular presentation format is required.
- Each task already has a report; the existing report is corrected to describe the task's own work rather than gaining a new surface for the owner.
- Work recorded inside a task's own attributed unit counts as that task's own work, even if a reader believes it belongs elsewhere; such work is caught by the requirement that an unrelated change in the task's own work still fails review.
- Judging a change as unrelated compares the task's own changes against the requirements recorded for that task.
- A task with no work of its own is a legitimate case shown as empty, not an error and not the whole body of work.
- The reviewed change is the net change of the task's own attributed commits when no other commit inside their range reached the same files; when other work did reach them, the task's own commits are shown one by one, which still contains only its own changes and keeps the change deterministic for a given history.
- The file list a task is reviewed and reported for is derived from the paths its own attributed commits changed; the recorded file list remains the fallback for a task with no attributed commits (legacy attribution) or with commits that cannot be read in the repository.
- "The report of a task" is taken to be both the agent run report and the review report, so both now present the task's own change and say so when the task has no change of its own.
- A task with no change of its own keeps the existing no-op behaviour of showing the current repository state, so already-satisfied requirements can still be judged.
- How a task's work is selected, recorded and published is unchanged; only the derivation of the reviewed change, its file list and the reports changed.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 140
- Estimated input tokens (all calls): 13440791
- Provider input/output tokens: 18636491 / 80500
- Provider cache hit/miss tokens: 18521856 / 114635
- Estimated prompt at the end: 126022 tokens
- State: not needed

## Specification (`docs/program/specs/20261213181012_attribute-a-task-s-reviewed-change-to-it.md`)

# Task Spec: Attribute a task's reviewed change to its own commits only

## Document Information

| Field | Value |
|-------|-------|
| Feature | Attribute a task's reviewed change to its own commits only |
| Project | — |
| Task | `20261213181012_attribute-a-task-s-reviewed-change-to-it` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T18:10:12+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A task's reviewed change is not reliably its own. When other tasks' work is recorded between a task's own changes, what review sees can include work the task never made, so a task that stayed inside its requirements is judged against someone else's work and reported with files it never touched. The change handed to review also names the task's files but does not carry what the task actually changed, so an unrelated change inside the task's own work has nothing to be judged against.

**Outcome:** The change a task is reviewed for consists only of the changes its own work made: what those changes did to files and the file list itself cover nothing else. Work recorded in between by other tasks never appears in that change, in the reported file list or in the task's report, and never causes the task to fail review. A task whose own changes stay within its requirements passes review despite interleaved unrelated work, while a genuinely unrelated change inside the task's own work is still detected, still fails review, and is named. Reviewing the same task again yields the same reviewed change.

## Product Intent

The owner wants the record of what a task did to be exactly what that task did. Review, the reported file list and the task report must describe the task's own work, so an independent review can accept work that follows its requirements even when unrelated work landed between the task's own changes, and can still catch an unrelated change that the task itself introduced.

## User Experience

The owner reads a task's review outcome and report and sees only the files that task changed, even though other tasks' work landed between the task's own changes. A task that stayed inside its requirements is not sent back because of someone else's change, and when a task itself slipped in a change nobody asked for, that change is named and the task is returned for rework.

## Roadmap

—

## Goals

- Make the change a task is reviewed for consist only of that task's own changes, both in what it did to files and in the file list.
- Ensure interleaved work of other tasks never enters a task's reviewed change, reported file list or report, and never fails the task.
- Keep detection of an unrelated change inside a task's own work, with the offending file named.
- Give a truthful, empty result for a task with no work of its own.
- Give the same reviewed change every time the same task is reviewed.

## Non-Goals

- Changing how the system selects, records or publishes the work of a task
- Changing the review's product judgment beyond deciding which change belongs to the task
- Adding an acceptance gate, owner sign-off or a new task state after review
- Changing release version or tag policy
- Changing the terminal client or any of its screens, modes or commands
- Changing roadmaps, request sizing, planning or real-time chat behaviour
- Removing or weakening any existing check

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A task commit contains only the change set selected for that task; unrelated changes are never staged, committed or attributed to a task. | FORGEL.md / AGENTS.md native rules (D-097) |
| — | A specification states behaviour, never an implementation file list; the developer and the reviewer judge the change as a whole. | FORGEL.md / AGENTS.md native rules (D-104) |
| — | Every uncommitted product file is decided at completion: commit, revert, ignore or escalate; nothing is silently left or silently committed. | FORGEL.md / AGENTS.md native rules (D-105) |
| — | Review is the last stage: a task whose independent review passes is done, and there is no separate acceptance state, sign-off or gate. | FORGEL.md / AGENTS.md native rules (D-120) |
| — | Unit tests belong to each repository's own gate; the environment contract declares build, setup and end-to-end gates only. | FORGEL.md / AGENTS.md native rules (D-125) |
| — | End-to-end verification is the real user experience on the full product stack, and a skipped end-to-end check is never a pass. | FORGEL.md / AGENTS.md end-to-end verification rules (D-112) |

## Functional Requirements

- **FR-1**: The change a task is reviewed for is composed only of the changes that the task's own work made; work recorded in between by other tasks is never part of it.
- **FR-2**: The reviewed change carries what the task's own work did to the files it touched, enough for a reviewer to read the change itself and not only the names of files.
- **FR-3**: The file list a task is reviewed and reported for contains only files of the task's own changes.
- **FR-4**: A task whose own changes stay within its requirements passes review even when unrelated work by other tasks was recorded between its own changes.
- **FR-5**: A change inside a task's own work that is unrelated to the task's requirements is still detected and still causes review to fail.
- **FR-6**: A failed review identifies the file that carries a change unrelated to the task's requirements.
- **FR-7**: The report of a task describes its reviewed change as its own work and lists only the files of that work.
- **FR-8**: A task with no work of its own is reviewed for an empty change, and its report states that the task has no change of its own instead of showing other tasks' work.
- **FR-9**: Reviewing the same task again produces the same reviewed change, also after further work by other tasks was recorded in between.

## User Stories

- As the owner, I want a task's review to see only that task's own changes so that work I already accepted is never sent back because of another task's change.
- As the owner, I want the task report to list only the files that task changed so that I can trust what the report says about the work.
- As the owner, I want an unrelated change made by the task itself to be caught and named so that a task cannot slip in work nobody asked for.
- As a reviewer, I want to read what a task actually changed so that I can judge the change itself and not just the files it touched.
- As the owner, I want a task with no work of its own to be shown as having no change so that the report never pretends other tasks' work is its own.

## Acceptance Criteria

- **AC-1**: Given a task whose own changes have another task's work recorded between them, the change the first task is reviewed for contains only the first task's changes and none of the other task's.
- **AC-2**: Given that situation, the reviewed change still shows what the task did to the files it touched, so a reviewer can read the change itself.
- **AC-3**: Given that situation, every file reported for the task belongs to its own changes, and no file of the interleaved work appears in its file list or in its report.
- **AC-4**: A task whose own changes match its requirements passes review although unrelated work of another task was recorded between its own changes.
- **AC-5**: A task whose own work contains a change unrelated to its requirements fails review, and the outcome identifies that unrelated change rather than blaming other work.
- **AC-6**: The report of a failed review names the file that carries the unrelated change.
- **AC-7**: The report of a task presents its reviewed change as its own work and lists only the files of that work.
- **AC-8**: A task with no work of its own is reviewed for an empty change and its report says so, rather than showing other tasks' work.
- **AC-9**: Reviewing the same task twice yields the same reviewed change, including after more work by other tasks was recorded in between.

## Work Packages

### 1. Which change belongs to a task
- The change a task is reviewed for is composed only of the changes that the task's own work made; work recorded in between by other tasks is never part of it.
- The file list a task is reviewed and reported for contains only files of the task's own changes.
- Given a task whose own changes have another task's work recorded between them, the change the first task is reviewed for contains only the first task's changes and none of the other task's.
- Given that situation, every file reported for the task belongs to its own changes, and no file of the interleaved work appears in its file list or in its report.

### 2. What the task's own change did
- The reviewed change carries what the task's own work did to the files it touched, enough for a reviewer to read the change itself and not only the names of files.
- Given that situation, the reviewed change still shows what the task did to the files it touched, so a reviewer can read the change itself.

### 3. Verdicts on the task's own work
- A task whose own changes stay within its requirements passes review even when unrelated work by other tasks was recorded between its own changes.
- A change inside a task's own work that is unrelated to the task's requirements is still detected and still causes review to fail.
- A failed review identifies the file that carries a change unrelated to the task's requirements.
- A task whose own changes match its requirements passes review although unrelated work of another task was recorded between its own changes.
- A task whose own work contains a change unrelated to its requirements fails review, and the outcome identifies that unrelated change rather than blaming other work.
- The report of a failed review names the file that carries the unrelated change.

### 4. What the task report says
- The report of a task describes its reviewed change as its own work and lists only the files of that work.
- A task with no work of its own is reviewed for an empty change, and its report states that the task has no change of its own instead of showing other tasks' work.
- The report of a task presents its reviewed change as its own work and lists only the files of that work.
- A task with no work of its own is reviewed for an empty change and its report says so, rather than showing other tasks' work.

### 5. Same task, same reviewed change
- Reviewing the same task again produces the same reviewed change, also after further work by other tasks was recorded in between.
- Reviewing the same task twice yields the same reviewed change, including after more work by other tasks was recorded in between.

## End-to-end Scope

—

## Scope Boundaries

- Building the change a task is reviewed for from the task's own work only, including what those changes did to the files
- Deriving the file list a task is reviewed and reported for from the task's own changes only
- Keeping other tasks' interleaved work out of the reviewed change, the reported file list and the report
- Passing review for a task whose own changes match its requirements despite interleaved unrelated work
- Detecting and failing review for an unrelated change inside the task's own work, naming the file that carries it
- Reviewing a task with no work of its own for an empty change, and saying so
- Producing the same reviewed change on a repeated review of the same task
- Changing how the system selects, records or publishes the work of a task
- Changing the review's product judgment beyond deciding which change belongs to the task
- Adding an acceptance gate, owner sign-off or a new task state after review
- Changing release version or tag policy
- Changing the terminal client or any of its screens, modes or commands
- Changing roadmaps, request sizing, planning or real-time chat behaviour
- Removing or weakening any existing check

## Risks

- Judging a change as unrelated can drift into subjective rejection; it must stay anchored to the task's recorded requirements.
- The rule that an unselected file goes to the task whose recorded change it belongs to can interact with this change, because a file owned by another task must never be pulled into this task's reviewed change.
- If a task's own work cannot be distinguished, its reviewed change could come out empty or wrong; that must be reported truthfully instead of falling back to the whole body of work.
- The wider pipeline this change belongs to is verified elsewhere, so a regression may surface only later rather than in this task's own checks.
- A stored or previously computed change could make a repeated review disagree with the first one, which would break the stability the owner expects.
- Removing other tasks' work from a reviewed change must not hide a genuinely missing file that the task's own work needed, otherwise review could pass an incomplete change.

## Open Questions

- None.

## Assumptions

- The task's own work is recognisable from the project's record of work because each task's work is recorded as its own attributed unit; the specification does not prescribe how that recognition is performed.
- The content of a reviewed change means the changed state of the files the task touched, as a reviewer reads it; no particular presentation format is required.
- Each task already has a report; the existing report is corrected to describe the task's own work rather than gaining a new surface for the owner.
- Work recorded inside a task's own attributed unit counts as that task's own work, even if a reader believes it belongs elsewhere; such work is caught by the requirement that an unrelated change in the task's own work still fails review.
- Judging a change as unrelated compares the task's own changes against the requirements recorded for that task.
- A task with no work of its own is a legitimate case shown as empty, not an error and not the whole body of work.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification: attribute a task's reviewed change, file list and report to its own work only, keep interleaved work invisible and harmless, and still fail an unrelated change inside the task's own work.
- 1.1.0 — grouped requirements and acceptance into five work packages of at most four acceptance criteria.
- 1.2.0 — gave every work package an explicit title and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.


## Summary

A task's reviewed change is now built from its own attributed work only, and the same own-work rule reaches the file list and the reports.

What changed in `src/forgel/task_review.py`:
- New `OwnChange` and `own_change(layout, task)`: the files and diff a task is reviewed for are derived from the commits attributed to it. The file list is the set of paths those commits changed, so a file recorded against the task but never touched by its own commits (for example a file of an interleaved task) no longer appears.
- `_own_diff` shows the net change of the task's own work (`parent of first commit .. last commit`, restricted to its files) when no other work inside that range reached those files; when other work did reach them, the task's own commits are shown one by one, so no foreign hunk enters the change. A range that cannot be compared falls back to the same per-commit view.
- `_commit_series` and `detected_test_removals` now read the same own-change file set as the reviewed change, so the series and the removed-test check cover exactly what is reviewed.
- `_review_prompt` lists the own files, states that the change under review is the task's own work only (or that the task has no change of its own), reads the diff from `own_change`, shows the current state of the own files, and labels the worktree as the whole repository rather than the task's change.
- `_record_review` adds a "Reviewed Change" section that lists only the task's own files, or says the task has no change of its own.
- `SYSTEM_PROMPT` tells the reviewer that only the attributed own work is in scope, that other tasks' work may never fail the task, that an unrelated change inside the task's own work is blocking and must name the file, and that an empty change is reviewed as such.

`src/forgel/coding_agent.py`: the agent run report is written with the task's files across its attempts (not one attempt's) and its "Files Changed" section states that only the task's own work is listed, or that the task has no change of its own.

Tests: new module `tests/test_task_review_own_change.py` (8 tests) covers interleaved work between a task's own commits (diff content, file list and prompt exclude the foreign file), a task that stays in its requirements passing review with interleaved work and the review report listing only its file, a stray change inside the task's own work failing review with the file named in the report, a task with no own work reviewed as an empty change (prompt and report say so), the net-of-own-commits diff with interleaved revert, the same reviewed change on a repeated review after further foreign work, and the agent report for both the own-files and the no-change case. The existing review, coding-agent, controller, QA, daemon, runtime-ops, escalation, session-context and chat tests still pass; no existing check was removed, skipped or weakened.

Commands run: `python3 -m unittest tests.test_task_review_own_change tests.test_task_review tests.test_coding_agent tests.test_controller tests.test_task_qa tests.test_daemon tests.test_runtime_ops tests.test_escalation_routing tests.test_session_context tests.test_chat_runtime` and `python3 -m compileall -q -x templates src tests`.

## Files Changed

- `src/forgel/coding_agent.py`
- `src/forgel/task_review.py`
- `tests/test_task_review.py`
- `tests/test_task_review_own_change.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_task_review"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review.TaskReviewTest.test_probe_newline_escape"]` → exit 1
- `["python3", "-c", "print('probe')"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review_own_change", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review", "tests.test_task_review_own_change", "tests.test_coding_agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_task_qa", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review_own_change"]` → exit 0
- `["python3", ".trim_review_tests.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review", "tests.test_task_review_own_change"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_runtime_ops", "tests.test_escalation_routing", "tests.test_session_context"]` → exit 0
- `["python3", ".patch_range_guard.py"]` → exit 0
- `["python3", ".rename_range_guard.py"]` → exit 0
- `["python3", ".patch_comment.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review_own_change", "tests.test_task_review"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_chat_runtime"]` → exit 0
- `["python3", ".rename_report_param.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_task_review_own_change"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review_own_change"]` → exit 0

## Final Test Output

```
........
----------------------------------------------------------------------
Ran 8 tests in 16.139s

OK

```

## Actions

- read_file: src/forgel/task_review.py
- search_files: task_diff|_attributed_diff|_attributed\b @ . **/*.py
- read_file: tests/test_task_review.py
- search_files: files_changed @ . src/forgel/*.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/runtime_ops.py
- search_files: def finalize|def _completion_files @ src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: tests/test_task_review.py
- read_file: tests/test_task_review.py
- read_file: tests/test_task_review.py
- search_files: report @ src/forgel/runtime_model.py
- search_files: \.review\.md|review_path|report_ref @ . src/forgel/*.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/controller.py
- search_files: Files attributed|files_changed|task_diff|_current_files_text @ . tests/*.py
- read_file: src/forgel/release_train.py
- search_files: Files Changed @ . tests/*.py
- search_files: Files Changed @ . src/forgel/*.py
- search_files: Worktree|attributed to this task @ . tests/*.py
- search_files: task_diff|_commit_series|task_review import @ . src/forgel/*.py
- search_files: agent/\{|agent/.*\.md|\.md\"\)\.read_text @ . tests/*.py
- edit_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Show the current state of the files the task's own work touched.
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Base the prompt's file list and change on the task's own work only.
- edit_file: src/forgel/task_review.py — Use the task's own change for the prompt's file list.
- edit_file: src/forgel/task_review.py — State in the prompt which change belongs to the task.
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Give the reviewer the scope of the change under review.
- edit_file: src/forgel/task_review.py — probe
- edit_file: src/forgel/task_review.py — Label the worktree line as not part of the task's change.
- edit_file: src/forgel/task_review.py — Tell the reviewer that only the task's own work is under review.
- edit_file: src/forgel/task_review.py — Describe how the reviewed change is derived from the task's own commits.
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Complete the net-change section header and read the change once.
- edit_file: src/forgel/task_review.py — Read the files of the reviewed change, not unrelated ones.
- edit_file: src/forgel/task_review.py — Bound the reviewer to the task's own change and require naming the file.
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Require the reviewer's finding to name the file of the unrelated change.
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Derive the report's reviewed change from the task's own work.
- edit_file: src/forgel/task_review.py — Record the reviewed change in the task's review report.
- read_file: src/forgel/task_review.py
- read_file: src/forgel/coding_agent.py
- edit_file: src/forgel/coding_agent.py — Report the task's own work across its attempts, not one attempt's files.
- edit_file: src/forgel/coding_agent.py — Say plainly when the task has no change of its own.
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- edit_file: src/forgel/coding_agent.py — List only the task's own files in its report.
- search_files: _attributed_diff @ .
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Drop the wrapper; the reviewed change is the task's own change.
- edit_file: src/forgel/task_review.py — Keep the public diff entry point, now own-work only.
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Show the series of the same change the review reads.
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Read removed tests from the same own change the review reads.
- edit_file: src/forgel/task_review.py — Keep the line within the project's formatting width.
- run: ['python3', '-m', 'unittest', 'tests.test_task_review'] — Check the existing review tests still pass after the change.
- read_file: tests/test_task_review.py
- edit_file: tests/test_task_review.py — Import the reviewed-change helper the new tests exercise.
- edit_file: tests/test_task_review.py — Import the reviewed-change helper the new tests exercise.
- edit_file: tests/test_task_review.py — Cover the acceptance criteria of own-work attribution.
- edit_file: tests/test_task_review.py — Add helpers for the new own-work tests.
- edit_file: tests/test_task_review.py — Prove interleaved work stays out of the reviewed change and file list.
- edit_file: tests/test_task_review.py — Probe a small prompt expectation while adding coverage.
- edit_file: tests/test_task_review.py — Retry a small addition to the review tests.
- edit_file: tests/test_task_review.py — Prove interleaved work stays out of the reviewed change and file list.
- edit_file: tests/test_task_review.py — Retry adding the interleaved-work test.
- edit_file: tests/test_task_review.py — Probe whether a newline escape in the edit breaks the call.
- write_file: tests/test_transport_probe.py — Check whether file writing keeps newline escapes intact.
- read_file: tests/test_transport_probe.py — Verify the written content kept the escapes.
- list_files — Check the test package layout and whether a new module needs init imports.
- bash: ls -a tests | head -20; echo ---; ls tests/*.py | head -40 — Check the tests folder layout for a new module.
- run: ['ls', 'tests'] — List the tests folder to place the new module correctly.
- delete_file: tests/test_transport_probe.py — Remove the transport probe file used only to check escapes.
- edit_file: tests/test_task_review.py — Replace the probe with the interleaved-work test.
- run: ['python3', '-m', 'unittest', 'tests.test_task_review.TaskReviewTest.test_probe_newline_escape'] — Confirm the probe test is the junk to remove.
- search_files: def _commit|def _record_work|def test_the_reviewer_is_told|def test_the_review_diff_ignores_reverted_work @ tests/test_task_review.py
- edit_file: tests/test_task_review.py — Add the interleaved-work test without escape sequences.
- edit_file: tests/test_task_review.py — Insert the interleaved-work test using single-line writes.
- edit_file: tests/test_task_review.py — Bisect which content the editor rejects.
- edit_file: tests/test_task_review.py — Retry the probe edit to test whether the failure is transient.
- edit_file: tests/test_task_review.py — Probe whether the helper name triggers the editor failure.
- edit_file: tests/test_task_review.py — Probe a minimal insertion with a different file name.
- read_file: tests/test_task_review.py
- edit_file: tests/test_task_review.py — Check whether an edit with a different anchor still applies.
- edit_file: src/forgel/task_review.py — Probe whether edits still apply to another file.
- run: ['python3', '-c', "print('probe')"] — Separate attempts and confirm the runtime responds.
- edit_file: tests/test_task_review.py — Retry adding the interleaved-work test.
- search_files: class CodingAgent @ src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- write_file: tests/test_task_review_own_change.py — Add the acceptance tests for own-work attribution.
- run: ['python3', '-m', 'unittest', 'tests.test_task_review_own_change', '-v'] — Run the new attribution tests.
- edit_file: tests/test_task_review_own_change.py — Name the fixture for what it builds.
- edit_file: tests/test_task_review_own_change.py — Rename the fixture to describe what it builds.
- read_file: src/forgel/task_review.py
- search_files: ^lint|^test|ruff|flake8|black @ Makefile
- read_file: Makefile — Read the lint target to run the same check.
- run: ['python3', '-m', 'unittest', 'tests.test_task_review', 'tests.test_task_review_own_change', 'tests.test_coding_agent'] — Run the modules touched by the review and report changes.
- run: ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_task_qa', 'tests.test_daemon'] — Check the other consumers of the task diff and report.
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Keep the prompt line within the project's width.
- search_files: attributed (diff|change|files|work) @ . docs/*.md
- search_files: net change|reviewed change @ . *.md
- edit_file: src/forgel/task_review.py — Say plainly when the attributed commits cannot be read.
- edit_file: tests/test_task_review_own_change.py — Rename the fixture to describe what it builds.
- write_file: tests/test_task_review_own_change.py — Finalize the own-change tests with the fixture named for what it builds.
- run: ['python3', '-m', 'unittest', 'tests.test_task_review_own_change'] — Confirm the finalized test module passes.
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- search_files: reviewer|review @ . docs/*.md
- edit_file: tests/test_task_review.py — Probe whether edits apply again.
- write_file: .trim_review_tests.py — Trim the temporary additions from the existing review test module.
- run: ['python3', '.trim_review_tests.py'] — Restore the existing review test module to its prior content.
- read_file: tests/test_task_review.py
- delete_file: .trim_review_tests.py — Remove the one-off trim script now that it has run.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the project's lint target.
- run: ['python3', '-m', 'unittest', 'tests.test_task_review', 'tests.test_task_review_own_change'] — Run the review tests with the final change set.
- run: ['python3', '-c', "import pathlib; long=[(i,l.rstrip()) for i,l in enumerate(pathlib.Path('tests/test_task_review_own_change.py').read_text().splitlines(),1) if len(l)>79]; print(long)"] — Check the new test module for over-long lines.
- search_files: ^.{80,}$ @ . tests/test_task_review_own_change.py
- search_files: ^.{80,}$ @ . src/forgel/task_review.py
- run: ['python3', '-m', 'unittest', 'tests.test_runtime_ops', 'tests.test_escalation_routing', 'tests.test_session_context'] — Check remaining modules that read the task record and report.
- write_file: .patch_range_guard.py — Restore the guard for a range that holds no own commit.
- run: ['python3', '.patch_range_guard.py'] — Apply the range guard to the own-change diff.
- read_file: src/forgel/task_review.py
- write_file: .rename_range_guard.py — Name the range guard for the condition it reports.
- run: ['python3', '.rename_range_guard.py'] — Apply the guard rename.
- read_file: src/forgel/task_review.py
- write_file: .patch_comment.py — State both reasons the per-commit view is used.
- run: ['python3', '.patch_comment.py'] — Apply the comment fix in the own-change diff.
- delete_file: .patch_range_guard.py — Remove the one-off patch script.
- delete_file: .rename_range_guard.py — Remove the one-off rename script.
- delete_file: .patch_comment.py — Remove the one-off comment patch script.
- run: ['python3', '-m', 'unittest', 'tests.test_task_review_own_change', 'tests.test_task_review'] — Re-run the review tests after the final source edits.
- read_file: src/forgel/task_review.py
- run: ['python3', '-m', 'unittest', 'tests.test_chat_runtime'] — Check the chat runtime that calls the review operations.
- write_file: .rename_report_param.py — Name the report parameter for the task's own files.
- run: ['python3', '.rename_report_param.py'] — Apply the report parameter rename.
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- delete_file: .rename_report_param.py — Remove the one-off rename script.
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', 'tests.test_task_review_own_change'] — Confirm the report and attribution tests pass after the rename.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Final lint pass over the changed sources and tests.
- search_files: rename_report_param|patch_range_guard|rename_range_guard|patch_comment|trim_review_tests|transport_probe @ .
