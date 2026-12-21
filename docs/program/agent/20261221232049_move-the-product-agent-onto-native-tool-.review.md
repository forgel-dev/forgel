# Task Review: Move the product agent onto native tool calling

- Task: `20261221232049_move-the-product-agent-onto-native-tool-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T23:48:25+00:00

## Summary

The attributed change moves only the product agent onto the shared native tool-calling foundation: it adds the product agent's stage declaration (repository inspection, web research, product-description update, volume sizing and the shared owner contradiction question), a turn executor that carries out returned structured calls in order, reports unoffered or unusable calls back to the model with the offered action names, keeps the existing free-text instruction and answer shape for services without tool support, and preserves the decision/roadmap/sizing guards without any new turn or call cap. The product agent's own tests are extended for the native declaration, structured execution of each action, failure reporting, the free-text fallback and repeated calls, and the QA gate and task test command pass. No other role is moved onto native tool calling, no product decision is changed and no test is removed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/product.py`
- `tests/test_product.py`
- `tests/test_question_native.py`

## Requirements

- **AC-1**: With a model service that supports native tool calling, the offered action set equals the product agent's stage actions and contains no action of another stage, and the instruction sent asks for tool calls rather than a fixed answer shape; a call naming an unoffered action, or carrying arguments that cannot be interpreted, is not carried out and the model receives a failure naming the offered actions; a test covering each behaviour exists and fails when the behaviour regresses.: pass — product_declaration() combines the research specs, update_product, size_request and the shared PRODUCT owner question only; PRODUCT_NATIVE_INSTRUCTION asks for declared tool calls instead of a fixed shape; an unoffered name or bad arguments raise _ActionError before any effect and _call_failed prefixes the reason with the declaration.names; tests assert the declaration set, the instruction and both failure behaviours.
- **AC-2**: A structured call for updating the product description, for sizing as one release, for sizing as several releases and for asking an owner contradiction question each produces the same recorded product state and owner question as the free-text path produces today; appended decisions are neither rewritten nor narrowed, an explicit owner replacement is recorded without a question, and one contradiction with no stated replacement yields exactly one question with options; the cases are driven with a model service that reports native tool support and the recorded outcome is asserted.: pass — _update reuses _normalize, _decision_change and _roadmap_change with the same request_digest, _size reuses _normalize_sizing and _sizing_problem, and _ask reuses question_store.requests_from_arguments; the product tests drive a tool-capable ScriptedModelClient through update_product, one_release sizing, several_releases sizing and the contradiction question and assert the recorded product state, the appended decision, the replacement and the single question with options.
- **AC-3**: With a model service that reports no tool support the product agent takes the free-text path, never attempts a tool call, reaches the same recorded product state and owner question through structured action objects in the free-text answer, and reports a failure naming the offered actions for an action object it did not declare.: pass — PRODUCT_TEXT_INSTRUCTION and the existing JSON answer shape are retained for the non-tool path; the tests that drive ScriptedModelClient without tool support never issue a tool call and still record the same product state and owner question, and an undeclared action object is reported with the offered action names.
- **AC-4**: Repeated calls of the same action are neither capped, counted nor stopped by the product agent and the sequence continues until the model answers; the existing behaviour of the coding agent, the controller and the chat agent is unchanged and their existing tests pass unchanged; no recorded product decision is added, narrowed or rewritten by this work.: pass — The new turn executor holds no turn, call or repeat counter; a repeated-call test drives the same action many times until the model states its final answer; no coder, controller or chat agent code or test files are touched and no decision artifact is edited.
- **AC-5**: A reviewer confirms that the product agent's own tests exercise every declared action and both paths, and that no role other than the product agent was moved onto native tool calling in this change.: pass — The attributed files are src/forgel/product.py, tests/test_product.py and tests/test_question_native.py; the product tests cover every declared action (list_files, read_file, search_files, web_search, web_fetch, update_product, size_request, owner question) and both native and free-text paths, and no other model-using role is touched.
- FR-5: The product agent holds no hard limit and no retry counter that interrupts the development loop.: pass — No cap, counter or stop was added; the native instruction asks the model to repeat while actions are needed and then answer.
- FR-6: The existing native behaviour of the coding agent, the controller and the chat agent is unchanged by this work.: pass — The change is confined to the product module and its tests; the shared native_tools foundation and the other native roles are untouched.

## Blocking

- none

## Test Removals

- none


