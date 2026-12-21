# Task Review: Extend the shared native tool-calling layer to single-shot decision roles

- Task: `20261221232049_extend-the-shared-native-tool-calling-la`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T23:29:07+00:00

## Summary

The attributed change extends the shared native tool-calling layer with a single-decision path: Action gains a decision flag, ActionDeclaration exposes its decision action names, DecisionRule pairs the existing one-per-role declaration with the role's own call-to-decision and text-to-decision readers, and run_decision selects the native or free-text path under the same routing rule as run_role. The native path offers exactly the declared tools, executes returned calls in order with results fed back, re-asks on tool markup instead of parsing it, and treats a declared decision call as the role's answer; the free-text path accepts the same declared action objects and reads the same decision from plain text, so both paths converge on the same decision. Preemption checkpoints bound every executed action, no turn, attempt or repeated-action counter is introduced, and ModelUnavailable propagates unchanged from either path so the existing no-answer rule is identical. No real role was converted, consistent with the recorded non-goals. The test file grew from 433 to 1299 lines with behaviour coverage for both paths, ordering, per-call failures, markup re-ask, invalid declarations, path selection, decision equivalence, absence of limits, preemption boundaries and unavailability, and no existing test was removed. QA reported pass and the task test command passed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/native_tools.py`
- `tests/test_native_tools.py`

## Requirements

- **AC-1**: For a role using the layer, the action set offered to a tool-capable model service and the action set accepted from a free-text answer are identical and come from one declaration; verified by the engine's own tests.: pass — run_decision and run_role take one ActionDeclaration; tool_specs() builds the native tools and parse_text() accepts action objects from that same declaration, so the offered and accepted sets cannot diverge; tests compare the two sets.
- **AC-2**: An action outside a role's declaration is refused and reported on both the native and the free-text path, and nothing is executed for it; verified by the engine's own tests.: pass — _native_call returns a failure naming the declared actions for an undeclared name and dispatch is skipped; parse_text yields a ParsedAction error containing the declared names and both decision loops turn it into a failure result without dispatching.
- **AC-3**: A declaration that names no action or names two actions the same is refused as invalid; verified by the engine's own tests.: pass — ActionDeclaration.__init__ raises ValueError for an empty name and for a duplicate name; those tests remain in place and pass.
- **AC-4**: The action names, descriptions and required arguments offered to the model are exactly those the role declared; verified by the engine's own tests.: pass — Action.tool_spec emits name, description, properties and required verbatim; a new test compares each offered tool's name, description, properties and required list against the declared actions.
- **AC-5**: With a tool-capable model service, the calls a role returns are executed in the order returned and their results reach the model before its next turn, and the role's final answer or decision is unchanged; verified by the engine's own tests.: pass — _run_native_decision walks the returned calls in order, appends a tool message per call to the conversation before the next completion call, and returns the DecisionRule decision object unmodified.
- **AC-6**: A turn carrying several structured calls executes all of them in order; a turn carrying none ends the run and returns that turn's answer; verified by the engine's own tests.: pass — The call loop dispatches every returned call in sequence; a reply with no tool calls goes to rule.from_text and returns the decision, otherwise the model is asked again.
- **AC-7**: An unknown action or unreadable arguments in a structured call yields a failure result for that call alone and the model is asked again, with none of that call's effects observed; verified by the engine's own tests.: pass — _native_call rejects unknown names, invalid JSON arguments and non-object arguments; the failure is appended as that call's tool result, dispatch is skipped, and the loop re-asks the model.
- **AC-8**: An answer from a tool-capable service that carries action markup in text is asked again rather than parsed as actions; verified by the engine's own tests.: pass — A call-free reply matching looks_like_tool_markup appends TOOL_MARKUP_INSTRUCTION and continues without parsing the text, in the decision path and the updated native role path.
- **AC-9**: For the same declared actions, a model service without tool support reaches the same outcome through the free-text path as a tool-capable service reaches through the native path; verified by the engine's own tests.: pass — Both decision loops share the same declaration, DecisionRule and dispatch, producing the same decision object; tests run the same scenario on a tool-capable and a non-capable client and compare outcomes.
- **AC-10**: On the free-text path an undeclared action is refused and reported, a plain answer ends the run and is returned unchanged, and a role that declares no actions behaves as before; verified by the engine's own tests.: pass — _run_text_decision reports parse_text errors without dispatching, returns rule.from_text(raw) when no action object is present, and run_decision routes a role with an empty declaration to the text path.
- **AC-11**: On the free-text path the results of executed actions are given back to the model before it is asked again, in the order the actions appeared; verified by the engine's own tests.: pass — Action objects are iterated in parse order and each result is appended as a user message before the next completion call.
- **AC-12**: A role that obtains one decision through the shared layer yields the same decision on a tool-capable service and on a service without tool support; verified by the engine's own tests.: pass — The decision comes from DecisionRule.from_call on the native path and from DecisionRule.from_call or from_text on the text path and is returned unchanged; tests assert the identical decision object on both paths.
- **AC-13**: Each role that adopts the layer has behaviour coverage of the native path, the free-text path and its stage-allowed action set; verified by the engine's own tests.: pass — No real role is converted in this task (recorded non-goal), so the shared decision path is the layer that adopts it and tests cover its native path, its free-text path and its declared decision and non-decision action set.
- **AC-14**: Path selection follows the same rule for every role: native when the service supports tool calling and the role declares actions, free-text otherwise; verified by the engine's own tests.: pass — run_decision and run_role both branch on `declaration and _supports_tools(client)`, where _supports_tools requires the capability flag and a callable complete_with_tools.
- **AC-15**: A role converted to the layer accepts only the actions its stage declares and no other; verified by the engine's own tests.: pass — Only names present in the single ActionDeclaration are dispatched; both paths refuse anything outside it and list the declared names.
- **AC-16**: No turn, attempt or repeated-action limit exists: a role that keeps requesting actions is asked again until it states its final answer or decision, and no interruption of the run is observed for that reason; verified by the engine's own tests.: pass — Both decision loops are unbounded while-loops with no counter; tests drive repeated action turns and confirm the run continues to the stated decision.
- **AC-17**: An answer without a usable decision is asked again with no additional counter introduced by the layer, while a complete absence of answer behaves identically on the native and the free-text path under the existing rule; verified by the engine's own tests.: pass — A (None, reason) from the rule appends a re-ask instruction and continues; ModelUnavailable from the client is not caught in either loop, so it propagates unchanged from both paths, and tests establish the same behaviour on each.
- **AC-18**: An owner message arriving between two executed actions takes control at that boundary for a role using the layer, including a role that obtains a single decision; verified by the engine's own tests.: pass — preemption.checkpoint() is called before and after every executed action in both decision loops, so a preemption lands between actions of a single-decision role; tests mock the checkpoint and assert it is called at those boundaries.
- **AC-19**: A decision is not lost or altered by the layer when a role needs actions in more than one model turn before it states that decision; verified by the engine's own tests.: pass — Non-decision action results are fed back and the conversation continues until a decision is stated; the returned object is the DecisionRule output with no wrapping or alteration.
- **AC-20**: The native tool-calling behaviour of the coding agent, the controlling agent and the chat agent is unchanged and their existing behaviour coverage still passes; verified by the engine's own tests.: pass — run_role's signature and native/text routing are untouched apart from the spec-required markup re-ask; no existing test was removed and the task test command plus QA gate passed.
- **AC-21**: Every role that already reaches its result on a service without tool support still does so unchanged; verified by the engine's own tests.: pass — The free-text paths of run_role and the new run_decision both go through the existing complete() call with the same declaration parsing; the existing no-tool-support tests remain and pass.

## Blocking

- none

## Test Removals

- none


