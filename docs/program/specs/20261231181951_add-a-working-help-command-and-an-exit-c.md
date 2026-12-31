# Task Spec: Add a working help command and an exit command to Forgel Code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add a working help command and an exit command to Forgel Code |
| Project | — |
| Task | `20261231181951_add-a-working-help-command-and-an-exit-c` |
| Plan | `20261231164521_the-engine-owns-one-settings-catalog-cov` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-31T18:19:51+00:00 |
| Source | Plan `20261231164521_the-engine-owns-one-settings-catalog-cov` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code's interactive session has no way for the owner to discover which commands the session offers, and no command-shaped way to end a session: only the commands forwarded to the engine are offered, and the only ways to leave are bare session-ending words. The unconfigured-engine state this release introduces needs commands it can name and rely on while everything else is refused, so without a working help command and a working exit command a newcomer is neither told which commands to use nor given a way out of the session.

**Outcome:** The interactive session offers a working help command that shows, inside the session, every command the session offers with its syntax and a short description, and every command it names works when invoked — including the configuration command, the exit command and the commands the session forwards to the engine. The session also offers a working exit command that ends the session exactly as the existing session-ending words do. Both commands are carried out by the client itself: neither reaches the model or the engine, and both work whether the engine is configured, unconfigured, unreachable or refusing requests. While a command is being typed the session still offers its suggestions and still invokes a confirmed command, unchanged by the added commands. The client's user-facing description of its session commands states both commands consistently with what is delivered.

## Product Intent

A newcomer must be able to open Forgel Code and, without reading source or documentation, discover every command the session offers with its syntax and a short description, use them without hitting commands that do nothing, and end the session the way they entered commands — including when the engine is not configured yet. The client remains a thin terminal client over the engine: what it can carry out itself (listing its own commands, ending the session) it carries out without asking the engine, and everything else stays the engine's.

## User Experience

The owner types the help command in the input window and confirms it; the session writes a listing of the commands it offers, each with its syntax and one short line about what it does — the configuration command, the help command itself, the exit command, the commands forwarded to the engine and the session-ending words. Every command in that listing works when the owner uses it. The listing appears where the session's other output appears, so it stays on the screen and can be scrolled back and copied. The owner enters the exit command the way they enter the session's other commands and the session ends at once, exactly as it does for the session-ending words they used before, which keep working unchanged. Typing a command still shows the offered suggestions and confirming a typed command still invokes it. If the engine is not configured, not reachable or refusing, help still writes the same listing and exit still ends the session — nothing is asked of the engine for either of them.

## Roadmap

—

## Goals

- A newcomer can list, from inside the session, every command the session offers with its syntax and a short description.
- Every command the listing shows is real and works when invoked, so the listing never advertises something that does nothing.
- The owner can end the session with a command, alongside the session-ending words they already use.
- Help and exit work with no engine configured, reachable or answering, so the unconfigured-engine state can name them and rely on them.
- The command suggestions and command entry keep behaving as before in a real terminal session.
- The client's user-facing description of its session commands matches what is delivered.

## Non-Goals

- No coloured suggestion presentation, no suggestion caps, no project or task argument choice lists, no hand-off of typed arguments to a command, and no per-command explanation for every invalid input — those belong to the later command-surface work of the same product request.
- No new command beyond the help and exit commands; the approved command set is unchanged and no task acceptance command is added.
- No change to the engine, to the library the client reaches the engine through, or to any command the session forwards to the engine.
- No change to the meaning, the set or the behaviour of the existing session-ending words.
- No full documentation rewrite; only the text describing the session's commands is brought into line with delivered behaviour.
- No fix for the client's display-side masking and no change to how the client redacts what it shows.
- No automated check that reads a documentation file; documentation correctness is established by review of the text.
- No change to the release approval gates, reconciliation decisions, file-proposal decisions or the meaning of acceptance criteria.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-163: The approved command set is final, including rework and excluding task acceptance; help and exit are part of that approved set. | User decision log, D-163 (owner request, Decisions section). |
| — | D-176: An unconfigured engine shows a clear state; on an unconfigured engine only the configuration, help and exit commands work, any other free text receives an explanation that it was not sent to the model, and the client does not crash and stays usable. | User decision log, D-176 (owner request, section 2.6). |
| — | D-049: Commands are entered through a slash with a suggestion list, and typing a command by hand must also work without breaking the ordinary meaning of the arrow keys and confirmation. | User decision log, D-049. |
| — | D-050: The free-text entry point may be excluded from the slash commands. | User decision log, D-050. |
| — | D-002 and D-004: The client is a thin UI client that calls no model, reads no project files and runs no checks itself, and it imports nothing from the engine. | User decision log, D-002 and D-004. |
| — | D-106 and D-123: Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-106 and D-123. |
| — | D-122: Every end-to-end scenario has a deterministic, reliably verifiable outcome and state is fully reset between scenarios or groups. | User decision log, D-122. |
| — | D-174: The request covers the engine and the client together; this task's change lives in the client. | User decision log, D-174. |

## Functional Requirements

- **FR-1**: The interactive session offers a help command; entering it in the input window and confirming it shows, inside the session, a listing of the commands the session offers, each with its syntax and a short description of what it does.
- **FR-2**: The listing names the configuration command, the help command itself, the exit command, the commands the session forwards to the engine and the existing session-ending words; it names no command the session cannot carry out, and free text is not listed as a command.
- **FR-3**: Every command named in the listing works when invoked from the session and does what its description says.
- **FR-4**: The help command is carried out by the client itself: entering it sends nothing to the model and nothing to the engine, and it shows the same listing whether the engine is configured, unconfigured, unreachable or refusing requests.
- **FR-5**: The listing is written into the session's output where the session's other output appears, so it stays on the screen and can be scrolled back and copied like the rest of the session's output.
- **FR-6**: The session accepts an exit command, entered the way the session's other commands are entered, in addition to the existing session-ending words, and it ends the session exactly as those words do, including while a request is in flight.
- **FR-7**: The exit command is carried out by the client itself: it sends nothing to the model and nothing to the engine, and it ends the session whether the engine is configured, unconfigured, unreachable or refusing requests.
- **FR-8**: Each existing session-ending word keeps ending the session as it does today, with unchanged meaning and unchanged recognition.
- **FR-9**: The listing states each command's syntax as the command is actually invoked, including the arguments a command takes, so no description promises a form the session does not accept.
- **FR-10**: The listing is written in the language of the session, like the session's other own wording.
- **FR-11**: Entering the help command or the exit command with surrounding whitespace has the same effect as entering it alone.
- **FR-12**: The client's user-facing description of its session commands describes the help command and the exit command as delivered and names the exit command among the ways to end a session.
- **FR-13**: Everything the session delivered before this change stays in force unchanged: the conversation and its retained history, questions and answers, file proposals, the working-state section, the live progress and actions, the task list view, the commands forwarded to the engine and the session-ending words.
- **FR-14**: In a real terminal session the client still offers its command suggestions while a command is being typed and still invokes a command that is confirmed, and the added help and exit commands change neither behaviour.

## User Stories

- As a newcomer, I want a help command that lists every command the session offers with its syntax and a short description, so that I can discover what I can do without reading source or documentation.
- As the owner, I want every command shown in help to actually work, so that I never pick a listed command and get nothing.
- As the owner, I want to end the session with an exit command as well as the words I already use, so that ending the session fits the way I enter commands.
- As the owner of an engine that is not configured yet, I want help and exit to keep working while other input is explained and not sent, so that I can find my way and get out without configuring anything.
- As the owner, I want the help listing to stay on my screen so that I can scroll back to it and copy a command from it.
- As the owner, I want the command suggestions and command entry I already rely on to keep working unchanged after the new commands are added.

## Acceptance Criteria

- **AC-1**: Entering the help command in a session shows, in the session's output, a listing of the commands the session offers, each with its syntax and a short description of what it does.
- **AC-2**: The listing names the configuration command, the help command, the exit command, the commands forwarded to the engine and the session-ending words; it names no command the session cannot carry out, and every command it names can be invoked from the session and does what its description says.
- **AC-3**: With the engine configured, unconfigured, unreachable and refusing requests, the help command shows the same listing and produces no request to the model or to the engine.
- **AC-4**: Entering the exit command ends the session the same way a session-ending word does, including while a request is in flight, and produces no request to the model or to the engine in any of those engine states.
- **AC-5**: Each existing session-ending word still ends the session exactly as it did before this change.
- **AC-6**: The listing's syntax matches how each command is actually invoked, its wording follows the session's language, and entering the help command or the exit command with surrounding whitespace behaves the same as entering it alone.
- **AC-7**: The client's user-facing description of its session commands describes the help command and the exit command consistently with the delivered behaviour and names the exit command among the ways to end a session.
- **AC-8**: The session's previously delivered behaviour is unchanged and the client's existing automated checks still pass, with none of them deleted or weakened to make the result pass.
- **AC-9**: In the real terminal the client still shows its offered command suggestions while a command is typed and still invokes a typed command on confirmation, with the added help and exit commands present, and those two behaviours did not change from before this task.

## Work Packages

### 1. Help command and its listing
- The interactive session offers a help command; entering it in the input window and confirming it shows, inside the session, a listing of the commands the session offers, each with its syntax and a short description of what it does.
- The listing names the configuration command, the help command itself, the exit command, the commands the session forwards to the engine and the existing session-ending words; it names no command the session cannot carry out, and free text is not listed as a command.
- Every command named in the listing works when invoked from the session and does what its description says.
- The help command is carried out by the client itself: entering it sends nothing to the model and nothing to the engine, and it shows the same listing whether the engine is configured, unconfigured, unreachable or refusing requests.
- The listing is written into the session's output where the session's other output appears, so it stays on the screen and can be scrolled back and copied like the rest of the session's output.
- Entering the help command in a session shows, in the session's output, a listing of the commands the session offers, each with its syntax and a short description of what it does.
- The listing names the configuration command, the help command, the exit command, the commands forwarded to the engine and the session-ending words; it names no command the session cannot carry out, and every command it names can be invoked from the session and does what its description says.
- With the engine configured, unconfigured, unreachable and refusing requests, the help command shows the same listing and produces no request to the model or to the engine.

### 2. Exit command and the session-ending words
- The session accepts an exit command, entered the way the session's other commands are entered, in addition to the existing session-ending words, and it ends the session exactly as those words do, including while a request is in flight.
- The exit command is carried out by the client itself: it sends nothing to the model and nothing to the engine, and it ends the session whether the engine is configured, unconfigured, unreachable or refusing requests.
- Each existing session-ending word keeps ending the session as it does today, with unchanged meaning and unchanged recognition.
- Entering the help command or the exit command with surrounding whitespace has the same effect as entering it alone.
- Entering the exit command ends the session the same way a session-ending word does, including while a request is in flight, and produces no request to the model or to the engine in any of those engine states.
- Each existing session-ending word still ends the session exactly as it did before this change.

### 3. Listing accuracy, session language and the client's command description
- The listing states each command's syntax as the command is actually invoked, including the arguments a command takes, so no description promises a form the session does not accept.
- The listing is written in the language of the session, like the session's other own wording.
- The client's user-facing description of its session commands describes the help command and the exit command as delivered and names the exit command among the ways to end a session.
- The listing's syntax matches how each command is actually invoked, its wording follows the session's language, and entering the help command or the exit command with surrounding whitespace behaves the same as entering it alone.
- The client's user-facing description of its session commands describes the help command and the exit command consistently with the delivered behaviour and names the exit command among the ways to end a session.

### 4. Previously delivered session behaviour and the real-terminal command entry stay in force
- Everything the session delivered before this change stays in force unchanged: the conversation and its retained history, questions and answers, file proposals, the working-state section, the live progress and actions, the task list view, the commands forwarded to the engine and the session-ending words.
- In a real terminal session the client still offers its command suggestions while a command is being typed and still invokes a command that is confirmed, and the added help and exit commands change neither behaviour.
- The session's previously delivered behaviour is unchanged and the client's existing automated checks still pass, with none of them deleted or weakened to make the result pass.
- In the real terminal the client still shows its offered command suggestions while a command is typed and still invokes a typed command on confirmation, with the added help and exit commands present, and those two behaviours did not change from before this task.

## End-to-end Scope

—

## Scope Boundaries

- A help command in the Forgel Code interactive session that lists the commands the session offers with their syntax and a short description.
- The content of that listing: the configuration command, the help command, the exit command, the commands the session forwards to the engine, and the existing session-ending words; nothing the session cannot carry out.
- A working handler for every command named in the listing, so the listing never advertises a command that does nothing.
- An exit command in the session, alongside the existing session-ending words, ending the session the same way they do.
- Both commands carried out by the client itself, with no request to the model or the engine and no dependency on the engine's configuration, reachability or answers.
- The listing written into the session's normal output so it stays visible, scrollable and copyable.
- The listing's wording following the session's language and its syntax matching how each command is actually invoked.
- The command suggestions shown while a command is typed, and command entry, staying unchanged in a real terminal session.
- The client's user-facing description of its session commands brought into line with the delivered behaviour.
- No coloured suggestion presentation, no suggestion caps, no project or task argument choice lists, no hand-off of typed arguments to a command, and no per-command explanation for every invalid input — those belong to the later command-surface work of the same product request.
- No new command beyond the help and exit commands; the approved command set is unchanged and no task acceptance command is added.
- No change to the engine, to the library the client reaches the engine through, or to any command the session forwards to the engine.
- No change to the meaning, the set or the behaviour of the existing session-ending words.
- No full documentation rewrite; only the text describing the session's commands is brought into line with delivered behaviour.
- No fix for the client's display-side masking and no change to how the client redacts what it shows.
- No automated check that reads a documentation file; documentation correctness is established by review of the text.
- No change to the release approval gates, reconciliation decisions, file-proposal decisions or the meaning of acceptance criteria.

## Risks

- The configuration command that the listing must name is delivered by another task of the same release; if this task runs before that command exists, the requirement that every listed command works cannot be met for it.
- Input that names no offered command currently sends nothing on confirmation, so wiring the help and exit commands touches the same input path the later command-surface work rewrites (coloured suggestions, caps, argument handling); the two changes can conflict.
- Existing checks treat the offered command list as exactly the commands forwarded to the engine; adding commands the client carries out itself can break them, and there is a risk of weakening those checks instead of bringing them into line.
- The affected real-terminal scenarios of the declared client-terminal run belong to the engine repository, while this task changes only the client; if the added commands disturb the suggestion list or command entry, the client change must be corrected here rather than the scenario being adjusted.
- Wiring help or exit through the same path that confirms the engine would make them fail exactly in the unconfigured state this release must support.
- The documentation wording is judged only by review, so a description that promises a command form the session does not accept has no automated backstop.
- The listing can drift from the real command surface if it is maintained in a second place by hand: a listed command that does nothing, or a real command missing from the list, fails acceptance.

## Open Questions

- None.

## Assumptions

- Only the client's interactive command surface changes; the engine and everything the client reaches it through are untouched.
- The configuration command the listing must name is delivered by another task of the same release and is expected to be in place first, so the listing can describe it as one command with its syntax and short description, its own subcommands included.
- The client builds the listing from its own knowledge of the commands it offers, so the help command needs nothing from the engine to produce it.
- Whether the help and exit commands also appear among the offered suggestions while a command is typed is a reversible detail left to the developer; the required behaviour is that entering either of them in the input window works, whether typed by hand or offered, and that the suggestion list and command entry keep working as before.
- The listing's wording follows the session's language, like every other piece of wording the session writes itself.
- The exit command is entered the way the session's other commands are entered, while the existing bare session-ending words keep their meaning and appear in the listing as the other ways to end a session.
- Leading or trailing whitespace around either command does not change its effect.
- This task's own proof is the client's own automated checks plus the three existing real-terminal scenarios of the declared client-terminal run whose outcome the added commands can change — the one covering the suggestion list while a command is typed and the two covering command entry — declared in the end-to-end scope and limited to exactly those scenarios, never the whole run.
- The real-terminal proof that only configuration, help and exit work on an unconfigured engine, and that help and exit behave there as required, is delivered as declared end-to-end scenario work of the same release in the engine's end-to-end area.
- The documentation change is confined to the text describing the session's commands.

## Related Documents

- README.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — Initial specification: help command with a listing of the session's commands, exit command alongside the session-ending words, both carried out by the client, with the client's command description brought into line.
- 1.1.0 — Grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Titled every work package; restated the client's own proof without implementation detail.
- 1.3.0 — Declared the end-to-end scope the command-surface change requires: the three affected existing scenarios of the real-terminal client run (the suggestion list while a command is typed and command entry), named individually and never as the whole command; added the matching requirement and acceptance for the unchanged suggestion list and command entry in a real terminal; recorded in assumptions and risks that this task's proof is the client's own checks plus those three scenarios, while the unconfigured-engine proof stays with the real-terminal task of this release.
- 1.4.0 — Grouped every requirement and acceptance criterion into four cohesive work packages of at most four acceptance criteria each, each package titled.
