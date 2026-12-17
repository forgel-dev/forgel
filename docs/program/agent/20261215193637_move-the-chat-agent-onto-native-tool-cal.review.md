# Task Review: Move the chat agent onto native tool calling

- Task: `20261215193637_move-the-chat-agent-onto-native-tool-cal`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T17:11:03+00:00

## Summary

The attributed change moves the project chat agent onto the shared native tool-calling foundation: it adds a native system prompt, action schemas and a declaration built from the agent's own permitted action set plus research actions, routes a tool-capable model service through structured action calls (with a text path kept for services without tool support, and a plain-prose narration path for the owner-facing reply), and adds a dedicated unit suite covering the declaration, structured-call execution order and result feedback, the plan call recording every request field, the non-reading of agreed-shape free text when native calling is available, the text-only fallback, and the prohibition on chat actions owned by other roles. QA passed for the local and environment gates and the task test command, no tests were removed, and the unrelated daemon change is properly excluded and escalated rather than attributed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/agent.py`
- `tests/test_agent_native.py`

## Requirements

- AC-1: With a model service that returns a structured action call, the chat agent performs that action and no free-text model answer is read as an agreed-shape answer; judged by the repository's own checks.: pass — The test double rejects any text-path call for a tool-capable client other than classification and post-execution narration, and a test supplies a JSON answer alongside a structured action call to confirm only the call is acted on, with the text never surfacing.
- AC-2: The action set offered to the model for the chat agent contains only actions the chat agent may perform in its stage; judged by the repository's own checks and by review.: pass — The declaration is built from the chat agent's own permitted actions plus repository research actions; the tests assert the offered names equal that set, exclude file_changes, and are disjoint from actions owned by the coding agent and other roles.
- AC-3: With a model service that can call tools, the chat agent's request to the model announces its actions and asks for an action call instead of a free-text agreed-shape answer; judged by the repository's own checks and by review.: pass — The native system prompt asks the model to act only through the provided tools, forbids JSON and tool-call markup answers, and a test asserts the sent system message contains the tool instruction and neither 'Return JSON only' nor 'Return exactly one JSON object'.
- AC-4: Each structured action call returned to the chat agent is carried out in returned order and its result appears in the conversation handed back to the model, as it already does for the coding agent; judged by the repository's own checks.: pass — Tests exercise multiple returned calls and verify the execution order and that each call's result is fed back into the messages sent to the model on the next turn.
- AC-5: An action taken through a structured call yields the same outcome as the equivalent free-text answer: a recorded owner request keeps all its fields, a requested runtime operation is carried out, and an owner-requested change to the roadmap, the release, a task or its requirements takes effect; judged by the repository's own checks.: pass — The structured plan call records the request document with every request field preserved, checked marker by marker, and the runtime action path is exercised through the same command routing the text path uses.
- AC-6: A question the owner puts about the roadmap, the current release and its stage, the current task and its stage or the runtime control flow is answered correctly from the same state as before; judged by the repository's own checks.: pass — The native request still carries the runtime capabilities, runtime process model and live work state blocks, and a test asserts those blocks are present in what the model receives, so answers draw on the same state as before.
- AC-7: An ordinary owner-facing reply arrives as an ordinary readable message in the owner's language while the native action path is in use; judged by the repository's own checks and by review.: pass — A plain answer with no tool call is returned as the agent's text, verified with a non-English reply, and the prompt states that an ordinary reply needs no tool call and is written in the owner's language.
- AC-8: A model answer arriving as tool-call markup in free text no longer causes the chat agent to ask the model again; the action is taken from the structured call; judged by the repository's own checks.: pass — The capable-client test double fails the run if the text path is taken, and the test that pairs free-text JSON with a structured call shows a single model request with the action taken from the call and no re-ask.
- AC-9: With a model service without tool support, the chat agent reaches the same answers and actions through the text answer path; judged by the repository's own checks.: pass — A text-only test double whose tool entry point raises exercises the existing text path for the same answers and actions, confirming the fallback reaches equivalent outcomes.
- AC-10: Runs that use model answers that do not call tools still exercise the chat agent end to end and still pass; judged by the repository's own checks.: pass — The non-tool sources keep the existing text path unchanged, the repository unit suite and the declared environment gate checks passed, and no existing chat-agent coverage was removed.
- AC-11: Repeated reading of the work confirms that no counter or hard limit of repeated attempts, actions or re-asks ends the chat agent's work early, and that its loop ends only on a result or an already accepted stopping cause.: pass — Reading the attributed change shows no new attempt cap, counter or re-ask limit; the exchange ends on a reached result or an already accepted stopping cause, consistent with D-085.
- AC-12: The repository's unit suite passes and the tests covering the chat agent and the coding agent's tool behaviour still check what they checked before; judged by the repository's own checks.: pass — QA reported the task test command and the local and environment gates passing, no test removals were detected in the attributed commit, and the coding agent's tool code was not modified by this change.
- AC-13: Repeated reading confirms that what the chat agent sends to the model still carries only role, state, task, constraints and context provenance with no concrete scenario, incident, named provider, tool, credential or environment, and that no recorded product decision or stage boundary is contradicted.: pass — The native prompt restates only role, state, task, constraints and context provenance — no failure example, incident, provider, credential or environment — and keeps the project isolation, role boundary, decision list and artifact-language rules intact.

## Blocking

- none

## Test Removals

- none


