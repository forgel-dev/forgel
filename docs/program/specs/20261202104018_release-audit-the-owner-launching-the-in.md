# Task Spec: Release audit: The owner launching the installed client in a repository is not shown a delivery

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner launching the installed client in a repository is not shown a delivery |
| Project | — |
| Task | `20261202104018_release-audit-the-owner-launching-the-in` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T15:57:59+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code release in progress ships code for a continuous interactive agent session over the Forgel engine, but its own observation record states that no interactive session was ever held and marks every owner-visible behaviour as not observed. The delivery therefore rests on checks of parts and on reading code, not on an installed client behaving as a terminal agent environment in a working place. Nothing shows an answer arriving while the owner keeps typing, the agent's actions and a proposed change appearing and being decided inside the session, replies drawn as marked-up text, or the conversation continuing after a restart. The audit finding is that this session is unverified rather than delivered.

**Outcome:** An installed Forgel Code client, started the way an owner starts it from a working place unrelated to the source it was installed from, on an ordinary terminal, runs one continuous session in which an answer is visible while it is still being produced and typing remains possible, the agent's actions appear in order with what they acted on and how they ended, a proposed change is shown as a diff with additions and removals distinguishable and accepted or rejected inside the session, a reply written with markup is drawn as structure, and the conversation is restored and continued after the client is started again. The project's own checks deliver that evidence from one whole-session run on an ordinary terminal, and the release's observation record states each of the five behaviours as observed with what the session showed.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code at the 20/80 level, never a console wrapper around a single ask-answer flow. The owner rejected the earlier one-stream console as reaching only a sliver of that intent. This task serves the release audit of that intent: the milestone must be shown as delivered to the owner, not merely present in the code.

## User Experience

The owner launches the installed client in a working place and stays in one continuous terminal session. While the agent answers, the answer grows on the screen, the owner keeps typing, can move through the earlier dialogue, and submits the next message without waiting. Each thing the agent does appears in turn with what it acted on and how it ended; a change to files arrives as a diff the owner accepts or rejects with one key without leaving the session. Answers read as headings, lists, emphasis, inline code, code blocks, tables and quotes rather than as raw punctuation. Closing the client and starting it again in the same place brings the conversation back and the next message continues it.

## Roadmap

—

## Goals

- Close the audit gap by making the installed client demonstrably behave as the requested interactive environment on an ordinary terminal.
- Produce the delivery evidence from the project's own checks instead of from inspection of code or of redirected runs.
- Replace the release's not-observed record with a record of what the session actually showed, without claiming more than was seen.

## Non-Goals

- Adding interactive-agent features beyond the agreed 20/80 slice, such as slash commands, subagents, permission modes, external tool integrations or mouse support.
- A pixel-identical reproduction of another product's screen.
- Reworking the engine side beyond what the client needs in order to show the session; engine work is a separate effort the owner allowed in this release and is not part of this task.
- Moving model access, the sandbox, independent QA, review or release approval into the client.
- Removing or changing the non-interactive way scripts drive the client, or its scripted one-shot behaviour.
- Supplying the client a live model, a network connection or credentials.
- Adding or keeping any automated check that reads a documentation file; the observation record and the user instructions are judged by a person reading them.
- Weakening, deleting or skipping any existing check to make the delivery pass.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Forgel Code is reworked into a full interactive agent environment like Claude Code; the console utility with one input-output stream is explicitly rejected. | D-008 |
| — | The original 20/80 requirement means a real slice of Claude Code functionality, not the roughly 1% the earlier console iterations delivered. | D-009 |
| — | The client must provide non-linear I/O, keyboard handling such as arrows, unlimited input length, and Markdown highlighting in replies. | D-010 |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies and context/history, and must not be a single-threaded I/O loop. | D-011 |
| — | Forgel Code is a thin UI client over the Forgel engine; the non-interactive operation of the engine stays and the chat mode is what gets replaced. | D-012 |
| — | The client lives in a public place of its own alongside the engine, in the same organization. | D-013 |
| — | The client is installed as a stable copy rather than run from the source it is developed in, and imports nothing from the engine. | D-014 |
| — | The previously invented machine-readable-failures requirement is cancelled; the owner's feature document is the source of truth. | D-015 |
| — | The blocked release must be replanned repeatedly rather than left as one oversized task. | D-016 |
| — | The engine may be changed in this release where required to deliver the interactive environment the owner asked for. | D-017 |

## Functional Requirements

- **FR-1**: Started the way an owner starts it, from a working place unrelated to the source it was installed from, on an ordinary terminal, the client runs one session on that terminal: the dialog history, the current answer, the work state and the input line are visible at the same time as separate areas that do not overwrite one another, and leaving the session returns the terminal to what it showed before.
- **FR-2**: While a request is being answered, that answer's text becomes visible before the request ends, the input line stays usable, and a message submitted during the answer is accepted in the same session and handled after that answer.
- **FR-3**: Every action the agent performs appears in the session in the order it happened, naming the action, what it acted on and how it ended; an action first shown as started settles into its final outcome in the same entry, and an action left unfinished is marked as not completed.
- **FR-4**: A change the agent proposes to files appears inside the session as one diff per affected file, with the lines it adds and the lines it removes distinguishable without colour, and the whole proposal is accepted or rejected with one key pressed inside the session; the decision the agent receives is the one taken there, nothing is applied when the proposal is rejected, and the same conversation carries on afterwards.
- **FR-5**: A reply written in the markup the agent uses is drawn on the terminal as marked-up text: a heading, a list, emphasis, inline code, a delimited code block, a table and a quote appear as structure, and the characters that marked those constructs are not shown as raw punctuation.
- **FR-6**: After the client ends and is started again in the same working place, the earlier turns of that conversation are visible in the order they happened and the next message is handed to the agent together with those turns, so the answer continues that conversation; turns of a different working place never appear.
- **FR-7**: The project's own checks deliver one whole-session proof that starts the installed copy the way an owner starts it, in a working place unrelated to the source it was installed from, on an ordinary terminal, and in one continuous session covers all five owner-visible behaviours — an answer visible while typing remains possible, the actions in order with their outcome, a proposed change shown as a diff and decided inside the session, a marked-up reply, and the conversation restored and continued — and that proof fails when any of those five is absent.
- **FR-8**: The release's observation record states, for each of the five owner-visible behaviours, what a session with the installed copy showed; none is recorded as not observed, and internal checks are not presented in place of what the session showed.
- **FR-9**: That record names the version the observed copy reports, the working place the session was held in, the engine version it ran against and that the terminal was an ordinary one, and claims nothing the observed session did not show.

## User Stories

- As the owner, I want to start the installed client in a working place and see the answer arrive while I keep typing, so that working with the agent is one session rather than a chain of requests.
- As the owner, I want to see what the agent is doing and to decide a proposed file change without leaving the session, so that I stay in control of what changes.
- As the owner, I want replies to read as marked-up text, so that long answers are legible in the terminal.
- As the owner, I want to close the client and continue the same conversation later, so that a restart does not cost me what was already discussed.
- As the owner, I want the release record to tell me what was actually seen in a session, so that I know the environment was delivered and not only coded.

## Acceptance Criteria

- **AC-1**: The visible session takes an ordinary terminal: started as an owner starts it, in a working place unrelated to the source it was installed from, the dialog history, the current answer, the work state and the input line are visible at the same time in separate areas; after leaving, the terminal shows what it showed before the session and the cursor is where it was.
- **AC-2**: An answer becomes visible while it is being produced, and typing remains possible: part of that answer is on the screen before the request ends, characters typed at that moment appear in the input line, and the message submitted then is handled after that answer in the same session.
- **AC-3**: The agent's actions are visible in order: each appears in the dialog in the order it happened with what it acted on and how it ended; a started action settles into its final outcome in the same entry; an unfinished action is marked as not completed and no started entry is left behind.
- **AC-4**: A proposed change is decided inside the session: it appears as one diff per affected file with additions and removals distinguishable without colour; one key decides the whole proposal; rejection applies nothing; the decision the agent receives is the one taken inside the session; the conversation continues afterwards.
- **AC-5**: A reply is drawn as marked-up text: one containing a heading, a list, emphasis, inline code, a code block, a table and a quote is shown as structure, and none of the characters that marked those constructs is shown.
- **AC-6**: The conversation is restored and continued: after the session ends and the client is started again in the same working place, the earlier turns are visible once each and in their order, the next message the agent receives carries them, and turns of another working place are absent.
- **AC-7**: The project's own checks deliver the whole-session proof and pass with it present.
- **AC-8**: The whole-session proof starts the installed copy as the owner does on an ordinary terminal, covers all five owner-visible behaviours in one continuous session, and fails if any of them is withdrawn rather than only showing that the client runs.
- **AC-9**: The release's observation record states all five behaviours as observed with what the session showed, and none is left as not observed.
- **AC-10**: That record names the observed version, the working place, the engine version and an ordinary terminal, and no claim in it goes beyond what the observed session showed.

## Work Packages

### 1. Session surface on the owner's own terminal
- Started the way an owner starts it, from a working place unrelated to the source it was installed from, on an ordinary terminal, the client runs one session on that terminal: the dialog history, the current answer, the work state and the input line are visible at the same time as separate areas that do not overwrite one another, and leaving the session returns the terminal to what it showed before.
- The visible session takes an ordinary terminal: started as an owner starts it, in a working place unrelated to the source it was installed from, the dialog history, the current answer, the work state and the input line are visible at the same time in separate areas; after leaving, the terminal shows what it showed before the session and the cursor is where it was.

### 2. An answer that arrives while the owner keeps typing
- While a request is being answered, that answer's text becomes visible before the request ends, the input line stays usable, and a message submitted during the answer is accepted in the same session and handled after that answer.
- An answer becomes visible while it is being produced, and typing remains possible: part of that answer is on the screen before the request ends, characters typed at that moment appear in the input line, and the message submitted then is handled after that answer in the same session.

### 3. The agent's actions shown in order with their outcome
- Every action the agent performs appears in the session in the order it happened, naming the action, what it acted on and how it ended; an action first shown as started settles into its final outcome in the same entry, and an action left unfinished is marked as not completed.
- The agent's actions are visible in order: each appears in the dialog in the order it happened with what it acted on and how it ended; a started action settles into its final outcome in the same entry; an unfinished action is marked as not completed and no started entry is left behind.

### 4. A proposed change shown as a diff and decided inside the session
- A change the agent proposes to files appears inside the session as one diff per affected file, with the lines it adds and the lines it removes distinguishable without colour, and the whole proposal is accepted or rejected with one key pressed inside the session; the decision the agent receives is the one taken there, nothing is applied when the proposal is rejected, and the same conversation carries on afterwards.
- A proposed change is decided inside the session: it appears as one diff per affected file with additions and removals distinguishable without colour; one key decides the whole proposal; rejection applies nothing; the decision the agent receives is the one taken inside the session; the conversation continues afterwards.

### 5. Replies drawn as marked-up text
- A reply written in the markup the agent uses is drawn on the terminal as marked-up text: a heading, a list, emphasis, inline code, a delimited code block, a table and a quote appear as structure, and the characters that marked those constructs are not shown as raw punctuation.
- A reply is drawn as marked-up text: one containing a heading, a list, emphasis, inline code, a code block, a table and a quote is shown as structure, and none of the characters that marked those constructs is shown.

### 6. The conversation restored and continued in the same working place
- After the client ends and is started again in the same working place, the earlier turns of that conversation are visible in the order they happened and the next message is handed to the agent together with those turns, so the answer continues that conversation; turns of a different working place never appear.
- The conversation is restored and continued: after the session ends and the client is started again in the same working place, the earlier turns are visible once each and in their order, the next message the agent receives carries them, and turns of another working place are absent.

### 7. Whole-session delivery evidence from the project's own checks
- The project's own checks deliver one whole-session proof that starts the installed copy the way an owner starts it, in a working place unrelated to the source it was installed from, on an ordinary terminal, and in one continuous session covers all five owner-visible behaviours — an answer visible while typing remains possible, the actions in order with their outcome, a proposed change shown as a diff and decided inside the session, a marked-up reply, and the conversation restored and continued — and that proof fails when any of those five is absent.
- The project's own checks deliver the whole-session proof and pass with it present.
- The whole-session proof starts the installed copy as the owner does on an ordinary terminal, covers all five owner-visible behaviours in one continuous session, and fails if any of them is withdrawn rather than only showing that the client runs.

### 8. Observation record of what the session showed
- The release's observation record states, for each of the five owner-visible behaviours, what a session with the installed copy showed; none is recorded as not observed, and internal checks are not presented in place of what the session showed.
- That record names the version the observed copy reports, the working place the session was held in, the engine version it ran against and that the terminal was an ordinary one, and claims nothing the observed session did not show.
- The release's observation record states all five behaviours as observed with what the session showed, and none is left as not observed.
- That record names the observed version, the working place, the engine version and an ordinary terminal, and no claim in it goes beyond what the observed session showed.

## Scope Boundaries

- The installed client's session on the terminal the owner starts it from: the visible areas of the session and the terminal being left as it was found.
- An answer that becomes visible before the request ends, with the input line usable and a message typed during it accepted in the same session.
- The agent's actions shown in the order they happened, each with what it acted on and how it ended.
- A proposed change to files shown as diffs per file with additions and removals distinguishable without colour, and decided inside the session.
- Replies drawn as marked-up text with a heading, a list, emphasis, inline code, a delimited code block, a table and a quote.
- Restoring the conversation of the working place after the client ends and continuing it with the next message.
- One whole-session delivery of evidence from the project's own checks, run on an ordinary terminal, covering the five owner-visible behaviours in a single session.
- The release's observation record stating, per behaviour, what the session showed.
- Adding interactive-agent features beyond the agreed 20/80 slice, such as slash commands, subagents, permission modes, external tool integrations or mouse support.
- A pixel-identical reproduction of another product's screen.
- Reworking the engine side beyond what the client needs in order to show the session; engine work is a separate effort the owner allowed in this release and is not part of this task.
- Moving model access, the sandbox, independent QA, review or release approval into the client.
- Removing or changing the non-interactive way scripts drive the client, or its scripted one-shot behaviour.
- Supplying the client a live model, a network connection or credentials.
- Adding or keeping any automated check that reads a documentation file; the observation record and the user instructions are judged by a person reading them.
- Weakening, deleting or skipping any existing check to make the delivery pass.

## Risks

- The earlier audit of this release failed because acceptance demanded a session against a live model-backed engine that the task cannot obtain; repeating that demand makes the task impossible to close.
- The session's terminal-level behaviour has so far only been exercised with input and output redirected; running it on an ordinary terminal may expose defects that widen the change beyond the evidence work.
- An ordinary terminal available where the project's checks run may be absent or behave differently, so the proof could fail or be skipped instead of demonstrating the behaviour.
- Showing that an answer is visible before a request ends depends on that answer being slower than the observation; a careless proof can pass without demonstrating anything.
- The observation record can only be judged by reading it, so a record that overstates what was seen passes only if the reviewer catches it.
- The whole-session proof may make the project's checks markedly slower, and a slow check suite has already been a release concern.
- The client shows what the engine reports; if the engine it runs against reports no answer text as it arrives, no actions and no proposed change, the client can be correct and still show the owner nothing, which this task cannot fix from the client side.
- The owner may accept only a session held by a person as evidence, while this delivery relies on the project's own checks.

## Open Questions

- None.

## Assumptions

- The five owner-visible behaviours are exactly those the release's observation record lists: an answer arriving while the input line stays usable and a further message accepted during it; the actions in order with what they acted on and how they ended; a file change shown as a diff and decided inside the session; a reply rendered as marked-up text; the earlier conversation visible after a restart and continued with its context.
- An installed copy means the client installed for ordinary use and started from a working place unrelated to the source it was installed from, which is how the project's delivery checks already run it.
- An ordinary terminal provided for the proof counts as the terminal the owner uses; the product targets ordinary terminals on the systems it supports, without administrative rights.
- An engine that answers while it works, reporting the answer's text as it is produced, the actions with what they acted on and how they ended, and a proposed change held until the owner's decision, is the client's side of the expectation and is acceptable evidence for the client's own behaviour; the engine side lies outside this task.
- The release's observation record already in place is replaced with what the session actually showed rather than extended from internal checks.
- The 20/80 slice agreed with the owner is the behaviour listed here; further interactive-agent features stay out of this task.
- A defect found when the session runs on an ordinary terminal is fixed here when it blocks one of the five behaviours; anything else found is reported rather than silently added to the task.

## Related Documents

- docs/engine-contract.md
- README.md
- CHANGELOG.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification for the release audit gap: the installed client's session must be delivered on an ordinary terminal and recorded as observed.
- 1.1.0 — removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — regrouped requirements and acceptance into cohesive work packages of no more than four acceptance criteria each, every index used once.
- 1.3.0 — removed the remaining statements about other repositories from the non-goals and the constraints, keeping requirements and acceptance consistent with the evidence the task can produce.
