# Task Spec: Remove the old interactive Forgel client started without a command

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the old interactive Forgel client started without a command |
| Project | — |
| Task | `20261216115814_remove-the-old-interactive-forgel-client` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The product still exposes an old interactive Forgel client that starts when the engine is launched with no request. The owner decided that this legacy entry must be removed, so the interactive experience lives solely in Forgel Code and the explicitly parameterized operation surface becomes the engine's only entry point.

**Outcome:** Launching the engine with no request no longer opens an interactive client: the engine shows a description of the operations it offers and ends by itself. Every explicitly parameterized operation, including the free-text entry and its machine-readable output, behaves exactly as before. No launch path in the engine begins the retired interactive client, user-facing documentation no longer presents a no-request launch as an interactive client, and checks of the retired behaviour are removed or updated without weakening any other check.

## Product Intent

Forgel Code is the thin interactive client over the engine's parameterized operations, and the engine keeps only its parameterized operation surface as an entry point. The former interactive client reached by launching the engine without a request is removed because Forgel Code replaced it.

## User Experience

A person who launches the engine without a request sees a short list of the operations available and gets their prompt back instead of being dropped into an old interactive session. Interactive work happens in Forgel Code. Scripts and integrations are unaffected because every explicitly parameterized operation behaves as before.

## Roadmap

—

## Goals

- Remove the interactive client started by launching the engine with no request.
- Make the parameterized operation surface the only entry point of the engine.
- Keep every explicitly parameterized operation, the free-text entry and the machine-readable output unchanged.
- Leave no operation, option, default or fallback that begins the retired interactive client.
- Reflect the removal in user-facing documentation and keep the remaining checks green without weakening them.

## Non-Goals

- Removing or changing any explicitly parameterized engine operation, including the free-text entry and the messaging gateway.
- Changing Forgel Code or any repository other than the engine repository.
- Changing audit behaviour, the declared end-to-end scenario set, native tool calling or any other release item.
- Adding any new interactive mode, prompt or session to the engine.
- Replacing the retired client with a different interactive path in the engine.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The old interactive Forgel client invoked by launching the engine without arguments must be removed. | D-076 in docs/program/decisions.md; owner message, item 4: «Удалить старый интерактивный клиент Forgel (вызов `forgel` без аргументов).» |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive mode. | D-003 in docs/program/decisions.md; owner, 2026-11-16 18:31 |
| — | The interactive client moves to a separate public repository in the same organization as the engine and is a thin UI over the engine's parameterized operations; model access, the sandbox, independent verification, review and release approval stay in the engine. | D-001, D-002, D-005 and D-012 in docs/program/decisions.md |
| — | The single free-text engine entry is the dedicated free-text operation; every client-facing operation is an explicitly parameterized operation with an optional machine-readable output. | D-007 in docs/program/decisions.md; owner, 2026-11-16 18:34 |
| — | The work order was: machine-readable engine operations first, then the client repository and the console move, then removal of the replaced interactive mode from the engine. | D-006 in docs/program/decisions.md |

## Functional Requirements

- **FR-1**: A launch of the engine with no request must not begin an interactive session: the engine shows a description of the operations it offers and finishes by itself without presenting a prompt or waiting for further input.
- **FR-2**: A launch of the engine with no request must end in an unsuccessful outcome, signalling that no operation was requested.
- **FR-3**: The operation description shown on a launch with no request must name only operations the engine actually offers and must not present any retired interactive entry among the ways to start the engine.
- **FR-4**: Every explicitly parameterized operation offered before this change must remain offered with the same names, accepted inputs and observable outcome, including its machine-readable output form and its reading for people.
- **FR-5**: The single free-text entry operation must keep accepting free text and producing the same recorded result it produced before.
- **FR-6**: A launch naming an unrecognised operation or an invalid parameter must report the problem and end unsuccessfully, and must never fall into a retired interactive session.
- **FR-7**: No launch path may begin a retired interactive session: no operation, option, default behaviour or fallback may open an interactive prompt or session loop.
- **FR-8**: User-facing documentation must present the parameterized operation surface as the engine's entry point, must no longer describe a no-request launch as an interactive client, and must attribute the interactive experience to Forgel Code.
- **FR-9**: Checks covering the retired interactive behaviour must be removed or updated to the new behaviour; no other check may be removed, skipped or weakened, and documentation is judged by reading it rather than by an automated check.

## User Stories

- As the Forgel owner, I want a launch of the engine without a request to show the available operations and finish, so that no second, legacy interactive client competes with Forgel Code.
- As a script or automation author, I want every explicitly parameterized engine operation and its output to remain unchanged, so that removing the legacy client does not break my integration.
- As a maintainer, I want the retired interactive behaviour gone from every launch path and its checks updated, so that no hidden interactive path can reappear.

## Acceptance Criteria

- **AC-1**: A launch of the engine with no request shows a description of the operations available and ends unsuccessfully, verified by the repository test gate.
- **AC-2**: A launch of the engine with no request finishes on its own in a real interactive terminal session without presenting a prompt or awaiting input, verified by the repository test gate and by review.
- **AC-3**: The operation description shown on such a launch names only offered operations and contains no retired interactive entry among the ways to start the engine, verified by the repository test gate and by review.
- **AC-4**: The repository's existing checks of explicitly parameterized operations pass unchanged and their observable outputs are the same, verified by the repository test gate.
- **AC-5**: The free-text entry operation still accepts text and returns the same recorded result as before, verified by the repository test gate.
- **AC-6**: An unrecognised operation or an invalid parameter produces an error report and an unsuccessful outcome with no interactive session, verified by the repository test gate.
- **AC-7**: Review confirms that no launch path begins a retired interactive session, that checks of that behaviour are removed or updated, and that no other check was removed, skipped or weakened; the remaining checks pass in the repository test gate.
- **AC-8**: Review of the user-facing documentation confirms the parameterized operation surface is presented as the engine entry point, the retired interactive launch is no longer described, and the interactive experience is attributed to Forgel Code; documentation is judged by reading it and never by an automated check.

## Work Packages

### 1. No-request launch behaviour
- A launch of the engine with no request must not begin an interactive session: the engine shows a description of the operations it offers and finishes by itself without presenting a prompt or waiting for further input.
- A launch of the engine with no request must end in an unsuccessful outcome, signalling that no operation was requested.
- The operation description shown on a launch with no request must name only operations the engine actually offers and must not present any retired interactive entry among the ways to start the engine.
- A launch of the engine with no request shows a description of the operations available and ends unsuccessfully, verified by the repository test gate.
- A launch of the engine with no request finishes on its own in a real interactive terminal session without presenting a prompt or awaiting input, verified by the repository test gate and by review.
- The operation description shown on such a launch names only offered operations and contains no retired interactive entry among the ways to start the engine, verified by the repository test gate and by review.

### 2. Parameterized operation surface preserved
- Every explicitly parameterized operation offered before this change must remain offered with the same names, accepted inputs and observable outcome, including its machine-readable output form and its reading for people.
- The single free-text entry operation must keep accepting free text and producing the same recorded result it produced before.
- A launch naming an unrecognised operation or an invalid parameter must report the problem and end unsuccessfully, and must never fall into a retired interactive session.
- The repository's existing checks of explicitly parameterized operations pass unchanged and their observable outputs are the same, verified by the repository test gate.
- The free-text entry operation still accepts text and returns the same recorded result as before, verified by the repository test gate.
- An unrecognised operation or an invalid parameter produces an error report and an unsuccessful outcome with no interactive session, verified by the repository test gate.

### 3. Complete removal and consistency
- No launch path may begin a retired interactive session: no operation, option, default behaviour or fallback may open an interactive prompt or session loop.
- User-facing documentation must present the parameterized operation surface as the engine's entry point, must no longer describe a no-request launch as an interactive client, and must attribute the interactive experience to Forgel Code.
- Checks covering the retired interactive behaviour must be removed or updated to the new behaviour; no other check may be removed, skipped or weakened, and documentation is judged by reading it rather than by an automated check.
- Review confirms that no launch path begins a retired interactive session, that checks of that behaviour are removed or updated, and that no other check was removed, skipped or weakened; the remaining checks pass in the repository test gate.
- Review of the user-facing documentation confirms the parameterized operation surface is presented as the engine entry point, the retired interactive launch is no longer described, and the interactive experience is attributed to Forgel Code; documentation is judged by reading it and never by an automated check.

## End-to-end Scope

—

## Scope Boundaries

- Removing the interactive client that starts when the engine is launched with no request, together with the behaviour used only by that client.
- Defining the engine's behaviour on a launch with no request: show the available operations and finish.
- Keeping every explicitly parameterized operation and its observable output unchanged.
- Updating user-facing documentation that describes how the engine is started and where the interactive experience lives.
- Removing or changing any explicitly parameterized engine operation, including the free-text entry and the messaging gateway.
- Changing Forgel Code or any repository other than the engine repository.
- Changing audit behaviour, the declared end-to-end scenario set, native tool calling or any other release item.
- Adding any new interactive mode, prompt or session to the engine.
- Replacing the retired client with a different interactive path in the engine.

## Risks

- Presentation or input capabilities shared with the explicitly parameterized console operation or the messaging gateway could be removed wholesale, breaking unrelated behaviour.
- An unrecognised-operation path that previously opened the interactive client could survive as a fallback unless the removal is checked through operation recognition.
- User-facing documentation describing the retired interactive launch may lag behind; because documentation is never tested, the review step must check it explicitly.
- Any script or local habit that relies on a no-request launch starting an interactive client will now see an operation list and an unsuccessful outcome; this is the intended behaviour and should be stated in the report.

## Open Questions

- None.

## Assumptions

- A launch with no request ends unsuccessfully because no operation was asked for; this behaviour is chosen here and is observable.
- The parameterized console operation and the messaging gateway remain part of the explicit operation surface; neither is the client reached by launching the engine without a request, so both stay.
- Forgel Code is the only intended interactive experience for the owner after this change.
- Behaviour shared with explicitly parameterized operations stays; only the behaviour that exists solely for the retired interactive client goes.
- The retired behaviour can be verified by local repository checks, so no declared program end-to-end scenario is affected by this change.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for the task removing the legacy no-argument interactive Forgel client.
- 1.0.1 — grouped requirements and acceptance into cohesive titled work packages and restated them as observable behaviour only.
