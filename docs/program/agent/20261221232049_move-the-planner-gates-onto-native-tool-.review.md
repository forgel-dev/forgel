# Task Review: Move the planner gates onto native tool calling

- Task: `20261221232049_move-the-planner-gates-onto-native-tool-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T00:28:19+00:00

## Summary

The attributed change moves the three planner-facing gates onto the shared native structured-call foundation: the release requirements gate, the planner's correction decision (new planner_correction_declaration, _correction_message, _correction_payload and _GateClient in planner.py) and the audit/review verdict gate. Each role declares only its stage actions, runs returned calls in order with results fed back, and reaches a judgment; the decision rule keeps the structured-text fallback, unknown or malformed calls return a failed result without stopping the loop, and no turn limit or retry counter is added. Per-role native coverage (tests/test_specs_native.py, tests/test_planner_native.py, tests/test_release_train.py, tests/test_question_native.py) and a real-engine driver (tests/e2e/run_planner_gates_native_e2e.py, declared with its three named scenarios in environment.yaml and documented in tests/e2e/README.md) exercise the real model client over a local deterministic stand-in service with fresh state per scenario and a re-ordered second pass. Recorded owner questions and answers, the shared question mechanism, findings filtering and the recorded-evidence rules of the verdict gate are unchanged, no unrelated or temporary file is committed, and the declared task test command and QA gate pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/native_tools.py`
- `src/forgel/planner.py`
- `src/forgel/release_train.py`
- `src/forgel/specs.py`
- `tests/test_planner_native.py`
- `tests/test_question_native.py`
- `tests/test_release_train.py`
- `tests/test_specs_native.py`
- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_planner_gates_native_e2e.py`
- `tests/test_e2e.py`

## Requirements

- **AC-1**: Given a model service with native structured calls, the release requirements gate offers its declared stage actions, runs returned calls in order with each result fed back, and reaches a final judgment without action text in prose or guessed action text.: pass — specs.py drives the release requirements gate through run_decision with the submit_release_review decision action; native_tools.py adds NATIVE_DECISION_INSTRUCTION and the decision_names re-ask branch so a prose or fixed-JSON answer is not accepted while native calls are available, and tests/test_specs_native.py covers declaration, order and result feedback.
- **AC-2**: Given a model service with native structured calls, the planner's correction decision offers its declared actions, runs returned calls in order with results fed back, and produces the same correction outcomes as the prior behaviour.: pass — planner_correction_declaration declares respec/revise/ask as decision actions; _correction_payload validates them with the same rules as the prior text path and plan_project's review loop drives them through the shared decision loop; tests/test_planner_native.py covers each correction outcome on the native path.
- **AC-3**: The verdict gate's model-involved judgment uses native declaration and structured calls, and valid and invalid returned audit or review results are still accepted or rejected with the same recorded-evidence reasoning and without added findings.: pass — release_train.py gains AUDIT_VERDICT_GATE_DECLARATION and runs the gate through the shared decision loop while the deterministic recorded-evidence rules stay as before; tests/test_release_train.py keeps the pass/fail and return-to-auditor cases and adds native-path cases.
- **AC-4**: Review of the declared actions of all three roles shows only actions allowed at their stage and no cross-stage action offered or accepted.: pass — Each declaration contains only its stage's actions: respec/revise/ask for the correction decision, the release review submission for the requirements gate, the verdict decision for the audit gate; _native_call rejects an undeclared action name with a failed result.
- **AC-5**: With a model service that has no native structured-call capability, each of the three roles reaches the same final judgment through the preserved structured-text path as through the native path.: pass — run_decision keeps the text loop with DecisionRule.from_text when the client lacks supports_tools or complete_with_tools; both paths share the same payload normalisers, and each role's test file exercises the fallback and compares outcomes with the native path.
- **AC-6**: A gate that performs many valid action rounds, beyond any small fixed count, completes its judgment without a new limit or counter interrupting it.: pass — The native and text loops in native_tools.py are unbounded while-loops and the change adds no counter or cap; the role tests exercise a long action sequence to a decision.
- **AC-7**: An unknown, disallowed or malformed call receives a failed action result, and the gate continues to a final judgment instead of being stopped by that call.: pass — _native_call returns 'call failed: ...' for an unknown action name and for arguments that are not valid JSON or not an object; the loop feeds the failure back and continues, as exercised in the per-role native tests.
- **AC-8**: Regression evidence shows unchanged verdicts, findings filtering, deviation judgments, correction outcomes and reported errors for the same inputs, and unchanged native behaviour of the coding agent, the controller and the chat agent.: pass — The change only routes the three gates through the existing decision loop and shares the prior payload validation; no file of the coding agent, controller or chat agent is touched, and the pre-existing tests for those paths remain in place.
- **AC-9**: Recorded owner questions and answers reach the release requirements gate and the planner's correction decision; ambiguity is settled by the recorded owner answer; an unanswered ambiguity is not resolved by an assumption; and recorded owner decisions remain binding in gate judgments.: pass — The requirements gate and correction decision keep their existing recorded question/answer context; _correction_payload refuses to ask again a question already answered by the owner and returns the recorded answer instead, and the gate prompt keeps recorded owner decisions binding.
- **AC-10**: The shared owner-question mechanism's recording, delivery, answering and access semantics are unchanged, shown by review and by previously existing coverage remaining satisfied.: pass — src/forgel/questions.py is not modified; the ask path only normalises the payload into the existing question shape, and the existing question coverage remains satisfied (tests/test_question_native.py extends it).
- **AC-11**: Each of the three roles has its own coverage of the native path, the structured-text fallback path, stage-allowed actions, continuation after an invalid or disallowed call, and judgment equivalence between paths; every new or changed check is observable through the project's declared verification process, and no automated check inspects written guidance instead of behaviour.: pass — tests/test_specs_native.py, tests/test_planner_native.py, tests/test_release_train.py and tests/test_question_native.py add behavioural coverage for each role across all five aspects; they run in the unit suite and no test reads a documentation file.
- **AC-12**: The declared real end-to-end run with a model service offering native structured calls passes for the three roles; a regression that makes any of them emit action syntax in prose or fixed action text instead of native calls fails it; and the scenarios are deterministic with state reset between scenarios or related groups.: pass — tests/e2e/run_planner_gates_native_e2e.py drives the real planner, release audit and model client over HTTP against a local deterministic stand-in service, declares the three named scenarios in environment.yaml, asserts native declaration and rejection of prose/fixed-JSON actions, and starts each scenario from fresh engine home and project state with a re-ordered second pass; tests/test_e2e.py checks the declared script exists and tests/e2e/README.md documents it.

## Blocking

- none

## Test Removals

- none


