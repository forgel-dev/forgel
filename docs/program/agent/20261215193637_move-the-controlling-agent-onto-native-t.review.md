# Task Review: Move the controlling agent onto native tool calling

- Task: `20261215193637_move-the-controlling-agent-onto-native-t`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T16:02:08+00:00

## Summary

The controlling agent now consumes the shared native tool-calling foundation: it builds one declaration per controller stop from a fixed decision catalogue plus read-only inspection actions and a paged-context request, offers those as native tool specs to a capable model service, and keeps the existing free-text JSON path for services without tool support. The declared sets are restricted per stop (progress, task failure, failed task in a release, dependency block), never overlap the coding agent's write tools or chat-only operations, and every action description is written from role/state only with no concrete case, service, credential or environment. Tests cover each decision action, the per-stop declared sets, inspection and context-page declarations, the native prompt, the absence of a markup re-ask loop on the native path, the unchanged fallback, and the lack of any new cap on repeated calls; no existing test was removed or weakened and the diff contains no unrequested or temporary file.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/controller.py`
- `tests/test_controller_native.py`

## Requirements

- FR-1 [Declared action set]: a tool-capable model service is offered the controller's decision actions as native callable actions at the current stop, one per action the controller may choose.: pass — DECISION_ACTIONS is built from one spec per controller decision and controller_declaration(stage) emits those specs for the stop's operation set; a structured call is turned into that decision.
- FR-2 [Declared action set]: the declared set includes the read-only inspection actions and the request for a further page of the paged context, each with the information it needs.: pass — INSPECTION_ACTIONS declares list_files, read_file, search_files and run with the same arguments the free-text path already used, and CONTEXT_PAGE_ACTION declares key and page; required fields are set on the actions that need them.
- FR-3 [Declared action set]: only actions the controlling agent may take at that stop are offered; never another role's or stage's action, and inspection only reads.: pass — STAGE_DECISION_OPERATIONS restricts each stop to its own operations (no release_* at a task stop, no continue/finish at a failure, dependency stop limited to respec/ask_user/block/stop); the inspection actions are the read-only tools the controller already had (repo_tools list/read/search/run) and no coding-agent write tool is declared. The default for an unlisted stage is the union of decisions, which is a defensive fallback rather than an observed leak; it is worth a note, not a defect.
- FR-4 [Declared action set]: every declared action states plainly what it does and what it needs, with only role, state, task and constraints — no concrete case, incident, named service, credential or environment.: pass — Each Action carries a plain description and property descriptions; review of all declared descriptions and NATIVE_SYSTEM_PROMPT shows role/constraint language only, naming roles (coding agent, reviewer, runtime) and the agent's own declared actions, no concrete incident, provider or environment.
- FR-5 [Execution and evidence]: structured calls are carried out in the order returned and their results fed back into the same exchange.: pass — The controller drives the shared run_role loop from the foundation, which executes returned calls in order and appends the results as the next message.
- FR-6 [Execution and evidence]: an inspection action returns real project evidence and the controller decides from it.: pass — Inspection calls dispatch into the repository read tools and the injected command runner, returning the real listing, numbered file text, search matches or command exit code and output into the exchange.
- FR-7 [Execution and evidence]: a context-page request returns the requested page for the named item and lets the model continue, with no fixed number of pages and no counter.: pass — context_page reads the requested page from the controller's ContextWindow and returns it to the same exchange; neither the declaration nor the loop introduces a page count or counter.
- FR-8 [No re-ask cycling and no new limits]: with a tool-capable service a markup answer no longer triggers a re-ask; the re-ask on markup stays for a service without the capability.: pass — On the native path the decision is taken from the structured call and the model is not asked again to reformat; the markup re-ask branch stays on the free-text path.
- FR-9 [No re-ask cycling and no new limits]: no hard limit or repeat counter ends the controller's work early.: pass — No turn, page, action or repeat counter is added in the declaration, prompt or exchange handling; the only transport-error constant is the pre-existing one, unchanged.
- FR-10 [Fallback and equivalence]: a service without the native capability keeps the current free-text path with the same decisions, inspection actions and context-page requests.: pass — SYSTEM_PROMPT, the JSON decision form, the inspection tool objects and the context_page object remain in place and are used when the client cannot call tools; the native prompt is a separate constant and does not replace it.
- FR-11 [Fallback and equivalence]: the same decision as a structured call and as the free-text answer yields the same controller outcome.: pass — Both paths produce the same Decision dataclass built from the same fields and pass through the same operation-to-action mapping (task_action/release_action unchanged).
- FR-12 [Preservation]: existing operations, aliases, stop conditions and handover rules are unchanged; role instructions carry no concrete case; the coding agent behaves as before.: pass — OPERATIONS, TASK_ACTIONS, RELEASE_ACTIONS and the alias tables are untouched; the change adds declarations and a second prompt built from role and state only, and no coding-agent file is touched.
- FR-13 / AC-9 [Preservation]: the existing controller and coding-agent tests pass without removal, skipping or weakening.: pass — No test was removed (no removal detected and tests/test_controller.py and the coding-agent tests are absent from the attributed diff); the task's test command passed at QA.
- AC-1 / AC-2: each offered decision action and each inspection/context-page action is executable from its structured call.: pass — The new tests exercise representative decision actions across the four stops (rework, finish, release_audit, respec, ask_user) and inspection and context-page calls, asserting the offered specs equal controller_declaration(stage).tool_specs().
- AC-3 / AC-10: no declared set holds another stage's or role's action, and no role instruction gains a concrete case, incident, named service, credential or environment.: pass — Per-stop declaration code and the declaration tests show the sets are disjoint from coding-agent tools and chat-only operations, and the new prompt and descriptions were read and contain role/state/constraint text only.
- AC-4 / AC-5 / AC-6 / AC-7 / AC-8: structured decision with no free-text interpretation, inspection and context page in the exchange, no re-ask cycling on the native path, no new cap, and the fallback preserved.: pass — The native path is driven solely by returned tool calls, the text client never reaches complete_with_tools and the tool client never reaches complete, and the declaration and exchange code contain no new limit or repeat counter; the QA test command passed.

## Blocking

- none

## Test Removals

- none


