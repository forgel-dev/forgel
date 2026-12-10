# Task Review: Add a structured agent question mechanism to the engine

- Task: `20261210103630_add-a-structured-agent-question-mechanis`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-10T10:55:11+00:00

## Summary

The attributed change adds a generic, per-agent structured question mechanism to the engine: src/forgel/questions.py defines the question store (single-select and multi-select questions with options carrying labels and descriptions, always-available own-text, pending/answered/declined states, answering/declining with refusal of empty multi-select and of a single-select answer that carries both kinds, deliveries keyed per agent and per question, and conversation items), src/forgel/client.py and src/forgel/client_cli.py expose the documented `questions` and `answer` engine commands that return the stable `questions`/`question`/`decision` payloads, session.py folds questions, answers and declines into the project's conversation history for the owner, planner.py and product.py hook the two granted agents (planner, product) with suspension while a question is pending and reporting of declines, and locale strings plus docs/engine-behaviour.md describe the delivered behaviour. tests/test_questions.py covers the work packages and no test was removed; QA passed the repository test command and the environment gate, and the unrelated release_train.py change was escalated instead of committed. No contradicted product decision, committed secret, debug artifact or weakened test was found. The behaviour-delivery audit file is a release-audit artifact, not a deliverable of this task.

## Requirements

- FR-1: a granted agent can put a decision question with a short prompt, ordered labelled/described options, and an always-available own-words answer: pass — questions.ask stores prompt and ordered Option(label, description); payload always advertises free_text, and tests assert prompt, labels, descriptions and free-text availability.
- FR-2 / AC-2: a single-select answer is exactly one thing, an option or own text, never both: pass — answer() refuses an option together with text and refuses neither; the question stays open on refusal and the delivered answer equals the single accepted choice.
- FR-3 / AC-3: the delivered answer names the chosen option with its label and description, or states it is the owner's own text, carried verbatim: pass — decision() returns choices with label and description plus own_text and the exact text; tests assert the option description and the verbatim text.
- FR-4 / AC-4: an agent that puts a question suspends its turn until an answer or decline exists and assumes no default: pass — planner.plan_project refuses to plan while a question of the planner is pending and raises PlanningError instead of continuing.
- FR-5 / FR-6 / AC-5: multi-select accepts several options plus own text and delivers exactly the chosen options in offered order plus the text: pass — Multi-select answering keeps the offered order and the tests assert the delivered set, its order and the accompanying text.
- FR-7 / AC-6: an empty multi-select answer is refused and the question is asked again: pass — EmptyAnswer/AnswerError leaves the question pending, and the answer command returns the question in its open state with a failure.
- FR-8 / FR-9 / AC-7: several pending questions form one ordered list, answered one by one, each answer attached to its own question and only to its own agent: pass — pending() returns asked order, deliveries() is filtered by the asking agent and by undelivered state, and answers are keyed by question id so an answer cannot be applied to another question.
- FR-10 / AC-8: only an agent holding the capability can ask; others continue as before: pass — AGENT_CAPABILITIES grants the capability per agent (product, planner in this release) and _require raises QuestionNotAllowed for any other agent.
- FR-11 / AC-9: a declined or unanswered question tells the asking agent that no decision was given and it does not proceed on an invented answer: pass — decline() records the declined state, the decision payload marks declined, and the planner branch reports the decline instead of continuing; the answer command exposes the decline outcome.
- FR-12: the mechanism is generic; an agent granted the capability later can ask without changing the mechanism: pass — Granting is a single mapping entry; the question, answer and delivery paths contain no agent-specific logic.
- FR-13 / AC-10: every question, answer and decline stays visible in the project's conversation history together with the asking agent: pass — session.conversation merges question_store.conversation_items into the project's read, and each item carries the asking agent.
- Task constraints: one coherent change with every needed file, no unrelated/temporary/generated files, no weakened or deleted tests, no unrequested interfaces: pass — The module, its wiring, locales, tests and the engine-behaviour description are present and consistent; no test was removed; the unrelated release_train.py change was escalated and is not part of the commit; the new commands are the engine side of the documented command surface the later client task consumes.
- Documentation is text judged by review and states behaviour and stable interfaces without volatile implementation detail: pass — The new section 8 of docs/engine-behaviour.md states observable behaviour, the command surface and its payload fields; no timing, internal structure or test-duration detail was introduced, and no test reads the document.

## Blocking

- none

## Test Removals

- none


