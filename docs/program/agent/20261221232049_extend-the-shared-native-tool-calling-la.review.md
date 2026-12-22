# Task Review: Extend the shared native tool-calling layer to single-shot decision roles

- Task: `20261221232049_extend-the-shared-native-tool-calling-la`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T04:18:59+00:00

## Summary

The change in src/forgel/native_tools.py extends the shared native tool-calling layer so a single-decision role declares its stage-allowed actions once (Action gains a decision marker, ActionDeclaration exposes decision_names) and drives them on both paths through run_decision and DecisionRule: structured calls are executed in returned order with results fed back before the next turn, a declared decision action yields the decision returned unchanged, unknown actions and unreadable arguments produce per-call failure results, tool-call markup on a tool-capable service is asked again rather than parsed, path selection depends only on tool support and a non-empty declaration, no turn or attempt counter is added, preemption checkpoints bracket each executed action, and the existing run_role and role free-text paths stay in force with the same declaration. tests/test_native_tools.py adds behaviour coverage for the native and free-text decision paths, exact offered tool definitions, unknown-action and malformed-call rejection, markup re-asking, path selection, preemption boundaries, unbounded repeated-action runs, unavailable-model parity, and the preserved foundation tests; QA and the task test command pass. Only the two attributed files change, with no excluded role, client, e2e scenario, new dependency or documentation-reading test.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/native_tools.py`
- `tests/test_native_tools.py`

## Requirements

- A model-using role declares the set of actions allowed at its stage once, and that single declaration both forms the native tool definitions offered to a tool-capable model service and defines the action requests accepted from the model's free-text answer, so the two paths cannot diverge.: pass — ActionDeclaration remains the single declaration: tool_specs() feeds complete_with_tools and parse_text() reads free-text action requests from the same action list.
- For a role using the layer, the action set offered to a tool-capable model service and the action set accepted from a free-text answer are identical and come from one declaration; verified by the engine's own tests.: pass — tool_specs() and parse_text() derive from the same declared names; test_text_path_accepts_the_same_declared_action_set compares the offered tool names with declaration.names and drives the text path from that declaration.
- An action outside a role's declaration is refused and reported on both the native and the free-text path, and nothing is executed for it; verified by the engine's own tests.: pass — _native_call and parse_text both reject names not in the declaration with a message listing declaration.names; neither path dispatches an undeclared action, and the tests assert the reported failure.
- A declaration that names no action or names two actions the same is refused as invalid; verified by the engine's own tests.: pass — ActionDeclaration.__init__ keeps the empty-name and duplicate-name ValueError checks and the existing tests for both remain in the file.
- The action names, descriptions and required arguments offered to the model are exactly those the role declared; verified by the engine's own tests.: pass — tool_specs() emits each declared name, description, properties and required list verbatim; test_offered_tools_carry_exact_declared_details asserts all four against the declaration.
- With a tool-capable model service, the calls a role returns are executed in the order returned and their results reach the model before its next turn, and the role's final answer or decision is unchanged; verified by the engine's own tests.: pass — _run_native_decision appends one tool message per call before the next complete_with_tools turn and returns the rule's decision object untouched; the native ordering and result-feedback tests cover this.
- A turn carrying several structured calls executes all of them in order; a turn carrying none ends the run and returns that turn's answer; verified by the engine's own tests.: pass — The per-turn loop iterates all returned calls in order, and a call-less reply in run_role returns its text after markup rejection; the several-native-calls test covers multi-call turns.
- An unknown action or unreadable arguments in a structured call yields a failure result for that call alone and the model is asked again, with none of that call's effects observed; verified by the engine's own tests.: pass — _native_call rejects unknown names, non-JSON and non-object arguments; the failure is recorded for that call alone, dispatch is not invoked, and the loop asks again.
- An answer from a tool-capable service that carries action markup in text is asked again rather than parsed as actions; verified by the engine's own tests.: pass — Both native runners check looks_like_tool_markup on a call-less reply and re-ask with the markup instruction instead of returning or parsing the text; the tests exercise this on the native path.
- For the same declared actions, a model service without tool support reaches the same outcome through the free-text path as a tool-capable service reaches through the native path; verified by the engine's own tests.: pass — The decision tests drive a native client and a text client with the same declaration and rule and assert equal decisions and executed actions.
- On the free-text path an undeclared action is refused and reported, a plain answer ends the run and is returned unchanged, and a role that declares no actions behaves as before; verified by the engine's own tests.: pass — parse_text keeps unknown names with an error that is reported back, run_role returns a plain answer unchanged, and _CapableTextClient with an empty declaration asserts the text path.
- On the free-text path the results of executed actions are given back to the model before it is asked again, in the order the actions appeared; verified by the engine's own tests.: pass — _run_text_decision and _run_text append a result message per action in appearance order before the next complete() call; the text-path tests check that content in the next request.
- A role that obtains one decision through the shared layer yields the same decision on a tool-capable service and on a service without tool support; verified by the engine's own tests.: pass — run_decision returns the rule's decision unchanged and the decision tests assert identical decision objects across the native and text clients.
- Each role that adopts the layer has behaviour coverage of the native path, the free-text path and its stage-allowed action set; verified by the engine's own tests.: pass — The decision role in the tests is exercised on both the native and free-text paths with its declared agree/return/context_page action set.
- Path selection follows the same rule for every role: native when the service supports tool calling and the role declares actions, free-text otherwise; verified by the engine's own tests.: pass — run_role and run_decision both dispatch on declaration truthiness plus _supports_tools(client); _CapableTextClient with no actions asserts the text path.
- A role converted to the layer accepts only the actions its stage declares and no other; verified by the engine's own tests.: pass — Both decision runners reject any name outside declaration.names and never dispatch it; the tests assert rejection on both paths.
- No turn, attempt or repeated-action limit exists: a role that keeps requesting actions is asked again until it states its final answer or decision, and no interruption of the run is observed for that reason; verified by the engine's own tests.: pass — The decision loops and the existing run_role loops are unbounded with no counter; a test drives a long repeated-action sequence and observes the final decision.
- An answer without a usable decision is asked again with no additional counter introduced by the layer, while a complete absence of answer behaves identically on the native and the free-text path under the existing rule; verified by the engine's own tests.: pass — An unusable decision re-asks with _decision_instruction carrying the rule's reason and no counter; ModelUnavailable propagates from the client identically on both paths and is covered by the tests.
- An owner message arriving between two executed actions takes control at that boundary for a role using the layer, including a role that obtains a single decision; verified by the engine's own tests.: pass — Each executed call/action in both decision runners is bracketed by preemption.checkpoint(), matching run_role; the preemption test patches the checkpoint and asserts a boundary per action.
- A decision is not lost or altered by the layer when a role needs actions in more than one model turn before it states that decision; verified by the engine's own tests.: pass — The conversation list is carried across turns and the recorded decision object is returned as produced by the rule; multi-turn action sequences are covered by the decision tests.
- The native tool-calling behaviour of the coding agent, the controlling agent and the chat agent is unchanged and their existing behaviour coverage still passes; verified by the engine's own tests.: pass — The change is confined to the shared foundation; Action.decision defaults to False and run_role keeps its behaviour with only the required markup re-ask added; QA and the task test command pass with existing coverage.
- Every role that already reaches its result on a service without tool support still does so unchanged; verified by the engine's own tests.: pass — The free-text path in run_role and the new text decision path both reach their answer or decision without tool support; the existing _NoToolSupportClient and external-answer tests remain.
- Non-goals and constraints: exclude the request-shaping roles, named gates, owner-question mechanism and remaining roadmap roles, add no e2e scenario, client change, new external dependency, hard limit or retry counter, and no automated check reading documentation.: pass — The attributed diff touches only src/forgel/native_tools.py and tests/test_native_tools.py, adds no dependency or counter, and leaves the non-goal roles untouched.

## Blocking

- none

## Test Removals

- none


