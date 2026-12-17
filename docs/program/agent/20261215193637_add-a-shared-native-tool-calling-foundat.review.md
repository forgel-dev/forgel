# Task Review: Add a shared native tool-calling foundation for engine roles

- Task: `20261215193637_add-a-shared-native-tool-calling-foundat`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T15:49:34+00:00

## Summary

The task adds a single new module, src/forgel/native_tools.py, with a self-contained foundation for role action declarations (Action, ActionDeclaration), native tool defs, in-order execution of returned tool calls with results fed back as tool messages, repetition without any counter, and a text fallback that parses structured action objects and reports failed calls. tests/test_native_tools.py exercises declaration/offering, the shared native/text action set, the no-tool-support and external ScriptedModelClient text path, single and multiple native calls in order, failed calls (undeclared action, invalid JSON, non-object arguments) continuing the work, repeated turns (40 turns) with no counter, and returning the final answer unchanged. No other role is moved, the coding agent is untouched, and no extra, temporary or generated file is committed. The requirements and acceptance criteria are met, and the change is coherent and safe to commit.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/native_tools.py`
- `tests/test_native_tools.py`

## Requirements

- FR-1/AC-1: A role declares its actions once; with a tool-capable service the declared actions are offered exactly in the request.: pass — ActionDeclaration/Action produce tool specs; test_declared_actions_are_offered_exactly_natively asserts the sent tool list equals declaration.tool_specs() and the declared names, with the text path never invoked.
- FR-1/FR-3/AC-2: Native offer and text-path acceptance come from the same declaration; an action left out is not offered.: pass — parse_text checks membership in the same declaration.names used for tool_specs(); test_text_path_accepts_the_same_declared_action_set asserts the name sets match, an undeclared action is rejected as a failed call and not dispatched.
- FR-4/AC-3: A service or answer source without tool support is offered no actions and reaches its result through the text path.: pass — _supports_tools requires supports_tools plus complete_with_tools; tests cover both supports_tools=False and ScriptedModelClient (external answers), asserting no tool calls are sent and the result is reached via the text path.
- FR-5/AC-4: Native calls are carried out and their result reaches the model in the next turn, with no free-text parsing of the structured answer on the native path.: pass — _run_native appends the assistant message with the calls and a tool message per call; the test verifies the tool message content/ID in the second request and that a JSON-looking final text is returned verbatim, not parsed.
- FR-6/AC-5: A turn with several tool calls executes all of them in order and returns a result for each.: pass — The per-call loop runs in returned order and appends one tool message per call; the test asserts dispatch order and matching (tool_call_id, content) pairs.
- FR-7/FR-8/AC-6: Repetition continues until the final answer, which reaches the caller unchanged; undeclared actions and uninterpretable arguments are reported as failed calls without ending the work.: pass — _run_native/_run_text loop on action-bearing turns and return the final text unchanged (test checks leading/trailing whitespace and newline preserved). Undeclared names, invalid JSON and non-object arguments produce 'call failed: ...' tool/user messages while the loop continues, and valid calls still dispatch.
- FR-9/AC-7: No hard limit or counter of turns, attempts or repeated actions ends the work early.: pass — Both loops are unbounded `while True` with no counter; the test drives 40 successive tool-calling turns and still reaches the final answer. The module docstring states the same. The coding agent's own guards are not inherited.
- FR-10/AC-8: Coding agent behaviour, action set and existing role tests are unchanged; an external answer source without tool support still drives the text path as before.: pass — The diff adds only the new module and its tests; no existing role or coder file is touched. An external ScriptedModelClient run is covered by a test on the text path, and QA reports the repository suite passing.
- FR-11/AC-9: A role reaches the same outcome from an equivalent native tool call as from the equivalent structured free-text answer.: pass — Both paths flow through the same dispatch(name, arguments) contract with the same declaration and produce the same action call and final answer; the text and native tests exercise the same declaration and action set with equivalent arguments and results.
- AC-10: Model instructions still carry only role, state, task, constraints and provenance, with no concrete scenario, incident, failure example, named provider, tool, credential or environment.: pass — NATIVE_TOOL_INSTRUCTION is generic tool-use guidance (act through tools, results arrive next turn, state a plain-text final answer); no scenario, incident, named provider, credential or environment is added.
- Scope boundaries: no role is moved onto the foundation; no coding-agent, pipeline, gate or release-policy change; no Forgel Code change.: pass — The attributed change is limited to src/forgel/native_tools.py and tests/test_native_tools.py; no other role or product surface is modified.
- Change hygiene: every needed file present, internally consistent, and no unrelated, temporary, debug or generated file committed.: pass — Only the new module and its unit tests are committed; the untracked agent/QA notes in the worktree are control artifacts outside the task's commit.

## Blocking

- none

## Test Removals

- none


