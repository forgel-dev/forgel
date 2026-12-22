# Task Review: Move the requirements writer onto native tool calling

- Task: `20261221232049_move-the-requirements-writer-onto-native`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T04:23:11+00:00

## Summary

The attributed change moves the requirements writer onto the shared native action mechanism. src/forgel/specs.py now builds one requirements-writer declaration from the five read-only research actions (list_files, read_file, search_files, web_search, web_fetch) plus that role's owner-question action, offers exactly those tool definitions when the model service supports structured calls, carries returned calls out in order with each result fed back, answers an undeclared action or unusable arguments with a failure result and continues, and keeps the free-text route otherwise. The specification content is preserved by extracting the shared field and rule block used by both the text and the native prompt, adding only a native header that routes actions to the tools and asks for the final specification as the plain final answer. No limit, attempt counter or repeat counter was added, the free-text fallback texts are intact, and no other role's path was touched. tests/test_specs_native.py adds the role's own coverage and tests/test_question_native.py was re-aimed rather than deleted; the recorded environment, QA and task test runs passed and no test removal was reported.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/specs.py`
- `tests/test_question_native.py`
- `tests/test_specs_native.py`

## Requirements

- **AC-1**: On a model service that supports structured action declarations, the role's requests offer exactly its declared stage actions, and the role does not demand a fixed structured answer in free text.: pass — write_task_spec selects SPEC_NATIVE_SYSTEM_PROMPT and passes requirements_writer_declaration() tool specs when the client supports structured calls; the native prompt replaces the old 'Return exactly one JSON object' action demand with a plain-text final answer and forbids writing actions or questions as text.
- **AC-2**: The declared set contains no action outside the role's stage and contains every action the role can take, including repository inspection, external-source research and owner-question handling.: pass — requirements_writer_declaration combines _RESEARCH_ACTION_SPECS (the five read-only RESEARCH_ACTIONS: list_files, read_file, search_files, web_search, web_fetch) with question_store.declaration(REQUIREMENTS_WRITER, ...), which contributes only the owner-question action for that capability; no editing, commit, planning or acceptance action is declared.
- **AC-3**: A turn returning several calls carries them out in order, feeds each result back, and the role returns the model's final specification unchanged.: pass — The for-loop over reply_calls dispatches each call in returned order and appends a tool message keyed by its call id with the observation; the loop continues until a usable specification arrives, which is then parsed and returned as before without rewriting its content.
- **AC-4**: A call with an undeclared action or unusable inputs yields a failure result to the model, and the role continues.: pass — An undeclared name receives a 'call failed: unknown action ...; available actions: ...' tool message; _native_tool_arguments rejects non-JSON, non-object and missing-required inputs with a 'call failed' message; RepoActionError and QuestionError become 'call failed'/'error:' observations. In each case the loop continues instead of aborting.
- **AC-5**: On a model service without structured action support the role produces the same specification through the existing free-text route, including carrying out action requests written in the answer.: pass — When native is false the client is driven through the unchanged text route: SPEC_SYSTEM_PROMPT is rebuilt from the original text header, the shared fields and rules, and the original JSON-only tail; the text question/action instruction and the JSON retry message are unchanged, so action objects written in the answer are still parsed and executed.
- **AC-6**: A model service able to return structured calls never receives the role's own actions through the free-text action route.: pass — With a structured-capable client the native system prompt, native question instruction and TOOL_MARKUP_INSTRUCTION retry are used instead of the free-text action examples and JSON demand; the test client in tests/test_specs_native.py asserts the text path is never taken.
- **AC-7**: Every specification section and every rule the role applied before the change is still produced and still enforced on the structured route.: pass — Both prompts share _SPEC_FIELDS_AND_RULES, which still lists every section (problem, outcome, product intent, user experience, scope, non-goals, requirements, acceptance, constraints, e2e, assumptions, external dependencies, risks, goals, user decisions, user stories, open questions, related documents, revision history) and every rule (research before asking, respec, owner-only open questions, reference products, real acceptance checks, review-only documentation judgement); the native header adds only the tool route and the plain final answer.
- **AC-8**: The role's own tests pass for the structured route, the fallback route, the stage boundary and the absence of an interrupting counter, and the existing checks of the product still pass.: pass — tests/test_specs_native.py adds the role's structured and fallback route tests and the stage-boundary check of the declaration; tests/test_question_native.py was re-aimed at the new writer declaration for the changed behaviour and no test was deleted or weakened. The recorded environment, QA and task test commands exited 0.
- **AC-9**: Review of the change confirms that no counter or limit interrupts the role's loop, that the free-text fallback stays intact, and that the other roles' structured paths are unchanged.: pass — The diff adds no attempt, turn or repeat counter and no new bound; the pre-existing MAX_SPEC_CHARS observation slice only caps an individual tool result, as the text route already did, and never stops the loop. The free-text prompts and retry message keep their wording, and the only product file changed is the requirements-writer path in src/forgel/specs.py, leaving the coding agent, controller, chat agent and shared native foundation untouched.
- FR-1 / FR-2 / FR-3: The role declares only its stage actions, each with a readable description and declared inputs including every required one, and works through returned calls instead of a fixed free-text action answer.: pass — Each _RESEARCH_ACTION_SPECS entry has a description and typed properties; required tuples reference declared property names (path, pattern, query, url) and list_files declares none; the owner-question action comes from question_store with its own description and inputs.
- FR-4 / FR-10: Calls are carried out in order, several may arrive together, results are fed back, the loop runs until the final answer, and no hard limit or counter interrupts it.: pass — The native dispatch loop processes every call of a turn and appends each result; no counter, attempt cap or repeat cap was added in the role or in the mechanism it relies on.
- FR-11: The already-existing structured paths of the coding agent, the controller and the chat agent keep their current behaviour.: pass — Attributed files are src/forgel/specs.py, tests/test_question_native.py and tests/test_specs_native.py; src/forgel/native_tools.py, the controller, the chat agent and the coding agent are not modified.

## Blocking

- none

## Test Removals

- none


