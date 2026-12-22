# Task Review: Move the task reviewer onto native tool calling

- Task: `20261222184152_move-the-task-reviewer-onto-native-tool-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T20:46:18+00:00

## Summary

The change moves the independent task reviewer onto the shared native tool-calling mechanism behind the existing capability signal: the reviewer declares only its review-stage actions (read-only inspection tools plus the pass and fail decisions, the failure carrying summary, requirements and blocking findings), records its verdict and blocking findings from the structured call through a single shared normaliser, refuses out-of-stage or malformed calls with a failed tool result instead of a verdict, and treats an answer with no structured call while native tools are available (including action syntax or tool markup written as text) as no verdict, re-asking without adding any counter or limit. The plain-text JSON path is preserved and normalises through the same function so equivalent input yields the same verdict, blocking findings and review record. The shared native mechanism and other roles are untouched, no tests were removed, new and updated repository tests cover the declaration, the stage-limited set, structured execution, the no-structured-call re-ask and the fallback, and the added behaviour documentation in docs/engine-behaviour.md is accurate and free of volatile implementation detail. QA and the task test command pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/task_review.py`
- `tests/test_task_review.py`
- `tests/test_task_review_native.py`

## Requirements

- A review driven by a model or service that supports native tool calling records its verdict from a declared review action, and its findings come from that action's arguments.: pass — review_declaration() declares the pass and fail decision actions with the verdict schema; when the native capability signal is positive the reviewer offers that declaration, and the review result is built from the returned action name and arguments via _review_decision_from_action and the shared _review_result_from_data normaliser.
- The actions offered to the task reviewer during a review are limited to review-stage actions, and both a pass and a return for rework with blocking findings are reachable.: pass — REVIEW_DECLARATION contains only the read-only inspection actions (list_files, read_file, search_files, web_search, web_fetch) plus the two decision actions pass and fail; the fail action requires blocking findings, so both outcomes remain reachable and no planning, implementation, release or gate action is offered.
- The recorded review result reflects the structured call and does not depend on parsing the prose of the answer.: pass — On the native path the result is produced solely from the structured action name and its arguments; the answer prose is never parsed for a verdict, and an answer carrying no structured call yields no verdict at all.
- With native tool calling unavailable, a review still yields pass and return-for-rework outcomes through the text-answer path.: pass — _parse_review keeps the existing JSON extraction and delegates to the same normaliser; the tool declaration is empty when the capability signal is negative and the prompt still asks for the JSON verdict object returned one action per turn.
- With native tool calling available, an answer carrying no structured call produces no review verdict and causes another ask of the model.: pass — A reply without a structured decision is not accepted as a verdict while native tools are offered; the reviewer issues another ask, using the tool-markup instruction when the reply looks like tool markup and a plain re-ask otherwise.
- Repeated answers without a structured call keep producing further asks rather than ending at a fixed count, and no hard limit or retry counter that interrupts the development loop is introduced.: pass — The native re-ask loop adds no attempt counter or bound; only the pre-existing model-unavailability handling remains, so repeated unstructured answers keep producing further asks.
- The coding agent, the controller and the chat agent keep their existing native tool-calling behaviour, proven by their existing tests passing unchanged.: pass — The shared native_tools module is imported, not modified; no other role's source or tests appear in the attributed change and the existing tests are unchanged.
- The same review input yields the same verdict, blocking findings and recorded review result through both the native path and the text-answer path.: pass — Both paths normalise through the same _review_result_from_data function, producing the identical result structure (verdict, summary, requirements, blocking), so the recorded review outcome is the same for equivalent input.
- The reviewer's native declarations, stage-only action set, structured execution, handling of an answer without a structured call and text fallback are exercised by repository tests that fail on regression.: pass — tests/test_task_review_native.py was added and tests/test_task_review.py extended to cover the declaration, stage-limited set, structured verdict and blocking findings, the re-ask on an unstructured answer and the text-answer fallback; no test was removed and the task test command passes.
- FR-7 / non-goals: the shared native tool-calling mechanism, its transport, other model-using roles, the review outcomes and the client surface are left unchanged.: pass — The attributed change touches only src/forgel/task_review.py, its tests and docs/engine-behaviour.md; no new review outcome or meaning is added and the shared mechanism is only consumed.
- Documentation (D-106, D-109): the added text in docs/engine-behaviour.md states behaviour and stable contracts accurately, carries no volatile implementation detail, and is judged by reading only.: pass — The new paragraphs describe the declared review actions, the refusal of out-of-stage and malformed calls, the refusal of unstructured answers with re-asking and no counter, parity with the plain-text path and the fallback; the claims match the code change, and no test reading documentation was added.

## Blocking

- none

## Test Removals

- none


