# Task Spec: Release audit: The owner must be able to rely on the delivered session to stream answers, accep

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner must be able to rely on the delivered session to stream answers, accep |
| Project | — |
| Task | `20261201185255_release-audit-the-owner-must-be-able-to-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T20:10:59+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The running release claims a Claude Code-level interactive session over the engine, but nothing demonstrates the loop end to end in a real terminal: an answer is never shown arriving while it is produced, no run shows a further message being accepted while the agent is still working, action and file-change reporting, in-session accept or reject of changes, restart continuity and engine-failure handling are unproven, and the engine's own side of every one of these behaviours is neither guaranteed nor exercised. A regression in the installed pair would therefore reach the owner unnoticed, and the release cannot be decided on bounded observed evidence.

**Outcome:** The engine delivers, and the project's automated verification demonstrates once in a real terminal against the real engine, everything a continuous interactive session depends on: answers arriving in successive parts while they are produced, a further request accepted and answered while an earlier answer is still in progress, interruption with the partial answer kept and marked, large and multiline requests delivered unaltered, every action reported in occurrence order with target, state and result, every file change shown as a diff and accepted or rejected inside the session before application, the conversation persisted so that reopening it shows the earlier dialog and continues it, and engine failures keeping the session open with an explanation and a next step. The demonstration needs no network and no operator, reports one named observed outcome per covered behaviour, and fails naming the behaviour that broke. The non-interactive parameterized surface keeps behaving exactly as before.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle: a real working slice of Claude Code behaviour, never a one-line console with a single ask-answer flow. Forgel Code remains a thin UI client; the engine remains the harness that owns the model, the sandbox, independent QA, review and release control. The non-interactive parameterized surface stays for scripts, and the interactive chat mode is what the client replaces. Engine changes are permitted in this release where required to deliver that environment. This task covers the engine side: it must actually provide, and demonstrate, the session behaviours the client depends on, so the release is decided on observed evidence instead of claims.

## User Experience

The owner opens the session in a repository and works in one continuous conversation: the answer appears as it is being produced while the owner reads, scrolls back through the dialog, keeps typing and sends the next message, and interrupts the answer when it goes the wrong way. Actions the agent performs appear as they happen, with what they act on and how they ended. Each file change appears as a diff the owner accepts or rejects inside the session, and the outcome says which changes were applied and which were not. After closing and reopening the session, the earlier dialog is still there and the conversation continues in the same context. When the engine cannot reach the model, is refused, waits too long or receives something unusable, the session stays open and says what happened and what can be done. Because the whole loop runs as part of every verification pass, a regression is caught before the release reaches the owner.

## Roadmap

—

## Goals

- Deliver the engine-side behaviours that make a continuous, non-serial interactive session possible: incremental answers, a further request accepted mid-answer, interruption, and unaltered large and multiline requests.
- Make every action and every file change observable in the session in order, with changes decided inside the session before application.
- Persist the conversation so reopening it shows the earlier dialog and continues it, and keep the session open with an explanation when the engine fails.
- Demonstrate the whole loop once, in a real terminal against the real engine, offline and unattended, with bounded evidence that lets the release be decided in one pass.
- Keep the non-interactive parameterized surface exactly as scripts expect.

## Non-Goals

- A pixel-identical reproduction of Claude Code's screen; the requirement is behavioural comparability on the agreed core loop.
- Any change to the separate client, its interface or its installation; this task guarantees and demonstrates the engine side only.
- Moving model access, sandbox execution, independent QA, review or release control into the client.
- Removing, renaming or narrowing the non-interactive parameterized surface used by scripts.
- Claude Code features outside the agreed core loop: slash commands, file references, permission modes beyond a change decision, subagents, external tool integration, mouse support.
- Full Claude Code parity beyond the 20/80 slice of this milestone.
- Rebuilding the engine beyond what the session behaviours require.
- The cancelled machine-readable-failures work; it is not part of this milestone.
- Installer and minimum-engine-version integration work; the pair is already released and is not re-opened here.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized operations; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, user 2026-11-16 18:31 |
| — | The base parameterized surface stays in the engine; the separate client replaces the interactive chat mode. | D-003, user 2026-11-16 18:31 |
| — | Forgel Code is a public repository in the same organization as the engine and imports nothing from the engine. | D-004, D-005, user 2026-11-16 18:34 and 21:14 |
| — | Rework Forgel Code into a full interactive agent environment like Claude Code; the console utility with one input-output stream is explicitly rejected. | D-008, owner statement recorded in the request |
| — | The original 20/80 requirement means a real slice of Claude Code functionality, not the approximately one percent delivered by prior console iterations. | D-009, owner statement recorded in the request |
| — | The client must provide non-linear input and output, keyboard handling such as arrows, unlimited input length, and Markdown highlighting in replies. | D-010, owner statement recorded in the request |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies and context and history, and must not be a single-threaded input-output loop. | D-011, owner statement recorded in the request |
| — | The previously invented machine-readable-failures requirement is cancelled; the owner's feature document is the source of truth. | D-015, owner statements of 2026-11-23 |
| — | The blocked Forgel Code release must be replanned into ordered, independently verifiable tasks, repeatedly if necessary, rather than left as one oversized task. | D-016, owner repeatedly asked to replan the release |
| — | The engine may be changed in this release where required to deliver the Claude Code-level environment. | D-017, owner: 'Да можешь менять движок в этом релизе если это требуется' |

## Functional Requirements

- **FR-1**: FR-1: While an answer to a request is being produced, the engine makes its content available to the session in successive parts as it is produced, not only when the answer is finished; the parts joined together equal the complete answer, which remains retrievable whole afterwards.
- **FR-2**: FR-2: The engine accepts a further request from the same session while an earlier answer is still being produced; that request is held and processed once the earlier answer is complete and any change decision it raised is settled; requests are answered in submission order and none is discarded.
- **FR-3**: FR-3: The engine accepts an interruption of an answer in progress; production stops, the partial content stays recorded and is marked as interrupted, any file change that is still undecided is not applied and is reported as not applied, and the session remains usable for further requests.
- **FR-4**: FR-4: A request containing several lines or several thousand characters reaches the engine unaltered and is processed in full; no truncation and no request-length limit apply in normal terminal use, and leading, trailing and inner whitespace as well as long unbroken tokens are preserved exactly.
- **FR-5**: FR-5: For every action the engine performs while answering, the session receives an event in the order the action occurred, carrying the action's target, its state (started, finished, failed) and its result; events are delivered while the answer is being produced rather than only at its end.
- **FR-6**: FR-6: Every file change the engine proposes is presented as a diff in which added content and removed content are distinguishable from each other and from unchanged surrounding context, and which identifies the file and the place in it.
- **FR-7**: FR-7: Each proposed file change can be accepted or rejected from inside the session before it is applied; an accepted change is applied exactly as shown in its diff, a rejected change is not applied and is reported as rejected; a change belongs to the request that proposed it, a decision on one change never applies to another, and a change is never applied twice or while undecided.
- **FR-8**: FR-8: When a request proposes several changes and only some are accepted, the request completes with an outcome that names which changes were applied and which were rejected, and the remainder of the request proceeds on the applied set.
- **FR-9**: FR-9: The engine persists each conversation's dialog and context; after a session ends and a new session opens the same conversation, the earlier exchanges are available for display and a new request is answered using that earlier context.
- **FR-10**: FR-10: A conversation whose session ends abnormally retains every exchange completed before the interruption and continues from there; no completed exchange is lost, reordered or rewritten.
- **FR-11**: FR-11: When the model cannot be reached, the answer is refused, the permitted waiting time is exceeded, or the answer is unusable, the session stays open, states what happened and what can be done next, and later requests in the same session are answered normally.
- **FR-12**: FR-12: The project's automated verification includes one end-to-end demonstration of the interactive session that drives a real terminal against the real engine, covering incremental answers, a request submitted while an answer is in progress, an interruption, ordered action reporting, one change accepted and one change rejected, continuation after reopening the conversation, and one engine-failure case; no substitute, simulated or recorded engine takes part.
- **FR-13**: FR-13: The end-to-end demonstration yields a finite, concrete set of named observed outcomes, one per covered behaviour, sufficient for a reviewer to decide the release in a single pass; deciding the release never requires examining the whole change set.
- **FR-14**: FR-14: The end-to-end demonstration needs no network access and no operator input, finishes inside the verification's normal time budget, and a failure of any covered behaviour makes it fail while naming that behaviour.
- **FR-15**: FR-15: Every non-interactive parameterized operation keeps the behaviour and result it had before this change; nothing previously supported is removed, renamed, changes meaning, or becomes dependent on a terminal being attached.

## User Stories

- As the owner, I want the answer to appear while it is being produced so I can read and react without waiting for it to finish.
- As the owner, I want to keep typing and send the next message while the agent is still working so the conversation is continuous instead of a prompt loop.
- As the owner, I want to see each action the agent performs, in order and with its result, so I know what it is doing rather than only what it concluded.
- As the owner, I want file changes shown as diffs I can accept or reject in the session, so nothing is changed behind my back.
- As the owner, I want to reopen the session and continue the same conversation in the same context, so restarting loses none of my work.
- As the release owner, I want one bounded terminal demonstration of the whole loop, so a regression cannot ship unnoticed and the release can be decided in one pass.

## Acceptance Criteria

- **AC-1**: AC-1: In a real terminal session against the engine, an answer is observed arriving in at least two successive parts before it completes, and the parts joined together equal the complete answer retained afterwards. Judged by the end-to-end terminal run's report.
- **AC-2**: AC-2: With an answer in progress, a second request sent from the session is accepted, the first answer completes, then the second is answered; both appear in the recorded conversation in submission order and neither is lost. Judged by the end-to-end terminal run's report.
- **AC-3**: AC-3: An interruption during production stops the answer; the recorded conversation shows the partial content kept and marked as interrupted, no undecided change is applied, and a following request is answered normally. Judged by the end-to-end terminal run's report.
- **AC-4**: AC-4: A request of many lines and several thousand characters, containing an unbroken long token and deliberate spacing, reaches the engine unchanged and is answered as a whole. Judged by comparing the delivered text with the sent text in the end-to-end terminal run's report.
- **AC-5**: AC-5: During an answer that performs several actions, each action appears exactly once, in the order it occurred, with its target, state and result, and at least one action appears before the answer completes. Judged by the end-to-end terminal run's report.
- **AC-6**: AC-6: A proposed file change is shown as a diff that displays removed content and added content distinguishably and names the file and the place in it. Judged by the end-to-end terminal run's report.
- **AC-7**: AC-7: Accepting one change inside the session leaves its file in exactly the state its diff showed, rejecting another leaves that file unchanged, and the session reports both decisions. Judged by comparing the resulting files in the end-to-end terminal run's report.
- **AC-8**: AC-8: A request proposing two changes, one accepted and one rejected, completes with an outcome naming both, the accepted change applied and the rejected one absent from the result. Judged by the end-to-end terminal run's report.
- **AC-9**: AC-9: After the session ends and a new session opens the same conversation, the earlier exchanges are available and a new request is answered with a detail from the earlier exchange reflected in the answer. Judged by the end-to-end terminal run's report.
- **AC-10**: AC-10: A conversation whose session ends abnormally keeps every completed exchange, and a new session continues it without loss, reordering or rewriting. Judged by the end-to-end terminal run's report.
- **AC-11**: AC-11: For each of unreachable model, refused answer, exceeded waiting time and unusable answer, the session stays open with an explanation and a next step, and the request that follows in the same session is answered. Judged by the end-to-end terminal run's report, which covers all four cases.
- **AC-12**: AC-12: The end-to-end terminal run passes and reports one named observed outcome for each behaviour the session depends on, as a single bounded result. Judged by the run succeeding and its report listing one named outcome per covered behaviour.
- **AC-13**: AC-13: A reviewer confirms from the run's evidence that a real terminal session and the real engine were driven, that no substitute or simulated engine took part, and that each covered behaviour has its own named outcome. Judged by review in one pass.
- **AC-14**: AC-14: The end-to-end run completes with no network access, no operator input and inside the verification's time budget, and when one covered behaviour is broken the run fails while naming that behaviour. Judged by observing the run once intact and once with one covered behaviour broken.
- **AC-15**: AC-15: Non-interactive parameterized operations behave exactly as before the change, with the same results as the existing checks of that surface record. Judged by the existing checks of the non-interactive surface passing unchanged.

## Work Packages

### 1. Continuous answer and continuous input
- FR-1: While an answer to a request is being produced, the engine makes its content available to the session in successive parts as it is produced, not only when the answer is finished; the parts joined together equal the complete answer, which remains retrievable whole afterwards.
- FR-2: The engine accepts a further request from the same session while an earlier answer is still being produced; that request is held and processed once the earlier answer is complete and any change decision it raised is settled; requests are answered in submission order and none is discarded.
- FR-3: The engine accepts an interruption of an answer in progress; production stops, the partial content stays recorded and is marked as interrupted, any file change that is still undecided is not applied and is reported as not applied, and the session remains usable for further requests.
- FR-4: A request containing several lines or several thousand characters reaches the engine unaltered and is processed in full; no truncation and no request-length limit apply in normal terminal use, and leading, trailing and inner whitespace as well as long unbroken tokens are preserved exactly.
- AC-1: In a real terminal session against the engine, an answer is observed arriving in at least two successive parts before it completes, and the parts joined together equal the complete answer retained afterwards. Judged by the end-to-end terminal run's report.
- AC-2: With an answer in progress, a second request sent from the session is accepted, the first answer completes, then the second is answered; both appear in the recorded conversation in submission order and neither is lost. Judged by the end-to-end terminal run's report.
- AC-3: An interruption during production stops the answer; the recorded conversation shows the partial content kept and marked as interrupted, no undecided change is applied, and a following request is answered normally. Judged by the end-to-end terminal run's report.
- AC-4: A request of many lines and several thousand characters, containing an unbroken long token and deliberate spacing, reaches the engine unchanged and is answered as a whole. Judged by comparing the delivered text with the sent text in the end-to-end terminal run's report.

### 2. Visible actions and decided file changes
- FR-5: For every action the engine performs while answering, the session receives an event in the order the action occurred, carrying the action's target, its state (started, finished, failed) and its result; events are delivered while the answer is being produced rather than only at its end.
- FR-6: Every file change the engine proposes is presented as a diff in which added content and removed content are distinguishable from each other and from unchanged surrounding context, and which identifies the file and the place in it.
- FR-7: Each proposed file change can be accepted or rejected from inside the session before it is applied; an accepted change is applied exactly as shown in its diff, a rejected change is not applied and is reported as rejected; a change belongs to the request that proposed it, a decision on one change never applies to another, and a change is never applied twice or while undecided.
- FR-8: When a request proposes several changes and only some are accepted, the request completes with an outcome that names which changes were applied and which were rejected, and the remainder of the request proceeds on the applied set.
- AC-5: During an answer that performs several actions, each action appears exactly once, in the order it occurred, with its target, state and result, and at least one action appears before the answer completes. Judged by the end-to-end terminal run's report.
- AC-6: A proposed file change is shown as a diff that displays removed content and added content distinguishably and names the file and the place in it. Judged by the end-to-end terminal run's report.
- AC-7: Accepting one change inside the session leaves its file in exactly the state its diff showed, rejecting another leaves that file unchanged, and the session reports both decisions. Judged by comparing the resulting files in the end-to-end terminal run's report.
- AC-8: A request proposing two changes, one accepted and one rejected, completes with an outcome naming both, the accepted change applied and the rejected one absent from the result. Judged by the end-to-end terminal run's report.

### 3. Conversation continuity and engine failures
- FR-9: The engine persists each conversation's dialog and context; after a session ends and a new session opens the same conversation, the earlier exchanges are available for display and a new request is answered using that earlier context.
- FR-10: A conversation whose session ends abnormally retains every exchange completed before the interruption and continues from there; no completed exchange is lost, reordered or rewritten.
- FR-11: When the model cannot be reached, the answer is refused, the permitted waiting time is exceeded, or the answer is unusable, the session stays open, states what happened and what can be done next, and later requests in the same session are answered normally.
- AC-9: After the session ends and a new session opens the same conversation, the earlier exchanges are available and a new request is answered with a detail from the earlier exchange reflected in the answer. Judged by the end-to-end terminal run's report.
- AC-10: A conversation whose session ends abnormally keeps every completed exchange, and a new session continues it without loss, reordering or rewriting. Judged by the end-to-end terminal run's report.
- AC-11: For each of unreachable model, refused answer, exceeded waiting time and unusable answer, the session stays open with an explanation and a next step, and the request that follows in the same session is answered. Judged by the end-to-end terminal run's report, which covers all four cases.

### 4. Bounded end-to-end demonstration and preserved non-interactive surface
- FR-12: The project's automated verification includes one end-to-end demonstration of the interactive session that drives a real terminal against the real engine, covering incremental answers, a request submitted while an answer is in progress, an interruption, ordered action reporting, one change accepted and one change rejected, continuation after reopening the conversation, and one engine-failure case; no substitute, simulated or recorded engine takes part.
- FR-13: The end-to-end demonstration yields a finite, concrete set of named observed outcomes, one per covered behaviour, sufficient for a reviewer to decide the release in a single pass; deciding the release never requires examining the whole change set.
- FR-14: The end-to-end demonstration needs no network access and no operator input, finishes inside the verification's normal time budget, and a failure of any covered behaviour makes it fail while naming that behaviour.
- FR-15: Every non-interactive parameterized operation keeps the behaviour and result it had before this change; nothing previously supported is removed, renamed, changes meaning, or becomes dependent on a terminal being attached.
- AC-12: The end-to-end terminal run passes and reports one named observed outcome for each behaviour the session depends on, as a single bounded result. Judged by the run succeeding and its report listing one named outcome per covered behaviour.
- AC-13: A reviewer confirms from the run's evidence that a real terminal session and the real engine were driven, that no substitute or simulated engine took part, and that each covered behaviour has its own named outcome. Judged by review in one pass.
- AC-14: The end-to-end run completes with no network access, no operator input and inside the verification's time budget, and when one covered behaviour is broken the run fails while naming that behaviour. Judged by observing the run once intact and once with one covered behaviour broken.
- AC-15: Non-interactive parameterized operations behave exactly as before the change, with the same results as the existing checks of that surface record. Judged by the existing checks of the non-interactive surface passing unchanged.

## Scope Boundaries

- The engine behaviours a continuous interactive session depends on: incremental answers, a further request accepted while an answer is in progress, interruption, unaltered delivery of large and multiline requests, ordered action reporting, file changes shown as diffs and decided inside the session, persisted dialog and context across reopenings, and resilience to engine failures.
- One bounded end-to-end demonstration of the whole interactive loop in a real terminal against the real engine, offline and unattended, with one named observed outcome per covered behaviour.
- Keeping the non-interactive parameterized surface behaving exactly as before.
- A pixel-identical reproduction of Claude Code's screen; the requirement is behavioural comparability on the agreed core loop.
- Any change to the separate client, its interface or its installation; this task guarantees and demonstrates the engine side only.
- Moving model access, sandbox execution, independent QA, review or release control into the client.
- Removing, renaming or narrowing the non-interactive parameterized surface used by scripts.
- Claude Code features outside the agreed core loop: slash commands, file references, permission modes beyond a change decision, subagents, external tool integration, mouse support.
- Full Claude Code parity beyond the 20/80 slice of this milestone.
- Rebuilding the engine beyond what the session behaviours require.
- The cancelled machine-readable-failures work; it is not part of this milestone.
- Installer and minimum-engine-version integration work; the pair is already released and is not re-opened here.

## Risks

- The result repeats the failure this task exists to prevent: a session that still behaves as one ask-answer flow, which must be rejected outright rather than accepted because checks pass.
- Driving a real terminal can be flaky — timing, terminal capabilities, Unicode width, resizing — so the demonstration may fail intermittently and block verification on noise instead of regressions.
- If the model service can only deliver complete answers, incremental delivery may fake progress instead of reflecting the real answer.
- In-session change decisions may duplicate existing engine confirmation semantics, leaving an ambiguous double confirmation or a change applied after rejection.
- Persisting dialog and context across reopenings may conflict with existing session storage, and abnormal termination may lose exchanges the owner saw completed.
- Very long answers with many actions may exceed the verification's time budget or degrade the session, making the demonstration unusable in practice.
- Engine changes made for the session may break the script surface other tooling depends on, which would go unnoticed if that surface is checked only weakly.
- The separate client is unavailable here; if it expects a different shape of these behaviours, the demonstration can pass while the installed pair still fails for the owner.
- A reviewer may again wander beyond the bounded evidence and exhaust the inspection budget, leaving the release without a verdict.
- Wording about concurrency must stay per request and per change; a session-wide reading would contradict the rule that a further request is accepted while an earlier one is in progress.

## Open Questions

- None.

## Assumptions

- The engine can already run a terminal-facing interactive session; where a required behaviour is missing, this release adds it under the permission to change the engine.
- A real terminal session can be driven without network access or an operator in the verification environment, so the demonstration is reproducible there.
- 'Before the answer completes' means at least two successive content parts and at least one action event observed while the answer is still being produced; no exact latency is prescribed.
- Delivery of a request is judged unchanged by comparing the delivered text with the text sent, including whitespace and long unbroken tokens.
- A change decision belongs to the request that proposed the change; a further request arriving while a decision is pending is accepted and held, never blocked, and is answered once that decision is settled.
- Interruption marks the partial answer as interrupted rather than discarding it, so the owner can see where the agent was stopped.
- Dialog and context are persisted by the engine, so continuity after reopening is judged on the engine's own record.
- The previously cancelled machine-readable-failures work is not part of this milestone.
- Features named in the recorded request outside the agreed core loop are deferred and are not required by this task.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md

## Revision History

- 1.0.0 — specification written for the release-audit behaviour gap: the engine must deliver and demonstrate the interactive session loop end to end.
- 1.0.1 — concurrency rule stated per request and per change: a further request is accepted and held rather than blocked, a change decision belongs to the request that proposed it, and interruption leaves no undecided change applied.
- 1.0.2 — work packages carry a title and integer indices; every requirement and acceptance criterion appears in exactly one package; no command, path, identifier, tool or provider name remains in any section.
