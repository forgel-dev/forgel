# Task Spec: Keep the session context and history across restarts

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the session context and history across restarts |
| Project | — |
| Task | `20261201000618_keep-the-session-context-and-history-acr` |
| Plan | `20261130234209_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:06:18+00:00 |
| Source | Plan `20261130234209_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive client keeps nothing between runs: closing it discards the conversation, the decisions the owner took inside it and the project that was in force, so every start is an empty screen and the owner must restate context the session already had. The milestone's continuity requirement — the dialog is saved, reachable when scrolled back and continued later in the same context — is therefore unmet, and the client still reads as a one-shot console rather than an agent environment.

**Outcome:** When the owner leaves the client and comes back, the session presents the earlier exchange in its original order with interrupted answers and unanswered messages marked as such, the project that was in force is in force again and named, the decisions taken in the session are still visible with their meaning, the whole saved dialogue can be scrolled back through while the input stays usable, and a new message continues that same conversation instead of opening a new one. When no saved dialogue exists, or the saved dialogue cannot be read, the session still opens and says what happened instead of failing or presenting a partial record as complete.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, comparable to Claude Code by the 20/80 principle. Continuous context is part of that bar: an agent environment remembers the working conversation, the owner's decisions and the project, so the owner resumes work instead of rebuilding context. The engine stays as published and only the client is rebuilt.

## User Experience

The owner closes the client, opens it again and finds the conversation where it stopped: earlier messages and answers in order, a cut-off answer still visible as interrupted, the acceptances and returns for rework still shown, and the project name still on screen with the state and task information already about that project. Scrolling back reaches the beginning of the dialogue without losing the input line. Typing a new message continues the same discussion, and the agent treats the restored exchange as context. If the record cannot be read, the owner sees an empty session with a plain statement that the earlier dialogue could not be restored, and can start typing immediately.

## Roadmap

—

## Goals

- The owner leaves the client and comes back to the conversation where they stopped, rather than to an empty screen.
- The decisions taken in the session and the project in force are still there and still mean the same thing.
- Older exchanges remain reachable inside the session by scrolling back through the saved dialogue.
- A message sent after reopening continues the same conversation instead of starting a new one.
- A missing or unreadable saved dialogue never blocks the owner from working.

## Non-Goals

- Redesigning the screen, live streaming of an answer, markdown rendering, action display or diffs — those are separate pieces of the milestone.
- Any change to the engine, its behaviour, its version or its release; continuity is the client's responsibility.
- Storing the conversation outside the machine where the session runs, or synchronising dialogue between machines or between owners.
- Exporting, printing or sharing the saved dialogue in a separate file format.
- Preserving text the owner typed but never submitted; only submitted messages belong to the conversation.
- Changing the behaviour of the client's existing non-interactive commands.
- Adding any automated check that reads documentation; documented instructions are judged by review only.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine: it does not call the model, read project files or run checks itself, so keeping the conversation is the client's own responsibility and the engine is not changed for it. | D-002, user 2026-11-16 18:31 |
| — | The client's working name is Forgel Code; it is a Python client installed as its own command, follows a Pareto 20/80 scope and imports nothing from the engine. | D-004, user accepted the proposal 2026-11-16 18:34 |
| — | The project a session works in is stated by the engine, so the client restores the engine's statement of the active project rather than inventing one. | D-007, user accepted the proposal 2026-11-16 18:34 |
| — | An answer interrupted by the owner stays in the session marked as interrupted, and a message typed while the agent works is accepted and handled right after the current answer. | Plan notes recorded assumption for the Forgel Code milestone |
| — | The engine is not re-released without need; the work on the client does not depend on a new engine version. | D-006, user accepted the proposal 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: {'package': 'Conversation survives a restart', 'indices': [0, 1, 2, 3], 'items': ['After the client is closed and started again, the session presents the exchange that took place before closing — every message the owner sent and every answer the agent produced, in their original order.', 'An answer the owner interrupted before closing remains in the restored conversation and is marked as interrupted, not presented as a finished answer.', 'A message the owner submitted that received no answer before closing remains in the restored conversation and is marked as unanswered.', 'Messages exchanged after the restart are appended to the restored ones, so the session presents one continuous conversation rather than a new conversation following an old one.']}
- **FR-2**: {'package': 'Working context and decisions survive a restart', 'indices': [4, 5, 6, 7], 'items': ['The project that was in force when the client was closed is in force after the restart, so the state and task information the session presents refer to that project without the owner selecting it again.', 'The session shows which project it is working in as part of its ordinary presentation, without the owner asking for it.', 'Decisions the owner took inside the session — accepting a task, sending a task back for rework, confirming or rejecting a change — remain part of the restored conversation and keep the meaning they had when they were taken.', 'A message the owner sends after the restart is handled as a continuation of the restored conversation, not as the first message of a new one.']}
- **FR-3**: {'package': 'The whole saved dialogue stays reachable', 'indices': [8, 9, 10], 'items': ['The owner can scroll the restored conversation from the most recent exchange back to the earliest one it holds, while the current answer area and the input line remain usable.', 'Reopening the client removes no exchange the session held when it was closed, so the restored conversation is complete with respect to what was on screen.', "The restored conversation reads from top to bottom as one session — earlier requests and answers keep their original order and the owner's requests keep their original wording."]}
- **FR-4**: {'package': 'Coming back when nothing can be restored', 'indices': [11, 12, 13], 'items': ['When no saved dialogue exists for the session, the client opens an empty conversation ready for input, without an error.', 'When the saved dialogue cannot be read, the client still opens the session, presents an empty conversation and states that the earlier dialogue could not be restored, instead of refusing to start or presenting a partial dialogue as complete.', 'After either of those cases the owner can send a message immediately, and the new dialogue is kept so that a further restart restores it.']}

## User Stories

- As the owner, I want my conversation with the agent to be there when I reopen the client so that I continue where I stopped instead of retyping the context.
- As the owner, I want the project I was working in to still be the one the session acts on so that after a break I do not send work to the wrong project.
- As the owner, I want the acceptances and returns for rework I already made to stay visible so that I can see what is settled without asking again.
- As the owner, I want to scroll back through earlier exchanges so that I can check what was decided and what the agent reported without losing my input line.
- As the owner, I want an answer I cut off to stay marked as interrupted so that I never mistake it for a finished answer.
- As the owner, I want the session to open anyway when the saved conversation cannot be read, and to tell me so, so that a damaged record never blocks my work.

## Acceptance Criteria

- **AC-1**: {'package': 'Conversation survives a restart', 'indices': [0, 1, 2, 3], 'criteria': ['Closing the client mid-conversation and starting it again shows the earlier owner messages and agent answers in their original order.', 'An answer the owner interrupted before closing appears after the restart marked as interrupted.', 'A submitted message that never received an answer before closing appears after the restart marked as unanswered.', 'A message sent after the restart appears below the restored exchange inside the same conversation.']}
- **AC-2**: {'package': 'Working context and decisions survive a restart', 'indices': [4, 5, 6, 7], 'criteria': ['After a restart the state and task information the session presents describe the project that was in force before closing, with no selection step by the owner.', 'The session presents, without the owner asking, which project it is working in.', 'An acceptance, a return for rework and a confirmation or rejection taken before closing are visible after the restart with the meaning they had when taken; judged by review.', 'A message sent after the restart is handled as a continuation of the restored exchange rather than as a first message.']}
- **AC-3**: {'package': 'The whole saved dialogue stays reachable', 'indices': [8, 9, 10], 'criteria': ['The restored conversation can be scrolled back to its earliest exchange while the current answer area and the input line remain usable.', 'Comparing what the session held before closing with what it presents after reopening shows no missing exchange.', 'Reading the restored conversation from the top confirms one continuous session whose earlier requests are unaltered; judged by review.']}
- **AC-4**: {'package': 'Coming back when nothing can be restored', 'indices': [11, 12, 13], 'criteria': ['Starting a session with no saved dialogue opens an empty conversation that accepts input and shows no error.', 'Starting with a saved dialogue that cannot be read opens the session, shows an empty conversation and states that the earlier dialogue could not be restored.', 'In both cases the first message sent afterwards is answered and survives the next restart.']}

## Work Packages

### 1. All requirements
- {'package': 'Conversation survives a restart', 'indices': [0, 1, 2, 3], 'items': ['After the client is closed and started again, the session presents the exchange that took place before closing — every message the owner sent and every answer the agent produced, in their original order.', 'An answer the owner interrupted before closing remains in the restored conversation and is marked as interrupted, not presented as a finished answer.', 'A message the owner submitted that received no answer before closing remains in the restored conversation and is marked as unanswered.', 'Messages exchanged after the restart are appended to the restored ones, so the session presents one continuous conversation rather than a new conversation following an old one.']}
- {'package': 'Working context and decisions survive a restart', 'indices': [4, 5, 6, 7], 'items': ['The project that was in force when the client was closed is in force after the restart, so the state and task information the session presents refer to that project without the owner selecting it again.', 'The session shows which project it is working in as part of its ordinary presentation, without the owner asking for it.', 'Decisions the owner took inside the session — accepting a task, sending a task back for rework, confirming or rejecting a change — remain part of the restored conversation and keep the meaning they had when they were taken.', 'A message the owner sends after the restart is handled as a continuation of the restored conversation, not as the first message of a new one.']}
- {'package': 'The whole saved dialogue stays reachable', 'indices': [8, 9, 10], 'items': ['The owner can scroll the restored conversation from the most recent exchange back to the earliest one it holds, while the current answer area and the input line remain usable.', 'Reopening the client removes no exchange the session held when it was closed, so the restored conversation is complete with respect to what was on screen.', "The restored conversation reads from top to bottom as one session — earlier requests and answers keep their original order and the owner's requests keep their original wording."]}
- {'package': 'Coming back when nothing can be restored', 'indices': [11, 12, 13], 'items': ['When no saved dialogue exists for the session, the client opens an empty conversation ready for input, without an error.', 'When the saved dialogue cannot be read, the client still opens the session, presents an empty conversation and states that the earlier dialogue could not be restored, instead of refusing to start or presenting a partial dialogue as complete.', 'After either of those cases the owner can send a message immediately, and the new dialogue is kept so that a further restart restores it.']}
- {'package': 'Conversation survives a restart', 'indices': [0, 1, 2, 3], 'criteria': ['Closing the client mid-conversation and starting it again shows the earlier owner messages and agent answers in their original order.', 'An answer the owner interrupted before closing appears after the restart marked as interrupted.', 'A submitted message that never received an answer before closing appears after the restart marked as unanswered.', 'A message sent after the restart appears below the restored exchange inside the same conversation.']}
- {'package': 'Working context and decisions survive a restart', 'indices': [4, 5, 6, 7], 'criteria': ['After a restart the state and task information the session presents describe the project that was in force before closing, with no selection step by the owner.', 'The session presents, without the owner asking, which project it is working in.', 'An acceptance, a return for rework and a confirmation or rejection taken before closing are visible after the restart with the meaning they had when taken; judged by review.', 'A message sent after the restart is handled as a continuation of the restored exchange rather than as a first message.']}
- {'package': 'The whole saved dialogue stays reachable', 'indices': [8, 9, 10], 'criteria': ['The restored conversation can be scrolled back to its earliest exchange while the current answer area and the input line remain usable.', 'Comparing what the session held before closing with what it presents after reopening shows no missing exchange.', 'Reading the restored conversation from the top confirms one continuous session whose earlier requests are unaltered; judged by review.']}
- {'package': 'Coming back when nothing can be restored', 'indices': [11, 12, 13], 'criteria': ['Starting a session with no saved dialogue opens an empty conversation that accepts input and shows no error.', 'Starting with a saved dialogue that cannot be read opens the session, shows an empty conversation and states that the earlier dialogue could not be restored.', 'In both cases the first message sent afterwards is answered and survives the next restart.']}

## Scope Boundaries

- Conversation continuity: the owner's messages and the agent's answers survive closing and reopening the client, in their original order.
- Interrupted answers stay in the restored conversation marked as interrupted.
- Submitted messages that received no answer before closing stay in the restored conversation marked as unanswered.
- The project in force at closing is in force after reopening, and the session shows which project it is working in.
- Decisions taken inside the session — acceptance, return for rework, confirmation and rejection of a change — are part of the restored conversation with their original meaning.
- A message sent after reopening continues the restored conversation rather than starting a new one.
- The whole saved dialogue can be scrolled back through inside the session while the current answer area and input line stay usable.
- Reopening removes no exchange the session held; the restored dialogue is complete with respect to what was on screen.
- Opening a session with no saved dialogue, or with a saved dialogue that cannot be read, keeps the session usable and states what happened.
- Redesigning the screen, live streaming of an answer, markdown rendering, action display or diffs — those are separate pieces of the milestone.
- Any change to the engine, its behaviour, its version or its release; continuity is the client's responsibility.
- Storing the conversation outside the machine where the session runs, or synchronising dialogue between machines or between owners.
- Exporting, printing or sharing the saved dialogue in a separate file format.
- Preserving text the owner typed but never submitted; only submitted messages belong to the conversation.
- Changing the behaviour of the client's existing non-interactive commands.
- Adding any automated check that reads documentation; documented instructions are judged by review only.

## Risks

- Continuity is only as truthful as what is recorded at the moment it happens: if interrupted answers and unanswered messages are not noted when they occur, the restored conversation can present a cut answer as finished, which is worse than losing it.
- The engine keeps its own notion of the active project; if that state changes between runs, a client that shows a remembered project instead of the one actually in force would silently send new work to the wrong project.
- Long dialogues may exceed comfortable screen capacity; if scrolling back is slow or the restored record is truncated, the session stops feeling continuous even though the data exists.
- Because the dialogue lives on the client's machine, two machines or two owners never continue the same conversation — an expectation users bring from other tools.
- Restoring decisions as plain text without their meaning would satisfy a naive reading while failing the intent; the surrounding pieces of the milestone must exist for those entries to be shown in context.
- The criterion that the restored conversation reads as one session is subjective; it stays review-only, while ordering, completeness and the interrupted/unanswered marking are judged as observable outcomes.
- A future change to how the engine identifies its session could break continuity for existing saved dialogues unless a missing or mismatched record keeps falling back to the stated empty-session behaviour.

## Open Questions

- None.

## Assumptions

- The saved dialogue belongs to the client's session, and continuity is judged for that session rather than for a repository directory.
- The dialogue is stored on the machine where the client runs; the engine is not required to keep it, so a different machine never continues the same conversation.
- The whole dialogue of a session is retained; no capacity limit that would drop exchanges from the visible conversation is applied in this work.
- An answer interrupted by the owner stays in the session marked as interrupted, and a message accepted while the agent works is handled right after the current answer; if the client is closed before it is handled, it is restored as unanswered rather than sent later on its own.
- Text the owner typed but never submitted is not part of the conversation and may be lost with the session.
- An unreadable saved dialogue is treated as absence, with a statement to the owner, rather than as a reason to refuse to start.
- Where the engine already asks for its own confirmation of a change, the session shows that decision rather than inventing a second one for the restored record.
- Similarity to Claude Code means the described behaviour and layout, not a pixel-identical reproduction of another product's screen.

## Related Documents

- docs/engine-contract.md
- README.md

## Revision History

- 1.0.0 — initial specification for this task: the conversation, the decisions taken in it and the project in force survive leaving and reopening the client, older exchanges stay reachable, and a missing or unreadable record leaves the session usable.
- 1.1.0 — requirements and acceptance grouped into four cohesive work packages with integer indices; every behavioural point stated as an observable outcome, and all technical detail removed.
