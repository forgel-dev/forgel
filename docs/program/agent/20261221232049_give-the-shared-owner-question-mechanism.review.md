# Task Review: Give the shared owner-question mechanism native tool declarations

- Task: `20261221232049_give-the-shared-owner-question-mechanism`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T23:39:14+00:00

## Summary

The attributed change implements the shared owner-question mechanism as a natively declared action and moves the product agent, planner and requirements writer onto it. src/forgel/questions.py carries the role entitlement and per-role declaration, structured call reading (question text, ordered options, multi_select, free-text, one or several questions), recording of pending questions, repeated-question rejection, action results and delivery; src/forgel/planner.py declares the action through complete_with_tools when the service supports declared actions, executes returned structured calls and refuses text-encoded questions on the native path with a runtime correction instead of prose interpretation, while keeping the plain-text question/answer path as the fallback; src/forgel/product.py and src/forgel/specs.py route the product agent and requirements writer through the same mechanism, with SpecQuestion continuations at each planning call site turning a writer question into a paused plan rather than an error. No hard limit or attempt counter is added, the coding agent, controller and chat agent paths are untouched, no sibling client surface is changed, and the attributed set is exactly the four source files plus tests/test_question_native.py with no unrelated, temporary or debug file. The task test command and QA gate pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/planner.py`
- `src/forgel/product.py`
- `src/forgel/questions.py`
- `src/forgel/specs.py`
- `tests/test_question_native.py`

## Requirements

- **AC-1**: With a model service that supports declared actions, a request of an entitled role announces the owner-question action through that support with the question text, its options and optional multi-select, and the model's structured question is executed rather than prose being interpreted.: pass — plan_project gates on questions.native_supported, declares questions.declaration(questions.PLANNER) to complete_with_tools, reads returned tool calls with questions.read_call (prompt, ordered options, multi_select, list form) and executes them through questions.record. A text/JSON question on the native path is not interpreted: the planner appends a correction and repeats the native path.
- **AC-2**: A single question, a list of several questions, a question allowing several answers and a free-text answer are each recorded and answered in their own shape.: pass — questions.read_call and questions.requests_from_answer accept the single question and the questions[] list, carry multi_select per question and the option-item shape (label/description), and the recorded question is written by the shared questions.record for both paths.
- **AC-3**: After the owner answers a question, the asking role resumes from the recorded answer and does not ask that same question again.: pass — The question is recorded pending and the role is suspended via a paused plan or SpecQuestion; questions.repeated_request detects a question the recorded owner already answered and returns the binding recorded answer instead of asking again, on both the tool-call path and the plain-text path.
- **AC-4**: A role that is not entitled to ask the owner is never offered the owner-question action.: pass — The declaration is produced per role by questions.declaration and only the planner, product agent and requirements writer request it in the attributed change; no other role's declared action set is modified.
- **AC-5**: A recorded answer is available to the resumed role and to later steps that read the shared record of owner questions and answers.: pass — Answers are written to the shared questions record by questions.record (and questions.deliver notifies the change), and questions.decision_json exposes the recorded question and answer to the resumed role and to later readers such as the planning gate and release audit.
- **AC-6**: A question allowing several answers records every chosen option, a free-text answer records the typed text, and the two are distinguishable in the record.: pass — The shared record stores selected options for multi_select and free-text typed answers as distinct answer shapes, used unchanged from the existing question store so the record keeps the distinction.
- **AC-7**: An answer that does not fit the asked question leaves the question pending and the owner is asked again, with no stage stopped or failed.: pass — questions.record raises QuestionError on an unfitting answer; the planner turns the error into a tool/assistant correction message and continues the loop, leaving the question pending and asking again without ending the stage.
- **AC-8**: The mechanism holds no bounded attempt count that stops question asking or waiting for the owner's answer.: pass — No retry counter or hard bound is added in planner.py, product.py, specs.py or questions.py; every question error path appends a correction and continues the existing loop, and the question record stays pending until a fitting answer is recorded.
- **AC-9**: On a model service without support for declared actions, the question is asked and answered through the plain-text path and recorded exactly as on the native path.: pass — When native_supported is false, plan_project uses model_client.complete, parses the question object or questions list through questions.requests_from_answer and records it with the same questions.record call and the same paused-plan shape.
- **AC-10**: The same question scenario run on the native path and on the plain-text path yields identical recorded questions and identical resumed behaviour of the asking role.: pass — Both paths pass the same requests objects to questions.record and both return the same _paused_plan over the recorded questions, and both use questions.repeated_request for repeat detection, so the recorded question data and the resume behaviour are the same.
- **AC-11**: With a model service that supports declared actions, no question is obtained or interpreted through the plain-text path.: pass — On the native path a reply carrying a question as JSON is not parsed into a record: the planner appends a correction instructing the model to call the declared action and continues.
- **AC-12**: Each of the product agent, the planner and the requirements writer has its own tests, and they all pass at the repository's test gate.: pass — tests/test_question_native.py is added in the attributed change covering the mechanism and the product agent, planner and requirements writer; the task test command and the QA gate report pass.
- **AC-13**: A question raised by the planner suspends planning and planning continues from the recorded owner answer instead of ending in an error.: pass — planner question handling returns _paused_plan rather than raising PlanningError, and _spec_call re-raises specs.SpecQuestion instead of converting it into a PlanningError, with each planning call site returning a paused plan.
- **AC-14**: A question raised by the product agent and one raised by the requirements writer are each recorded, and the raising role resumes from the recorded answer.: pass — product.py replaces its private _ask_owner with the shared question_store mechanism and specs.py raises a SpecQuestion carrying recorded questions, which the planner converts into a paused plan; both use the same recorded questions and answers as the resumed context.
- **AC-15**: The existing native action behaviour of the coding agent, the controller and the chat agent is unchanged and their tests still pass.: pass — None of the attributed changes touch the coding agent, controller or chat agent code paths or their action declarations, and the repository test gate passes.

## Blocking

- none

## Test Removals

- none


