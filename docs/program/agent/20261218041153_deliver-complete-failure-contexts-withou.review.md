# Task Review: Deliver complete failure contexts without tail truncation

- Task: `20261218041153_deliver-complete-failure-contexts-withou`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T04:25:59+00:00

## Summary

The change removes the length-driven cuts that shortened failure texts at their ends across every assembly point that carries them: the QA output recorded into the failure message, the failed test output stored on the task result and read by the console/controller observations, and the respec issue carried through the task-respec prompt and the controller's failure context. The QA and review report items read into the controlling agent's window were being looked up under doubled suffixes and therefore never carried the QA output at all; the path correction is what makes the QA output actually reach that role, so it is required by the task rather than incidental. Ordinary-size contexts are unchanged because every removed bound passed short text through untouched (the remaining logic is the same `.strip()`), and the instruction text of the roles is untouched, honouring AC-8. The added tests exercise real failure output (a failing subprocess run and task artifacts) at twelve thousand characters plus a distinct tail marker and assert the whole text including the ending, so a return of the cut fails the suite; no tests were deleted or weakened, and the existing test premise was extended rather than loosened.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/coding_agent.py`
- `src/forgel/console.py`
- `src/forgel/controller.py`
- `src/forgel/task_qa.py`
- `tests/test_console.py`
- `tests/test_controller.py`
- `tests/test_runtime_ops.py`
- `tests/test_task_qa.py`

## Requirements

- FR-1 / AC-1: the QA output carried by a failure context arrives complete, with the final characters present and unchanged.: pass — src/forgel/task_qa.py no longer slices the evidence to 1200 characters when building the failure detail; src/forgel/console.py reads the QA report with limit=None; the controller's QA report item path was corrected so the report is actually read. tests/test_task_qa.py, tests/test_console.py and tests/test_controller.py assert the full 12k QA output and its QA-TAIL-MARKER.
- FR-2 / AC-2: the output of the failed test run arrives complete.: pass — src/forgel/coding_agent.py stores the test output without the 6000-character cap; src/forgel/console.py drops `_tail_text` for the final test output; src/forgel/controller.py no longer cuts the transcript observation at 1500 characters. Tests assert the whole 12k test output and its TEST-TAIL-MARKER in the console observation and in the controller's situation, task and transcript items.
- FR-3 / AC-3: the text of the respec issue arrives complete.: pass — The respec issue is carried whole through the failure message and into the task_respec prompt; tests/test_runtime_ops.py asserts the 12k issue and its tail marker in the model prompt, and tests/test_controller.py asserts it in the failure and situation items.
- FR-4 / AC-4: no length bound shortens the three texts, including when one context carries all three at once.: pass — tests/test_controller.py.test_a_failure_context_carries_all_three_long_texts_whole builds a single task_failure window carrying all three long texts and asserts each arrives whole with its marker.
- FR-5 / AC-5: a long failure text's ending arrives at the reading role.: pass — Every added test uses text well past the previous cutoffs with a distinct end marker asserted by equality or containment; the reviewer read the assertions and they check the full body, not a prefix.
- FR-6 / AC-6: a return of the tail cut is reported by the studio's verification.: pass — The suite compares full text, so re-introducing any of the removed caps (1200, 1500, 3000, 6000, 8000, 2000) fails the new assertions rather than passing silently. The proof uses real failing subprocess output and real task artifacts, not documentation text.
- FR-7 / AC-7: ordinary-size failure contexts deliver the same content as before, in the same situations and with the same surrounding context.: pass — Each former bound returned the stripped text untouched for short input, and the replacement path still applies the same strip, so short texts are byte-identical. tests/test_console.py.test_an_ordinary_failure_context_is_unchanged pins this for the console observation, and the diff leaves the surrounding context structures and the order of the three texts intact.
- AC-8: the instruction text of the roles that read failure contexts gains no concrete failure scenario, incident or named example.: pass — The SYSTEM_PROMPT texts in coding_agent.py and controller.py are unchanged by this diff; only the assembly code is touched.
- Non-goals: no change to audit prompt rules or result format, to which roles receive failure contexts or when, to what roles do with the text, to very large context handling, to the interactive client, or to declared e2e scenarios.: pass — The diff touches only the three named texts and closely related report reads; no prompt rules, audit result format, recipient set, client code or end-to-end declaration is altered.
- Quality: every file the change needs is present, no unrelated, temporary, debug or generated file is committed, and no test is deleted or weakened.: pass — The attributed commit contains only the two product modules that assemble failure contexts, the two modules that record and read the texts, and their four test modules; no test removals were detected and the added assertions tighten rather than loosen coverage.

## Blocking

- none

## Test Removals

- none


