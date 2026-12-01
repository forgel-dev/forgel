# Task Spec: Show proposed changes as diffs and confirm them inside the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show proposed changes as diffs and confirm them inside the session |
| Project | — |
| Task | `20261201103656_show-proposed-changes-as-diffs-and-confi` |
| Plan | `20261201100841_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T10:36:56+00:00 |
| Source | Plan `20261201100841_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive session has no way to show the owner a change the engine is holding back for approval, and no way to take that owner's decision from inside the session. Without it the owner must leave the conversation and decide elsewhere, so a withheld change cannot be confirmed where it is seen, and the session stops being an interactive environment.

**Outcome:** A withheld change is visible in the session as a readable diff of the file it touches, with added and removed content distinguishable from each other and from context; the owner accepts it or sends it back with a reason in their own words from the keyboard inside the session; the decision reaches the engine session that produced the change; the decided change stays in the transcript marked with its outcome and the conversation continues in the same context. The client itself never applies, reverts or edits anything.

## Product Intent

Forgel Code is the interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle, not a console wrapper around line-based request/response. Among the daily interactions the owner named for that slice are visible tool calls and actions, diffs of file changes, markdown-rendered replies and persisted session context. The engine stays the execution harness that owns the model, the sandbox, the checks and the changes; the client stays a thin interface that shows what the engine is doing and hands every decision back to the same engine session it opened.

## User Experience

While reading the agent's answer the owner sees the change the agent proposes to a file: the file it touches and the content the change would add and remove, marked so added, removed and unchanged context are distinguishable. The owner can keep scrolling back through the dialog and keep typing while the proposal waits for them. For a pending proposal the session shows both outcomes and the owner moves between them and confirms from the keyboard; to send a change back the owner types the reason in the session in their own words, in the same input line they use for messages. The decided proposal stays in the transcript marked as accepted or returned, and the conversation carries on with its earlier context. Nothing the owner declines is applied, and the client never touches the files itself.

## Roadmap

—

## Goals

- Make a withheld change visible in the session as a readable diff of the file it touches, with added, removed and unchanged content distinguishable.
- Take the owner's acceptance or return, including a reason in the owner's own words, from the keyboard inside the session.
- Deliver that decision to the engine session that produced the change and never let the client apply, revert or edit anything itself.
- Keep the decided change in the transcript with its outcome and continue the same conversation in the same context.
- Keep the session usable while a proposal waits and when one answer carries several proposals or a very large diff.
- Regress nothing already delivered: incremental answer, action list with results, markdown rendering, history and multiline editing.

## Non-Goals

- A pixel-identical reproduction of Claude Code's diff or confirmation screen; behavioural comparability is the requirement
- The client applying, reverting or editing anything, or deciding on the engine's behalf
- An in-session diff editor or partial acceptance of individual lines inside one change
- A side-by-side diff viewer
- Producing the change itself: doing the agent's work, deciding what to propose and applying an accepted change belong to the engine side of this milestone
- Changing how changes are confirmed outside the interactive session, or removing the script-facing way of driving the engine
- Moving model access, the sandbox, independent checking, review or release control into the client
- Documentation of this behaviour in the client's public documents, which is a separate review-only task

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin interface over the engine; it does not call the model, inspect the owner's sources or run checks, and model access, the sandbox, independent checking, review and release approval stay in the engine. | User decision log D-002 |
| — | Every client-facing operation is a parameterized command with an optional single machine-readable answer, and the active project is an engine-side session. | User decision log D-007 |
| — | Forgel Code is reworked into a full interactive agent environment like Claude Code; the one-stream console utility is explicitly rejected. | User decision log D-008 |
| — | The 20/80 requirement means a real slice of Claude Code functionality, not the minimal slice previously delivered. | User decision log D-009 |
| — | The agent dialog must show tool calls and actions, diffs, markdown-rendered replies and context and history, and must not be a single-threaded input-output loop. | User decision log D-011 |
| — | Forgel Code is a thin interface client over the Forgel engine; the parameterized way of driving the engine remains, and the interactive chat behaviour is what gets replaced. | User decision log D-012 |
| — | The client lives in a second public repository in the same organisation as the engine. | User decision log D-013 |
| — | The previously invented machine-readable-failures requirement is cancelled; the existing feature document is the source of truth. | User decision log D-015 |
| — | The Forgel engine may be changed in this release where required to deliver the Claude Code-level environment, including the work reporting this display depends on. | User decision log D-017 |

## Functional Requirements

- **FR-1**: Diff display: when the session is told about a proposed change to a file, it shows the file the change touches and the change itself as a diff.
- **FR-2**: Diff display: within that diff, content the change adds, content it removes and unchanged surrounding content are distinguishable, so the owner can tell what the file gains and loses without opening it.
- **FR-3**: Diff display: the diff appears in the transcript at the point the answer reached, and the earlier dialog, the current answer and the input line remain visible and unchanged.
- **FR-4**: Diff display: a proposal stays pending until the owner decides; while it is pending the owner can scroll back through the dialog and keep typing in the input line.
- **FR-5**: Decision: for a pending proposal the session presents acceptance and return as the available outcomes and indicates which one is currently selected.
- **FR-6**: Decision: the owner moves between the outcomes and confirms the choice with the keyboard alone, without leaving the session and without retyping the change.
- **FR-7**: Decision: when the owner returns a proposal, the session takes the reason in the owner's own words inside the session and that reason goes with the decision; returning with no reason also completes.
- **FR-8**: Decision: the client never applies, reverts or edits content itself; the displayed change reaches the files only through the engine, and the decision goes back to the engine session that produced the change.
- **FR-9**: Continuation: after a decision the proposal stays in the transcript marked with the outcome the owner chose, and the next message continues the same conversation with its earlier context.
- **FR-10**: Continuation: a decision is marked accepted or returned only after the engine has taken it; until then the proposal stays visibly undelivered.
- **FR-11**: Continuation: if the decision cannot be delivered — the engine cannot be reached, refuses it or fails to answer in time — the session stays open, keeps the proposal and its state visible, and states what happened and what to do next.
- **FR-12**: Many and large: when one answer proposes several changes, each is shown as its own diff naming its own file and carries its own decision, and deciding one does not decide another.
- **FR-13**: Many and large: a diff taller or wider than the visible region can be read to its end by scrolling, and doing so neither loses the input line nor discards the rest of the transcript.
- **FR-14**: Many and large: long lines and non-ASCII content in a diff are shown without truncation and without breaking the layout of the session.
- **FR-15**: Earlier proposals: scrolling back later distinguishes proposals still awaiting a decision from those accepted and those returned.
- **FR-16**: No regression: showing a proposal and taking a decision leave the delivered session behaviour intact — the answer still arrives incrementally, actions are still listed in order with their result, replies are still rendered as markdown, and history, editing and multiline entry still work.

## User Stories

- As the owner working in a repository, I want a change the agent proposes to appear in the session as a diff of the file it touches so that I can see what will be gained and lost before anything happens.
- As the owner, I want to accept a proposed change or send it back with my reason in my own words from the keyboard in the same session so that reviewing the agent's work does not break the conversation.
- As the owner, I want a decided change to stay in the transcript with its outcome and the conversation to continue so that I can later follow what was accepted and what was returned.

## Acceptance Criteria

- **AC-1**: Diff display: in a session where the agent proposes a change, the file it touches and a diff of it appear in the transcript, and added lines, removed lines and unchanged context are distinguishable from one another.
- **AC-2**: Diff display: the added and removed content is shown in the order it occupies in the file, with surrounding context, so what the file gains and loses is readable without opening the file.
- **AC-3**: Diff display: while the proposal is shown, the earlier dialog, the current answer and the input line are all still visible, and the proposal sits where the answer had reached.
- **AC-4**: Diff display: while a proposal is pending, scrolling back through the dialog shows earlier turns and the input line still accepts text.
- **AC-5**: Decision: for a pending proposal both outcomes are shown with the current selection indicated, and the owner moves between them and confirms using the keyboard alone.
- **AC-6**: Decision: returning a proposal lets the owner type a reason in the session in their own words and that reason goes with the decision; returning with no reason also completes.
- **AC-7**: Decision: whatever the owner chooses, the client itself applies, reverts and edits nothing; the change is applied, held or discarded only by the engine.
- **AC-8**: Decision: the decision reaches the same engine session that produced the proposal, and making it does not end the session.
- **AC-9**: Continuation: after the decision the proposal stays in the transcript marked accepted or returned, and the owner's next message continues the same conversation with its earlier context.
- **AC-10**: Continuation: a decision is marked accepted or returned only after the engine has taken it; while undelivered the proposal keeps a pending or undelivered marking.
- **AC-11**: Continuation: when the engine cannot be reached, refuses the decision or fails to answer in time, the session stays open, the proposal and its state stay visible, and the owner is told what happened and what to do next.
- **AC-12**: Many and large: two proposals in one answer appear as two diffs naming their two files, and accepting one leaves the other still awaiting its own decision.
- **AC-13**: Many and large: a diff larger than the screen is scrollable to its end while the input line stays usable, and a diff containing very long lines and non-ASCII text is displayed without truncation or a broken layout.
- **AC-14**: Earlier proposals: scrolling back through a session that contains pending, accepted and returned proposals shows each of those three states distinguishably.
- **AC-15**: No regression: in the same session the answer still arrives incrementally, actions are still listed in order with their target and result, replies are still rendered as markdown, and history and multiline editing still behave as before.

## Work Packages

### 1. A withheld change appears as a readable diff
- Diff display: when the session is told about a proposed change to a file, it shows the file the change touches and the change itself as a diff.
- Diff display: within that diff, content the change adds, content it removes and unchanged surrounding content are distinguishable, so the owner can tell what the file gains and loses without opening it.
- Diff display: the diff appears in the transcript at the point the answer reached, and the earlier dialog, the current answer and the input line remain visible and unchanged.
- Diff display: in a session where the agent proposes a change, the file it touches and a diff of it appear in the transcript, and added lines, removed lines and unchanged context are distinguishable from one another.
- Diff display: the added and removed content is shown in the order it occupies in the file, with surrounding context, so what the file gains and loses is readable without opening the file.
- Diff display: while the proposal is shown, the earlier dialog, the current answer and the input line are all still visible, and the proposal sits where the answer had reached.

### 2. A pending proposal stays readable and workable
- Diff display: a proposal stays pending until the owner decides; while it is pending the owner can scroll back through the dialog and keep typing in the input line.
- Many and large: when one answer proposes several changes, each is shown as its own diff naming its own file and carries its own decision, and deciding one does not decide another.
- Many and large: a diff taller or wider than the visible region can be read to its end by scrolling, and doing so neither loses the input line nor discards the rest of the transcript.
- Many and large: long lines and non-ASCII content in a diff are shown without truncation and without breaking the layout of the session.
- Diff display: while a proposal is pending, scrolling back through the dialog shows earlier turns and the input line still accepts text.
- Many and large: two proposals in one answer appear as two diffs naming their two files, and accepting one leaves the other still awaiting its own decision.
- Many and large: a diff larger than the screen is scrollable to its end while the input line stays usable, and a diff containing very long lines and non-ASCII text is displayed without truncation or a broken layout.

### 3. Taking the owner's decision in the session
- Decision: for a pending proposal the session presents acceptance and return as the available outcomes and indicates which one is currently selected.
- Decision: the owner moves between the outcomes and confirms the choice with the keyboard alone, without leaving the session and without retyping the change.
- Decision: when the owner returns a proposal, the session takes the reason in the owner's own words inside the session and that reason goes with the decision; returning with no reason also completes.
- Decision: for a pending proposal both outcomes are shown with the current selection indicated, and the owner moves between them and confirms using the keyboard alone.
- Decision: returning a proposal lets the owner type a reason in the session in their own words and that reason goes with the decision; returning with no reason also completes.

### 4. The decision reaches the engine and the client changes nothing
- Decision: the client never applies, reverts or edits content itself; the displayed change reaches the files only through the engine, and the decision goes back to the engine session that produced the change.
- Continuation: a decision is marked accepted or returned only after the engine has taken it; until then the proposal stays visibly undelivered.
- Continuation: if the decision cannot be delivered — the engine cannot be reached, refuses it or fails to answer in time — the session stays open, keeps the proposal and its state visible, and states what happened and what to do next.
- Decision: whatever the owner chooses, the client itself applies, reverts and edits nothing; the change is applied, held or discarded only by the engine.
- Decision: the decision reaches the same engine session that produced the proposal, and making it does not end the session.
- Continuation: a decision is marked accepted or returned only after the engine has taken it; while undelivered the proposal keeps a pending or undelivered marking.
- Continuation: when the engine cannot be reached, refuses the decision or fails to answer in time, the session stays open, the proposal and its state stay visible, and the owner is told what happened and what to do next.

### 5. The outcome stays in the transcript and the conversation continues
- Continuation: after a decision the proposal stays in the transcript marked with the outcome the owner chose, and the next message continues the same conversation with its earlier context.
- Earlier proposals: scrolling back later distinguishes proposals still awaiting a decision from those accepted and those returned.
- Continuation: after the decision the proposal stays in the transcript marked accepted or returned, and the owner's next message continues the same conversation with its earlier context.
- Earlier proposals: scrolling back through a session that contains pending, accepted and returned proposals shows each of those three states distinguishably.

### 6. Delivered session behaviour is not regressed
- No regression: showing a proposal and taking a decision leave the delivered session behaviour intact — the answer still arrives incrementally, actions are still listed in order with their result, replies are still rendered as markdown, and history, editing and multiline entry still work.
- No regression: in the same session the answer still arrives incrementally, actions are still listed in order with their target and result, replies are still rendered as markdown, and history and multiline editing still behave as before.

## Scope Boundaries

- Showing a withheld change in the session as a diff of the file it touches, with added, removed and unchanged content distinguishable
- Placing the proposal in the transcript at the point the answer reached, without displacing history, the current answer or the input line
- Keeping a pending proposal workable: scrolling back through the dialog and typing continue while it waits
- Offering acceptance and return for a pending proposal and showing which is currently selected
- Taking the choice from the keyboard and collecting the owner's reason for a return in their own words
- Delivering the decision to the engine session that produced the change and marking the outcome only after the engine has taken it
- Keeping the decided change in the transcript with its outcome and continuing the same conversation
- Surviving an undeliverable decision with the session still open and the situation explained
- Handling several proposals in one answer, diffs longer or wider than the screen, long lines and non-ASCII content
- Preserving the session behaviour already delivered: incremental answer, action list with results, markdown rendering, editing and history
- A pixel-identical reproduction of Claude Code's diff or confirmation screen; behavioural comparability is the requirement
- The client applying, reverting or editing anything, or deciding on the engine's behalf
- An in-session diff editor or partial acceptance of individual lines inside one change
- A side-by-side diff viewer
- Producing the change itself: doing the agent's work, deciding what to propose and applying an accepted change belong to the engine side of this milestone
- Changing how changes are confirmed outside the interactive session, or removing the script-facing way of driving the engine
- Moving model access, the sandbox, independent checking, review or release control into the client
- Documentation of this behaviour in the client's public documents, which is a separate review-only task

## Risks

- The previous attempt at this task blocked because the requirement was written as depending on an outside contract that could not be retrieved or stood in for. This specification keeps the whole requirement on the client's own display, decision and continuation behaviour, and treats an arriving proposal as input the session consumes.
- If the engine side of this milestone does not carry a withheld change to the session at all, the owner sees no proposal and the feature cannot be demonstrated; the client side must still display whatever proposal arrives.
- A change applied before the owner decides would make the confirmation meaningless and contradict the owner's decision that the engine owns applying changes.
- Terminal rendering of very long lines, non-ASCII content and resizing can break the layout or lose the input line, which the owner notices immediately.
- Very large diffs or many proposals in one answer can degrade the session until it stops being usable while the agent works.
- Deciding an answer's proposals one by one can diverge from whatever grouping the engine already uses for confirmations, leaving one proposal undecided or decided twice.
- Accepting live terminal behaviour has failed before because it rested on an unbounded inspection of material; the evidence here has to stay concrete and bounded to what the session visibly renders.
- Visible progress depends on the surrounding release process as well as on this change, so a complete feature can still be delayed by work outside this task.

## Open Questions

- None.

## Assumptions

- The agent's work reaches the session while it happens, and that work can include a change the engine withholds for the owner's decision; this task takes what arrives and displays it.
- The engine, not the client, applies an accepted change and discards a returned one.
- Each proposed change is decided on its own; one answer's proposals are not decided as a single bundle.
- A decision is delivered to the engine as soon as it is made and does not wait for the rest of the answer to finish.
- A return may carry no reason; when a reason is given it is passed on unchanged and complete.
- An accepted or returned marking appears only after the engine confirms it took the decision.
- The reason is typed in the session's ordinary input line rather than in a separate prompt screen.
- Where the engine already asks the owner to confirm a change, this in-session decision is that same confirmation rather than a second, competing one.
- The displayed diff reflects the change as the engine states it; the client does not work out a change of its own.
- This task does not change how the client is installed or updated.
- The display is judged by what the session visibly renders, not by a person sitting at a real terminal.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- releases/0.3.0/plan.md

## Revision History

- 1.0.0 — initial specification for showing proposed changes as diffs and taking the decision inside the session.
- 1.1.0 — rewritten after the block report: the engine's work reporting is no longer declared as an outside contract with no retrieved description and no stand-in; the whole requirement is the client's own display, decision and continuation behaviour, judged through what the session visibly renders.
- 1.2.0 — requirements and acceptance criteria grouped into six cohesive work packages, none exceeding four acceptance criteria; process and implementation wording removed.
- 1.3.0 — every work package carries a title and lists its requirement and acceptance criteria indices.
- 1.4.0 — work package criterion indices restated in the form the plan reader recognises, with the same grouping and bounds.
