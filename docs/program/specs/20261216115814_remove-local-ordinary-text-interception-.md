# Task Spec: Remove local ordinary-text interception in Forgel Code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove local ordinary-text interception in Forgel Code |
| Project | — |
| Task | `20261216115814_remove-local-ordinary-text-interception-` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code inspects ordinary owner text locally: it recognises task actions, task identifiers, goals and project switches in a typed sentence, answers some sentences itself (for example that the request names a task but no action) and turns others into engine operations. The client thus becomes a second interpreter of the owner's words beside the model, occasionally withholds a message the owner actually wrote, and contradicts its own role as a thin UI over the engine. This release replaces that with exactly three input paths: a slash operation, a local session-ending word, or a model request through the engine.

**Outcome:** The client no longer parses, rewords or intercepts ordinary text. Owner input follows exactly one of three paths: a message opening with a slash is forwarded to the engine as the engine's own operation; a session-ending word ends the local session; everything else is sent to the engine as a model request, unaltered, even when it names a task identifier or reads like a former client action. The branch that replied locally that a request names a task without an action is gone, as are all other local text-parsing branches. All other client behaviour is unchanged and the client's own checks pass.

## Product Intent

Forgel Code is a thin interactive client over the Forgel engine: it never calls a model, reads a project or runs a check itself. The owner's rule for this task: any owner input is either an operation opened with a slash, or a local session-ending word (exit, quit, leave, bye, logout, выход, выйти, пока, хватит, конец, завершить, заверши сеанс — kept as they are), or a request to the model through the engine; no other input-handling branches may exist, and free text always goes to the engine as a model request even when it contains task identifiers or command-like words.

## User Experience

The owner types as before. A sentence that happens to mention a task identifier, or that reads like an action such as accepting a task, pausing work or naming a goal, is simply sent to the engine and answered by the model instead of being answered or converted by the client. Nothing the owner types is dropped or rewritten. Typing a session-ending word still leaves the session at once, and a message that opens with a slash still shows the operation suggestions and reaches the engine as that operation.

## Roadmap

—

## Goals

- The client stops interpreting ordinary owner text and lets the engine's model decide what a sentence means.
- The branch that answered that a request names a task without an action is gone, together with every other local text-parsing or interception branch.
- Owner input has exactly three paths: a slash operation, a session-ending word, and a model request to the engine.
- Free text, including text with task identifiers or command-like words, always reaches the engine as a model request.
- Everything else the client does keeps working and stays covered by its own checks.

## Non-Goals

- Changing the engine, its operation surface or how the engine answers free text.
- Changing which operations the slash list offers, the suggestion list behaviour, or the way operations are forwarded.
- Adding, removing or rewording the session-ending words.
- Changing the two project modes, the question surface, live progress, task list rendering, answer rendering, Markdown highlighting or diffs.
- Reworking the sending-with-Enter behaviour, which was completed earlier in this release.
- Repairing or removing the unstable no-project terminal scenarios, which belong to another task.
- Changing the release audit or installer behaviour, which belong to other tasks.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized operations: it does not call the model, read project files or run checks itself; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, D-004, D-012 in the project's user decision log |
| — | The parameterized engine surface stays in the engine; the separate client replaces the interactive chat mode, and the single free-text engine entry point is the engine's own free-text operation. | D-003, D-007 in the project's user decision log |
| — | The engine's operations are entered through a slash with a suggestion list navigable by arrows and accepted with Enter, hand typing must work beside it, and the free-text entry point may be left out of the slash list. | D-049, D-050 in the project's user decision log |
| — | Pressing Enter in the input window sends the typed message; the earlier failure after the task list was a defect and is fixed. | D-073, D-082, D-083 in the project's user decision log |
| — | In Forgel Code remove the local client-side check that replies that a request names a task but no action and does not send the message, and remove any other similar local branch that parses or intercepts ordinary text. Any owner input is either an operation starting with a slash, or a local session-ending word (exit, quit, leave, bye, logout, выход, выйти, пока, хватит, конец, завершить, заверши сеанс — kept as they are), or a request to the model through the engine; no other input-handling branches may exist, and free text always goes to the engine as a model request even when it contains task identifiers or command-like words. | Owner's replanning request for this release, item 5, recorded in the release plan notes |

## Functional Requirements

- **FR-1**: Package A — Free text reaches the engine: Any owner input that is neither a message opening with a slash nor one of the session-ending words is forwarded to the engine as a model request exactly as the owner typed it, and the owner sees the engine's answer in the session.
- **FR-2**: Package A — Free text reaches the engine: Free text that names a task identifier without naming an action is forwarded to the engine as a model request; the client shows no local reply that a task is named without an action and does not withhold the message.
- **FR-3**: Package A — Free text reaches the engine: Free text whose wording resembles an action the client used to perform itself — accepting a task, sending a task back for rework, retrying a task, pausing or resuming work, naming a goal, asking for status or switching the project — is not converted by the client into an engine operation and is not intercepted; it travels as a model request.
- **FR-4**: Package B — The closed set of input paths and unchanged behaviour: Exactly three paths handle owner input: a message opening with a slash is forwarded to the engine as the engine's own operation; a message equal to one of the session-ending words ends the local session; every other message is sent to the engine as a model request. No other path parses, rewords or intercepts ordinary text, and the client never decides what a free-text sentence means.
- **FR-5**: Package B — The closed set of input paths and unchanged behaviour: The session-ending words recognised today are kept unchanged, and typing one still ends the session.
- **FR-6**: Package B — The closed set of input paths and unchanged behaviour: A message that opens with a slash is still forwarded to the engine as the engine's own operation, and its suggestion list — narrowed while typing, walked with the arrows, accepted with Enter, with hand typing working beside it — behaves as before.
- **FR-7**: Package B — The closed set of input paths and unchanged behaviour: All other client behaviour is unchanged: the engine receives the owner's text unaltered so a model-composed answer still arrives in the owner's language, and answers, questions, task and release state, live progress, both project modes, the slash suggestion list, Markdown and diff rendering, and sending with Enter work as before.
- **FR-8**: Package B — The closed set of input paths and unchanged behaviour: The client's existing checks still pass and they cover the new behaviour: free text naming a task identifier and free text that reads like a former client action both reach the engine as a model request, and no check asserts the removed local handling or the withheld message. No other check is deleted, skipped or weakened.

## User Stories

- As the owner I want whatever free text I type to reach the engine as a model request so that the model, not the client's guesswork, decides what my request means.
- As the owner I want slash operations and the session-ending words to keep working so that I can still drive the engine and leave the session directly.
- As the owner I want nothing I type to be dropped or answered locally about a missing action, so that a sentence naming a task is still sent and answered.

## Acceptance Criteria

- **AC-1**: Package A — Free text reaches the engine: In a session, free text naming a task identifier without an action is sent to the engine as a model request and the engine's answer is shown; no local message that a task is named without an action appears.
- **AC-2**: Package A — Free text reaches the engine: In a session, text that reads like an action — for example accepting or retrying a named task, pausing or resuming work, naming a goal or switching the project — is sent to the engine as a model request and is not converted by the client into an engine operation.
- **AC-3**: Package A — Free text reaches the engine: The text the engine receives is the owner's message unaltered, with its wording, task identifiers and command-like words intact.
- **AC-4**: Package B — The closed set of input paths and unchanged behaviour: For any owner input other than a message opening with a slash and a session-ending word, the only effect is a model request; review finds no remaining client branch that parses, rewords or intercepts ordinary text.
- **AC-5**: Package B — The closed set of input paths and unchanged behaviour: Typing one of the existing session-ending words still ends the session, and a message opening with a slash still reaches the engine as the engine's own operation with its suggestion list and hand typing unchanged.
- **AC-6**: Package B — The closed set of input paths and unchanged behaviour: All other client behaviour still works as before — the engine receives the owner's text unaltered, and answers, questions, task and release state, live progress, both project modes, the slash suggestion list, Markdown and diff rendering, and sending with Enter behave as previously — and the client still never calls a model, reads a project or runs a check itself.
- **AC-7**: Package B — The closed set of input paths and unchanged behaviour: The client's checks pass and include coverage that free text naming a task identifier and free text that reads like a former client action both reach the engine as a model request; no check asserts the removed local handling, and no other check is deleted, skipped or weakened.

## Work Packages

### 1. Free text reaches the engine
- Package A — Free text reaches the engine: Any owner input that is neither a message opening with a slash nor one of the session-ending words is forwarded to the engine as a model request exactly as the owner typed it, and the owner sees the engine's answer in the session.
- Package A — Free text reaches the engine: Free text that names a task identifier without naming an action is forwarded to the engine as a model request; the client shows no local reply that a task is named without an action and does not withhold the message.
- Package A — Free text reaches the engine: Free text whose wording resembles an action the client used to perform itself — accepting a task, sending a task back for rework, retrying a task, pausing or resuming work, naming a goal, asking for status or switching the project — is not converted by the client into an engine operation and is not intercepted; it travels as a model request.
- Package A — Free text reaches the engine: In a session, free text naming a task identifier without an action is sent to the engine as a model request and the engine's answer is shown; no local message that a task is named without an action appears.
- Package A — Free text reaches the engine: In a session, text that reads like an action — for example accepting or retrying a named task, pausing or resuming work, naming a goal or switching the project — is sent to the engine as a model request and is not converted by the client into an engine operation.
- Package A — Free text reaches the engine: The text the engine receives is the owner's message unaltered, with its wording, task identifiers and command-like words intact.

### 2. The closed set of input paths and unchanged behaviour
- Package B — The closed set of input paths and unchanged behaviour: Exactly three paths handle owner input: a message opening with a slash is forwarded to the engine as the engine's own operation; a message equal to one of the session-ending words ends the local session; every other message is sent to the engine as a model request. No other path parses, rewords or intercepts ordinary text, and the client never decides what a free-text sentence means.
- Package B — The closed set of input paths and unchanged behaviour: The session-ending words recognised today are kept unchanged, and typing one still ends the session.
- Package B — The closed set of input paths and unchanged behaviour: A message that opens with a slash is still forwarded to the engine as the engine's own operation, and its suggestion list — narrowed while typing, walked with the arrows, accepted with Enter, with hand typing working beside it — behaves as before.
- Package B — The closed set of input paths and unchanged behaviour: All other client behaviour is unchanged: the engine receives the owner's text unaltered so a model-composed answer still arrives in the owner's language, and answers, questions, task and release state, live progress, both project modes, the slash suggestion list, Markdown and diff rendering, and sending with Enter work as before.
- Package B — The closed set of input paths and unchanged behaviour: The client's existing checks still pass and they cover the new behaviour: free text naming a task identifier and free text that reads like a former client action both reach the engine as a model request, and no check asserts the removed local handling or the withheld message. No other check is deleted, skipped or weakened.
- Package B — The closed set of input paths and unchanged behaviour: For any owner input other than a message opening with a slash and a session-ending word, the only effect is a model request; review finds no remaining client branch that parses, rewords or intercepts ordinary text.
- Package B — The closed set of input paths and unchanged behaviour: Typing one of the existing session-ending words still ends the session, and a message opening with a slash still reaches the engine as the engine's own operation with its suggestion list and hand typing unchanged.
- Package B — The closed set of input paths and unchanged behaviour: All other client behaviour still works as before — the engine receives the owner's text unaltered, and answers, questions, task and release state, live progress, both project modes, the slash suggestion list, Markdown and diff rendering, and sending with Enter behave as previously — and the client still never calls a model, reads a project or runs a check itself.
- Package B — The closed set of input paths and unchanged behaviour: The client's checks pass and include coverage that free text naming a task identifier and free text that reads like a former client action both reach the engine as a model request; no check asserts the removed local handling, and no other check is deleted, skipped or weakened.

## End-to-end Scope

—

## Scope Boundaries

- Removing from the client the local branch that answers that a request names a task but names no action and withholds the message.
- Removing every other local branch that parses, rewords or intercepts ordinary owner text.
- Keeping exactly three input paths: a slash operation, a local session-ending word, and a model request to the engine.
- Free text, including text with task identifiers or command-like words, always reaching the engine as a model request.
- Aligning the client's own checks with the new behaviour so that no check asserts the removed local handling and the new behaviour is covered.
- Changing the engine, its operation surface or how the engine answers free text.
- Changing which operations the slash list offers, the suggestion list behaviour, or the way operations are forwarded.
- Adding, removing or rewording the session-ending words.
- Changing the two project modes, the question surface, live progress, task list rendering, answer rendering, Markdown highlighting or diffs.
- Reworking the sending-with-Enter behaviour, which was completed earlier in this release.
- Repairing or removing the unstable no-project terminal scenarios, which belong to another task.
- Changing the release audit or installer behaviour, which belong to other tasks.

## Risks

- Checks and terminal scenarios in the client may encode the removed local translation of ordinary text; if they are not realigned, the change looks like a regression, and if the real terminal run is not exercised the change can pass unnoticed on the full stack.
- Owners used to typing a plain sentence that begins with an action and a task identifier will now have it answered by the model instead of executed by the client; if the engine's model path does not recognise such a sentence, the experience regresses.
- The removed handling also carried the client's own recognition of project switching and of goal planning; the project modes and the slash route must stay intact so the owner can still switch project and plan a goal explicitly.
- Removing branches without touching the remaining input paths can accidentally disturb the completed sending-with-Enter behaviour or the slash suggestion list, so both must stay demonstrably working.

## Open Questions

- None.

## Assumptions

- The engine already answers free text through its single free-text entry, so forwarding an arbitrary sentence as a model request is existing working behaviour and only the client's local interception is being removed.
- Text the owner types that reads like an action is expected to be understood by the model through the engine; the client no longer guesses intent.
- Checks in the client that asserted the local translation of ordinary text — for example accepting or resuming from a typed sentence — contradict the owner's rule for input handling and are rewritten to the new behaviour rather than kept.
- The terminal scenario that exercises ordinary input is part of the engine-side end-to-end suite; this task changes the client side the scenario drives away from the old local handling and toward forwarding as a model request.

## Related Documents

- README.md
- CHANGELOG.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification for the client task that removes local ordinary-text interception.
- 1.1.0 — grouped requirements and acceptance into two work packages with integer indices, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — each work package now carries a title.
