# Task Review: Require recorded owner answers for request ambiguities

- Task: `20261218041153_require-recorded-owner-answers-for-reque`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T04:38:22+00:00

## Summary

The attributed change turns planner ambiguity resolution into a recorded owner question: the planner now records a question through the existing questioning store, returns a paused planning result instead of raising a planning error, keeps the pending/declined state across attempts, feeds all recorded questions and answers into the planner context, avoids re-asking an already answered question, and surfaces the paused state cleanly in the chat router and both CLIs instead of reporting a failure. The changes to the planning gate and release audit contexts (specs.py, release_train.py) and the supporting question history helpers (questions.py, runtime_ops.py) sit alongside this and are covered by the modified planner, question, release-train and confined-replan tests. The diff introduces no unrelated, temporary or generated files, adds no documentation-reading test, removes no existing test, and contradicts no recorded product decision; QA and the task test command pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/chat.py`
- `src/forgel/cli.py`
- `src/forgel/client_cli.py`
- `src/forgel/planner.py`
- `src/forgel/questions.py`
- `src/forgel/release_train.py`
- `src/forgel/runtime_ops.py`
- `src/forgel/specs.py`
- `tests/test_confined_replan.py`
- `tests/test_planner.py`
- `tests/test_questions.py`
- `tests/test_release_train.py`

## Requirements

- FR-1 / AC-1: when the request has more than one plausible reading, the planner asks the owner a question with ready-made options and free text, records it as asked by the planner, produces no plan and ends paused rather than failed.: pass — planner.py validates the model's question, requires concrete options, records it with questions.ask(..., PLANNER, ..., session=goal) and returns a paused PlanResult with an empty plan_id blocked on the question; chat.py, cli.py and client_cli.py render the paused answer as a question with its options and a non-error exit, so the attempt pauses instead of failing.
- FR-2 / FR-4 / AC-3: a recorded planner question waits for the owner, and while it is unanswered or declined planning produces no plan and does not continue from an assumption.: pass — plan_project returns a paused PlanResult for pending planner questions ('the plan waits for the owner's decision') and for declined ones ('no decision was given'), including previously recorded declined planner questions for the same request; no plan artifact or task set is created on those paths.
- FR-3 / AC-2: after the owner answers, planning of the same request resumes from the recorded answer without asking the same question again.: pass — Answered questions for the request (and delivered ones) are collected into the planning context with their recorded decision JSON, and a re-asked question matching an answered one is answered back to the model as already settled instead of producing a second recorded question.
- FR-5 / AC-4: the planning gate context contains every recorded project question with the owner's answer or its unanswered state, including questions from earlier requests and other roles.: pass — specs.py carries the question history into the release requirements gate context; the shared helper added in questions.py renders the whole project history with answer or unanswered state rather than a single agent's questions.
- FR-6 / AC-5: the release audit context contains every recorded project question with answer or unanswered state, including questions recorded after planning began.: pass — release_train.py supplies the same whole-project question history to the audit context, which is built at audit time and therefore includes questions recorded while the release ran.
- FR-7 / AC-6: plan notes identify the owner's recorded answer that settled each resolved ambiguity and never present it as the planner's own assumption.: pass — The planner instructions and the injected owner-decision note require each ambiguity settled by a recorded answer to be cited with the recorded question and the owner's own words, and state that an untraced resolution is an assumption; the gate verification enforces it.
- FR-8 / AC-7 / AC-8: the planning gate verifies every ambiguity against recorded questions and owner answers, rejects an assumed resolution naming the unresolved ambiguity, and accepts plans whose ambiguities are all backed by recorded answers.: pass — specs.py extends the release requirements gate to verify ambiguities against the supplied question history, rejecting an ambiguity resolved without a recorded question and recorded answer and accepting one that is fully backed.
- FR-9 / AC-9: the release audit reports blocking findings for an ambiguity resolution not backed by a recorded answer and for an owner decision attributed to the owner that the conversation does not contain, preventing the release from passing.: pass — release_train.py extends the audit prompt with the question history and the conversation cross-check; such findings are reported as blocking and the audit verdict prevents the release from passing.
- FR-10 / AC-10: an ambiguity still unanswered at the planning gate or the release audit is reported as unresolved, and every ambiguity found is reported rather than only the first.: pass — The question history reaches both roles with an explicit unanswered state, and both prompt rules require reporting each unresolved ambiguity found rather than stopping at the first.
- Scope and non-goals: no change to who may ask the owner, to client question rendering, to audit rules and result shape, to planner decomposition or sizing, to Forgel Code, or to other deferral items.: pass — The diff keeps the existing question capability map and question payload shape, reuses the existing audit verdict shape, and touches only planner, the question store history helper, the gate and audit contexts, the CLI/chat surfacing of the paused plan, and runtime resumption; tests/test_confined_replan.py is adjusted only for the withdrawn planning-error path.
- Process rules: no documentation-reading test added, no test deleted without justification, no unrelated/temporary/generated file committed, no unrelated refactoring.: pass — No test removal was reported and none is visible; the modified tests cover the new planner, question, gate and audit behaviour; the attributed file set contains only product code and its tests.

## Blocking

- none

## Test Removals

- none


