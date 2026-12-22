# Task Review: Move the watchdog judge and selection agent onto native tool calling

- Task: `20261222184152_move-the-watchdog-judge-and-selection-ag`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T21:06:20+00:00

## Summary

The attributed change moves the next-release selection agent and the liveness judge onto the shared declared-action foundation (declarations, structured calls executed in order with results fed back, re-ask on unstructured markup or an unusable answer) while keeping the free-text JSON path for models without tool support. selection.py declares a single stage-bounded decision action and validates the choice through one shared validator so both paths record the identical candidate, criterion and reason and any unoffered candidate or criterion is answered back as a failed action. watchdog.py replaces the hand-written tool schema with a declaration holding the inspection actions plus one verdict decision action, with a native prompt that forbids writing the verdict as text, while the verdict meaning, the no-verdict re-ask and the five consecutive answers without any response that stop the watch are untouched. The new unit suite covers both roles on the declared-action and free-text paths, the refusal of unoffered actions and candidates, stage-bounded declarations and the unchanged coding agent, controller and chat agent; environment.yaml declares a new selection_declared_action end-to-end scenario that drives the real engine and model client over HTTP against a local deterministic stand-in and re-asks on tool markup or a fixed-form choice. QA passed the repository suite and the environment e2e, no test was removed without justification, and the change contains only files the task needs.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `environment.yaml`
- `src/forgel/selection.py`
- `src/forgel/watchdog.py`
- `tests/e2e/README.md`
- `tests/e2e/run_planner_gates_native_e2e.py`
- `tests/test_next_release_selection.py`
- `tests/test_watchdog_selection_native.py`

## Requirements

- **AC-1**: With a model that can act through declared actions, the selection agent's choice arrives as a declared action and the recorded selection names the chosen candidate and the deciding criterion; no fixed-form answer in free text is required or accepted.: pass — selection_declaration() declares one decision action; with a tool-capable client _model_choice uses the native prompt and run_decision, and the recorded selection is built from the returned action's candidate, criterion and reason.
- **AC-2**: An action naming a candidate that was never offered is answered back as a failed action, the offered candidates are unchanged, and no selection is recorded from that action.: pass — _validated_choice returns an error when _match_candidate finds nothing among the offered candidates; run_decision feeds that error back as the failed result, the offered list is never mutated and no choice is recorded.
- **AC-3**: With a model that cannot act through declared actions, the same candidate, criterion and reason are recorded from the free-text answer, and an answer carrying no usable choice is asked again instead of accepted.: pass — from_text runs the same _validated_choice over parsed JSON and returns an error for a missing or unoffered choice, which triggers the re-ask; the selection system prompt is preserved.
- **AC-4**: A recorded selection names the criterion that decided it: dependency, continuation or importance when the recorded information decided it, the next criterion when the earlier one could not be judged from that information, and queue order together with the first candidate in queue order when no criterion applied.: pass — CRITERIA and its priority text are unchanged, candidates() still returns the same queue order with queue_position, and the recorded criterion comes from the validated answer restricted to that fixed set.
- **AC-5**: The recorded selection is the same whether the choice arrived as a declared action or as a free-text answer, including the chosen candidate, the deciding criterion and the offered order of the candidates.: pass — Both paths funnel through the single _validated_choice helper and the offered list is built once, so candidate, criterion, reason and offered order are identical.
- **AC-6**: With a model that can act through declared actions the judge states its verdict as a declared verdict action, and the alive-or-hung outcome with its reason reaches the runtime unchanged.: pass — judge_declaration() adds a decision action named verdict with the alive-or-hung outcome and one reason; the judge loop consumes it into the same Verdict object and the runtime's reaction to alive and hung is untouched.
- **AC-7**: Only the actions valid at the judge's stage are offered to it; an action it did not declare is answered back as a failed action and never executed, and unstructured action text instead of a declared action is asked again.: pass — The declaration contains only the inspection actions and the verdict action; run_decision rejects undeclared names as failed actions and the native prompt forbids writing the verdict as text, as exercised by the new judge checks.
- **AC-8**: With a model that cannot act through declared actions the judge's verdict is read from the free-text answer with the same meaning, and an answer without a usable verdict is asked again and never recorded as a verdict.: pass — JUDGE_PROMPT keeps the JSON verdict form and the existing verdict parser is reused on the text path; an unusable answer produces an error and re-ask rather than a verdict.
- **AC-9**: Neither role adds a hard limit or repeat counter, the existing re-ask on an answer without a usable verdict stays in force, and only consecutive checks with no answer at all still end the watch after the existing number of such checks.: pass — NO_VERDICT_CHECKS and no_verdict_checks() are unchanged, the no-answer counting and the re-ask of answers without a usable verdict are unchanged, and the native foundation adds no turn or attempt cap.
- **AC-10**: The coding agent, the running controller and the chat agent keep their existing behaviour, shown by that behaviour remaining unchanged.: pass — Their modules are not modified by the change; the new suite imports chat_declaration, controller_declaration and the planner/coding declarations to confirm they remain valid, duplicated-proof and stage-appropriate.
- **AC-11**: Both roles are shown to work on the declared-action path, on the free-text path, against an action or candidate that was not offered, and to offer only the actions valid at their stage.: pass — tests/test_watchdog_selection_native.py exercises the selection agent and the judge on both paths, with unoffered candidate and unoffered action, and asserts the offered action names are only the stage-valid ones.
- **AC-12**: The declared next-release selection behaviour passes and records the same chosen candidate and criterion as before; a run in which either role falls back to unstructured action text or a fixed-form answer while declared actions are available turns the check red.: pass — environment.yaml declares the new selection_declared_action scenario in tests/e2e/run_planner_gates_native_e2e.py, which drives the real engine and model client over HTTP against a local deterministic stand-in, re-asks on tool markup or a fixed-form choice, and is executed by the passing environment e2e gate; the judge has no e2e scenario, the gap the specification records as a known risk and covers with its own checks.

## Blocking

- none

## Test Removals

- none


