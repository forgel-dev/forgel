# Task Review: Attribute a task's reviewed change to its own commits only

- Task: `20261213181012_attribute-a-task-s-reviewed-change-to-it`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T18:30:05+00:00

## Summary

The attributed change rewrites the reviewed-change derivation in `src/forgel/task_review.py` around a new `own_change()` that reads only the files and commits recorded for the task, takes the file list from the task's own attributed commits, and produces the diff either from the parent-of-first-commit range when no other commit in that range touches the task's files, or from the task's own commits shown individually when another task's work interleaves on those files. The review prompt, the review report and the coding agent's task report now use that derived file list and state an empty change when the task has no work of its own, and the review instructions were extended to require naming the file of an unrelated change inside the task's own work. The added tests build real git histories with foreign commits interleaved and exercise the prompt, the diff, the report and the verdict plumbing; no existing check was removed or weakened, and the change stays inside the review-attribution scope without touching selection, publication, release policy, the client, or the planning/roadmap surfaces.

## Requirements

- FR-1: The change a task is reviewed for is composed only of the changes that the task's own work made; work recorded in between by other tasks is never part of it.: pass — `own_change()` reads only the attributed commits; the range diff is refused via `_range_holds_other_work` when any non-attributed commit inside the range touches the task's files, falling back to per-own-commit diffs.
- FR-2: The reviewed change carries what the task's own work did to the files it touched, enough for a reviewer to read the change itself.: pass — The prompt embeds `change.diff`, which is either the net range diff limited to the task's own files or the task's own commits shown individually, not a file-name list.
- FR-3: The file list a task is reviewed and reported for contains only files of the task's own changes.: pass — `_commit_paths` derives the list from the task's own commits, and `_review_prompt`, `_current_files_text`, `detected_test_removals` and `_record_review` all use `change.files`.
- FR-4: A task whose own changes stay within its requirements passes review even when unrelated work by other tasks was recorded between its own changes.: pass — Interleaved foreign work never enters the diff or the file list, and the prompt states that such work must not fail the task; the new test suite covers the pass outcome with a scripted reviewer.
- FR-5: A change inside a task's own work that is unrelated to its requirements is still detected and still causes review to fail.: pass — Own commits are always included in the reviewed change, and the prompt instructs that an unrequested change inside the task's own work is blocking.
- FR-6: A failed review identifies the file that carries a change unrelated to the task's requirements.: pass — The report section instructs the reviewer to name the file of its own change carrying the unrequested work, and the review report records the blocking entries verbatim.
- FR-7: The report of a task describes its reviewed change as its own work and lists only the files of that work.: pass — `_record_review` gains a 'Reviewed Change' section built from `change.files`, and the coding agent's task report now takes `own_files` and labels the section as the task's own work only.
- FR-8: A task with no work of its own is reviewed for an empty change, and its report says so instead of showing other tasks' work.: pass — `OwnChange([])` with an explicit empty-change note is used in the prompt, and `_record_review` writes 'This task has no change of its own: its reviewed change is empty.'
- FR-9: Reviewing the same task again produces the same reviewed change, also after further work by other tasks was recorded in between.: pass — The derivation is a pure function of the recorded attribution and the git history bounded by the task's own commits; later commits by other tasks fall outside the range and do not alter the result.
- Constraints: review remains the last stage; no acceptance gate, sign-off or new task state is added.: pass — Only prompt text, report content and diff derivation changed; no task state or gate was introduced.
- Constraints: only the work selected for a task is attributed to it, and a file of another task is never pulled into this task's reviewed change.: pass — Everything is keyed off the task's recorded files and commits; foreign commits are only inspected to avoid comparing across them, never included.
- Constraints: every unselected product file still receives an explicit decision at completion; nothing is silently attributed or left.: pass — The completion decision path is untouched; the escalated list is reported as none and no unrelated file was committed.
- Constraints: whether a change is unrelated is judged against the task's recorded requirements, never against a reviewer's preference.: pass — The injected note anchors the judgment to 'its recorded requirements' and forbids blaming other work.
- Constraints: the behaviour is proven by the project's own unit checks and by independent review.: pass — New tests in `tests/test_task_review.py` and `tests/test_task_review_own_change.py` build real git repositories with interleaved foreign commits; QA reports the local gate and the task test command pass.
- Constraints: no existing check may be deleted, skipped or weakened.: pass — No test removals were detected in the attributed commit and the diff only adds cases and adjusts expectations where renamed, without asserting less.
- Acceptance: an interleaved-work task is reviewed only for its own change, that change is readable, and no foreign file appears in its file list or report.: pass — Covered by the own-change derivation and by the new interleaving tests.
- Acceptance: a compliant task passes despite interleaved foreign work; a task with an unrequested change in its own work fails with the offending file named.: pass — The prompt distinguishes the two cases explicitly and the report carries the reviewer's blocking entries.
- Acceptance: a task with no work of its own is reviewed as empty and its report says so; repeated review yields the same change.: pass — Empty change is represented and stated in both the prompt and the recorded report; the derivation is deterministic in the recorded attribution.
- Non-goals: no change to selection/recording/publication, to the review's product judgment beyond attribution, to release policy, the client, or planning and chat behaviour.: pass — The diff is confined to the review derivation, the review prompt/report and the coding agent's task report text.
- Rules: one coherent change, every needed file present, no unrelated, temporary, debug or generated file committed.: pass — The four attributed files form the complete change for the behaviour; untracked docs are runtime control artifacts left out of the commit.

## Blocking

- none

## Test Removals

- none


