# Task Spec: Show the agent's actions and tool calls in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show the agent's actions and tool calls in the session |
| Project | — |
| Task | `20261130212016_show-the-agent-s-actions-and-tool-calls-` |
| Plan | `20261130205813_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T21:20:16+00:00 |
| Source | Plan `20261130205813_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the interactive client the owner sees only the agent's final text, so the agent's work is invisible: which actions it performed, in what order, against what target and with what outcome is unknown while the session runs and afterwards. Without that visibility the client still reads as an ask-answer console rather than as an agent environment, and the owner cannot tell whether work is progressing, stuck or failing.

**Outcome:** While the agent produces an answer, the session shows every action it performs as its own entry, in the order the actions happened, naming the action and its target, showing that it is underway and then whether it completed or failed together with the outcome. These entries keep arriving while the owner can still edit and submit the next message, every performed action stays reachable when many occur, earlier entries remain readable when the dialog is scrolled back, and the session presents the actions exactly as the agent reported them while its own wording stays in the owner's language.

## Product Intent

Forgel Code is an interactive agent environment over the Forgel engine, functionally comparable to the reference product by the 20/80 principle, not a console wrapper with one ask-answer flow. Making the agent's actions observable inside the session is one of the capabilities that distinguish the two, and the client stays thin: the work happens elsewhere and the client shows what is done.

## User Experience

The owner starts a request in a session and, instead of a blank pause followed by a wall of text, sees the agent's actions appear one after another — what is being done, to what, whether it is still running and how it ended, including failures with their reason. The action list keeps growing while the owner reads, the input line stays usable, earlier entries can be reviewed by scrolling back, and the display reads in the owner's own wording while the action names and targets are exactly those the agent reported.

## Roadmap

—

## Goals

- The owner can see, inside the session, everything the agent does while producing an answer, in order, with the target and the outcome of each action.
- The action display updates live and coexists with a usable input line, so the session remains an interactive environment rather than a serial ask-answer flow.
- Failures become visible and explained in the session as they happen, instead of becoming known only at the end or not at all.
- No action is lost from view: everything performed stays reachable within the session, including after scrolling back.

## Non-Goals

- Displaying file changes as diffs and confirming or rejecting them inside the session — a separate capability, not part of this task.
- Rendering the agent's replies as marked-up text.
- The terminal input layer: key handling, cursor movement, multiline editing, input history and paste.
- The live answer stream itself, and interruption of an answer.
- Persisting the dialog so that a restarted client shows the earlier conversation.
- Any change to the behaviour of the side that performs the work, or to the non-interactive behaviour of the client.
- Any action performed by the client itself: it does not perform the work it displays.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client lives in the separate public repository of the same organization as the engine. | User, 2026-11-16 21:14 (D-001, D-005) |
| — | The client is a thin UI over the work-performing side: it does not perform the work, and model access, the sandbox, independent verification, review and release approval stay outside it. | User, 2026-11-16 18:31 (D-002) |
| — | The separate client replaces the interactive chat mode while the base command surface stays where it is. | User, 2026-11-16 18:31 (D-003) |
| — | The client is named Forgel Code, follows a Pareto 20/80 scope, and depends on nothing imported from the engine. | User accepted the proposal, 2026-11-16 18:34 (D-004) |
| — | The owner's free text reaches the work-performing side unaltered; it is never rewritten by the client. | User accepted the proposal, 2026-11-16 18:34 (D-007) |
| — | The client must become a reference-grade interactive agent environment with visible tool calls and actions, not a console wrapper with one input-output flow; previous iterations were rejected for shipping a different product. | User, 2026-11-30 18:56 and conversation of the same day |

## Functional Requirements

- **FR-1**: During a session, every action the agent performs while producing an answer appears in the session as its own entry, in the order the actions happened.
- **FR-2**: Each action entry identifies the action by the name the agent reported for it and the target it acted on.
- **FR-3**: Actions performed within one answer are grouped with that answer, so a reader can tell which answer produced which actions.
- **FR-4**: Each action entry shows its state: it becomes visibly underway when it starts and settles into a state that distinguishes completion from failure.
- **FR-5**: A failed action is distinguishable from a completed one before its detail is read, and carries the reason reported for the failure.
- **FR-6**: Each settled action shows an outcome the owner can read within the session, without opening anything else.
- **FR-7**: Action entries appear while the agent is still working, not only after the answer is complete.
- **FR-8**: Incoming action entries do not block the owner from editing and submitting the next message, and do not move or overwrite the text being edited.
- **FR-9**: When many actions occur in one answer, every performed action remains reachable: no entry is silently dropped, and if the list is condensed the owner can tell how many actions are contained and can inspect any of them.
- **FR-10**: Action entries that were shown earlier stay readable in the session when the owner scrolls back through the dialog.
- **FR-11**: The session presents action names, targets and outcomes exactly as the agent reported them: it adds no action, drops none, and does not rename or paraphrase them.
- **FR-12**: The wording around the actions — labels, state words and failure explanations — is in the owner's language, while the reported action names, targets and outcomes are shown unchanged.

## User Stories

- As the owner, I want to see each action the agent performs while it works, so that I know what is being done to my work instead of guessing from the final text.
- As the owner, I want a failed action to stand out with its reason, so that I can step in or correct the work instead of discovering the failure at the end.
- As the owner, I want to keep typing while the action list updates, so that the session behaves like a real agent environment and not a serial console.
- As the owner, I want every action still reachable in a long answer, so that nothing the agent did disappears from view.
- As the owner, I want the action names and targets shown exactly as reported, with the wording around them in my own language, so that I can trust what I read.

## Acceptance Criteria

- **AC-1**: In a session where the agent performs several actions for one request, the session lists each of them as a separate entry, in the order they happened.
- **AC-2**: Each listed action shows the action name and the target it acted on, matching what the agent reported.
- **AC-3**: The actions of one answer are visibly associated with that answer rather than with another answer in the same session.
- **AC-4**: An action is shown as underway while it runs and afterwards as completed or failed, and a failed action is distinguishable from a completed one before its detail is read.
- **AC-5**: A failed action shows the reason reported for the failure.
- **AC-6**: A completed action shows an outcome that can be read in the session without opening anything else.
- **AC-7**: Action entries become visible while the agent is still producing the answer, before the answer is finished.
- **AC-8**: While action entries are arriving, the owner submits a next message whose text is neither lost nor altered, and the text being edited is not moved or overwritten by the incoming entries.
- **AC-9**: In an answer that performs many actions, every performed action can be reached in the session, and when the list is condensed the number of contained actions is stated and any of them can be inspected.
- **AC-10**: After the owner scrolls back through the dialog, the action entries shown earlier are still readable in the session.
- **AC-11**: Across the session, the actions, targets and outcomes shown correspond exactly to those reported — none added, none missing, none renamed.
- **AC-12**: The labels, state words and failure explanations around the actions are in the owner's language, while reported action names and targets appear unchanged.
- **AC-13**: A session in which the agent works reads as an interactive agent environment in which the owner can see what is being done, not as a console that prints only the final answer.

## Work Packages

### 1. Ordered action entries with their target, grouped by answer
- During a session, every action the agent performs while producing an answer appears in the session as its own entry, in the order the actions happened.
- Each action entry identifies the action by the name the agent reported for it and the target it acted on.
- Actions performed within one answer are grouped with that answer, so a reader can tell which answer produced which actions.
- In a session where the agent performs several actions for one request, the session lists each of them as a separate entry, in the order they happened.
- Each listed action shows the action name and the target it acted on, matching what the agent reported.
- The actions of one answer are visibly associated with that answer rather than with another answer in the same session.

### 2. Live state and outcome of each action
- Each action entry shows its state: it becomes visibly underway when it starts and settles into a state that distinguishes completion from failure.
- A failed action is distinguishable from a completed one before its detail is read, and carries the reason reported for the failure.
- Each settled action shows an outcome the owner can read within the session, without opening anything else.
- Action entries appear while the agent is still working, not only after the answer is complete.
- An action is shown as underway while it runs and afterwards as completed or failed, and a failed action is distinguishable from a completed one before its detail is read.
- A failed action shows the reason reported for the failure.
- A completed action shows an outcome that can be read in the session without opening anything else.
- Action entries become visible while the agent is still producing the answer, before the answer is finished.

### 3. Coexistence with input and retention of every action
- Incoming action entries do not block the owner from editing and submitting the next message, and do not move or overwrite the text being edited.
- When many actions occur in one answer, every performed action remains reachable: no entry is silently dropped, and if the list is condensed the owner can tell how many actions are contained and can inspect any of them.
- Action entries that were shown earlier stay readable in the session when the owner scrolls back through the dialog.
- While action entries are arriving, the owner submits a next message whose text is neither lost nor altered, and the text being edited is not moved or overwritten by the incoming entries.
- In an answer that performs many actions, every performed action can be reached in the session, and when the list is condensed the number of contained actions is stated and any of them can be inspected.
- After the owner scrolls back through the dialog, the action entries shown earlier are still readable in the session.

### 4. Fidelity of reported content and the owner's language
- The session presents action names, targets and outcomes exactly as the agent reported them: it adds no action, drops none, and does not rename or paraphrase them.
- The wording around the actions — labels, state words and failure explanations — is in the owner's language, while the reported action names, targets and outcomes are shown unchanged.
- Across the session, the actions, targets and outcomes shown correspond exactly to those reported — none added, none missing, none renamed.
- The labels, state words and failure explanations around the actions are in the owner's language, while reported action names and targets appear unchanged.
- A session in which the agent works reads as an interactive agent environment in which the owner can see what is being done, not as a console that prints only the final answer.

## Scope Boundaries

- An ordered, continuously updated list of the actions the agent performs during an answer, visible inside the interactive session.
- Each action entry naming the action and the target it acted on.
- Each action entry showing that it is underway and then a distinguishable completed or failed state.
- Each settled action entry showing the outcome, including the reason of a failure.
- Grouping of the actions with the answer during which they happened.
- Arrival of action entries without disturbing the owner's editing or the submission of the next message.
- Retention of every performed action when many occur, with a stated count and a way to inspect any contained action.
- Readability of earlier action entries when the owner scrolls back through the dialog.
- Presentation of action names, targets and outcomes unchanged from what the agent reported, with the surrounding wording in the owner's language.
- Continuity of the display in ordinary terminal emulators, with very long answers and with many actions in one answer.
- Displaying file changes as diffs and confirming or rejecting them inside the session — a separate capability, not part of this task.
- Rendering the agent's replies as marked-up text.
- The terminal input layer: key handling, cursor movement, multiline editing, input history and paste.
- The live answer stream itself, and interruption of an answer.
- Persisting the dialog so that a restarted client shows the earlier conversation.
- Any change to the behaviour of the side that performs the work, or to the non-interactive behaviour of the client.
- Any action performed by the client itself: it does not perform the work it displays.

## Risks

- The live work reporting available to the client may not carry target, state and outcome for every action, in which case the session cannot show more than it receives and the capability would only partly meet the intent.
- The reference product named by the owner is the stated benchmark, but its concrete presentation of actions was never described; a different presentation could be judged as not meeting the intent.
- A rapidly growing action list can make the session feel slow or can make the input line hard to keep in view if the layout of the display is not handled carefully.
- Very long targets or large outcomes can exceed the visible area and make entries hard to read or make the session scroll in a way the owner did not ask for.
- Showing actions may create the impression that the client performs them, which contradicts its thin role; the presentation must not imply a capability the client does not have.
- The visible result of this task is bounded by live reporting produced elsewhere; if that reporting is incomplete, the acceptance criteria here cannot be satisfied by this change alone.

## Open Questions

- The owner named a reference product as the behavioural benchmark but did not describe how it presents tool calls and actions; the concrete expected presentation — for example how an action and its outcome are shown together, and how much of a long outcome appears in the list — is undecidable from the recorded request and is left for review against the stated intent.

## Assumptions

- The live work reporting available to the client carries, for each action, at least the action name, its target, the transition from underway to settled, and an outcome; where less is reported for a given action, the session shows what is available and invents nothing.
- Similarity to the reference product means the behaviour described here — visible, ordered, stateful action entries — and not a pixel-identical reproduction of another product's screen.
- Grouping actions with an answer is understood as the natural reading of the session output, not as an additional user-facing capability.
- When the owner's language cannot be inferred, the session keeps the language of the owner's most recent message.
- Condensing a long action list is permitted only if the count and every contained action remain reachable; showing all entries is equally acceptable.
- Persistence of the dialog across restarts is outside this task, so readability of earlier entries applies within a running session.
- Very long targets or large outcomes may be shortened in the list as long as the full content remains reachable on inspection.

## Related Documents

- FORGEL.md
- AGENTS.md
- README.md
- CHANGELOG.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification for showing the agent's actions and tool calls in the interactive session; scope bounded to the client repository, with diffs, marked-up replies, the input layer, answer streaming and persistence excluded.
- 1.1.0 — respec after a planner defect report: requirements and acceptance grouped into four cohesive work packages, each covering at most four acceptance criteria with every index used once; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions.
- 1.2.0 — respec after a planner defect report: every work package now carries an explicit title; no other scope changed.
- 1.3.0 — respec after a planner defect report: the flagged wording in the risks was replaced with behaviour-level wording, and the documentation rule was removed from the constraints because this task is not documentation; no other scope changed.
