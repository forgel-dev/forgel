# Task Spec: Remove the accept command from Forgel Code and keep rework

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the accept command from Forgel Code and keep rework |
| Project | — |
| Task | `20261230214302_remove-the-accept-command-from-forgel-co` |
| Plan | `20261230205816_remove-task-acceptance-everywhere-in-the` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-30T21:43:02+00:00 |
| Source | Plan `20261230205816_remove-task-acceptance-everywhere-in-the` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine no longer accepts a task, yet Forgel Code still presents acceptance as something it can do: its offered command list, its command help and its user-facing command documentation all carry an acceptance entry, and an acceptance attempt is carried through to the engine. A client that offers an operation the engine no longer performs is inconsistent and misleading, and the client's command surface must match the engine it talks to.

**Outcome:** Forgel Code offers no way to accept a task on any path. A command-line attempt to accept a task fails locally with a statement that the client does not offer that command and what can be run instead, ends with a failure status and sends nothing to the engine. Typed as a command at the interactive prompt, the acceptance command shows no suggestion entry, states that no offered command matches, keeps the typed text in the input window and sends nothing. Rework with remarks, every other command, the free-text entry, ordinary input handling and the client's display behaviour are unchanged. The declared real-terminal client scenario that asks to accept a task and the rework scenario of the same declared run both pass with the client refusing locally, and the repository's checks stay green without weakening any remaining check.

## Product Intent

A clean and truthful Forgel Code command surface for a public launch: task acceptance disappears completely and everywhere while rework remains, and the client refuses to carry an acceptance itself without passing anything to the engine. This task is the client side of the binding owner decision to remove task acceptance everywhere and keep rework (D-164), with no compatibility window (D-165), inside the approved command set that includes rework and excludes task acceptance (D-163).

## User Experience

The owner no longer sees or can invoke any way to accept a task in Forgel Code. Typing the acceptance command on the command line gives an immediate answer that the client does not offer that command together with the commands that are available, ends in a failure status and contacts no engine. Typing it as a command at the prompt matches no entry, the screen says that no offered command begins with that text, the text stays in the input window untouched and nothing is sent. Sending a task back for rework with remarks works exactly as before, and so does every other command, ordinary free text and the rest of the terminal session.

## Roadmap

—

## Goals

- Task acceptance is gone from Forgel Code on every path: no command, action, suggestion entry, help text or user-facing command documentation presents it, and no acceptance request is passed to the engine.
- An acceptance attempt is refused by the client itself with a clear statement of what is offered and nothing sent to the engine, on the command line and at the interactive prompt alike.
- Rework with remarks and every other client behaviour remain exactly as they are.
- The real terminal and the repository's checks show the refusal and keep every remaining behaviour covered without weakening a check.

## Non-Goals

- No change in the engine; the engine-side removal of task acceptance is separate work, and this task only brings the client's command surface into line with the engine that no longer accepts a task.
- Removal of deploy and the wider command-layer cleanup belong to later releases and are not part of this task.
- Engine-owned runtime settings, configuration from the client, a help command, coloured argument suggestions and other command-surface work belong to later releases and are not added here.
- No replacement for acceptance is invented and no compatibility window is provided: no deprecated alias, no hidden command and no fallback that still reaches the engine.
- No change to the meaning of task acceptance criteria, to release approval and rejection gates, to reconciliation decisions, or to file-proposal acceptance and rejection.
- No change to free-text handling: ordinary text, including text that mentions accepting a task, still reaches the engine as a model request.
- No change to the client's display-side masking, redaction, rendering or screen layout.
- Past release records and changelog entries describing earlier releases are history and are not rewritten.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-163: The proposed Forgel Code command set is approved, including rework and excluding task acceptance. | Owner request, Decisions section |
| — | D-164: Remove task acceptance everywhere; keep rework. | Owner request, Decisions section and section 4.1 |
| — | D-165: Remove legacy acceptance support completely, with no compatibility window; old acceptance state is not migrated. | Owner request, Decisions section and section 4.1 |
| — | D-119: Forgel Code lives in its own public repository `code` in the organisation `forgel-dev`, alongside the engine in `main`; it is a thin client that imports nothing from the engine. | Owner message asking for a second public repository in the same organisation as the first |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier owner messages on the rule prohibiting documentation tests |

## Functional Requirements

- **FR-1**: R1. The client offers no way to accept a task: no command performs it, no action available to the owner performs it, no option requests it, and no acceptance entry appears in the client's offered command list, its command help or its user-facing command documentation.
- **FR-2**: R2. Rework is unchanged: sending a task back for rework with remarks is still carried out through the engine exactly as before, including the requirement that remarks are given and the attribution of the request to the active project.
- **FR-3**: R3. Every other client command, the free-text entry, ordinary input handling (the session-ending words, keyboard navigation, sending with Enter, pasting and multi-line editing) and the client's display behaviour stay unchanged.
- **FR-4**: R4. A command-line attempt to accept a task is refused by the client itself before anything is sent: the owner is told that the client does not offer that command and what can be run instead, the invocation ends with a failure status, and no request reaches the engine or the daemon for it.
- **FR-5**: R5. When the owner asks for the client's machine-readable answer, that refusal is reported as exactly one structured failure carrying the explanation, never as a success and never without the explanation.
- **FR-6**: R6. The refusal is decided by the client without asking the engine, and it is the same whether the client is configured for a local engine or for a remote one.
- **FR-7**: R7. The acceptance command typed as a command at the interactive prompt shows no suggestion entry for it, states that no offered command matches the typed text, keeps the typed text in the input window and sends nothing to the engine.
- **FR-8**: R8. Confirming while no offered command matches the typed text performs no engine call and no local action and leaves the typed text as the owner typed it; the suggestion list offers only commands the client actually offers.
- **FR-9**: R9. A request to accept a task reaches the engine through no client path, and no acceptance decision is recorded as a result of any client action.
- **FR-10**: R10. The real terminal proves the refusal: the declared terminal client scenario that asks to accept a task passes with the request not carried out and no acceptance recorded, and the rework scenario of the same declared run passes unchanged beside it.
- **FR-11**: R11. No remaining behaviour loses its check: the repository's checks stay green, and only checks that asserted the removed acceptance path are gone or rewritten to assert the refusal.

## User Stories

- As the owner, I want Forgel Code to stop offering task acceptance at all, so that the client's command surface matches the engine and never promises something the engine no longer does.
- As the owner, I want a command-line attempt to accept a task to fail at once with a statement of what I can run instead and nothing sent to the engine, so that I do not get a confusing failure for a command that no longer exists.
- As the owner, I want the acceptance command typed at the prompt to match no entry, tell me nothing matches, keep my text and send nothing, so that an obsolete command never reaches the engine and never disappears from my input.
- As the owner, I want rework with remarks and every other command to keep behaving exactly as before, so that removing acceptance costs me nothing else.
- As the owner, I want the real terminal and the repository's checks to prove the refusal and keep everything else covered, so that acceptance cannot quietly come back.

## Acceptance Criteria

- **AC-1**: A1. The client's offered command list, its command help and the commands it can hand to the engine contain no acceptance command and no acceptance action, while rework is present and behaves unchanged; by review of the text, the user-facing command documentation no longer presents task acceptance as something the client can do and still describes rework with remarks.
- **AC-2**: A2. A command-line attempt to accept a task ends with a failure status, tells the owner that the client does not offer that command and names the commands that are offered, and produces no request on the engine or daemon side.
- **AC-3**: A3. With the client's machine-readable answer requested, that attempt yields exactly one structured failure carrying the explanation and never a success; the refusal is the same when the client is configured for a remote engine.
- **AC-4**: A4. The acceptance command typed as a command at the interactive prompt shows no suggestion entry for it, displays the statement that no offered command matches, leaves the typed text in the input window, and nothing reaches the engine.
- **AC-5**: A5. Confirming while no offered command matches sends nothing and changes nothing, the suggestion list holds no acceptance entry, and rework typed or picked in the session still reaches the engine with its remarks and the active project.
- **AC-6**: A6. On a real terminal the declared scenario that asks the installed client to accept a task passes with the request refused by the client and no acceptance recorded, and the rework scenario of the same declared run passes unchanged.
- **AC-7**: A7. The repository's checks pass, every check of a remaining behaviour is still present and unweakened, and only checks that asserted the removed acceptance path are gone or rewritten to assert the refusal.

## Work Packages

### 1. No acceptance on the client's command surface
- R1. The client offers no way to accept a task: no command performs it, no action available to the owner performs it, no option requests it, and no acceptance entry appears in the client's offered command list, its command help or its user-facing command documentation.
- R2. Rework is unchanged: sending a task back for rework with remarks is still carried out through the engine exactly as before, including the requirement that remarks are given and the attribution of the request to the active project.
- R3. Every other client command, the free-text entry, ordinary input handling (the session-ending words, keyboard navigation, sending with Enter, pasting and multi-line editing) and the client's display behaviour stay unchanged.
- A1. The client's offered command list, its command help and the commands it can hand to the engine contain no acceptance command and no acceptance action, while rework is present and behaves unchanged; by review of the text, the user-facing command documentation no longer presents task acceptance as something the client can do and still describes rework with remarks.

### 2. Local refusal of an acceptance attempt on the command line
- R4. A command-line attempt to accept a task is refused by the client itself before anything is sent: the owner is told that the client does not offer that command and what can be run instead, the invocation ends with a failure status, and no request reaches the engine or the daemon for it.
- R5. When the owner asks for the client's machine-readable answer, that refusal is reported as exactly one structured failure carrying the explanation, never as a success and never without the explanation.
- R6. The refusal is decided by the client without asking the engine, and it is the same whether the client is configured for a local engine or for a remote one.
- R9. A request to accept a task reaches the engine through no client path, and no acceptance decision is recorded as a result of any client action.
- A2. A command-line attempt to accept a task ends with a failure status, tells the owner that the client does not offer that command and names the commands that are offered, and produces no request on the engine or daemon side.
- A3. With the client's machine-readable answer requested, that attempt yields exactly one structured failure carrying the explanation and never a success; the refusal is the same when the client is configured for a remote engine.

### 3. Local refusal of an acceptance command at the interactive prompt
- R7. The acceptance command typed as a command at the interactive prompt shows no suggestion entry for it, states that no offered command matches the typed text, keeps the typed text in the input window and sends nothing to the engine.
- R8. Confirming while no offered command matches the typed text performs no engine call and no local action and leaves the typed text as the owner typed it; the suggestion list offers only commands the client actually offers.
- A4. The acceptance command typed as a command at the interactive prompt shows no suggestion entry for it, displays the statement that no offered command matches, leaves the typed text in the input window, and nothing reaches the engine.
- A5. Confirming while no offered command matches sends nothing and changes nothing, the suggestion list holds no acceptance entry, and rework typed or picked in the session still reaches the engine with its remarks and the active project.

### 4. Real-terminal proof and untouched remaining coverage
- R10. The real terminal proves the refusal: the declared terminal client scenario that asks to accept a task passes with the request not carried out and no acceptance recorded, and the rework scenario of the same declared run passes unchanged beside it.
- R11. No remaining behaviour loses its check: the repository's checks stay green, and only checks that asserted the removed acceptance path are gone or rewritten to assert the refusal.
- A6. On a real terminal the declared scenario that asks the installed client to accept a task passes with the request refused by the client and no acceptance recorded, and the rework scenario of the same declared run passes unchanged.
- A7. The repository's checks pass, every check of a remaining behaviour is still present and unweakened, and only checks that asserted the removed acceptance path are gone or rewritten to assert the refusal.

## End-to-end Scope

—

## Scope Boundaries

- Removal of every acceptance path from the Forgel Code client: the acceptance command, any action that would carry an acceptance to the engine, the acceptance entries in the client's offered command list, its command help and its user-facing command documentation, and the checks that assert the acceptance path.
- Local refusal of an acceptance attempt on the command line: a clear statement that the command is not offered with what to do next, a failure status, the same refusal in the client's machine-readable answer, and nothing sent to the engine.
- Local refusal of an acceptance command typed at the interactive prompt: no suggestion entry for it, the statement that no offered command matches, the typed text kept in the input, and nothing sent to the engine.
- Preservation of rework with remarks, every other client command, the free-text entry, ordinary input handling and the client's display behaviour.
- Real-terminal proof on the declared terminal client scenario that asks to accept a task and on the rework scenario of the same declared run, with the repository's checks green and no remaining check weakened.
- No change in the engine; the engine-side removal of task acceptance is separate work, and this task only brings the client's command surface into line with the engine that no longer accepts a task.
- Removal of deploy and the wider command-layer cleanup belong to later releases and are not part of this task.
- Engine-owned runtime settings, configuration from the client, a help command, coloured argument suggestions and other command-surface work belong to later releases and are not added here.
- No replacement for acceptance is invented and no compatibility window is provided: no deprecated alias, no hidden command and no fallback that still reaches the engine.
- No change to the meaning of task acceptance criteria, to release approval and rejection gates, to reconciliation decisions, or to file-proposal acceptance and rejection.
- No change to free-text handling: ordinary text, including text that mentions accepting a task, still reaches the engine as a model request.
- No change to the client's display-side masking, redaction, rendering or screen layout.
- Past release records and changelog entries describing earlier releases are history and are not rewritten.

## Risks

- The declared terminal client scenario that asks to accept a task belongs to the engine repository and is adjusted by the engine-side work; a mismatch in what it observes — the refusal wording, the empty suggestion state, nothing accepted recorded — would fail this task even with a correct client.
- Several existing checks model the engine's own handling of decisions; removing them carelessly could drop coverage of rework or of how a structured refusal is reported, both of which must stay in force.
- Some checks use ordinary text that mentions accepting a task to prove free text reaches the engine; those must stay, and removing them would break unchanged free-text behaviour.
- A check on the exact set of commands the client offers must be brought to the new set, not deleted, otherwise the remaining commands lose their guard.
- An acceptance request could still slip through if any remaining path of the client turns the owner's words into an acceptance; every such path must be checked, not only the command-line one.
- User-facing command documentation describes acceptance in several places; a partial edit would leave it describing a capability that no longer exists.

## Open Questions

- None.

## Assumptions

- The engine no longer accepts a task; the declared terminal client scenario that asks to accept a task is re-pointed by the engine-side work to an outcome that holds at every step, and this client change is what makes it pass with the client refusing locally.
- The client already answers a command it does not offer on both paths — a command-line attempt fails with what is available and reaches no engine, and a typed command with no matching entry keeps the text, says that nothing matches and sends nothing; removing acceptance from what the client offers brings both paths into line without new interception of ordinary text.
- Checks that asserted the removed acceptance path are rewritten to assert the refusal wherever the same check also covers remaining behaviour, so coverage of rework, free text and project attribution stays in force.
- Status words the engine reports and the colours the client gives them are not an acceptance capability and stay untouched.
- Past release records and changelog entries describing earlier releases are history and are not rewritten; only current user-facing command documentation and command help are brought into line.

## Related Documents

- AGENTS.md
- FORGEL.md
- README.md

## Revision History

- 1.0.0 — initial specification for the client-side removal of the task acceptance command and the local refusal of acceptance attempts, with the declared real-terminal proof.
- 1.1.0 — grouped all requirements and acceptance criteria into four cohesive work packages of at most four acceptance criteria each, and removed implementation detail and named checks from the specification so it states functional behaviour only.
- 1.2.0 — gave every work package its own title.
