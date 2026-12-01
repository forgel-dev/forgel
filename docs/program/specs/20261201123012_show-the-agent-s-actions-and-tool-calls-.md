# Task Spec: Show the agent's actions and tool calls with their results in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show the agent's actions and tool calls with their results in the session |
| Project | — |
| Task | `20261201123012_show-the-agent-s-actions-and-tool-calls-` |
| Plan | `20261201121303_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T12:30:12+00:00 |
| Source | Plan `20261201121303_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive session shows the agent's answer but not the work behind it: during a request the owner cannot see which actions the agent performed, in what order, on what they acted, or whether they ended well, so each run stays a black box between the request and the reply.

**Outcome:** During every request the session lists the agent's actions as they happen: each entry names the action, what it acted on and its outcome, appears while the request is still running, settles into its final outcome in place, and remains in the scrollback attached to the turn it belongs to — so the owner reads the agent's work, not only its final answer.

## Product Intent

Forgel Code is a Claude Code-level interactive agent environment over the Forgel engine, not a console wrapper. Seeing the agent work — what it touched and whether it worked — is part of that benchmark, the way a terminal agent environment shows its tool calls.

## User Experience

The owner asks for something, and while the answer is still being produced the session fills with the agent's actions in the order they occur: what was read, changed, run or checked, on what, and how each ended. Finished actions settle into their final state in place, failed ones show why, unfinished ones are marked as not completed, and everything stays in the scrollback attached to its turn. Throughout, the owner keeps scrolling the dialog and typing without any incoming entry overwriting the dialog, the current answer or the input line.

## Roadmap

—

## Goals

- The owner sees every action the agent performs during a request, in order, while the request runs.
- Each action shows what it acted on and a trustworthy outcome, settled in place when it finishes.
- The action record survives in the session scrollback attached to its turn.
- Failed, refused and unfinished actions are reported honestly without ending the session.
- The dialog, the current answer, the work state and the input line remain usable at the same time while entries arrive.

## Non-Goals

- Displaying file changes as confirmable diffs
- Markup rendering of the agent's replies
- Keyboard editing, multiline input, input history and paste handling
- A durable transcript surviving a client restart
- An in-session confirmation gate for applying changes
- Changing how the engine performs the work
- Permission modes, subagents, slash commands, file references, external tool integrations, mouse support and session resume
- Pixel-identical reproduction of another product's screen

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks, and model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, D-002 (2026-11-16) |
| — | Forgel Code is reworked into a full interactive agent environment like Claude Code; the existing console utility with one input-output stream is explicitly rejected. | Owner statement recorded as D-008 |
| — | The client must provide non-linear input and output, keyboard handling such as arrows, no limit on input length, and markup highlighting in replies. | Owner statement recorded as D-010 |
| — | The agent dialog must show tool calls and actions, diffs, markup-highlighted replies and context/history, and must not be a single-threaded input-output loop. | Owner statement recorded as D-011 |
| — | Forgel Code is a thin UI client over the Forgel engine; the parameterized engine command surface remains and the interactive chat mode is what gets replaced. | Owner statement recorded as D-012 |
| — | The engine keeps the command surface, the client is installed as forgel-code, and the client does not import engine internals. | Owner acceptance recorded as D-014 |

## Functional Requirements

- **FR-1**: While a request is running, every action the agent performs appears in the session as its own entry as soon as the session learns of it, before the request completes.
- **FR-2**: Action entries appear in the order the actions occurred; no entry is reordered, dropped or merged with another while the request runs.
- **FR-3**: Each entry names the action, states what it acted on, and states its outcome.
- **FR-4**: An action first shown as started settles into its final outcome in the same entry, with no duplicate entry and no stale started entry left behind.
- **FR-5**: A request that performs many actions shows all of them; a request that performs no actions shows no entries and leaves no empty entry area.
- **FR-6**: An action that fails or is refused is shown with a failing outcome and a short reason taken from what the session was told, and the session keeps running.
- **FR-7**: When a request ends without a final outcome for some actions — interruption, engine failure, timeout or an unreadable answer — those entries are marked as not completed rather than left started for ever, and the session explains what happened and what to do next.
- **FR-8**: Action entries remain in the session after the request completes, attached to the turn they belong to, in their original position relative to the owner's message, the agent's reply and earlier and later turns.
- **FR-9**: While entries are being added or updated, the dialog history, the current answer and the input line stay intact and usable, and the owner's scroll position is not moved by incoming entries.
- **FR-10**: Action entries read as a distinct kind of content from the agent's prose reply and from the owner's own message, with the action, its target and its outcome legible at a glance.
- **FR-11**: A long target is shortened in the compact entry, and its full text remains obtainable from the session so no information is permanently hidden.
- **FR-12**: The session's own labels for action name and outcome appear in the owner's language, while target and result text reported from the run is shown unaltered.
- **FR-13**: The session's existing behaviour and the existing non-interactive, parameter-driven use keep working as before.
- **FR-14**: The user documentation describes the action display as text and is accepted by review alone.

## User Stories

- As the owner, I want to see each action the agent performs while it works, in order and with what it acted on, so that I understand what is being done to my project instead of only seeing the final answer.
- As the owner, I want to know whether an action succeeded, failed or was refused, so that I can judge the answer against the work that produced it.
- As the owner, I want the action record to stay in the session scrollback with its turn, so that I can go back and see how an earlier result was reached.
- As the owner, I want incoming actions never to overwrite my dialog or my typing, so that reading and typing continue while the agent works.

## Acceptance Criteria

- **AC-1**: Starting a request that performs several actions shows each action in the session while the request is still running, before the final answer is complete (check: observed live in a real terminal session while a request runs).
- **AC-2**: A request that performs many actions shows every one of them in the order performed, with none missing, appended out of order or merged into another entry (check: review of the live session against the work the run reported).
- **AC-3**: Every entry names the action, its target and its outcome, and an action that finishes changes to its final outcome in the same entry with no duplicate line and no stale started line (check: observed live in a real terminal session).
- **AC-4**: An action that fails or is refused shows a failing outcome with a short reason, and the session keeps accepting input afterwards (check: observed live in a real terminal session).
- **AC-5**: When a request ends without a final outcome for some actions, those entries are shown as not completed and the session stays open explaining what happened and what to do next (check: observed live in a real terminal session).
- **AC-6**: After a completed request the action entries are still visible in the scrollback in their original positions relative to the owner's message, the agent's reply and earlier turns (check: observed by scrolling back in a real terminal session).
- **AC-7**: With entries arriving during a request the owner can scroll back through earlier dialog and keep typing, and no incoming entry overwrites the dialog, the current answer or the input line, nor moves the owner's scroll position (check: observed live in a real terminal session).
- **AC-8**: Action entries read as a distinct kind of content from the agent's prose reply and from the owner's own message, with action, target and outcome legible at a glance (check: review of the rendered session in a real terminal).
- **AC-9**: A long target is shortened in the compact entry yet its full text is still reachable from the session, and the session's own state labels read in the owner's language while reported target and result text is shown unaltered (check: review of the rendered session in a real terminal).
- **AC-10**: The session's existing behaviour and the existing non-interactive, parameter-driven use behave as before, and the user documentation describing the action display is accepted as text by review (check: existing checks unaffected and documentation read by review).

## Work Packages

### 1. Live action stream during a request
- While a request is running, every action the agent performs appears in the session as its own entry as soon as the session learns of it, before the request completes.
- Action entries appear in the order the actions occurred; no entry is reordered, dropped or merged with another while the request runs.
- Each entry names the action, states what it acted on, and states its outcome.
- An action first shown as started settles into its final outcome in the same entry, with no duplicate entry and no stale started entry left behind.
- A request that performs many actions shows all of them; a request that performs no actions shows no entries and leaves no empty entry area.
- Starting a request that performs several actions shows each action in the session while the request is still running, before the final answer is complete (check: observed live in a real terminal session while a request runs).
- A request that performs many actions shows every one of them in the order performed, with none missing, appended out of order or merged into another entry (check: review of the live session against the work the run reported).
- Every entry names the action, its target and its outcome, and an action that finishes changes to its final outcome in the same entry with no duplicate line and no stale started line (check: observed live in a real terminal session).

### 2. Honest outcomes for failed, refused and unfinished actions
- An action that fails or is refused is shown with a failing outcome and a short reason taken from what the session was told, and the session keeps running.
- When a request ends without a final outcome for some actions — interruption, engine failure, timeout or an unreadable answer — those entries are marked as not completed rather than left started for ever, and the session explains what happened and what to do next.
- An action that fails or is refused shows a failing outcome with a short reason, and the session keeps accepting input afterwards (check: observed live in a real terminal session).
- When a request ends without a final outcome for some actions, those entries are shown as not completed and the session stays open explaining what happened and what to do next (check: observed live in a real terminal session).

### 3. Scrollback retention and non-interference with the session
- Action entries remain in the session after the request completes, attached to the turn they belong to, in their original position relative to the owner's message, the agent's reply and earlier and later turns.
- While entries are being added or updated, the dialog history, the current answer and the input line stay intact and usable, and the owner's scroll position is not moved by incoming entries.
- After a completed request the action entries are still visible in the scrollback in their original positions relative to the owner's message, the agent's reply and earlier turns (check: observed by scrolling back in a real terminal session).
- With entries arriving during a request the owner can scroll back through earlier dialog and keep typing, and no incoming entry overwrites the dialog, the current answer or the input line, nor moves the owner's scroll position (check: observed live in a real terminal session).

### 4. Readable, distinct and localised presentation
- Action entries read as a distinct kind of content from the agent's prose reply and from the owner's own message, with the action, its target and its outcome legible at a glance.
- A long target is shortened in the compact entry, and its full text remains obtainable from the session so no information is permanently hidden.
- The session's own labels for action name and outcome appear in the owner's language, while target and result text reported from the run is shown unaltered.
- Action entries read as a distinct kind of content from the agent's prose reply and from the owner's own message, with action, target and outcome legible at a glance (check: review of the rendered session in a real terminal).
- A long target is shortened in the compact entry yet its full text is still reachable from the session, and the session's own state labels read in the owner's language while reported target and result text is shown unaltered (check: review of the rendered session in a real terminal).

### 5. Compatibility with existing behaviour and documentation
- The session's existing behaviour and the existing non-interactive, parameter-driven use keep working as before.
- The user documentation describes the action display as text and is accepted by review alone.
- The session's existing behaviour and the existing non-interactive, parameter-driven use behave as before, and the user documentation describing the action display is accepted as text by review (check: existing checks unaffected and documentation read by review).

## Scope Boundaries

- Live appearance of each action during a request, in execution order
- Each entry states the action, its target and its outcome, and settles into its final outcome in place
- Failed, refused and unfinished actions reported honestly without ending the session
- Action entries retained in the session scrollback with their turn
- Action entries visually distinct from the agent's prose and from the owner's own message
- Long targets readable compactly with the full text still obtainable
- The session's own state labels in the owner's language while reported target and result text stays unaltered
- The existing session behaviour and the existing non-interactive, parameter-driven use kept working
- The behaviour of the action display described in the user documentation as text, accepted by review
- Displaying file changes as confirmable diffs
- Markup rendering of the agent's replies
- Keyboard editing, multiline input, input history and paste handling
- A durable transcript surviving a client restart
- An in-session confirmation gate for applying changes
- Changing how the engine performs the work
- Permission modes, subagents, slash commands, file references, external tool integrations, mouse support and session resume
- Pixel-identical reproduction of another product's screen

## Risks

- The central risk is another under-delivery: an action list that appears only after the request finishes, or only as aggregate text, would fail the live-display acceptance and repeat the previously rejected console behaviour.
- If the session learns of an action only when it completes, the started state cannot be shown; entries then appear at completion, and the live-start expectation must be judged against what the run reports — a gap on the engine side, not a client defect.
- A request with hundreds of actions can make the session unusable or slow, and must not displace the input line or the current answer.
- Text reported with an action may contain characters or widths that corrupt the layout if drawn unguarded.
- Redrawing the action area on every update can disturb the owner's scroll position or interfere with typing unless updates are confined to their own region.
- Distinguishing started, finished, failed, refused and interrupted states from weakly typed reports may produce misleading outcomes if the mapping is guessed.
- Assumptions about usable screen space may fail on narrow windows or after a resize, collapsing action, target and outcome into unreadable text.
- Compacting long targets can hide the very information the owner needs when diagnosing a failure.
- Live terminal rendering is judged by review in a real terminal session; vague or unbounded evidence may make the result unverifiable and send the task back repeatedly.
- Scope creep from neighbouring work — diffs, markup, confirmation, a durable transcript — into this task would make the change unverifiable.

## Open Questions

- None.

## Assumptions

- What the session learns while a request runs already tells it which actions the agent performs and how each ended; the session surfaces that information instead of performing or guessing the actions.
- The order in which action reports arrive matches the order in which the actions occurred.
- The session already keeps a scrollback of the dialog for the current run, and action entries join that scrollback.
- A started state and a final state are distinguishable from what is reported; where an action is reported once only, that single report is shown as its final state.
- Agent answers and error text come from the engine and are displayed, not rewritten; only the session's own labels are localised.
- Legibility in a real terminal and the language of session labels are judgements made by review, since terminal rendering has no standard automated harness.
- Actions of earlier turns stay attached to those turns rather than being reset when a new request begins.
- The interactive session core, keyboard editing and reply streaming delivered earlier are already in place and are not re-specified here.

## Related Documents

- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — 2026-12-01 — Initial specification: live display of the agent's actions and tool calls with their results in the interactive session.
- 1.1.0 — 2026-12-01 — Respec after the planner's report: all requirements and acceptance criteria are grouped into cohesive work packages with at most four acceptance criteria each, with implementation details removed from every list.
- 1.2.0 — 2026-12-01 — Respec after the planner's report: every work package now carries its title, and each index still appears exactly once.
