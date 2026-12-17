# Task Spec: Activate a selected roadmap entry as the active release

## Document Information

| Field | Value |
|-------|-------|
| Feature | Activate a selected roadmap entry as the active release |
| Project | — |
| Task | `20261217191009_activate-a-selected-roadmap-entry-as-the` |
| Plan | `20261217190100_give-every-model-using-agent-native-tool` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T19:10:09+00:00 |
| Source | Plan `20261217190100_give-every-model-using-agent-native-tool` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When the next-release selection stage chooses a roadmap entry for which planning has not been done, the entry would stay listed as a roadmap item and the planner would lack the recorded roadmap text as the release's request, so the same work is tracked twice or starts from a restatement by the owner instead of from what was recorded. This task makes a selected roadmap entry become the active release and hands its recorded description to the planner.

**Outcome:** A roadmap entry picked for work leaves the roadmap, becomes the active release exactly once, and its recorded description is the request the planner plans from; the remaining roadmap entries, the other candidates and the existing tasks of the current release stay unchanged, and the transition survives a restart of the running system.

## Product Intent

The release process accepts a next-release selection stage whose candidates include roadmap entries that have never been planned; when such an entry is chosen, it is activated as a release rather than left on the roadmap, and the owner does not have to restate what the entry already says. The roadmap stays a living part of the single binding product description that the owner and the chat agent keep using, not a separate subsystem.

## User Experience

The owner sees a roadmap entry that was picked for work disappear from the roadmap and appear as the active release, with its own recorded description as the work being planned; the owner does not restate the request and never sees the same item in both places at once. The remaining roadmap entries stay visible in the order they were recorded.

## Roadmap

—

## Goals

- A roadmap entry selected as the next release becomes the active release and leaves the roadmap.
- The planner plans the activated release from the roadmap entry's recorded description.
- The transition is lossless, happens once, survives a restart, and leaves all other work untouched.

## Non-Goals

- Deciding which candidate is selected; the criteria for selection belong to the selection stage itself
- Changing how a release is planned once its request has been received
- Changing the roadmap editing operations available to the owner and the chat agent
- Replacing, removing or rewriting the existing tasks of the current release
- Introducing a hard limit or a counter of repeated attempts that interrupts the development loop
- Changing how the selection agent judges dependencies, continuation, importance or queue order

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | When a release is created from a roadmap item, remove that item from the roadmap and pass its description to the planner. | D-090 / D-097, owner message beginning «Если релиз создаётся из пункта дорожной карты то а) убираем пункт из карты ... б) передаём описание пункта планировщику» |
| — | The next-release selection stage examines pending planned releases and roadmap entries not yet planned; nothing is selected when there are none, a single candidate is chosen automatically, and several candidates are chosen by the selection agent. | D-089 / D-096, owner message «Новый этап работы над релизом - выбор следующего релиза…» |
| — | Keep all existing tasks of the current release unchanged and add the new requirements alongside them. | D-088 / D-095, owner message beginning «Оставь все задачи которые уже есть - с ними всё ок ... Добавить: ...» |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085 / D-087 / D-094, owner message «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» |
| — | The product description, including the roadmap, is one binding description, and the owner decisions recorded in the project instruction file are binding. | D-119 and D-092 / D-099 |

## Functional Requirements

- **FR-1**: When the candidate selected as the next release is a roadmap entry, that entry ceases to be a roadmap item and becomes the active release.
- **FR-2**: The release created from a roadmap entry carries the entry's recorded description as the release's request, and that description is what the planner receives as the basis of the plan.
- **FR-3**: The entry is consumed exactly once: it is never present both on the roadmap and as the active release, and it is not lost in the transition.
- **FR-4**: The other roadmap entries and the other candidates for the next release remain unchanged and keep the order in which they were recorded.
- **FR-5**: Consumption of the entry and activation of the release are durable: after a restart of the running system the roadmap no longer lists the consumed entry and the active release is still present with the same description.
- **FR-6**: A release created from a roadmap entry continues through the ordinary release process from planning onward, with no difference in how its later stages treat it.
- **FR-7**: The existing tasks of the current release remain in place and unchanged; this behaviour is an addition and not a replacement.
- **FR-8**: No hard limit and no counter of repeated attempts, repeated actions or repeated re-asks is introduced by this change; work continues until a result is reached or an already accepted stopping cause applies.

## User Stories

- As the owner, I want a roadmap entry picked for work to leave the roadmap and become the active release, so that the same item is not tracked twice.
- As the owner, I want the planner to plan the activated release from the description I recorded on the roadmap, so that I do not have to restate it.
- As the owner, I want the rest of my roadmap to look exactly as it did, so that activating one entry does not disturb my plans or the work already in progress.

## Acceptance Criteria

- **AC-1**: After the selected roadmap entry is activated, the roadmap no longer lists that entry and exactly one active release exists whose request is the entry's recorded description.
- **AC-2**: The planner that receives the activated release is given the roadmap entry's recorded description as the release's request, with its substance preserved rather than replaced by the entry's title or by a later restatement by the owner.
- **AC-3**: No roadmap entry is present both on the roadmap and as the active release, and no entry is lost in the transition.
- **AC-4**: The remaining roadmap entries and the other pending candidates are unchanged and appear in the order they were recorded.
- **AC-5**: After a restart of the running system following activation, the roadmap still does not list the consumed entry and the active release is still present with the same description.
- **AC-6**: The existing tasks of the current release are still present and their recorded content is unchanged by this work.

## Work Packages

### 1. Activation of a roadmap entry as the active release
- When the candidate selected as the next release is a roadmap entry, that entry ceases to be a roadmap item and becomes the active release.
- The entry is consumed exactly once: it is never present both on the roadmap and as the active release, and it is not lost in the transition.
- After the selected roadmap entry is activated, the roadmap no longer lists that entry and exactly one active release exists whose request is the entry's recorded description.
- No roadmap entry is present both on the roadmap and as the active release, and no entry is lost in the transition.

### 2. Handover of the recorded description to planning
- The release created from a roadmap entry carries the entry's recorded description as the release's request, and that description is what the planner receives as the basis of the plan.
- A release created from a roadmap entry continues through the ordinary release process from planning onward, with no difference in how its later stages treat it.
- The planner that receives the activated release is given the roadmap entry's recorded description as the release's request, with its substance preserved rather than replaced by the entry's title or by a later restatement by the owner.

### 3. Other work and the development loop stay intact
- The other roadmap entries and the other candidates for the next release remain unchanged and keep the order in which they were recorded.
- Consumption of the entry and activation of the release are durable: after a restart of the running system the roadmap no longer lists the consumed entry and the active release is still present with the same description.
- The existing tasks of the current release remain in place and unchanged; this behaviour is an addition and not a replacement.
- No hard limit and no counter of repeated attempts, repeated actions or repeated re-asks is introduced by this change; work continues until a result is reached or an already accepted stopping cause applies.
- The remaining roadmap entries and the other pending candidates are unchanged and appear in the order they were recorded.
- After a restart of the running system following activation, the roadmap still does not list the consumed entry and the active release is still present with the same description.
- The existing tasks of the current release are still present and their recorded content is unchanged by this work.

## End-to-end Scope

—

## Scope Boundaries

- Consuming a roadmap entry when it has been selected as the next release
- Making the consumed entry the active release with its recorded description as the release's request
- Giving the planner the entry's recorded description as the release's request
- Keeping the remaining roadmap entries, the other candidates and their order unchanged
- Keeping the activated release and the consumed entry consistent after a restart of the running system
- Deciding which candidate is selected; the criteria for selection belong to the selection stage itself
- Changing how a release is planned once its request has been received
- Changing the roadmap editing operations available to the owner and the chat agent
- Replacing, removing or rewriting the existing tasks of the current release
- Introducing a hard limit or a counter of repeated attempts that interrupts the development loop
- Changing how the selection agent judges dependencies, continuation, importance or queue order

## Risks

- If the entry is removed from the roadmap before the active release is recorded, a failure between the two steps leaves the work in neither place; the transition must never leave an entry lost.
- If the roadmap is stored in more than one place, removing the entry in one place and not the other leaves the item visible on the roadmap while a release exists, or the reverse.
- The description given to the planner could be shortened to a title or summary, making the planner plan something other than what the owner recorded.
- A later update of the product description during the transition could reintroduce or drop a roadmap entry if the update and the consumption are not reconciled.
- If the existing end-to-end scenarios do not yet exercise roadmap activation, coverage rests on the repository's own checks and the release audit rather than on a named end-to-end scenario, and that gap should be recorded honestly.

## Open Questions

- None.

## Assumptions

- The next-release selection stage already exists and produces the selected candidate together with whether that candidate is a pending planned release or a roadmap entry; this task consumes that result.
- A roadmap entry carries the description recorded for it, and that description is the text the planner is to receive.
- Roadmap entries preserve their recording order, which is the queue order the selection criteria fall back to.
- The roadmap and the active release are persisted records of the running system, so consumption and activation are durable across restarts.
- An entry for which planning already exists is not re-activated by this behaviour.
- Activating an entry does not itself decide the release version; the timing of the version is a separate requirement of the same release.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification: activation of a selected roadmap entry as the active release, handover of its recorded description to the planner, lossless and durable transition, other work and existing release tasks unchanged.
- 1.1.0 — split requirements and acceptance into cohesive work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions; no test command or automated check is declared by this specification.
- 1.2.0 — gave every work package an explicit title; indices remain integers and each requirement and acceptance criterion appears in exactly one package.
