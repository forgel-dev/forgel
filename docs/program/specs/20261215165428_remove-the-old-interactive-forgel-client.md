# Task Spec: Remove the old interactive Forgel client started with no arguments

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the old interactive Forgel client started with no arguments |
| Project | — |
| Task | `20261215165428_remove-the-old-interactive-forgel-client` |
| Plan | `20261215162516_fix-immediate-forgel-code-and-release-au` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-15T16:54:28+00:00 |
| Source | Plan `20261215162516_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine still opens its obsolete interactive console chat session when it is invoked with no command. That mode has been replaced by the separate interactive client, so the product currently presents two overlapping interactive entry points, one of which is no longer the way to work.

**Outcome:** Launching the engine with no command no longer starts an interactive session: it tells the user how the engine's commands are used, points to the separate interactive client as the interactive way to work, and finishes on its own without waiting for input. No invocation, option, setting or error path of the engine reaches the removed session. The parameterized engine commands and the machine-readable answers the separate client relies on behave exactly as before, and the engine's user documentation describes one interactive story only.

## Product Intent

The engine keeps one interactive product story: the interactive experience is provided by the separate public client, and the engine exposes only its parameterized commands (D-001, D-002, D-003, D-006, D-007, D-012, D-076). Removing the obsolete no-command session is the last step of that split.

## User Experience

Running the engine with no arguments no longer opens a chat prompt; the user sees how the engine's commands are used and the terminal is free again immediately. Running any documented engine command still gives the same result as before, and the separate interactive client still drives the engine unchanged. The engine's documentation and guidance no longer describe a second interactive console.

## Roadmap

—

## Goals

- Invoking the engine with no command no longer opens an interactive chat session.
- A launch with no command shows how the engine's commands are used with a pointer to the separate interactive client and finishes without input.
- The removed session cannot be reached by any engine invocation, option, setting or error path.
- Every documented engine command and the machine-readable answers the client relies on stay unchanged.
- Engine modes not started by a bare launch, including the messaging gateway, keep working.
- The engine's checks and user documentation reflect the single surviving interactive story.

## Non-Goals

- Removing or changing the parameterized engine command surface, its arguments, its results or its machine-readable answers.
- Removing the engine's conversational agent capability, the free-form text submission, the messaging gateway or any other engine mode that is not started by a bare invocation.
- Changing the separate interactive client or its repository.
- Weakening, skipping or tolerating the separate client's checks instead of removing the obsolete engine mode they replace.
- The other defects of the same release: sending a typed message on Enter in the interactive client, asking the auditor again when a check fails behind a passing verdict, and the no-project behaviour of the client.
- Documentation work beyond removing descriptions of the removed no-command session and naming the separate interactive client.
- Introducing any new engine mode, alias or convenience entry point.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client moves to a separate public repository in the same organization as the engine. | D-001 |
| — | The client is a thin interface over the engine's parameterized commands; model access, the sandbox, independent verification, review and release approval stay in the engine. | D-002 |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | D-003 |
| — | The work happens in order: machine-readable engine operations first, then the client repository and the console move, then removal of the replaced chat mode from the engine. | D-006 |
| — | Free-form text submission stays the single free-text engine entry; every client-facing operation is a parameterized operation answering with an optional single machine-readable result, and the active project is an engine-side session. | D-007 |
| — | The parameterized engine command line remains and the chat mode is what gets replaced. | D-012 |
| — | The old interactive engine client invoked by launching the engine without arguments must be removed. | D-076 |

## Functional Requirements

- **FR-1**: Invoking the engine with no command no longer opens an interactive chat session and never waits for the user to type anything.
- **FR-2**: A launch with no command tells the user how the engine's commands are used and names the separate interactive client as the interactive way to work.
- **FR-3**: A launch with no command finishes by itself, without needing any input, and hands the terminal back.
- **FR-4**: The removed session cannot be reached from the engine: no command, option, setting or error path leads into it.
- **FR-5**: Every documented engine command keeps its name, its arguments, its observable behaviour, its result and the way it reports success or failure exactly as before.
- **FR-6**: The operations the separate interactive client performs still answer with a single machine-readable result, and still report a failure in a machine-readable way.
- **FR-7**: Submitting free-form text and the engine-side active project session behave exactly as before.
- **FR-8**: Engine modes that are not started by a bare launch — the messaging gateway and any other existing mode — keep working unchanged.
- **FR-9**: Engine behaviour and settings that existed only for the removed session are gone, so the interactive experience is provided solely by the separate client.
- **FR-10**: The engine's user documentation no longer describes an interactive session started with no command, describes the engine's commands, and names the separate interactive client as the interactive way to work.

## User Stories

- As the owner, I want launching the engine with no arguments to stop opening an old chat prompt, so that the separate interactive client is the only interactive way I use.
- As the owner, I want a bare launch to tell me how the engine's commands are used, so that I am not left with an empty prompt.
- As the owner, I want every parameterized engine command to keep working as before, so that the interactive client and my own usage are unaffected by the removal.
- As an owner running the engine from an automated invocation, I want a bare launch to finish on its own instead of waiting for input.

## Acceptance Criteria

- **AC-1**: A user launching the engine with no command in a real terminal session sees how the engine's commands are used and gets the terminal back; no chat prompt and no request for input appears at any moment. Check: review of the recorded real launch, together with the project's own checks.
- **AC-2**: The same launch with no command finishes without any input being supplied and never hangs. Check: review of the recorded real launch, together with the project's own checks.
- **AC-3**: Trying any engine command, option, setting or error path that could lead to the removed session never starts it. Check: the project's own checks.
- **AC-4**: A documented engine command run with its documented arguments yields the same result and the same success or failure reporting as before the removal, and the interactive client's operations still answer with a single machine-readable result and a machine-readable failure. Check: the project's own checks.
- **AC-5**: Submitting free-form text and the engine-side active project session behave as before. Check: the project's own checks.
- **AC-6**: The messaging gateway and any other existing engine mode not started by a bare launch operate as before. Check: the project's own checks.
- **AC-7**: The project's own checks pass, nothing in them still expects a bare launch to open an interactive session, and no check of a retained command was deleted, skipped or weakened. Check: the project's own checks, together with review.
- **AC-8**: Reading the engine's user documentation shows no description of an interactive session started with no command and shows the separate interactive client as the interactive way to work. Check: review.

## Work Packages

### 1. A bare engine launch no longer opens an interactive session
- Invoking the engine with no command no longer opens an interactive chat session and never waits for the user to type anything.
- A launch with no command tells the user how the engine's commands are used and names the separate interactive client as the interactive way to work.
- A launch with no command finishes by itself, without needing any input, and hands the terminal back.
- The removed session cannot be reached from the engine: no command, option, setting or error path leads into it.
- A user launching the engine with no command in a real terminal session sees how the engine's commands are used and gets the terminal back; no chat prompt and no request for input appears at any moment. Check: review of the recorded real launch, together with the project's own checks.
- The same launch with no command finishes without any input being supplied and never hangs. Check: review of the recorded real launch, together with the project's own checks.
- Trying any engine command, option, setting or error path that could lead to the removed session never starts it. Check: the project's own checks.

### 2. The parameterized command surface the client drives is unchanged
- Every documented engine command keeps its name, its arguments, its observable behaviour, its result and the way it reports success or failure exactly as before.
- The operations the separate interactive client performs still answer with a single machine-readable result, and still report a failure in a machine-readable way.
- Submitting free-form text and the engine-side active project session behave exactly as before.
- Engine modes that are not started by a bare launch — the messaging gateway and any other existing mode — keep working unchanged.
- A documented engine command run with its documented arguments yields the same result and the same success or failure reporting as before the removal, and the interactive client's operations still answer with a single machine-readable result and a machine-readable failure. Check: the project's own checks.
- Submitting free-form text and the engine-side active project session behave as before. Check: the project's own checks.
- The messaging gateway and any other existing engine mode not started by a bare launch operate as before. Check: the project's own checks.

### 3. One interactive story in the engine's checks and user documentation
- Engine behaviour and settings that existed only for the removed session are gone, so the interactive experience is provided solely by the separate client.
- The engine's user documentation no longer describes an interactive session started with no command, describes the engine's commands, and names the separate interactive client as the interactive way to work.
- The project's own checks pass, nothing in them still expects a bare launch to open an interactive session, and no check of a retained command was deleted, skipped or weakened. Check: the project's own checks, together with review.
- Reading the engine's user documentation shows no description of an interactive session started with no command and shows the separate interactive client as the interactive way to work. Check: review.

## End-to-end Scope

—

## Scope Boundaries

- Removing the engine behaviour that starts an interactive console chat session when the engine is invoked with no command.
- Showing how the engine's commands are used, with a pointer to the separate interactive client, when the engine is invoked with no command.
- Keeping the parameterized engine commands and their machine-readable answers exactly as they are.
- Keeping engine modes that are not started by a bare invocation working unchanged.
- Keeping the engine's own checks meaningful: nothing still expects a bare launch to open a session, and retained commands stay covered.
- Updating the engine's user documentation to the single surviving interactive story.
- Removing or changing the parameterized engine command surface, its arguments, its results or its machine-readable answers.
- Removing the engine's conversational agent capability, the free-form text submission, the messaging gateway or any other engine mode that is not started by a bare invocation.
- Changing the separate interactive client or its repository.
- Weakening, skipping or tolerating the separate client's checks instead of removing the obsolete engine mode they replace.
- The other defects of the same release: sending a typed message on Enter in the interactive client, asking the auditor again when a check fails behind a passing verdict, and the no-project behaviour of the client.
- Documentation work beyond removing descriptions of the removed no-command session and naming the separate interactive client.
- Introducing any new engine mode, alias or convenience entry point.

## Risks

- Anyone who invokes the engine with no arguments expecting a session now receives guidance instead; the pointer to the separate client must make the replacement obvious.
- Checks that asserted the old interactive path must go, and that edit could accidentally drop coverage of a retained command.
- A conversational mode reachable by an explicit command still exists, so the single interactive story is only partly achieved until the owner decides otherwise.
- Descriptions of the no-command session may survive in several places in the documentation; because documentation is judged by reading, a leftover makes the story contradictory.
- No declared program end-to-end command covers a bare engine launch, so a regression that reopens the session would be caught only by the project's own checks; the recorded real launch is the visible evidence.

## Open Questions

- None.

## Assumptions

- A launch with no command is treated as an incomplete invocation: it shows how to use the engine's commands and reports failure; the exact wording and layout are left to the implementation.
- The obsolete interactive client means only the session started by invoking the engine with no command; the conversational agent capability, the chat-related parameterized operations, free-form text submission and the messaging gateway stay.
- Any engine mode reached only by an explicit command or option is out of scope and keeps working, even if it is conversational in character.
- The interactive replacement is the separate client that already drives the engine; the engine only needs to point the user to it, never to start it.
- Removing the session also removes the engine settings that only existed to run it, so no leftover setting can bring it back.
- No declared program end-to-end command launches the engine with no command, so the removed behaviour is evidenced by the project's own checks and a real launch recorded with the task, while the release audit's full end-to-end set still exercises the retained engine commands.

## Related Documents

- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for removing the obsolete no-command interactive engine client while keeping the parameterized command surface unchanged.
- 1.0.1 — removed implementation wording from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.0.2 — requirements and acceptance are flat lists; three titled work packages reference their indices.
