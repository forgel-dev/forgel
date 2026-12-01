# Task Spec: Show file changes as diffs and confirm them in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show file changes as diffs and confirm them in the session |
| Project | — |
| Task | `20261201000618_show-file-changes-as-diffs-and-confirm-t` |
| Plan | `20261130234209_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:06:18+00:00 |
| Source | Plan `20261130234209_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code session already shows the agent's answers, actions and a composed screen, but when the agent proposes a change to the owner's files there is no way to see what would change and no way to allow or refuse it inside the session. The owner is therefore confronted with a decision the interface never presents: the loop between what the agent wants to do to the files and what the owner permits stays outside the client.

**Outcome:** Inside the running session a proposed file change is shown as a diff in which added and removed content are distinguishable and the affected file is identifiable, the owner answers the request with the keyboard without leaving the dialog, the session reports whether the change was allowed or refused, and the dialog carries on afterwards with that decision visible in its history.

## Product Intent

Forgel Code must be an interactive agent environment comparable to Claude Code rather than a console wrapper. Showing the agent's file changes as diffs and letting the owner settle them in place is the part of that environment where the owner keeps control over what the agent does to the repository; the client stays a thin interface, the engine keeps the model, the sandbox, the checks and the release approval.

## User Experience

The owner asks the agent for something, and in the middle of the answer a change appears: the file it concerns, then the lines it would add and the lines it would remove, told apart at a glance. Underneath, the session asks whether to allow it, and the owner presses one key to allow or another to refuse — no command line, no leaving the dialog, no second window. The answer says what was decided and continues from there, and scrolling back later shows the change together with the decision that was made about it.

## Roadmap

—

## Goals

- The owner can see, inside the running session, exactly what the agent proposes to change in the files, as added and removed content rather than as prose.
- The owner can allow or refuse that change with the keyboard in the dialog, and the decision reaches the engine rather than being simulated by the client.
- The dialog reports what was decided and carries on afterwards, so the owner never has to leave the session to settle a change.

## Non-Goals

- Applying, writing or rolling back file changes inside the client
- Editing the diff line by line, staging individual lines or any diff editor capability
- Computing a diff from before and after content when the engine does not supply one
- Replacing or duplicating a confirmation the engine performs on its own account outside the session
- Changing the engine's behaviour, its commands or its release
- Markdown rendering, streaming text, keyboard editing, screen layout and session persistence beyond what the decision display needs — each is its own task

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: The interactive client moves to a separate public repository in the same organization as the engine. | docs/program/decisions.md |
| — | D-002: The client is a thin UI over the engine's parameterized commands. It does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | docs/program/decisions.md |
| — | D-004: The client's working name is Forgel Code; it is a Python client with a Pareto 20/80 scope and imports nothing from the engine. | docs/program/decisions.md |
| — | D-007: The single free-text engine entry point is the one the client uses for a sentence; every client-facing operation is a parameterized command, and the active project is an engine-side session. | docs/program/decisions.md |

## Functional Requirements

- **FR-1**: Diff presentation: (1) When the agent proposes a change to a file during an answer, the session shows that change as a diff attached to the answer, in the position in the answer where the change occurred. (2) In that diff, content that would be added and content that would be removed are distinguishable from each other and from unchanged context by more than the characters themselves, so the owner can tell them apart by looking. (3) The diff names the file the change concerns, and a diff for a different file is shown under its own name rather than merged with the previous one. (4) Unchanged context lines around the change are shown so the owner can locate the change in the file. (5) A change whose content the engine supplies only as the whole file before and after the change is presented in the same way, so the owner sees added and removed content and not two whole files.
- **FR-2**: In-session confirmation: (6) When the engine withholds a change until the owner decides, the session asks the owner for that decision inside the dialog, while the answer is still in progress, and the question is visible without leaving the screen or opening another window. (7) The owner answers with the keyboard alone: one ordinary key or key sequence allows the change and another refuses it, and both answers are reachable while the dialog, the answer and the input line remain on screen. (8) The decision is handed back to the engine process that asked for it; the client does not apply, write or revert the change itself and does not proceed as if the change had been applied. (9) The question states which file and which change it concerns, so the owner is not asked to allow an unnamed change. (10) While the question is open, the session does not accept an ordinary request as the answer to it and does not lose a message the owner was composing.
- **FR-3**: Outcome reporting: (11) Once the decision is made, the session states in the dialog whether the change was allowed or refused, in wording of the owner's language. (12) The reported outcome is tied to the change it concerns, so a refusal is not shown as an allowance and several decisions in one answer are each reported against their own change. (13) After a refusal the answer continues: the session does not end the dialog, does not close the session and still shows what the agent says and does next. (14) The change and the decision about it stay in the dialog history and are visible again when the owner scrolls back to that part of the dialog, including later in the same session.
- **FR-4**: Behaviour around changes that need no decision: (15) A change the engine applies without asking is still shown as a diff, but the session does not ask for a decision about it. (16) An answer that carries no change is displayed exactly as it is today, with no diff area, no empty diff frame and no confirmation prompt. (17) When an engine answer arrives whole, after the request has ended, any change it carries is still shown as a diff in that answer. (18) When the owner interrupts an answer while a decision is open, the session abandons the question, marks the answer as interrupted, and the next request is not blocked by the abandoned question.

## User Stories

- As the owner, I want to see a proposed file change as a diff with the file named and added and removed content told apart, so that I can judge what the agent is about to do before it does it.
- As the owner, I want to allow or refuse that change with one key in the dialog, so that I keep control over my repository without leaving the session or typing a command.
- As the owner, I want the session to say what was decided and to keep the change and the decision in the dialog, so that I can scroll back later and still know what the agent changed and what I permitted.

## Acceptance Criteria

- **AC-1**: Diff presentation: (1) In a session where the agent proposes a change to a file, the change appears inside the answer as a diff, at the point in the answer where it occurred. (2) In that diff, added and removed content are distinguishable from each other and from unchanged context by the eye alone, not only by the characters they contain. (3) The diff names the file it concerns, and changes to two different files appear under their own names. (4) A change supplied only as whole-file content before and after appears as added and removed content, not as two whole files. Judged against the repository's own checks and by review of a session transcript.
- **AC-2**: In-session confirmation: (5) When the engine withholds a change pending a decision, the session asks for that decision inside the dialog while the answer is in progress, without another window or a change of screen. (6) The owner allows and, in a second run, refuses the change using the keyboard only, and both runs complete without typing a command or leaving the dialog. (7) The decision reaches the engine that asked for it and the client applies nothing itself: no file in the owner's repository changes because the client decided to. (8) The question names the file and the change it concerns, and while it is open an ordinary request typed by the owner is not taken as the answer and is not lost. Judged against the repository's own checks and by review of a session transcript.
- **AC-3**: Outcome reporting: (9) After allowing a change the dialog states that it was allowed; after refusing one the dialog states that it was refused; a refusal is never reported as an allowance. (10) An answer containing several changes reports each decision against its own change. (11) After a refusal the dialog stays open and the agent's subsequent text and actions still appear. (12) Scrolling back to the change shows the change together with the decision made about it. Judged against the repository's own checks and by review of a session transcript.
- **AC-4**: Behaviour around changes that need no decision: (13) A change applied by the engine without asking is shown as a diff with no decision prompt. (14) An answer without any change shows no diff area, no empty diff frame and no confirmation prompt. (15) A change carried by an answer that arrives whole, after the request ended, is still shown as a diff. (16) Interrupting an answer while a decision is open marks the answer interrupted, abandons the question, and the next request is accepted normally. Judged against the repository's own checks and by review of a session transcript.

## Work Packages

### 1. All requirements
- Diff presentation: (1) When the agent proposes a change to a file during an answer, the session shows that change as a diff attached to the answer, in the position in the answer where the change occurred. (2) In that diff, content that would be added and content that would be removed are distinguishable from each other and from unchanged context by more than the characters themselves, so the owner can tell them apart by looking. (3) The diff names the file the change concerns, and a diff for a different file is shown under its own name rather than merged with the previous one. (4) Unchanged context lines around the change are shown so the owner can locate the change in the file. (5) A change whose content the engine supplies only as the whole file before and after the change is presented in the same way, so the owner sees added and removed content and not two whole files.
- In-session confirmation: (6) When the engine withholds a change until the owner decides, the session asks the owner for that decision inside the dialog, while the answer is still in progress, and the question is visible without leaving the screen or opening another window. (7) The owner answers with the keyboard alone: one ordinary key or key sequence allows the change and another refuses it, and both answers are reachable while the dialog, the answer and the input line remain on screen. (8) The decision is handed back to the engine process that asked for it; the client does not apply, write or revert the change itself and does not proceed as if the change had been applied. (9) The question states which file and which change it concerns, so the owner is not asked to allow an unnamed change. (10) While the question is open, the session does not accept an ordinary request as the answer to it and does not lose a message the owner was composing.
- Outcome reporting: (11) Once the decision is made, the session states in the dialog whether the change was allowed or refused, in wording of the owner's language. (12) The reported outcome is tied to the change it concerns, so a refusal is not shown as an allowance and several decisions in one answer are each reported against their own change. (13) After a refusal the answer continues: the session does not end the dialog, does not close the session and still shows what the agent says and does next. (14) The change and the decision about it stay in the dialog history and are visible again when the owner scrolls back to that part of the dialog, including later in the same session.
- Behaviour around changes that need no decision: (15) A change the engine applies without asking is still shown as a diff, but the session does not ask for a decision about it. (16) An answer that carries no change is displayed exactly as it is today, with no diff area, no empty diff frame and no confirmation prompt. (17) When an engine answer arrives whole, after the request has ended, any change it carries is still shown as a diff in that answer. (18) When the owner interrupts an answer while a decision is open, the session abandons the question, marks the answer as interrupted, and the next request is not blocked by the abandoned question.
- Diff presentation: (1) In a session where the agent proposes a change to a file, the change appears inside the answer as a diff, at the point in the answer where it occurred. (2) In that diff, added and removed content are distinguishable from each other and from unchanged context by the eye alone, not only by the characters they contain. (3) The diff names the file it concerns, and changes to two different files appear under their own names. (4) A change supplied only as whole-file content before and after appears as added and removed content, not as two whole files. Judged against the repository's own checks and by review of a session transcript.
- In-session confirmation: (5) When the engine withholds a change pending a decision, the session asks for that decision inside the dialog while the answer is in progress, without another window or a change of screen. (6) The owner allows and, in a second run, refuses the change using the keyboard only, and both runs complete without typing a command or leaving the dialog. (7) The decision reaches the engine that asked for it and the client applies nothing itself: no file in the owner's repository changes because the client decided to. (8) The question names the file and the change it concerns, and while it is open an ordinary request typed by the owner is not taken as the answer and is not lost. Judged against the repository's own checks and by review of a session transcript.
- Outcome reporting: (9) After allowing a change the dialog states that it was allowed; after refusing one the dialog states that it was refused; a refusal is never reported as an allowance. (10) An answer containing several changes reports each decision against its own change. (11) After a refusal the dialog stays open and the agent's subsequent text and actions still appear. (12) Scrolling back to the change shows the change together with the decision made about it. Judged against the repository's own checks and by review of a session transcript.
- Behaviour around changes that need no decision: (13) A change applied by the engine without asking is shown as a diff with no decision prompt. (14) An answer without any change shows no diff area, no empty diff frame and no confirmation prompt. (15) A change carried by an answer that arrives whole, after the request ended, is still shown as a diff. (16) Interrupting an answer while a decision is open marks the answer interrupted, abandons the question, and the next request is accepted normally. Judged against the repository's own checks and by review of a session transcript.

## Scope Boundaries

- A proposed change to a file is displayed inside the session as a diff whose added and removed content are distinguishable
- The diff identifies which file the change concerns
- The owner allows or refuses the change from the keyboard inside the session, without leaving the dialog
- The owner's decision is handed to the engine that asked for it; the client never applies the change itself
- The session reports the outcome of the decision in the dialog
- The decision and the change remain visible in the saved dialog when the owner scrolls back
- An answer that continues after a decision keeps working: further text, further actions and further changes still appear in order
- A change that the engine applies without asking is still shown as a diff, without a decision prompt
- Applying, writing or rolling back file changes inside the client
- Editing the diff line by line, staging individual lines or any diff editor capability
- Computing a diff from before and after content when the engine does not supply one
- Replacing or duplicating a confirmation the engine performs on its own account outside the session
- Changing the engine's behaviour, its commands or its release
- Markdown rendering, streaming text, keyboard editing, screen layout and session persistence beyond what the decision display needs — each is its own task

## Risks

- The engine's published contract records how an installation, a version report and a request are formed, but not the shape of an in-answer change or decision report; if the engine does not emit such reports for the work it performs, the diff and the confirmation cannot appear and this task can only deliver the behaviour that the engine's output makes possible — the gap must then be closed on the engine side, not in the client.
- Because the client must not apply changes itself, a confirmation whose answer cannot be delivered back to the engine process leaves the change undecided; the session must then report that the decision could not be carried out rather than silently appearing to have applied it.
- A confirmation that consumes ordinary input, or that leaves the input line unusable while the question is open, would contradict the streaming and keyboard work already delivered and would make the session feel like the console wrapper this milestone is replacing.
- Diffs of very large files, or many changes inside one answer, could make the composed screen unreadable or slow if the diff is drawn without limit.
- The recorded decisions describe the client as a thin interface over the engine's parameterized commands and forbid it to read project files or run checks; any attempt to build a diff by comparing files on the client side would contradict D-002.

## Open Questions

- None.

## Assumptions

- A diff is what the engine reports for a change; when the engine reports only the whole file before and after, that pair is presented as added and removed content.
- The owner's allowance and refusal are the only two answers to a withheld change; a change the engine does not withhold needs no answer.
- The confirmation question is answered by the keyboard and not by an ordinary typed sentence, so a sentence the owner was composing is never consumed as an answer.
- Decisions and changes belong to the saved dialog the client already keeps, so no separate history of decisions is introduced.
- Similarity to Claude Code means showing the change and settling it in place, not reproducing another product's keystrokes or frame layout.
- When the engine supplies neither a diff nor before-and-after content for an action, the action is shown as it is today and no diff is fabricated.

## Related Documents

- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md
- README.md

## Revision History

- 1.0.0 — initial specification for the task 'Show file changes as diffs and confirm them in the session' in repository code.
