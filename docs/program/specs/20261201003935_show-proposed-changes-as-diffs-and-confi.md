# Task Spec: Show proposed changes as diffs and confirm them in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show proposed changes as diffs and confirm them in the session |
| Project | — |
| Task | `20261201003935_show-proposed-changes-as-diffs-and-confi` |
| Plan | `20261201001510_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:39:35+00:00 |
| Source | Plan `20261201001510_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code is being rebuilt into an interactive agent environment comparable to Claude Code, and the one piece still missing for this milestone is that changes the agent proposes to files are neither shown as readable diffs nor decided by the owner inside the session. Without it the owner must leave the session or accept changes blindly, which is exactly the ask-answer console behaviour the owner rejected three times.

**Outcome:** During a session, a change proposed to files appears as a readable diff naming the affected files, with additions, removals and untouched content tellable apart without relying on colour; the owner confirms or rejects it from inside the session with the session's own keys, the decision reaches the agent side and the session shows the outcome that was actually reported; long diffs scroll with the decision still reachable, several proposals in one answer are decided separately and in order, an unreachable or refusing agent side keeps the session open with a stated next step, and the diff lives inside the composed screen next to the dialog, the current answer, the work state and the input line.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — the key requirement every previous iteration failed by shipping a different product, a linear ask-answer console utility. The owner sees what the agent wants to change and decides it in place, as in Claude Code, instead of reading a wall of text and leaving the session to answer.

## User Experience

The owner works in one continuous session. When the agent wants to change files, the session shows the proposal as a diff: which file, which lines are added, which are removed, which content stays untouched. The owner scrolls through it if it is long, presses the key the prompt names to confirm or the other one to reject — optionally with a short remark — and immediately sees the result: applied, rejected, or failed with the reported reason. The dialog, the answer being written, the work state and the input line stay on screen the whole time, and the conversation continues in the same session without a separate step.

## Roadmap

—

## Goals

- The owner sees exactly what the agent proposes to change, file by file, as a readable diff inside the session.
- The owner approves or rejects the change in place, with an optional remark on rejection, without leaving the conversation.
- The session reflects the real outcome — applied, rejected or failed with a reason — and never guesses it.
- Long diffs, failures, an unreachable agent side and several proposals in one answer are all handled without ending the input flow or losing a proposal.
- The diff and the decision live inside the composed screen alongside the dialog, the current answer, the work state and the input line.
- With this in place, a new session reads as a Claude Code-level interactive agent environment rather than a console wrapper.

## Non-Goals

- Producing, computing, recomputing or applying a proposed change inside the client; the change, its diff and its outcome come from the agent side
- Model access, the sandbox, independent checks, review and release approval — these stay outside the client
- The foundation of the full-screen session and its keyboard handling, the incremental answer stream, markdown rendering, the action log display and history persisted across a restart — each is delivered by a sibling task of the same milestone and is not re-specified here
- Side-by-side diffs, syntax colouring of diff content, and editing a proposed change inside the session
- Changes to the client's non-interactive surface
- Any change outside the client repository: this task must be satisfiable inside it alone
- Rewriting documentation or adding any automated check that reads documentation

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin interface over the agent side's parameterized operations; it does not call the model, read project files or run checks, and model access, the sandbox, independent checks, review and release approval stay on the agent side. | Project user-decision log, D-002 (2026-11-16 18:31) |
| — | D-003: The parameterized command line stays on the agent side and the separate client replaces the interactive chat mode. | Project user-decision log, D-003 (2026-11-16 18:31) |
| — | D-004: The client's working name is Forgel Code; it follows a Pareto 20/80 scope and depends on nothing internal to the agent side. | Project user-decision log, D-004 (2026-11-16 18:34) |
| — | D-005: The client repository is public and lives in the same organization as the agent side. | Project user-decision log, D-005 (2026-11-16 21:14) |
| — | D-007: Every client-facing operation is a parameterized operation of the agent side with an optional single machine-readable answer, free text has one single entry point, and the active project is held as a session on the agent side. | Project user-decision log, D-007 (2026-11-16 18:34) |
| — | Changing the agent side is permitted in this milestone when the Claude Code-level behaviour cannot be reached otherwise; this overrides the earlier sentence that only the client is rebuilt. | Owner in conversation, 2026-11-30: "Да можешь менять движок в этом релизе если это требуется" |

## Functional Requirements

- **FR-1**: When a change to files is proposed during a session, the session presents it as a diff of the affected content in which added lines, removed lines and unchanged content are distinguishable from one another.
- **FR-2**: A proposed change names the file or files it affects, so the owner can tell what is being changed without consulting anything outside the session.
- **FR-3**: Added and removed content stay distinguishable without colour: every added and every removed line carries a marker in addition to any colouring.
- **FR-4**: One proposal that touches several files is presented as a single proposal with a separate diff for each affected file, and the owner decides it once for all of them.
- **FR-5**: A diff taller than the visible area can be scrolled inside the session, the session states that the diff continues beyond what is shown, and the decision stays reachable while it is scrolled.
- **FR-6**: Nothing is applied before the owner decides: while a proposal awaits the decision the session shows it as awaiting and never reports the change as applied.
- **FR-7**: The owner confirms or rejects a proposal from within the session with the session's own keys, which the prompt names; no separate message, no separate step and no leaving the session is needed.
- **FR-8**: An approval reaches the agent side as an approval; a rejection reaches it as a rejection, together with the owner's remark when one was given and without one when it was not.
- **FR-9**: While a proposal awaits its decision, the confirm and reject keys act on that proposal and never become part of a message being composed, and any other key leaves the proposal awaiting.
- **FR-10**: The session shows the outcome that was reported for the decision — applied, rejected, or failed together with the reported reason — and never shows an outcome that was not reported.
- **FR-11**: The client itself never applies or recomputes a proposed change; it presents what arrives and returns the owner's decision.
- **FR-12**: Every proposal in a session is shown and decided separately, in the order it was produced; a proposal that is not yet decided never disappears and is never decided automatically.
- **FR-13**: If the agent side cannot be reached or refuses the decision, the session stays open, states what happened and what to do next, lets the same proposal be decided again once it answers, and the conversation continues.
- **FR-14**: The confirmation prompt and the outcome wording follow the session's own language, while the diff content and the owner's request are shown and delivered unaltered.
- **FR-15**: The diff and the decision are drawn into the composed session screen, so the dialog history, the current answer, the work state and the input line all remain visible and distinct while a proposal is shown or pending.

## User Stories

- As the owner, I want a proposed file change shown as a diff with clear additions, removals and file names, so that I can judge what the agent is about to do without opening anything else.
- As the owner, I want to approve or reject that change from inside the session, so that I stay in one conversation instead of answering somewhere else.
- As the owner, I want the session to tell me what actually happened after my decision, including a failure with its reason, so that I am never told a change was applied when it was not.
- As the owner, I want a long diff, a failed change, an unreachable agent side or several proposals in one answer to leave the session open and usable, so that my work is not interrupted.
- As the owner, I want the prompt and the result in my language while the code itself stays untouched, so that the interface is comfortable and the content is trustworthy.

## Acceptance Criteria

- **AC-1**: A proposed change that adds one line and removes another displays both, each carrying its added or removed marker and distinguishable without colour, with the affected file named.
- **AC-2**: A proposal touching two files is presented as one proposal in which both diffs are readable separately and both are settled by one decision.
- **AC-3**: A diff longer than the visible area states that it continues, can be scrolled, and keeps the decision reachable.
- **AC-4**: Before the owner decides, the change is not reported as applied and the session shows the proposal as awaiting.
- **AC-5**: Confirming from the session causes an approval to reach the agent side and the change to be shown as applied.
- **AC-6**: Rejecting from the session causes a rejection to reach the agent side with the owner's remark when one was given, and the change to be shown as rejected and not applied.
- **AC-7**: While a proposal awaits a decision, the confirm and reject keys act on the proposal and never appear in a message being composed.
- **AC-8**: A failure reported after an approval is shown as failed together with the reported reason, and the session keeps accepting input.
- **AC-9**: When the agent side cannot be reached at decision time, the session states what happened and what to do next, the proposal can be decided again once it answers, and the input flow is not ended.
- **AC-10**: Two proposals in one answer appear separately in the order they were produced, and each keeps its own outcome.
- **AC-11**: In a session whose language is not English, the prompt and the outcome are in that language, while the diff content and the owner's request match the wording they came with exactly.
- **AC-12**: While a diff is displayed and while a decision is pending, the dialog history, the current answer, the work state and the input line are all present as separate regions and the dialog can still be scrolled.
- **AC-13**: A fresh session in which a proposed change appears and is decided reads as one interactive agent environment with a live, non-serial dialog, not as a console wrapper around a single ask-answer flow; judged by review.

## Work Packages

### 1. Presenting a proposed change as a readable diff
- When a change to files is proposed during a session, the session presents it as a diff of the affected content in which added lines, removed lines and unchanged content are distinguishable from one another.
- A proposed change names the file or files it affects, so the owner can tell what is being changed without consulting anything outside the session.
- Added and removed content stay distinguishable without colour: every added and every removed line carries a marker in addition to any colouring.
- One proposal that touches several files is presented as a single proposal with a separate diff for each affected file, and the owner decides it once for all of them.
- A diff taller than the visible area can be scrolled inside the session, the session states that the diff continues beyond what is shown, and the decision stays reachable while it is scrolled.
- A proposed change that adds one line and removes another displays both, each carrying its added or removed marker and distinguishable without colour, with the affected file named.
- A proposal touching two files is presented as one proposal in which both diffs are readable separately and both are settled by one decision.
- A diff longer than the visible area states that it continues, can be scrolled, and keeps the decision reachable.

### 2. Deciding the change inside the session
- Nothing is applied before the owner decides: while a proposal awaits the decision the session shows it as awaiting and never reports the change as applied.
- The owner confirms or rejects a proposal from within the session with the session's own keys, which the prompt names; no separate message, no separate step and no leaving the session is needed.
- An approval reaches the agent side as an approval; a rejection reaches it as a rejection, together with the owner's remark when one was given and without one when it was not.
- While a proposal awaits its decision, the confirm and reject keys act on that proposal and never become part of a message being composed, and any other key leaves the proposal awaiting.
- Before the owner decides, the change is not reported as applied and the session shows the proposal as awaiting.
- Confirming from the session causes an approval to reach the agent side and the change to be shown as applied.
- Rejecting from the session causes a rejection to reach the agent side with the owner's remark when one was given, and the change to be shown as rejected and not applied.
- While a proposal awaits a decision, the confirm and reject keys act on the proposal and never appear in a message being composed.

### 3. Outcome, ordering and resilience
- The session shows the outcome that was reported for the decision — applied, rejected, or failed together with the reported reason — and never shows an outcome that was not reported.
- The client itself never applies or recomputes a proposed change; it presents what arrives and returns the owner's decision.
- Every proposal in a session is shown and decided separately, in the order it was produced; a proposal that is not yet decided never disappears and is never decided automatically.
- If the agent side cannot be reached or refuses the decision, the session stays open, states what happened and what to do next, lets the same proposal be decided again once it answers, and the conversation continues.
- A failure reported after an approval is shown as failed together with the reported reason, and the session keeps accepting input.
- When the agent side cannot be reached at decision time, the session states what happened and what to do next, the proposal can be decided again once it answers, and the input flow is not ended.
- Two proposals in one answer appear separately in the order they were produced, and each keeps its own outcome.

### 4. Language, composition and the overall read
- The confirmation prompt and the outcome wording follow the session's own language, while the diff content and the owner's request are shown and delivered unaltered.
- The diff and the decision are drawn into the composed session screen, so the dialog history, the current answer, the work state and the input line all remain visible and distinct while a proposal is shown or pending.
- In a session whose language is not English, the prompt and the outcome are in that language, while the diff content and the owner's request match the wording they came with exactly.
- While a diff is displayed and while a decision is pending, the dialog history, the current answer, the work state and the input line are all present as separate regions and the dialog can still be scrolled.
- A fresh session in which a proposed change appears and is decided reads as one interactive agent environment with a live, non-serial dialog, not as a console wrapper around a single ask-answer flow; judged by review.

## Scope Boundaries

- Presenting a proposed file change as a diff with the affected files named and added, removed and unchanged content tellable apart
- Presenting a proposal that touches several files as one decision with a readable diff per file
- Scrolling a diff taller than the visible area and keeping the decision reachable while it is long
- Confirming or rejecting a proposal inside the session with the session's own keys, named in the prompt
- Delivering the owner's decision, including an optional remark on rejection, to the agent side
- Showing the outcome that was actually reported — applied, rejected, or failed with its reason — and never an outcome that was not reported
- Handling an agent side that cannot be reached or refuses the decision without ending the input flow
- Deciding several proposals of one answer separately and in the order they were produced
- Keeping the prompt and outcome wording in the session's language while showing and delivering content unaltered
- Drawing the diff and the decision into the composed session screen so the dialog, the current answer, the work state and the input line stay visible and distinct
- The final read of a fresh session as an interactive agent environment rather than a console wrapper
- Producing, computing, recomputing or applying a proposed change inside the client; the change, its diff and its outcome come from the agent side
- Model access, the sandbox, independent checks, review and release approval — these stay outside the client
- The foundation of the full-screen session and its keyboard handling, the incremental answer stream, markdown rendering, the action log display and history persisted across a restart — each is delivered by a sibling task of the same milestone and is not re-specified here
- Side-by-side diffs, syntax colouring of diff content, and editing a proposed change inside the session
- Changes to the client's non-interactive surface
- Any change outside the client repository: this task must be satisfiable inside it alone
- Rewriting documentation or adding any automated check that reads documentation

## Risks

- If what the agent side delivers does not include per-file diffs and a reported outcome for each decision, the client cannot meet this specification; that delivery is owned outside this task and the parity gap stays open until it exists.
- The earlier blocking contradiction was about whether the agent side may change within this milestone; the owner later allowed it, but if that delivery does not appear, the diff and confirmation surface cannot be completed here.
- The owner has rejected three previous iterations as a completely different product; a diff and confirmation surface that is technically present but detached from the live composed session would repeat that failure.
- The quality of an interactive terminal experience is partly subjective: a mechanically complete implementation can still read as a console wrapper, which is why the overall read is judged by review.
- Large diffs and many proposals in one answer can make the screen unresponsive or move the decision out of view, breaking the stated usability boundary.
- Relying on colour alone to tell additions from removals would be unusable in monochrome terminal windows and for part of the audience.
- The milestone's overall parity also depends on the sibling client capabilities for streaming, markdown rendering, action display and history; this task cannot deliver them and cannot prove parity on its own.

## Open Questions

- None.

## Assumptions

- One decision settles a whole proposal, including all files it touches, rather than one decision per file.
- A proposal that arrives after the answer text has finished is still presented and still waits for the owner's decision.
- Changes are shown as one column of lines per affected file with file names and with added, removed and unchanged lines marked; a side-by-side presentation is not required because the terminal width is shared with the other regions of the screen.
- The prompt names the two keys that confirm and reject; the same keys are used for every proposal in a session, and the prompt keeps naming them.
- Colour is a convenience only; the marker on each added and removed line is the reliable signal.
- Diff content is shown and delivered exactly as it arrives, untranslated and without highlighting; only the prompt and the outcome wording follow the session's language.
- Where the agent side already asks for its own confirmation of a change, the session shows that decision rather than duplicating it.
- Decided proposals stay visible when the owner scrolls back through the session, together with the outcome that was reported.
- The agent side delivers a proposed change with its diffs and reports the outcome of each decision; this specification states only the client's obligations and treats that delivery as given.
- This task does not re-specify the keyboard foundation, the streaming answer, markdown rendering, the action log or history across a restart: sibling tasks of the same milestone own them.

## Related Documents

- docs/engine-contract.md
- releases/0.3.0/plan.md
- AGENTS.md
- README.md

## Revision History

- 1.0.0 — first formal specification for this task: presenting a proposed file change as a diff and deciding it inside the composed session.
- 1.1.0 — regrouped the requirements and acceptance criteria into cohesive work packages of at most four acceptance criteria each, with integer indices and no covering package; removed runtime and implementation detail from every behavioural section.
- 1.2.0 — every work package carries a title and lists its requirement and acceptance indices as integers.
- 1.3.0 — each work package lists the requirement and acceptance indices it covers under the package's own requirement and acceptance lists, so no package is empty and every index appears exactly once.
- 1.4.0 — reworded the risk about very long diffs and the user story about staying in one conversation to keep behavioural sections free of runtime wording.
