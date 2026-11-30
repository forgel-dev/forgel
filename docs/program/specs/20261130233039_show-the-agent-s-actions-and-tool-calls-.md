# Task Spec: Show the agent's actions and tool calls in the session as they run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show the agent's actions and tool calls in the session as they run |
| Project | — |
| Task | `20261130233039_show-the-agent-s-actions-and-tool-calls-` |
| Plan | `20261130230805_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T23:30:39+00:00 |
| Source | Plan `20261130230805_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The rebuilt Forgel Code session lets the owner follow the agent's prose answer but not what the agent actually does behind it. Individual actions the agent performs during an answer are not visible one by one, so the owner cannot tell what the agent is touching, in which order, or whether those actions succeeded or failed. A single answer that produces a lot of output, or repeats the same action many times, would either flood the conversation or hide the activity entirely. Without live, readable, collapsible action entries, the session still reads as a one-flow console exchange rather than as an interactive agent environment.

**Outcome:** During an answer the session shows every action the agent performs at the moment the action starts, as a readable line naming what that action acts on, and shows the action's outcome at that entry when it finishes, distinguishing success from failure, in the order the actions happened. Failure is readable and never ends the session. Bulky output and runs of repeated actions appear as a one-line summary that the owner opens in place on demand and closes again. Action entries coexist with the incoming answer and with the text being typed, are saved with the dialog, and stay readable when the owner scrolls back. An answer with no actions shows no action entry, empty line or placeholder.

## Product Intent

Forgel Code is a terminal client over the Forgel engine that must behave like an interactive agent environment of the reference product's class rather than a console wrapper around line-based request and response. The reference behaviour was researched rather than assumed: the agent's tool calls are shown inline with their parameters and results, the transcript can be expanded, and repeated calls collapse. This task delivers exactly that action visibility inside the session, while the client stays a thin front-end: the model, the sandbox, the independent checks and the releases remain in the engine.

## User Experience

The owner asks the agent for something and, while the answer is still being written, sees each action the agent takes appear as a short readable line naming what it is touching, and then that line acquiring its outcome, success or failure. When an action produces a lot of text, or the agent repeats the same kind of action many times, the owner sees one tidy line saying what happened and how many times, opens it to read the detail and closes it again, without losing the answer, the earlier conversation or the text being typed. If an action fails, the owner reads the failure in place and the session keeps going instead of dropping out.

## Roadmap

—

## Goals

- The owner sees, while the agent works, every action it performs, what it acts on and how it ended, in the order it happened.
- Bulky output and repeated actions appear as one readable line that opens on demand, so following the agent does not flood or bury the conversation.
- Failures are visible and readable, and a failure never ends the session or loses the rest of the answer.
- Action entries live inside the same conversation: they do not overwrite the incoming answer or the typed input, they are saved with the dialog and they are readable when scrolled back.
- A fresh session in which the agent does several things reads as an interactive agent environment rather than as a console wrapper.

## Non-Goals

- Showing file changes as diffs and confirming or rejecting them inside the session — separate task
- Markdown rendering of the agent's replies — separate task
- Composer behaviour such as cursor movement, editing, input history, multiline entry and unlimited paste — separate task
- Interrupting an answer and holding a message typed while the agent works — separate task
- Restoring a previous dialog after the client restarts — covered by the context and history task
- Changing anything in the engine: its operations, its sandbox, its independent checks, its review or its releases
- Changing the client's existing non-interactive surface or the shape of what it returns
- Pixel-identical reproduction of another product's screen

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001 — The interactive client lives in a separate public repository in the same organization as the engine. | User, 2026-11-16 21:14, project decision log |
| — | D-002 — The client is a thin UI over the engine's parameterized operations; it does not call the model, read project files or run checks. Model access, the sandbox, independent checks, review and release approval stay in the engine. | User, 2026-11-16 18:31, project decision log |
| — | D-004 — The client is called Forgel Code, is a Python client, follows a Pareto 20/80 scope and imports nothing from the engine. | User accepted the proposal, 2026-11-16 18:34, project decision log |
| — | D-005 — The second repository is public and lives in the same organization as the first. | User, 2026-11-16 21:14, project decision log |
| — | D-007 — The single free-text engine entry point is one operation; every client-facing operation is parameterized and its output may carry one machine-readable object, with the active project held as an engine-side session. | User accepted the proposal, 2026-11-16 18:34, project decision log |
| — | An interrupted answer is kept and marked as interrupted in the session, and a message typed while the agent is working is accepted and processed as soon as the current answer ends, so nothing is lost. | Owner decision recorded during the replan and carried into this backlog |

## Functional Requirements

- **FR-1**: Every action the agent performs while producing an answer appears in the session at the moment the action starts, before its outcome is known, and the entries follow the order in which the actions began.
- **FR-2**: Each action entry names in readable wording what that action acts on, so two actions acting on different things can be told apart without opening anything.
- **FR-3**: When an action finishes, its outcome appears at that action's own entry, and a successful outcome and a failed outcome are distinguishable from each other.
- **FR-4**: A failed action states the failure in readable form at its entry; the session stays open, later actions of the same answer still appear, and the answer continues instead of being abandoned.
- **FR-5**: When the output of an action would occupy more space than fits as one readable entry, the session shows a one-line summary of that output instead of the full text, and the owner opens that entry inside the session to read the full output and closes it again.
- **FR-6**: A run of repeated or near-identical actions within one answer appears as a single entry stating how many occurrences it stands for; opening that entry reveals each occurrence with its own target and its own outcome.
- **FR-7**: Opening and closing entries is controlled by the owner inside the session and changes nothing else: the order of actions, the other entries, the answer text and the text already typed in the input remain as they were.
- **FR-8**: A closed entry still states which action ran, on what, how many occurrences it stands for and whether the outcome was success or failure.
- **FR-9**: Action entries appear while the answer is still being produced, and their appearance does not interrupt or overwrite the text the owner is typing in the input line or the answer text already displayed.
- **FR-10**: Action entries are part of the conversation shown in the session: they are saved with the dialog and stay readable when the owner scrolls back to them.
- **FR-11**: When an answer contains no actions, the session shows no action entry, no empty action line and no action placeholder.
- **FR-12**: An answer that produces many action entries keeps the newest content visible and earlier entries reachable by scrolling, without replacing the input line or the current answer area.
- **FR-13**: The wording the client itself adds about actions — summary labels, the open-and-close affordance and the failure wording — follows the owner's session language, while the target and outcome text reported by the engine is displayed unaltered.
- **FR-14**: A session in which the agent performs several actions reads as one continuous interactive conversation in which the owner can follow what the agent did and in which order without losing any part of the conversation.

## User Stories

- As the owner watching the agent work, I want every action it takes to appear the moment it starts, with what it touches and how it ended, so that I can follow the work instead of guessing from the final answer.
- As the owner facing an answer full of repeated or verbose actions, I want those folded into one line that opens on demand, so that the conversation stays readable and I still reach the detail when I need it.
- As the owner typing my next message while the agent works, I want the arriving action entries never to overwrite my text or the answer, so that following the agent costs me nothing I have already written.

## Acceptance Criteria

- **AC-1**: While an answer is still being produced, each action the agent begins shows up in the session immediately, in the order it began, naming what it acts on.
- **AC-2**: An action that succeeds shows its outcome at its own entry, an action that fails shows a readable failure at its own entry, and the actions that follow still appear afterwards.
- **AC-3**: Two actions acting on different things are distinguishable from their entries alone, without opening anything, and the owner can tell from the entries in which order the actions happened.
- **AC-4**: An action whose output is bulky appears as a single summary line, opening it inside the session reveals the full output, and it can be closed again.
- **AC-5**: A run of repeated actions within one answer appears as one entry stating how many occurrences it stands for, and opening it shows each occurrence with its target and outcome.
- **AC-6**: Opening or closing any entry leaves the order of actions, the other entries, the answer text and the text already typed in the input unchanged.
- **AC-7**: Actions appear while the answer is still streaming, and text typed in the input line during that time stays in the input line and is not overwritten by the arriving entries.
- **AC-8**: Scrolling back over the dialog shows the action entries of that conversation with their targets and outcomes in their original order, and an answer without actions shows no action entry or placeholder.
- **AC-9**: An answer producing many action entries keeps the newest content visible and earlier entries reachable by scrolling, while the input line and the current answer area remain in place.
- **AC-10**: With the session set to the owner's language, the client's own action wording — summary label, open-and-close affordance and failure wording — appears in that language while the reported target and outcome text appears exactly as the engine reported it.
- **AC-11**: A fresh session in which the agent performs several actions reads as an interactive agent environment in which the owner follows what the agent did and in which order, not as a console exchange with one ask-and-answer flow.

## Work Packages

### 1. Actions appear live, say what they act on, and report how they ended
- Every action the agent performs while producing an answer appears in the session at the moment the action starts, before its outcome is known, and the entries follow the order in which the actions began.
- Each action entry names in readable wording what that action acts on, so two actions acting on different things can be told apart without opening anything.
- When an action finishes, its outcome appears at that action's own entry, and a successful outcome and a failed outcome are distinguishable from each other.
- A failed action states the failure in readable form at its entry; the session stays open, later actions of the same answer still appear, and the answer continues instead of being abandoned.
- While an answer is still being produced, each action the agent begins shows up in the session immediately, in the order it began, naming what it acts on.
- An action that succeeds shows its outcome at its own entry, an action that fails shows a readable failure at its own entry, and the actions that follow still appear afterwards.
- Two actions acting on different things are distinguishable from their entries alone, without opening anything, and the owner can tell from the entries in which order the actions happened.

### 2. Bulky output and repeated actions fold into one line that opens on demand
- When the output of an action would occupy more space than fits as one readable entry, the session shows a one-line summary of that output instead of the full text, and the owner opens that entry inside the session to read the full output and closes it again.
- A run of repeated or near-identical actions within one answer appears as a single entry stating how many occurrences it stands for; opening that entry reveals each occurrence with its own target and its own outcome.
- Opening and closing entries is controlled by the owner inside the session and changes nothing else: the order of actions, the other entries, the answer text and the text already typed in the input remain as they were.
- A closed entry still states which action ran, on what, how many occurrences it stands for and whether the outcome was success or failure.
- An action whose output is bulky appears as a single summary line, opening it inside the session reveals the full output, and it can be closed again.
- A run of repeated actions within one answer appears as one entry stating how many occurrences it stands for, and opening it shows each occurrence with its target and outcome.
- Opening or closing any entry leaves the order of actions, the other entries, the answer text and the text already typed in the input unchanged.

### 3. The session keeps flowing while actions run and keeps its record
- Action entries appear while the answer is still being produced, and their appearance does not interrupt or overwrite the text the owner is typing in the input line or the answer text already displayed.
- Action entries are part of the conversation shown in the session: they are saved with the dialog and stay readable when the owner scrolls back to them.
- When an answer contains no actions, the session shows no action entry, no empty action line and no action placeholder.
- Actions appear while the answer is still streaming, and text typed in the input line during that time stays in the input line and is not overwritten by the arriving entries.
- Scrolling back over the dialog shows the action entries of that conversation with their targets and outcomes in their original order, and an answer without actions shows no action entry or placeholder.

### 4. Many entries stay navigable and speak the owner's language
- An answer that produces many action entries keeps the newest content visible and earlier entries reachable by scrolling, without replacing the input line or the current answer area.
- The wording the client itself adds about actions — summary labels, the open-and-close affordance and the failure wording — follows the owner's session language, while the target and outcome text reported by the engine is displayed unaltered.
- An answer producing many action entries keeps the newest content visible and earlier entries reachable by scrolling, while the input line and the current answer area remain in place.
- With the session set to the owner's language, the client's own action wording — summary label, open-and-close affordance and failure wording — appears in that language while the reported target and outcome text appears exactly as the engine reported it.

### 5. The whole session reads as an interactive agent environment
- A session in which the agent performs several actions reads as one continuous interactive conversation in which the owner can follow what the agent did and in which order without losing any part of the conversation.
- A fresh session in which the agent performs several actions reads as an interactive agent environment in which the owner follows what the agent did and in which order, not as a console exchange with one ask-and-answer flow.

## Scope Boundaries

- Showing every action the agent performs during an answer, appearing in the session when the action starts, in the order the actions began
- A readable line per action naming the target the action acts on
- The outcome of each action shown at its own entry when the action finishes, with success distinguishable from failure
- Readable failure of an action, with the session and the rest of the answer continuing
- A one-line summary for action output too bulky for the inline area, openable on demand inside the session
- Runs of repeated actions within one answer collapsed into a single line stating how many occurrences it stands for, openable to each occurrence with its own target and outcome
- Owner-controlled opening and closing of entries that leaves the action order, the other entries, the answer text and the typed input unchanged
- Action entries coexisting with the incoming answer and the input line without overwriting either
- Action entries saved with the dialog and readable when the owner scrolls back
- No action entry, empty line or placeholder when an answer contains no actions
- The client's own wording about actions following the owner's session language while target and outcome text reported by the engine is shown unaltered
- A whole-session read judged against the interactive-environment intent
- Showing file changes as diffs and confirming or rejecting them inside the session — separate task
- Markdown rendering of the agent's replies — separate task
- Composer behaviour such as cursor movement, editing, input history, multiline entry and unlimited paste — separate task
- Interrupting an answer and holding a message typed while the agent works — separate task
- Restoring a previous dialog after the client restarts — covered by the context and history task
- Changing anything in the engine: its operations, its sandbox, its independent checks, its review or its releases
- Changing the client's existing non-interactive surface or the shape of what it returns
- Pixel-identical reproduction of another product's screen

## Risks

- The engine must report each action as it begins and finishes for a live per-action display to exist. If it currently reports an answer's actions only when the answer completes, the session can show them only after the fact and live display cannot be delivered by the client alone; the milestone ordering — the engine emits a turn as ordered events first, then the client rebuilds around it — is the precondition this task rests on.
- Summarising too eagerly hides exactly the detail the owner needs while the agent works; summarising too rarely floods the session and drives the answer out of view.
- Terminal resizing, very long answers and many entries within one answer are where a live multi-region session typically corrupts itself; such corruption would destroy the conversation and read as regression rather than as a missing feature.
- The client must not start interpreting engine content in order to summarise it; summarising only the client's own wording while leaving reported text unaltered is the boundary that keeps the client thin.
- The reference behaviour came from researched descriptions of the reference product rather than a hands-on specification; if the owner expects closer parity, more behaviour may be requested later.
- The existing non-interactive surface is easy to disturb while the interactive conversation changes; a regression there would break other consumers of the client.

## Open Questions

- Whether the engine already reports each action as it begins and finishes while a request is running, or only once the answer completes. If only afterwards, live per-action display cannot be delivered by the client alone and the engine-side ordering step must land first; this is a dependency fact for the review, not a product choice.

## Assumptions

- An entry counts as bulky and is summarised by default once its full text would occupy more than a few screen lines; the exact amount is a developer choice, not a product decision.
- Actions count as repeated when the same action on the same target happens consecutively within one answer; actions interleaved with different ones stay separate so the shown order remains truthful.
- The open or closed state of an entry belongs to the living session: an entry the owner opened stays open until the owner closes it or the session ends.
- An action reported without a distinguishable target is shown with the best readable description the engine provided rather than omitted.
- Where the engine itself already requires confirmation for a change, this task only displays that action and its outcome; confirming inside the session belongs to the diffs task.
- The client already receives the agent's answer incrementally; this task extends that same live conversation surface with action entries rather than introducing a second display mode.
- The client's own labels for actions are client wording, so the language requirement applies to them, while engine-reported text is never translated.

## Related Documents

- Project decision log
- Project state document
- Engine contract documentation
- Client readme
- Client changelog

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification for the task 'Show the agent's actions and tool calls in the session as they run', derived from the recorded interactive-agent-environment request and the researched reference behaviour of inline tool calls with parameters and results, expandable transcript and collapsed repeats.
- 1.1.0 — 2026-11-30 — Rewritten after the requirements gate: requirements and acceptance grouped into five cohesive work packages with integer indices and at most four acceptance criteria each; the whole-client review criterion given its own package; every command, path, tool and provider name removed from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions; no test command or automated check carried in the specification.
- 1.2.0 — 2026-11-30 — Every work package carries an explicit title with integer requirement and acceptance indices, each index appearing exactly once; documentation is stated as verified by reading; remaining paths and tool names removed from constraints, dependencies, decisions and related documents.
- 1.3.0 — 2026-11-30 — Removed the repository-delivery wording from the artifact-language constraint and the delivery wording from the risk about summarising, so no requirement, acceptance, constraint, goal, story, risk, question or assumption carries an implementation step.
