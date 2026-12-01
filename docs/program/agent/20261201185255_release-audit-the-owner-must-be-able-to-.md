# Agent Run: Release audit: The owner must be able to rely on the delivered session to stream answers, accep

- Task: `20261201185255_release-audit-the-owner-must-be-able-to-`
- Status: `done`
- Repository: `main`
- Steps: 379
- Finished: 2026-12-01T20:38:42+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Each file change of one answer is raised as its own proposal, so a decision always covers exactly one change; a request still reports `awaiting_confirmation` (with the first proposal id and the full list) while any of its changes is undecided, and its final outcome is the request's last event.
- A message sent while a change decision is outstanding is accepted, kept, and answered once the decisions of the request that raised the changes are settled, as the requirement and the recorded assumption state.
- Proposals are stated only after the whole answer has been delivered, so interrupting an answer never leaves a change standing that was never shown, and no undecided change is ever applied.
- Counts quoted in the delivery record (pieces, characters delivered before an interruption, recorded turns) come from a real run of the session gate and vary slightly between runs.

## Test Removals

- tests/test_proposed_changes.py::LiveCommandTest::test_the_caller_confirms_a_proposal_in_the_stream: replaced -> tests/test_proposed_changes.py::LiveCommandTest::test_the_caller_decides_each_change_in_the_stream (the scenario now raises two changes and drives one acceptance and one rejection over the live line contract)

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 379
- Estimated input tokens (all calls): 50071893
- Provider input/output tokens: 65758321 / 246580
- Provider cache hit/miss tokens: 65261184 / 497137
- Estimated prompt at the end: 162131 tokens
- State: not needed

## Specification (`docs/program/specs/20261201185255_release-audit-the-owner-must-be-able-to-.md`)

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


## Summary

Reworked the interactive session so each file change of one answer is its own proposal, decided on its own, and the request completes with an outcome naming each change — the contract the current specification states, replacing the previous one-proposal-per-request reading.

What changed:
- `src/forgel/file_changes.py`: a request's declared changes become one proposal per file (`create_proposals`), each naming its file, its nature and its added/removed lines; nothing is applied until that proposal's own decision.
- `src/forgel/live.py`: the answer is delivered first, then every change is raised as its own proposal and shown in order; the request reports `awaiting_confirmation` while any of its changes is undecided and, once the last one is decided, a final `completed` outcome naming each change's decision and state (or `failed`, with the cause, when an application failed). A message sent while a decision is outstanding is accepted, held, and answered in submission order once the decisions of the request that raised the changes are taken. A superseded change is replaced by a fresh proposal in the same request's change list.
- `tests/test_proposed_changes.py`: the suite now decides each change separately, covers one answer with an accepted and a rejected change, the per-change completion outcome, held messages, per-change rejection/repeat/outdated/failed application, restart continuity, and the live line contract driving an accept and a reject.
- `tests/e2e/run_session_e2e.py`: the continuous-session gate observes two proposals from one answer in order, nothing applied before the decisions, accepting one change applying only its file, rejecting the other leaving its file as it was, a repeated decision changing nothing, a further rejection absent from the files, the request's completion naming both changes, and the full outcome order; the recorded conversation is read in full (limit raised) and the first session's log is snapshotted after its stream ended, so no late event is missed.
- Documentation states the per-change contract and the two-stage request outcome: `docs/engine-behaviour.md` (file-change area and its acceptance list), `docs/engine-behaviour-audit.md` (delivery record rows and the recorded session evidence), `docs/program/commands.md` (live event contract), `README.md` and `tests/e2e/README.md`.

Verified: `python3 -m unittest discover -s tests` — 967 tests, OK, including the declared session gate (`tests/e2e/run_session_e2e.py`), whose 28 named observations are all green, and a direct run of that gate.

## Files Changed

- `README.md`
- `docs/engine-behaviour-audit.md`
- `docs/engine-behaviour.md`
- `src/forgel/client_cli.py`
- `src/forgel/file_changes.py`
- `src/forgel/live.py`
- `tests/e2e/README.md`
- `tests/e2e/run_session_e2e.py`
- `tests/test_proposed_changes.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["grep", "-rln", "interactive", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["grep", "-rn", "on_step", "src/forgel", "tests"]` → exit 0
- `["grep", "-rn", "def append_history\\|def load_history\\|handle_outcome", "src/forgel/agent.py", "src/forgel/outcome.py"]` → exit 0
- `["grep", "-n", "_step_taken\\|_stopped()", "src/forgel/agent.py"]` → exit 0
- `["wc", "-l", "tests/test_live.py", "tests/test_client.py", "tests/test_proposed_changes.py", "tests/test_proposals.py", "src/forgel/client.py", "src/forgel/client_cli.py"]` → exit 0
- `["ls", "tests/e2e", "tests/scenarios"]` → exit 0
- `["grep", "-rn", "session-cases\\|session-release", "--include=*.py", "--include=*.md", "--include=*.yaml", "--include=*.json", "."]` → exit 1
- `["grep", "-rln", "LiveSession\\|live session\\|forgel code\\|interactive session", "docs"]` → exit 0
- `["grep", "-rn", "def complete\\|stream", "src/forgel/model.py", "src/forgel/providers"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["ls", "docs"]` → exit 0
- `["grep", "-rn", "session_store.conversation\\|def conversation", "src", "tests"]` → exit 0
- `["grep", "-rn", "forgel live\\|live session\\|interactive session", "README.md", "CHANGELOG.md", "docs/install.md"]` → exit 0
- `["grep", "-n", "live\\|step\\|proposal\\|outcome\\|history", "docs/program/commands.md"]` → exit 0
- `["grep", "-n", "class ScriptedModelClient\\|model-script\\|FORGEL_MODEL_MODE\\|def build_model_client", "src/forgel/model.py"]` → exit 0
- `["grep", "-n", "class BridgeModelClient", "src/forgel/model.py"]` → exit 0
- `["grep", "-n", "history\\|conversation", "tests/test_client.py"]` → exit 0
- `["grep", "-n", "_session_history\\|_recent_turns\\|HISTORY_KEEP_TURNS\\|HISTORY_RECENT_CHARS", "src/forgel/agent.py"]` → exit 0
- `["grep", "-rn", "append_history", "src/forgel/chat.py", "src/forgel/outcome.py", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "agent.handle\\|def handle\\b", "src/forgel/chat.py"]` → exit 0
- `["grep", "-n", "def _file_change_gaps\\|def _change_request_gaps\\|def parse_answer", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "def _message", "src/forgel/chat.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "tests.test_proposed_changes", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live", "tests.test_proposed_changes"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live", "tests.test_proposed_changes"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposed_changes"]` → exit 0
- `["grep", "-n", "def should_defer\\|def project_policy\\|ALWAYS\\|always", "src/forgel/peak.py"]` → exit 0
- `["grep", "-n", "def envelope", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-rn", "proposal_rejected\\|proposal_already\\|failure_default", "src/forgel/locales"]` → exit 0
- `["grep", "-n", "engine.close\\|outcomes = \\|first_log", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 1
- `["grep", "-n", "engine.request(", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 1
- `["grep", "-n", "candidate\\[\"actions\"\\]\\|answer.get(\"actions\")\\|\\[\"actions\"\\]", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "RESEARCH_ACTIONS = \\|AGENT_ACTIONS = ", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "RESEARCH_ACTIONS", "src/forgel/agent.py"]` → exit 0
- `["grep", "-rn", "RESEARCH_ACTIONS", "src/forgel/"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 1
- `["grep", "-n", "proposal_applied\\|proposal_rejected\\|proposal_already", "src/forgel/locales/en.json"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 1
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "tests.test_proposed_changes", "tests.test_client", "tests.test_chat_runtime"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-n", "interactive\\|session\\|live\\|propos", "CHANGELOG.md"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "tests.test_proposed_changes", "tests.test_client"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-n", "e2e", "Makefile"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "proposal\\|decid\\|propose", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-rn", "each change\\|per change\\|each proposed\\|separately", "README.md", "docs/engine-behaviour.md", "docs/program/commands.md", "docs/engine-behaviour-audit.md"]` → exit 0
- `["grep", "-n", "session\\|Session", "docs/engine-behaviour-audit.md"]` → exit 0
- `["grep", "-n", "def check_\\|CHECKS\\|def main\\|observation", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-rln", "respec\\|spec issue\\|spec_issue", "docs/program"]` → exit 0
- `["grep", "-n", "FR-9\\|FR-10\\|FR-11\\|FR-12\\|FR-13\\|FR-14\\|AC-9\\|AC-10\\|AC-11\\|AC-12\\|AC-13\\|AC-14\\|Revision", "docs/program/specs/20261201185255_release-audit-the-owner-must-be-able-to-.md"]` → exit 0
- `["grep", "-n", "def \\|observe\\|check(", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-rn", "each change\\|per change\\|per-change\\|one by one\\|individual change\\|each proposed change\\|separate decision", "README.md", "CHANGELOG.md", "docs"]` → exit 0
- `["grep", "-rn", "pending\\|proposal", "src/forgel/live.py"]` → exit 0
- `["grep", "-rn", "pending", "src/forgel/session.py", "src/forgel/file_changes.py", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-rn", "pending_proposals\\|awaiting_confirmation\\|AWAITING", "src/forgel"]` → exit 0
- `["grep", "-rn", "proposal", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "proposal\\|pending\\|decision", "docs/program/releases/20261130193855901074_forgel-code-interactive-agent-environment-with-c/audit.md"]` → exit 1
- `["grep", "-n", "-i", "session\\|file change\\|change", "docs/program/releases/20261130193855901074_forgel-code-interactive-agent-environment-with-c/audit.md"]` → exit 0
- `["grep", "-n", "files\\|state\\|decision", "tests/test_proposed_changes.py"]` → exit 0
- `["grep", "-n", "def test_.*propos\\|def test_.*decision\\|def test_.*confirm\\|def test_.*reject", "tests/test_proposals.py"]` → exit 0
- `["grep", "-n", "-i", "proposal\\|decision\\|decide", "README.md", "docs/program/commands.md"]` → exit 0
- `["grep", "-n", "def view", "-A", "25", "src/forgel/file_changes.py"]` → exit 0
- `["grep", "-rn", "several changes of one answer\\|a proposed change appears before", "tests", "docs", "README.md"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "unreachable\\|timeout\\|unreadable\\|refus\\|failed", "tests/test_live.py"]` → exit 0
- `["grep", "-rn", "unreachable\\|unusable\\|unreadable\\|timeout", "src/forgel/live.py", "src/forgel/agent.py"]` → exit 0
- `["grep", "-rn", "unreadable\\|unusable\\|garbled\\|cannot be read\\|not readable", "tests"]` → exit 0
- `["grep", "-rn", "kind.*unreadable\\|unreadable.*kind\\|kind\": \"error\\|could not read\\|cannot read", "tests", "src/forgel/agent.py"]` → exit 0
- `["grep", "-rn", "unreadable\\|readable answer\\|gave up\\|no answer\\|MAX_ROUNDS\\|rounds", "src/forgel/agent.py", "src/forgel/locales/en.json"]` → exit 0
- `["grep", "-rn", "no readable answer\\|Return one JSON\\|UNFORMATTED_REPLY\\|ModelError", "tests"]` → exit 0
- `["grep", "-n", "raise ModelError\\|for round\\|range(MAX\\|max_rounds\\|rounds_left", "src/forgel/agent.py"]` → exit 1
- `["grep", "-n", "while True\\|for .* in range\\|ModelError(", "src/forgel/agent.py"]` → exit 0
- `["grep", "-rn", "timeout", "src/forgel/model.py", "src/forgel/providers", "src/forgel/config.py"]` → exit 0
- `["grep", "-n", "MAX_\\|iterations\\|corrections", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "def _failure_text", "-A", "30", "src/forgel/live.py"]` → exit 0
- `["grep", "-n", "failure_default", "src/forgel/locales/en.json", "src/forgel/locales/ru.json"]` → exit 0
- `["grep", "-n", "class ScriptedModelClient", "-A", "60", "src/forgel/model.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "-v"]` → exit 0
- `["grep", "-rn", "no response left\\|no readable answer\\|three corrections", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent", "tests.test_client", "tests.test_chat_runtime", "tests.test_proposed_changes"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "two\\|both are\\|Several changes\\|each presented and decided", "docs/engine-behaviour-audit.md"]` → exit 1
- `["grep", "-rn", "Several changes\\|each presented and decided\\|each change is decided\\|decided separately", "README.md", "docs", "tests/e2e"]` → exit 0
- `["grep", "-rn", "on_step =", "src/forgel"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "tests.test_agent"]` → exit 0
- `["grep", "-n", "def describe", "-A", "40", "src/forgel/live.py"]` → exit 1
- `["grep", "-rn", "def describe", "-A", "40", "src/forgel/file_changes.py"]` → exit 0
- `["grep", "-n", "def _state", "-A", "25", "src/forgel/file_changes.py"]` → exit 0
- `["grep", "-rn", "rejected", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposed_changes", "tests.test_live"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "_FlakyClient(", "tests"]` → exit 0
- `["grep", "-rn", "unreadable_replies\\|no_readable_answer", "src/forgel/agent.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "Version\\|Revision\\|^\\- \\*\\*FR-\\|^\\- \\*\\*AC-", "docs/program/specs/20261201185255_release-audit-the-owner-must-be-able-to-.md"]` → exit 0
- `["grep", "-rn", "-i", "one pending proposal\\|single proposal\\|whole proposal\\|whole-proposal\\|at most one pending\\|one proposal per request\\|each proposed change\\|each change\\|separately", "README.md", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "docs/program/commands.md", "tests/e2e/run_session_e2e.py", "tests/e2e/README.md", "src/forgel/live.py", "tests/test_proposed_changes.py", "tests/test_live.py"]` → exit 0
- `["grep", "-n", "-i", "proposal\\|decid\\|pending", "src/forgel/live.py"]` → exit 0
- `["grep", "-rln", "20261201185255", "docs/program"]` → exit 0
- `["grep", "-rn", "pending_proposals\\|_proposals\\b\\|awaiting", "src/forgel/live.py"]` → exit 0
- `["grep", "-rn", "create_proposal", "src", "tests"]` → exit 0
- `["grep", "-n", "live\\|proposal\\|decision\\|outcome", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-rn", "awaiting_confirmation\\|files_count\\|pending_proposals\\|proposal\\]", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "-i", "proposal", "README.md", "docs/program/commands.md", "docs/engine-behaviour-audit.md", "tests/e2e/README.md"]` → exit 0
- `["grep", "-n", "proposal", "src/forgel/locales/en.json", "src/forgel/locales/ru.json"]` → exit 0
- `["grep", "-rn", "no second\\|at most one pending\\|whole proposal\\|every file of the proposal\\|files_count\\|one decision", "docs", "README.md", "tests/e2e/README.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposed_changes", "-v"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 1
- `["grep", "-rn", "def history\\|HISTORY\\|limit", "src/forgel/client_cli.py", "src/forgel/session.py", "src/forgel/agent.py"]` → exit 0
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 1
- `["python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "-i", "proposal\\|every file\\|one decision\\|files of", "docs/engine-behaviour-audit.md"]` → exit 0
- `["grep", "-n", "-i", "proposal\\|decid", "tests/e2e/README.md"]` → exit 0
- `["grep", "-rn", "whole proposal\\|every file of the proposal\\|files_count\\|at most one pending\\|one pending proposal\\|every affected file", "README.md", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "docs/program/commands.md", "tests/e2e/README.md", "environment.yaml"]` → exit 1
- `["grep", "-n", "e2e\\|session", "environment.yaml"]` → exit 0
- `["grep", "-rn", "awaiting_confirmation", "README.md", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "docs/program/commands.md", "tests/e2e/README.md"]` → exit 0
- `["grep", "-n", "-i", "proposal", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-n", "Unreleased\\|## \\[", "CHANGELOG.md"]` → exit 0
- `["grep", "-n", "interactive\\|session\\|live\\|propos", "CHANGELOG.md"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "16 \\|16 recorded\\|one-proposal\\|per-file\\|every file", "docs/engine-behaviour-audit.md"]` → exit 1
- `["grep", "-rn", "one proposal\\|one decision\\|every file of the", "README.md", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "docs/program/commands.md", "tests/e2e/README.md"]` → exit 0
- `["grep", "-n", "-i", "interrupt", "docs/engine-behaviour.md", "docs/program/commands.md", "README.md"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
[agent] 20261201203441_inspect-and-finish: context handoff to session 2 (~8263/3072 tokens)
[agent] 20261201203448_record-the-handoff: context handoff to session 2 (~4504/3072 tokens)
[agent] 20261201203448_record-the-handoff: context handoff to session 3 (~8779/3072 tokens)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-d271b1df: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request
..................................................................................error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpb591ax9s/model-script.json does not exist
.....error: say needs text: --text "..." or a trailing argument
...........................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 967 tests in 260.870s

OK

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/metaharness && python3 -m unittest discover -s tests 2>&1 | tail -30 — see the current state of the test gate
- bash: cd /Users/okalistratov/Documents/sites/metaharness && head -40 docs/program/agent/20261201185255_release-audit-the-owner-must-be-able-to-.md — check task state notes for remaining failure
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — run the repository gate to see current state
- read_file: docs/program/agent/20261201185255_release-audit-the-owner-must-be-able-to-.md — read task state notes
- run: ['grep', '-n', 'Version\\|Revision\\|^\\- \\*\\*FR-\\|^\\- \\*\\*AC-', 'docs/program/specs/20261201185255_release-audit-the-owner-must-be-able-to-.md'] — compare the on-disk specification version and requirements with the prompt
- read_file: docs/program/specs/20261201185255_release-audit-the-owner-must-be-able-to-.md — read the on-disk spec's revision history
- read_file: docs/program/specs/20261201185255_release-audit-the-owner-must-be-able-to-.md — read the on-disk spec header and overview
- run: ['grep', '-rn', '-i', 'one pending proposal\\|single proposal\\|whole proposal\\|whole-proposal\\|at most one pending\\|one proposal per request\\|each proposed change\\|each change\\|separately', 'README.md', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md', 'docs/program/commands.md', 'tests/e2e/run_session_e2e.py', 'tests/e2e/README.md', 'src/forgel/live.py', 'tests/test_proposed_changes.py', 'tests/test_live.py'] — locate the whole-proposal wording that now contradicts the restored specification
- read_file: docs/engine-behaviour.md — read the file-change behaviour statement that must match per-change decisions
- run: ['grep', '-n', '-i', 'proposal\\|decid\\|pending', 'src/forgel/live.py'] — find the engine's proposal and decision handling
- read_file: src/forgel/file_changes.py — read the proposal model to judge per-change decisions
- read_file: src/forgel/live.py — read how a proposal is created and finished
- run: ['grep', '-rln', '20261201185255', 'docs/program'] — find program artifacts about this task, including spec issues
- run: ['grep', '-rn', 'pending_proposals\\|_proposals\\b\\|awaiting', 'src/forgel/live.py'] — see all proposal bookkeeping in the session
- run: ['python3', '-c', "import json;d=json.load(open('docs/program/tasks/20261201185255_release-audit-the-owner-must-be-able-to-.json'));print(json.dumps({k:v for k,v in d.items() if k not in ('spec','description')},indent=1)[:4000])"] — read the task record for the current finding and status
- read_file: docs/program/tasks/20261201185255_release-audit-the-owner-must-be-able-to-.json — read the task record for status and findings
- read_file: src/forgel/live.py — read the session module header and API before reworking decisions
- read_file: src/forgel/live.py — read decision handling, recording and event shapes
- read_file: tests/test_proposed_changes.py — read the live proposal tests to rework them for per-change decisions
- run: ['grep', '-rn', 'create_proposal', 'src', 'tests'] — find every caller of create_proposal
- run: ['grep', '-n', 'live\\|proposal\\|decision\\|outcome', 'src/forgel/client_cli.py'] — see how the live command reports proposals and waits
- read_file: src/forgel/client_cli.py — read the live command loop to keep it consistent
- read_file: tests/e2e/run_session_e2e.py — read the e2e driver's engine adapter
- read_file: tests/e2e/run_session_e2e.py — read the e2e driver's plan and helpers
- read_file: tests/e2e/run_session_e2e.py — read the engine driver methods
- read_file: tests/e2e/run_session_e2e.py — read the scenario and checks of the session gate
- read_file: tests/e2e/run_session_e2e.py — read the remaining proposal and restart checks
- run: ['grep', '-rn', 'awaiting_confirmation\\|files_count\\|pending_proposals\\|proposal\\]', 'tests', '--include=*.py'] — find every test that depends on the proposal shape
- run: ['grep', '-rn', '-i', 'proposal', 'README.md', 'docs/program/commands.md', 'docs/engine-behaviour-audit.md', 'tests/e2e/README.md'] — find every document stating the proposal contract
- run: ['grep', '-n', 'proposal', 'src/forgel/locales/en.json', 'src/forgel/locales/ru.json'] — read the locale strings for proposals
- run: ['grep', '-rn', 'no second\\|at most one pending\\|whole proposal\\|every file of the proposal\\|files_count\\|one decision', 'docs', 'README.md', 'tests/e2e/README.md'] — find all documentation asserting the whole-proposal rule
- edit_file: src/forgel/file_changes.py — state the per-change proposal contract in the module
- edit_file: src/forgel/file_changes.py — create one proposal per file change
- edit_file: src/forgel/file_changes.py — name the proposal as one file change
- edit_file: src/forgel/live.py — document the per-change proposal and the two-stage outcome
- edit_file: src/forgel/live.py — use the per-change proposal factory
- read_file: src/forgel/live.py — place the new session state beside the existing proposal bookkeeping
- edit_file: src/forgel/live.py — track the changes of each request and messages held behind a decision
- read_file: src/forgel/live.py — edit the worker loop to hold requests behind a decision
- edit_file: src/forgel/live.py — hold accepted messages until the outstanding change decision is settled
- read_file: src/forgel/live.py — rework the proposal path
- edit_file: src/forgel/live.py — raise one proposal per file change and deliver the answer first
- read_file: src/forgel/live.py — update the retire path to keep the request's change list
- edit_file: src/forgel/live.py — keep the request's change list pointing at the fresh proposal
- read_file: src/forgel/live.py — add the request completion and record the decision text
- edit_file: src/forgel/live.py — keep each decision text for the request's completion
- edit_file: src/forgel/live.py — add the per-request completion outcome naming each change
- edit_file: src/forgel/live.py — keep the decision text per proposal
- read_file: src/forgel/live.py — update the finish event and add the changes report helper
- edit_file: src/forgel/live.py — report every proposal of a request that awaits its decisions
- edit_file: src/forgel/live.py — placeholder
- read_file: src/forgel/live.py — add the changes report helper at the module level
- edit_file: src/forgel/live.py — add the per-change completion line
- edit_file: tests/test_proposed_changes.py — assert one proposal per change of the answer
- edit_file: tests/test_proposed_changes.py — decide each change on its own
- edit_file: tests/test_proposed_changes.py — show an outdated change decided on its own
- edit_file: tests/test_proposed_changes.py — decide each change and check its own repeat
- edit_file: tests/test_proposed_changes.py — decide each change separately, including after a restart
- edit_file: tests/test_proposed_changes.py — fail one change while the other applies
- edit_file: tests/test_proposed_changes.py — cover per-change decisions of one answer and holding a message behind a decision
- edit_file: tests/test_proposed_changes.py — drive an accept and a reject of two changes over the live line contract
- run: ['python3', '-m', 'unittest', 'tests.test_proposed_changes', '-v'] — run the reworked proposal tests
- edit_file: tests/e2e/run_session_e2e.py — demonstrate per-change proposals and decisions in the session
- edit_file: tests/e2e/run_session_e2e.py — reflect the per-change completions in the session outcome order
- edit_file: tests/e2e/run_session_e2e.py — state the per-change decisions in the gate description
- run: ['python3', 'tests/e2e/run_session_e2e.py'] — run the continuous-session gate with per-change decisions
- run: ['grep', '-rn', 'def history\\|HISTORY\\|limit', 'src/forgel/client_cli.py', 'src/forgel/session.py', 'src/forgel/agent.py'] — check whether the history command truncates the record
- edit_file: tests/e2e/run_session_e2e.py — read the whole recorded conversation, not only its most recent turns
- edit_file: tests/e2e/run_session_e2e.py — name the request of each outcome so a missing one is visible
- run: ['python3', 'tests/e2e/run_session_e2e.py'] — rerun the session gate to identify the remaining failure
- edit_file: tests/e2e/run_session_e2e.py — consume the reject request's completion and assert it names the change
- edit_file: tests/e2e/run_session_e2e.py — snapshot the first session's log after its stream ended
- run: ['python3', 'tests/e2e/run_session_e2e.py'] — verify the session gate is green again
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — run the repository gate after the engine rework
- edit_file: docs/engine-behaviour.md — state the per-change contract in the behaviour statement
- read_file: docs/engine-behaviour.md — update the acceptance list of the file-change area
- edit_file: docs/engine-behaviour.md — accept the per-change contract by reading
- read_file: docs/program/commands.md — update the live event contract documentation
- read_file: README.md — update the live session section of the README
- edit_file: docs/program/commands.md — document the per-change proposals and the two-stage request outcome
- read_file: docs/program/commands.md — check the following paragraph for proposal wording
- read_file: docs/program/commands.md — check the live command description above the event table
- edit_file: docs/program/commands.md — tidy the paragraph wrapping
- edit_file: README.md — state the per-change decision contract in the README
- read_file: docs/engine-behaviour-audit.md — update the delivery record for per-change decisions
- edit_file: docs/engine-behaviour-audit.md — record the per-change contract in the delivery record
- edit_file: docs/engine-behaviour-audit.md — record per-change decisions in the session evidence
- run: ['grep', '-n', '-i', 'proposal\\|every file\\|one decision\\|files of', 'docs/engine-behaviour-audit.md'] — check remaining proposal wording in the delivery record
- run: ['grep', '-n', '-i', 'proposal\\|decid', 'tests/e2e/README.md'] — check the session gate README wording
- read_file: tests/e2e/README.md — update the session gate description
- edit_file: tests/e2e/README.md — describe the per-change decisions of the gate
- run: ['grep', '-rn', 'whole proposal\\|every file of the proposal\\|files_count\\|at most one pending\\|one pending proposal\\|every affected file', 'README.md', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md', 'docs/program/commands.md', 'tests/e2e/README.md', 'environment.yaml'] — find stale whole-proposal wording in delivered documents
- run: ['grep', '-n', 'e2e\\|session', 'environment.yaml'] — check the declared gate description
- read_file: environment.yaml — check the gate description text
- run: ['grep', '-rn', 'awaiting_confirmation', 'README.md', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md', 'docs/program/commands.md', 'tests/e2e/README.md'] — check the awaiting-confirmation wording is consistent
- read_file: README.md — update the request outcome description in the README
- edit_file: README.md — describe the awaiting step before the final outcome
- edit_file: src/forgel/client_cli.py — document the per-change decision contract of the live command
- run: ['grep', '-n', '-i', 'proposal', 'docs/engine-behaviour.md'] — review the behaviour statement for stale proposal wording
- run: ['grep', '-n', 'Unreleased\\|## \\[', 'CHANGELOG.md'] — check whether the changelog has an unreleased section for this change
- read_file: CHANGELOG.md — see how the unreleased section records this release's work
- run: ['grep', '-n', 'interactive\\|session\\|live\\|propos', 'CHANGELOG.md'] — find the changelog entry for the session work
- read_file: src/forgel/live.py — review the worker loop and holding logic
- read_file: src/forgel/live.py — review the request completion code
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — final repository gate after engine, tests and documentation changes
- run: ['grep', '-n', '16 \\|16 recorded\\|one-proposal\\|per-file\\|every file', 'docs/engine-behaviour-audit.md'] — find stale counts or whole-proposal references in the delivery record
- run: ['grep', '-rn', 'one proposal\\|one decision\\|every file of the', 'README.md', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md', 'docs/program/commands.md', 'tests/e2e/README.md'] — confirm no whole-proposal wording remains in delivered docs
- run: ['grep', '-n', '-i', 'interrupt', 'docs/engine-behaviour.md', 'docs/program/commands.md', 'README.md'] — check interruption wording against the change
- read_file: src/forgel/live.py — review the proposal path once more
- read_file: tests/test_e2e.py — confirm the suite wiring does not assert the gate's check count
