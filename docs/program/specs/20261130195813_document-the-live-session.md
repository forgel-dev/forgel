# Task Spec: Document the live session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Document the live session |
| Project | — |
| Task | `20261130195813_document-the-live-session` |
| Plan | `20261130194202_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T19:58:13+00:00 |
| Source | Plan `20261130194202_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client's user-facing documentation and changelog still present and describe Forgel Code as a command wrapper with one ask-answer flow: the interactive section does not describe the session the owner actually gets, and it still states that leaving ends the session leaving no transcript. A reader is therefore told the product is something other than what was rebuilt, and the changelog does not record the rebuild in owner-visible terms.

**Outcome:** The client's user-facing documentation and changelog describe the session the owner actually gets: multi-line composition with history and no limit on message length, one continuously updating dialogue in which the answer appears while it is produced, activity and tool calls visible as they happen with their targets and results, file changes shown as diffs and confirmed or rejected before they are applied, rendered markdown and highlighted code with the dialogue, current answer, work state and input line kept as separate regions, and a dialogue that survives a restart and continues in the same context. The statement that leaving keeps no transcript is gone, the engine-unreachable behaviour is described, and the install, update and uninstall instructions still match the released client-and-engine pair.

## Product Intent

Forgel Code must be documented as what it was rebuilt to be: an interactive agent environment over the Forgel engine with Claude Code-level functionality by the 20/80 principle, not a console wrapper around a line-based request/response loop. The environment the owner named is a behavioural benchmark taken from the owner's own statement; describing the client never turns it into a runtime dependency, and the documentation describes the client's own behaviour rather than reproducing another product's screens, wording or branding.

## User Experience

A reader of the client's documentation learns, before installing anything, that starting the client opens one continuous session in which the agent's answer streams while they keep typing, that input is multi-line and editable with history and no length limit, that every action the agent performs is shown with its result, that file changes appear as diffs confirmed inside the session, that replies are rendered as marked-up text with highlighted code, and that the dialogue survives a restart and continues in the same context. On returning to an earlier exchange, the reader finds the dialog still there and no statement anywhere on the page that leaving discarded it.

## Roadmap

—

## Goals

- Replace the command-wrapper framing of the client with an accurate description of the interactive agent session the owner gets.
- Document the input surface: multi-line composition, keyboard editing, history, large pastes and no limit on message length.
- Document the live dialogue: the answer appearing while it is produced, the owner typing meanwhile, scrolling, and interrupting an answer in progress.
- Document agent activity and tool calls with their targets and results, file changes as diffs, and confirmation or rejection of a change inside the session.
- Document rendered markdown and highlighted code and the layout of separate, non-overwriting regions.
- Document a saved dialogue that is visible when scrolled back and continued in the same context after a restart, removing the claim that leaving keeps no transcript.
- Document what the session does when the engine is unreachable or refuses a request.
- Record the rebuild in the changelog in owner-visible terms without assigning a version.
- Keep the install, update and uninstall instructions consistent with each other and with the released client-and-engine pair, and add no check that reads documentation text.

## Non-Goals

- Changing the client's behaviour, its command surface or its interaction with the engine; this task is documentation and changelog text only.
- Assigning, announcing, promising or rewriting a release version, and publishing or re-publishing anything.
- Adding, keeping or accepting any automated check, guard or assertion that reads documentation text.
- Reproducing another product's screens, wording, assets or branding, or claiming a screen-identical or feature-identical copy of it.
- Documenting remote services, permissions, billing or any other capability of the benchmark environment that the owner did not name and the client does not have.
- Documenting volatile implementation detail: internal structure, timings, run-time bounds or local environment specifics.
- Documenting the specification, the process or the roles that produced this change.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client lives in a separate public repository in the same organization as the engine (D-001, D-005). | User decisions log, D-001 and D-005 (2026-11-16) |
| — | The client is a thin interface over the engine's parameterized commands and never calls the model, reads project files or runs checks itself; model access, the sandbox, independent QA, review and release approval stay in the engine (D-002). | User decisions log, D-002 (2026-11-16) |
| — | The engine keeps its parameterized command line and the separate client replaces the interactive chat mode (D-003). | User decisions log, D-003 (2026-11-16) |
| — | The client's working name is Forgel Code, it is installed as a single console command, follows a Pareto 20/80 scope and imports nothing from the engine (D-004). | User decisions log, D-004 (2026-11-16) |
| — | Every client-facing operation is a parameterized engine command answering with one machine-readable object, the single free-text engine entry point is the engine's say operation, and the active project is held engine-side as a session (D-007). | User decisions log, D-007 (2026-11-16) |

## Functional Requirements

- **FR-1**: The user documentation presents the interactive session as the surface the owner gets when starting the client in a project: one continuous dialogue in which the agent's answer becomes visible while it is still being produced, the owner keeps typing and can submit the next message meanwhile, can scroll the dialogue, and can interrupt an answer in progress.
- **FR-2**: The documentation describes the input surface as a real terminal input: multi-line composition, keyboard editing with arrow keys and cursor movement inside the text, editing at the cursor, input history of previously sent messages, pasting a large block of text, and no limit on the length of a single message.
- **FR-3**: The documentation describes agent activity as visible in the session: every action the agent performs appears in the order it happened, together with its target and its result.
- **FR-4**: The documentation describes file changes as diffs in which added and removed content are distinguishable, and states that such a change is confirmed or rejected by the owner inside the session before it is applied.
- **FR-5**: The documentation describes agent replies as marked-up text — headings, lists, emphasis, code spans, code blocks, tables and quotes distinguishable from plain characters — with code highlighted, and describes the screen as separate regions for dialogue history, the current answer, the work state and the input line that do not overwrite one another, with scrolling through the dialogue.
- **FR-6**: The documentation states that the dialogue is saved and can be scrolled back to and continued later in the same context, including after the client is restarted, and no statement remains that leaving, or the end of input, ends the session leaving no transcript.
- **FR-7**: The documentation states what the owner sees when the engine is unreachable or refuses a request: the session stays open and says what happened and what to do next, instead of ending the input flow.
- **FR-8**: The changelog records the rebuild as one owner-visible entry — an interactive session instead of a command wrapper, multi-line input with history and no length limit, visible activity and tool calls, inline diffs confirmed inside the session, rendered markdown and code, and a dialogue that survives a restart — and states no release version chosen by the author.
- **FR-9**: The documentation introduced by this task stays consistent with the install, update and uninstall instructions already published: it names no release that is not already published, keeps those three instructions pointing at the same already-published client version, and otherwise leaves them accurate for the installed client-and-engine pair.
- **FR-10**: The documentation states that the interactive session is the client's default surface when started in a project, and that the existing non-interactive commands keep their documented behaviour and output.
- **FR-11**: This task adds no automated check of documentation content and keeps every existing automated check in place: no check is removed, skipped or weakened, and documentation text is accepted or returned by a person reading it.

## User Stories

- As an owner evaluating Forgel Code before installing it, I want the documentation to show that starting the client opens one live interactive session rather than a line-based prompt, so that I know I am getting an agent environment and not a command wrapper.
- As an owner typing a long message, I want the documentation to state that input is multi-line, editable with history and free of a length limit, so that I trust a long request will not be truncated or lost.
- As an owner watching the agent work, I want the documentation to say that actions and tool calls appear with their results and that file changes arrive as diffs I confirm inside the session, so that I know nothing is applied invisibly.
- As an owner returning to a session later, I want the documentation to state that the dialogue is saved and continues in the same context, so that I can rely on it and am not told that leaving discards it.
- As a reader following the install instructions, I want the documentation to stay consistent with the released client-and-engine pair, so that the documented install, update and uninstall keep working as written.

## Acceptance Criteria

- **AC-1**: (review) The documentation describes the interactive session as one continuously updating dialogue where the answer appears while it is produced, the owner types the next message meanwhile, can scroll, and can interrupt an answer in progress.
- **AC-2**: (review) The documentation describes the input surface with multi-line composition, arrow-key cursor movement and editing at the cursor, input history, pasting a large block, and no limit on message length.
- **AC-3**: (review) The documentation states that every action the agent performs is shown in the order it happened, together with its target and its result.
- **AC-4**: (review) The documentation states that file changes are shown as diffs with distinguishable added and removed content and are confirmed or rejected inside the session before being applied.
- **AC-5**: (review) The documentation states that replies are rendered as marked-up text with headings, lists, emphasis, code spans, code blocks, tables and quotes distinguishable from plain characters, that code is highlighted, and that dialogue history, current answer, work state and input line are separate regions that do not overwrite one another while the dialogue stays scrollable.
- **AC-6**: (review) The documentation states that the dialogue is saved, visible when scrolled back and continued in the same context after a restart, and no statement remains anywhere on the page that leaving keeps no transcript.
- **AC-7**: (review) The documentation states that when the engine is unreachable or refuses a request the session stays open and says what happened and what to do next.
- **AC-8**: (review) The changelog carries one entry describing the owner-visible rebuild in the terms of these requirements and announcing no release version chosen by the author.
- **AC-9**: (review) The documentation names no unpublished release, and the install, update and uninstall instructions still point at the same already-published client version and remain accurate for the installed client-and-engine pair.
- **AC-10**: (review) The documentation states that the interactive session is the client's default surface and that non-interactive commands keep their documented behaviour.
- **AC-11**: (review) The documentation is accepted by a person reading it, no automated check of documentation content was added by this task, and no existing automated check was removed, skipped or weakened.

## Work Packages

### 1. Live dialogue and input surface
- The user documentation presents the interactive session as the surface the owner gets when starting the client in a project: one continuous dialogue in which the agent's answer becomes visible while it is still being produced, the owner keeps typing and can submit the next message meanwhile, can scroll the dialogue, and can interrupt an answer in progress.
- The documentation describes the input surface as a real terminal input: multi-line composition, keyboard editing with arrow keys and cursor movement inside the text, editing at the cursor, input history of previously sent messages, pasting a large block of text, and no limit on the length of a single message.
- (review) The documentation describes the interactive session as one continuously updating dialogue where the answer appears while it is produced, the owner types the next message meanwhile, can scroll, and can interrupt an answer in progress.
- (review) The documentation describes the input surface with multi-line composition, arrow-key cursor movement and editing at the cursor, input history, pasting a large block, and no limit on message length.

### 2. Activity, diffs, rendered output and layout
- The documentation describes agent activity as visible in the session: every action the agent performs appears in the order it happened, together with its target and its result.
- The documentation describes file changes as diffs in which added and removed content are distinguishable, and states that such a change is confirmed or rejected by the owner inside the session before it is applied.
- The documentation describes agent replies as marked-up text — headings, lists, emphasis, code spans, code blocks, tables and quotes distinguishable from plain characters — with code highlighted, and describes the screen as separate regions for dialogue history, the current answer, the work state and the input line that do not overwrite one another, with scrolling through the dialogue.
- (review) The documentation states that every action the agent performs is shown in the order it happened, together with its target and its result.
- (review) The documentation states that file changes are shown as diffs with distinguishable added and removed content and are confirmed or rejected inside the session before being applied.
- (review) The documentation states that replies are rendered as marked-up text with headings, lists, emphasis, code spans, code blocks, tables and quotes distinguishable from plain characters, that code is highlighted, and that dialogue history, current answer, work state and input line are separate regions that do not overwrite one another while the dialogue stays scrollable.

### 3. Context, history, failures and the changelog
- The documentation states that the dialogue is saved and can be scrolled back to and continued later in the same context, including after the client is restarted, and no statement remains that leaving, or the end of input, ends the session leaving no transcript.
- The documentation states what the owner sees when the engine is unreachable or refuses a request: the session stays open and says what happened and what to do next, instead of ending the input flow.
- The changelog records the rebuild as one owner-visible entry — an interactive session instead of a command wrapper, multi-line input with history and no length limit, visible activity and tool calls, inline diffs confirmed inside the session, rendered markdown and code, and a dialogue that survives a restart — and states no release version chosen by the author.
- (review) The documentation states that the dialogue is saved, visible when scrolled back and continued in the same context after a restart, and no statement remains anywhere on the page that leaving keeps no transcript.
- (review) The documentation states that when the engine is unreachable or refuses a request the session stays open and says what happened and what to do next.
- (review) The changelog carries one entry describing the owner-visible rebuild in the terms of these requirements and announcing no release version chosen by the author.

### 4. Consistency with the released pair and no documentation checks
- The documentation introduced by this task stays consistent with the install, update and uninstall instructions already published: it names no release that is not already published, keeps those three instructions pointing at the same already-published client version, and otherwise leaves them accurate for the installed client-and-engine pair.
- The documentation states that the interactive session is the client's default surface when started in a project, and that the existing non-interactive commands keep their documented behaviour and output.
- This task adds no automated check of documentation content and keeps every existing automated check in place: no check is removed, skipped or weakened, and documentation text is accepted or returned by a person reading it.
- (review) The documentation names no unpublished release, and the install, update and uninstall instructions still point at the same already-published client version and remain accurate for the installed client-and-engine pair.
- (review) The documentation states that the interactive session is the client's default surface and that non-interactive commands keep their documented behaviour.
- (review) The documentation is accepted by a person reading it, no automated check of documentation content was added by this task, and no existing automated check was removed, skipped or weakened.

## Scope Boundaries

- The client's user-facing documentation: how the interactive session is introduced and described end to end.
- The documentation's description of the input surface: multi-line composition, keyboard editing, input history, large pastes and no limit on message length.
- The documentation's description of the live dialogue: the answer appearing while it is produced, the owner typing meanwhile, scrolling, and interrupting an answer in progress.
- The documentation's description of agent activity and tool calls with their targets and results, of file changes shown as diffs, and of confirming or rejecting a change inside the session.
- The documentation's description of rendered markdown and highlighted code and of the screen layout that keeps dialogue history, current answer, work state and input line as separate regions.
- The documentation's description of a persisted dialogue that is visible when scrolled back and continues in the same context after a restart.
- The documentation's description of what happens when the engine is unreachable or refuses a request.
- Removal of the statement that leaving, or the end of input, ends the session with no transcript.
- A changelog entry that records the rebuild in owner-visible terms.
- Keeping the documented install, update and uninstall instructions consistent with each other and with the released client-and-engine pair.
- Changing the client's behaviour, its command surface or its interaction with the engine; this task is documentation and changelog text only.
- Assigning, announcing, promising or rewriting a release version, and publishing or re-publishing anything.
- Adding, keeping or accepting any automated check, guard or assertion that reads documentation text.
- Reproducing another product's screens, wording, assets or branding, or claiming a screen-identical or feature-identical copy of it.
- Documenting remote services, permissions, billing or any other capability of the benchmark environment that the owner did not name and the client does not have.
- Documenting volatile implementation detail: internal structure, timings, run-time bounds or local environment specifics.
- Documenting the specification, the process or the roles that produced this change.

## Risks

- The documentation can drift from what the client actually delivers: the live dialogue, activity display, inline diffs, markdown rendering and persisted context are delivered by other parts of the same milestone, so text written ahead of or apart from that behaviour would overstate the product.
- The benchmark environment could again be treated as a prerequisite: an earlier attempt blocked because that product was written up as a blocking dependency although every described behaviour is observable inside the client's own session. The specification records it as a benchmark only, and a reader or reviewer who reintroduces it as a dependency would re-create that block.
- The capabilities of the named benchmark are known here only from the owner's own statement; if the owner intended further behaviour beyond that list, this documentation would not cover it.
- A release version or tag chosen by the author would conflict with the release process that owns versions and could point readers at something that does not exist.
- Documentation could quietly re-acquire an automated check that reads it, which makes the work loop instead of finishing.
- Text could retain the old single-prompt framing somewhere while the interactive section is corrected, leaving the page self-contradictory.
- The documentation could reproduce another product's screens, wording or branding instead of describing the client's own behaviour, which the owner named as an error of previous iterations rather than the goal.

## Open Questions

- None.

## Assumptions

- The interactive session the documentation must describe is the behaviour the rebuilt client delivers within this milestone; this task records that behaviour rather than inventing or exercising it.
- Where the previous text said that leaving ends the session with no transcript, the corrected text describes the persisted dialogue and continuation in the same context instead.
- Documenting the benchmark environment means describing the behaviours the owner enumerated — live non-serial dialogue, keyboard and multi-line input, visible tool calls, inline diffs confirmed in the interface, rendered markdown, persisted history — and not any other capability of that environment.
- Similarity to the benchmark is expressed as the behaviour the owner listed; the documentation does not promise a screen-identical reproduction of another product.
- Markdown rendering is documented for the markup the agent commonly produces: headings, lists, emphasis, code spans, code blocks, tables and quotes.
- Where the engine already asks for its own confirmation of a change, the documentation describes the session showing that decision rather than promising a second, separate confirmation.
- The changelog entry belongs with the project's existing record of notable changes and is versioned by the release process, not by this task.
- The install, update and uninstall instructions already point at the current published client release, so this task keeps them as they are rather than inventing a new one.

## Related Documents

- README.md
- CHANGELOG.md
- docs/engine-contract.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of the documentation task for the client repository.
- 1.1.0 — removed implementation detail from the constraints, restated the documentation-check rule in behaviour terms, and grouped the requirements and acceptance criteria into indexed work packages.
