# Feature: Native tool calling for all model-using agents with next-release selection, roadmap activation, and version timing at work start

## Document Information

| Field | Value |
|-------|-------|
| Feature | Native tool calling for all model-using agents with next-release selection, roadmap activation, and version timing at work start |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | `20261217190100_give-every-model-using-agent-native-tool` |
| Repository | — |
| Status | Planned |
| Version | 1.0.0 |
| Created | 2026-12-17T19:00:02+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

Keep the current release's existing tasks unchanged. Add native tool calling for every role that obtains a structured model answer, add a next-release selection stage when no release is active, make a selected roadmap item become the active release and leave the roadmap, and calculate planned_version when active work starts from the actual latest version. No hard limits or retry counters may interrupt the development loop.

## Product Intent

Native tool calling should be the normal path for every Forgel role that asks the model for a structured answer. Each role declares the actions it may perform through the provider's native tool-calling capability, receives structured tool calls, executes them in the returned order, and continues from their results, as the coding agent already does. Free-text JSON guessing and markup-triggered re-ask cycles should stop being part of the normal path, while model services without tool support remain usable through the existing text path. The release process also gains a next-release selection stage: when no release is active at daemon start or after a release finishes, the system inspects pending planned releases and unplanned roadmap entries; it does nothing when there are no candidates, automatically selects a single candidate, or asks a new selection agent/model to choose among several using dependency, continuation, importance, and queue-order criteria. A chosen roadmap item becomes the active release by being removed from the roadmap and passing its description to the planner. The planned version is calculated when active work starts from the actual latest version, not at planning time. The current release's existing tasks remain unchanged and the new requirements are added alongside them.

## User Experience

The owner keeps using Forgel and Forgel Code as before. The visible difference is that the controlling agent, chat agent, planner, requirements writer, release auditor, reviewer, quality check, completeness decision, and other model-using roles act on structured tool calls instead of repeatedly asking the model to repair its formatting. A release moves forward instead of stalling on repeated re-asks, and the owner still receives ordinary chat replies in their own language. When no release is active, the owner sees the system do nothing if there is nothing to work on, automatically take the only pending release or roadmap entry if there is exactly one, or let a new selection agent choose among several candidates using the declared criteria. A roadmap item chosen for work becomes the active release and disappears from the roadmap. The version assigned to a release is fixed when active work begins, not when the release was planned.

## Roadmap

- None stated.

## Goals

- Every model-using role obtains structured answers as native tool calls rather than free-text JSON.
- The controlling agent stops cycling on re-asks triggered by tool-call markup.
- A role executes the structured tool calls it receives and receives each result in the conversation.
- The development loop continues without a new hard attempt limit or retry counter.
- Roles keep working through their text answer path when the model service cannot call tools.
- When no release is active, the system selects the next release from pending planned releases and unplanned roadmap entries according to the owner's rules.
- A release created from a roadmap item consumes that item and passes its description to the planner.
- The planned version is determined at the start of active work from the actual latest version, not at planning time.
- The current release's existing tasks remain in place and are not replaced by the new additions.

## Non-Goals

- Changing the coding agent's existing tool behaviour.
- Removing the text answer path for a model service that cannot call tools.
- Changing pipeline stages other than adding the next-release selection stage, or changing stage ownership or release acceptance policy.
- Introducing a hard limit or retry counter that interrupts the development loop.
- Giving a role a tool that belongs to another stage.
- Replacing, removing, or rewriting the current release's existing tasks.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-084 | Support native tools for all agents by analogy with the coder: declare tools to the model through the native tool-calling API and execute structured tool calls instead of text markup. | Owner's current message: «Новая задача: поддержка native tools для всех агентов по аналогии с кодером» |
| D-085 | No hard limits or retry counters that interrupt the development loop may be introduced. | Owner's current message: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» |
| D-088 | Keep all existing tasks of the current release unchanged and add the new next-release selection, roadmap-item activation, and version-timing requirements alongside them. | Owner message beginning: «Перепланируй текущий релиз ... Оставь все задачи которые уже есть - с ними всё ок ... Добавить: ...» |
| D-089 | Add a next-release selection stage: when no release is active, inspect pending planned releases and unplanned roadmap entries; do nothing if none; auto-select a single candidate; for multiple candidates use a new model/agent and choose by dependency-free first, direct continuation second, importance of affected functionality third, otherwise existing queue order. | Owner message: «Новый этап работы над релизом - выбор следующего релиза...» |
| D-090 | When a release is created from a roadmap item, remove that item from the roadmap and pass its description to the planner. | Owner message: «Если релиз создаётся из пункта дорожной карты то а) убираем пункт из карты ... б) передаём описание пункта планировщику» |
| D-101 | Calculate planned_version when active work on the release begins, from the actual latest version at that moment, not at planning time. | Owner message: «Считаем planned_version в момент НАЧАЛА РАБОТЫ НАД РЕЛИЗОМ а НЕ в момент планирования...» |
| D-092 | Owner decisions D-120..D-127 in FORGEL.md are binding. | Owner message: «The owner decisions D-120..D-127 in FORGEL.md are binding.» |

## Functional Requirements

- **FR-1**: Every agent that obtains a structured answer from the model, including the controlling agent, project chat agent, planner, requirements writer, release auditor, reviewer, quality check, completeness decision, and any other such role, declares its available actions through the provider's native tool-calling capability, as the coding agent already does.
- **FR-2**: An agent executes the structured tool calls returned by the model in the order returned and receives the result of each call in the conversation, as the coding agent does.
- **FR-3**: When native tool calling is available, no agent relies on the model guessing a JSON shape in free text; the model is asked to call a named tool instead.
- **FR-4**: The action set declared to a role contains only actions that role may perform in its stage; an agent never sees a tool it is not allowed to perform.
- **FR-5**: When the model service in use cannot call tools, the affected roles keep working through their existing text answer path.
- **FR-6**: The controlling agent no longer enters a cycle of re-asking the model to rewrite tool-call markup as JSON when the model can call tools natively.
- **FR-7**: The project chat agent performs its actions, including planning a request, running a runtime operation, inspecting files, and searching the web, through declared tools rather than through a single free-text JSON answer, while an ordinary reply to the owner still arrives as an ordinary answer.
- **FR-8**: No hard limit or counter of repeated attempts, repeated actions, or repeated re-asks is introduced that interrupts the development loop; work continues until a result is reached or an already accepted stopping cause applies.
- **FR-9**: Existing agent behaviour remains in force: recorded product decisions, stage role boundaries, the requirement that requirements state only observable product behaviour, and the rule that a prompt carries only role, state, task, constraints, and context provenance without concrete scenarios, incidents, named providers, tools, credentials, or environments.
- **FR-10**: Existing tests of the affected roles continue to pass, and a role receiving a structured tool call produces the same outcome as a role receiving the equivalent JSON answer.
- **FR-11**: When the daemon starts or a release finishes and there is no active release, the system examines candidates: already planned pending releases and roadmap entries for which planning has not yet been done. If there are no candidates, nothing is selected and no work starts.
- **FR-12**: If there is exactly one pending release or exactly one unplanned roadmap entry, that candidate is selected automatically. If there are several pending releases, several roadmap entries, or a release together with a roadmap entry, a new selection agent/model chooses the next candidate.
- **FR-13**: The selection agent/model applies the owner's criteria in order: choose a candidate with no dependencies over one that depends on another; choose a direct continuation of the previous work; choose the more important affected functionality; otherwise preserve the existing queue order, which is the order in which entries were added.
- **FR-14**: When a release is created from a roadmap item, that item is removed from the roadmap and its description is passed to the planner as the basis for the release.
- **FR-15**: The planned version is calculated when active work on the release begins, from the actual latest version at that moment. A version recorded during planning is not authoritative and does not override the version calculated at work start.
- **FR-16**: The current release's existing tasks remain unchanged; the new next-release selection, roadmap-item, and version-timing requirements are added alongside them.

## User Stories

- None stated.

## Acceptance Criteria

- **AC-1**: For each model-using role, a model service returning a structured tool call makes the role perform that action without any text answer from the model being interpreted as JSON.
- **AC-2**: A model service returning tool-call markup in free text no longer causes the controlling agent to re-ask in a loop; the action is executed from the structured call.
- **AC-3**: A model service without tool support still lets every affected role reach its result through the text answer path.
- **AC-4**: The declared action set of a role contains only actions that role may perform in its stage, as judged by review and by test.
- **AC-5**: No counter of repeated actions, repeated attempts, or repeated re-asks is added that ends the work early; work continues as before this change.
- **AC-6**: A reply the owner reads in chat still arrives as an ordinary message in the owner's language.
- **AC-7**: A request the owner makes is still recorded with all its request fields, and a runtime operation the owner asks for is still carried out.
- **AC-8**: Existing tests of the affected roles still pass, and structured tool-call handling produces outcomes equivalent to the corresponding JSON answers.
- **AC-9**: At daemon start or after a release finishes, if no release is active and there are no pending planned releases and no unplanned roadmap entries, no release is selected and no work starts.
- **AC-10**: If exactly one pending release or exactly one unplanned roadmap entry exists and no release is active, that candidate becomes the active release without a selection-agent call.
- **AC-11**: If several candidates exist and no release is active, the selection agent/model chooses one using the owner's criteria: no dependencies first, direct continuation second, more important affected functionality third, and existing queue order otherwise.
- **AC-12**: When a roadmap item becomes the active release, that item is removed from the roadmap and its description is given to the planner.
- **AC-13**: The version used for a release is the version calculated from the actual latest version when active work begins; a value recorded at planning time does not determine the release version.
- **AC-14**: The current release's existing tasks are still present and their outcomes are not replaced by the added next-release selection, roadmap-item, or version-timing requirements.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- Changing the coding agent's existing tool behaviour.
- Removing the text answer path for a model service that cannot call tools.
- Changing pipeline stages other than adding the next-release selection stage, or changing stage ownership or release acceptance policy.
- Introducing a hard limit or retry counter that interrupts the development loop.
- Giving a role a tool that belongs to another stage.
- Replacing, removing, or rewriting the current release's existing tasks.
- The current release's existing tasks must be kept as they are; the new requirements are additions, not replacements.
- The coding agent's existing tool behaviour stays unchanged.
- A role keeps its own stage and may not be given a tool another stage owns.
- The text answer path remains available for model services that cannot call tools.
- Roles that produce prose for the owner keep a plain reply path beside their tools.
- No hard limits or retry counters that interrupt the development loop may be introduced.
- A prompt carries only role, state, task, constraints, and the provenance of its context; no concrete scenario, incident, failure example, named provider, tool, credential, or environment may be added to prompt text.
- Every requirement and acceptance criterion states observable behaviour only, never a file, command, identifier, or implementation step.
- Next-release selection runs only when there is no active release. It does nothing when there are no candidates; it selects automatically for a single candidate; it uses the selection agent/model only for multiple candidates.
- A roadmap item consumed by a release must no longer appear as a roadmap item once the release becomes active.
- The planned version must not be frozen at planning time; it is determined when active work begins from the actual latest version.
- Owner decisions D-120..D-127 recorded in FORGEL.md are binding.
- Existing recorded product decisions and stage role boundaries remain in force.

## Risks

- A role whose action set is declared too broadly could be offered a tool that belongs to another stage, so each role's set must be reviewed.
- A role whose text answer is a plain reply to the owner, such as the chat agent's answer or the outcome report, could stop producing readable prose if the tool path takes over every answer.
- Scripted and bridged model clients used by local and test runs do not call tools; the shared path must keep them working.
- The tool-call markup loop could persist in a path where the model service reports tool support but the role still parses free text as its answer.
- Next-release selection could choose the wrong candidate if dependency, continuation, or importance signals are missing or ambiguous.
- Removing a roadmap item when it becomes an active release must not lose the item or duplicate it in both the roadmap and the active release.
- Recalculating the planned version at work start may invalidate planning-time assumptions or metadata; stale planning values must not leak into the release.
- Adding release-process requirements to the current release broadens its scope; the existing tasks must remain intact to avoid losing the original work.

## Open Questions

- How should importance of affected functionality be ranked when several candidates satisfy no dependency or direct-continuation rule?
- What concrete signals establish that one candidate is a direct continuation of the previous work?

## Assumptions

- The existing model client's native tool-calling capability is shared by every role; this change extends its use rather than the transport.
- A role's existing action set and outcome stay the same; only how the answer is obtained and executed changes.
- Scripted and bridged model clients used by local and test runs do not call tools and remain on the text path.
- A role that only produces prose for the owner keeps a plain reply path beside its tools.
- Pending planned releases and unplanned roadmap entries can be enumerated as candidates, and roadmap entries preserve their insertion order as queue order.
- The selection agent/model can inspect candidate metadata sufficient to judge dependencies, direct continuation of previous work, and importance of affected functionality.
- The actual latest version can be determined when active work on a release begins.
- The next-release selection stage, roadmap-item consumption, and version-timing change are additions to the current release and do not replace its existing tasks.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-17 — Initial request recorded.
