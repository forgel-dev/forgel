# Agent Run: Release audit: On an engine at the declared minimum the session starts with no compatibility no

- Task: `20261202104018_release-audit-on-an-engine-at-the-declar`
- Status: `done`
- Repository: `code`
- Steps: 54
- Finished: 2026-12-02T12:17:34+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- When the session ends while a decision is still pending, the client sends no answer at all — the engine contract's 'leaving the proposal undecided' path — so the change can never be applied, rather than sending any decision the owner did not take.
- The audit observation was made on an installed 0.3.0 client; the live-action and diff/decision behaviours already exist in this repository, so the change adds the gate evidence the acceptance asks for and fixes the one gap that evidence exposed (ending the session during a pending decision).
- The declared minimum supported engine version is unchanged and stays inclusive; no warning was added at the minimum.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 54
- Estimated input tokens (all calls): 4149670
- Provider input/output tokens: 5240710 / 39478
- Provider cache hit/miss tokens: 5143936 / 96774
- Estimated prompt at the end: 102151 tokens
- State: not needed

## Specification (`docs/program/specs/20261202104018_release-audit-on-an-engine-at-the-declar.md`)

# Task Spec: Release audit: On an engine at the declared minimum the session starts with no compatibility no

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: On an engine at the declared minimum the session starts with no compatibility no |
| Project | — |
| Task | `20261202104018_release-audit-on-an-engine-at-the-declar` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T11:25:54+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release audit reports that the interactive session does not deliver two behaviours the release promises: an action is not shown while it is happening, and a proposed file change is presented without the change being shown as a diff and without the owner deciding on it inside the session. The audit observed this in a session started against an engine that reports exactly the declared minimum supported version, where the session started normally and without any compatibility warning. The owner therefore loses the live view of the agent's work and the confirm-before-apply guarantee that define the product as a Claude Code-level environment rather than a console wrapper.

**Outcome:** In a session running on an engine that reports exactly the declared minimum supported version, an action appears in the dialog as soon as the engine reports that it began, with what it acts on, and later carries the outcome of that same action instead of appearing twice; file changes reach the owner as a diff with distinguishable additions and removals and are applied only after the owner accepts the change inside the session, or are left unapplied when the owner rejects it; and the session stays open and usable while that decision is pending. Nothing about the support of an engine exactly at the declared minimum changes: the session still starts with no compatibility warning or refusal, and an engine one step below is still refused with an actionable message.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code at the 20/80 level, and not a console utility with a single ask-answer flow. The environment promises that the owner sees the agent's work as it happens and decides on file changes inside the session before they are applied, while the client stays a thin UI over the engine and the engine keeps the model, sandbox, QA, review and release behaviour.

## User Experience

The owner starts the client in a repository, writes a sentence, and watches the work unfold in the same screen: each action the agent performs appears the moment it begins, naming what it works on, and later settles into its outcome without repeating itself. When the agent wants to change files, the change arrives as a readable diff with visible additions and removals, and the owner accepts or rejects it right there in the dialog, without leaving the session, before anything is applied. While that decision is pending the dialog can still be scrolled and the input line still works. If the change cannot be displayed, the owner is told exactly which part could not be shown rather than being handed an incomplete change as if it were complete.

## Roadmap

—

## Goals

- Show every action in the session at the moment it begins, with what it acts on, and settle it into its reported outcome on the same entry.
- Show a proposed file change as a diff and require the owner's decision inside the session before anything is presented as applied.
- Keep the session open, the scrollback readable and the input line usable while a decision is pending.
- Keep an engine reporting exactly the declared minimum supported version fully usable, with no compatibility warning and no reduction of the session.

## Non-Goals

- Pixel-identical reproduction of Claude Code's screen or full feature parity beyond the agreed 20/80 slice.
- Changing the declared minimum supported engine version, lowering or raising the supported floor, or moving the boundary to hide the defect.
- Changing the engine's behaviour in this task; only the client's side of the interaction is in scope here.
- Moving model access, sandbox execution, independent QA, review, or release control into the client.
- Removing or changing the non-interactive parameterised command surface used by scripts.
- Reworking the terminal input layer, Markdown rendering or persisted conversation history beyond keeping them working in the presence of live actions and pending decisions.
- Assigning a version, writing release records, tagging or publishing.
- Repeating or reopening the cancelled machine-readable-failures work.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Forgel Code is reworked into a full interactive agent environment like Claude Code; the one-stream console utility is explicitly rejected. | D-008 — owner statement recorded in the project user-decision log. |
| — | The 20/80 requirement means a real slice of Claude Code functionality, not the roughly one percent delivered by earlier console iterations. | D-009 — owner statement recorded in the project user-decision log. |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies and context/history, and must not be a single-threaded input-output loop. | D-011 — owner statement recorded in the project user-decision log. |
| — | Forgel Code is a thin UI client over the Forgel engine; the parameterised engine command surface stays, and it is the chat mode that gets replaced. | D-012 — owner statement recorded in the project user-decision log. |
| — | The client lives in a second public repository in the same organisation as the engine, and imports nothing from the engine. | D-013 and D-014 — owner statements recorded in the project user-decision log. |
| — | The blocked Forgel Code release must be replanned, repeatedly if necessary, rather than left as one oversized task. | D-016 — owner statement recorded in the project user-decision log. |
| — | The Forgel engine may be changed in this release if that is required to deliver the Claude Code-level environment. | D-017 — owner statement recorded in the project user-decision log. |

## Functional Requirements

- **FR-1**: When the engine reports exactly the declared minimum supported version, the session starts normally: an ordinary session start is shown with no compatibility warning, no refusal and no interruption.
- **FR-2**: In a session started on an engine at the declared minimum, every interactive behaviour below is available unchanged; reaching the minimum never reduces what the session offers.
- **FR-3**: As soon as the engine reports that an action has begun, the session shows that action together with what it acts on, before that action's outcome is known.
- **FR-4**: When the outcome of a started action arrives, the session shows that outcome on the same action with the same target, so the dialog never presents one action twice.
- **FR-5**: Actions are shown in the order the engine reported them and stay readable in the scrollback for the rest of the session.
- **FR-6**: An action the engine reports once only is shown once as its final outcome, and the session never shows an action the engine did not report.
- **FR-7**: When the agent proposes changes to files, the session shows those changes as a diff in which added and removed lines are distinguishable, before anything is presented as applied.
- **FR-8**: The decision on that proposal is taken inside the session: the owner accepts or rejects without leaving the session and without sending anything else first.
- **FR-9**: Nothing is presented to the owner as applied until the owner has accepted inside the session and the engine has reported the outcome.
- **FR-10**: A rejected proposal is not presented as applied, and the same answer continues in the same session after the rejection.
- **FR-11**: A file whose change cannot be displayed is shown as a part of the proposal that could not be displayed, together with the reason the engine gave, is never presented as a complete change, and the decision is still requested.
- **FR-12**: A proposal that carries no file shows no diff and asks no decision.
- **FR-13**: While a decision is pending, the session stays open, the dialog scrollback stays readable and the input line stays usable; ending or interrupting the session at that point leaves nothing presented as applied.

## User Stories

- As the owner of the project I want each action the agent performs to appear in the dialog the moment it begins so that I can follow the work while it happens instead of reconstructing it afterwards.
- As the owner of the project I want file changes to reach me as a diff that I accept or reject inside the session so that nothing is applied before I have decided on it.
- As the owner of the project I want the session to keep working while a decision is pending so that I can read the earlier dialog and keep typing without losing the change under review.
- As the owner of the project I want an engine exactly at the declared minimum to work fully and without compatibility complaints so that the supported floor means what it says.

## Acceptance Criteria

- **AC-1**: Starting the session against an engine that reports exactly the declared minimum supported version succeeds: an ordinary session start is shown with no compatibility warning and no refusal, and a sentence sent in that session produces its answer in that session. — judged by the repository test gate.
- **AC-2**: An engine one version step below the declared minimum is still refused with a message naming the declared minimum and the next action, so the boundary did not move. — judged by the repository test gate.
- **AC-3**: During an answer, the first action appears in the dialog while that answer is still being produced and before the outcome of that action is known. — judged by the repository test gate.
- **AC-4**: When the outcome of that action arrives, the dialog shows the outcome on the same action with the same target, and the action is not listed a second time. — judged by the repository test gate.
- **AC-5**: With several actions reported during one answer, the dialog lists them in the order reported, and they remain readable in the scrollback after the answer ends. — judged by the repository test gate.
- **AC-6**: An action reported once only appears exactly once, as its final outcome, and no action appears in the dialog that the engine did not report. — judged by the repository test gate.
- **AC-7**: A proposed change to files appears as a diff in which added and removed lines are distinguishable, and no applied result is shown before it. — judged by the repository test gate.
- **AC-8**: Accepting the change inside the session is followed by the engine's outcome shown in the same session, without leaving it. — judged by the repository test gate.
- **AC-9**: Rejecting the change inside the session leaves it not presented as applied, and the answer continues in the same session. — judged by the repository test gate.
- **AC-10**: A file whose change cannot be displayed is shown as a part of the proposal that could not be displayed together with the engine's reason, is not counted as a complete change, and the decision is still requested. — judged by the repository test gate.
- **AC-11**: A proposal that carries no file shows no diff and asks no decision. — judged by the repository test gate.
- **AC-12**: While a decision is pending, the scrollback can be read and the input line stays usable, and ending the session at that point leaves nothing presented as applied. — judged by the repository test gate.

## Work Packages

### 1. The supported floor stays inclusive and unchanged
- When the engine reports exactly the declared minimum supported version, the session starts normally: an ordinary session start is shown with no compatibility warning, no refusal and no interruption.
- In a session started on an engine at the declared minimum, every interactive behaviour below is available unchanged; reaching the minimum never reduces what the session offers.
- Starting the session against an engine that reports exactly the declared minimum supported version succeeds: an ordinary session start is shown with no compatibility warning and no refusal, and a sentence sent in that session produces its answer in that session. — judged by the repository test gate.
- An engine one version step below the declared minimum is still refused with a message naming the declared minimum and the next action, so the boundary did not move. — judged by the repository test gate.

### 2. Actions shown as they begin and settled into their outcome
- As soon as the engine reports that an action has begun, the session shows that action together with what it acts on, before that action's outcome is known.
- When the outcome of a started action arrives, the session shows that outcome on the same action with the same target, so the dialog never presents one action twice.
- Actions are shown in the order the engine reported them and stay readable in the scrollback for the rest of the session.
- An action the engine reports once only is shown once as its final outcome, and the session never shows an action the engine did not report.
- During an answer, the first action appears in the dialog while that answer is still being produced and before the outcome of that action is known. — judged by the repository test gate.
- When the outcome of that action arrives, the dialog shows the outcome on the same action with the same target, and the action is not listed a second time. — judged by the repository test gate.
- With several actions reported during one answer, the dialog lists them in the order reported, and they remain readable in the scrollback after the answer ends. — judged by the repository test gate.
- An action reported once only appears exactly once, as its final outcome, and no action appears in the dialog that the engine did not report. — judged by the repository test gate.

### 3. Proposed file changes shown as a diff and decided inside the session
- When the agent proposes changes to files, the session shows those changes as a diff in which added and removed lines are distinguishable, before anything is presented as applied.
- The decision on that proposal is taken inside the session: the owner accepts or rejects without leaving the session and without sending anything else first.
- Nothing is presented to the owner as applied until the owner has accepted inside the session and the engine has reported the outcome.
- A proposed change to files appears as a diff in which added and removed lines are distinguishable, and no applied result is shown before it. — judged by the repository test gate.
- Accepting the change inside the session is followed by the engine's outcome shown in the same session, without leaving it. — judged by the repository test gate.
- Rejecting the change inside the session leaves it not presented as applied, and the answer continues in the same session. — judged by the repository test gate.

### 4. Incomplete or empty proposals stated honestly and the session kept usable
- A rejected proposal is not presented as applied, and the same answer continues in the same session after the rejection.
- A file whose change cannot be displayed is shown as a part of the proposal that could not be displayed, together with the reason the engine gave, is never presented as a complete change, and the decision is still requested.
- A proposal that carries no file shows no diff and asks no decision.
- While a decision is pending, the session stays open, the dialog scrollback stays readable and the input line stays usable; ending or interrupting the session at that point leaves nothing presented as applied.
- A file whose change cannot be displayed is shown as a part of the proposal that could not be displayed together with the engine's reason, is not counted as a complete change, and the decision is still requested. — judged by the repository test gate.
- A proposal that carries no file shows no diff and asks no decision. — judged by the repository test gate.
- While a decision is pending, the scrollback can be read and the input line stays usable, and ending the session at that point leaves nothing presented as applied. — judged by the repository test gate.

## Scope Boundaries

- Showing an action in the session at the moment the engine reports that it began, with what the action acts on.
- Settling a started action into its reported outcome on the same entry, without duplicating the action.
- Keeping actions in the order reported and readable in the scrollback.
- Showing a reported action exactly once when the engine reports it only once, and never inventing an action.
- Presenting a proposed file change as a diff with distinguishable additions and removals before anything is presented as applied.
- Taking the accept or reject decision inside the session and delivering it to the engine for that same request.
- Presenting a change as applied only after an in-session acceptance and a reported outcome.
- Continuing the same answer in the same session after a rejection.
- Marking a proposal part that cannot be displayed as not displayable, with the engine's reason, and never as a complete change.
- Showing no diff and asking nothing for a proposal that carries no file.
- Keeping the session open, the scrollback readable and the input line usable while a decision is pending.
- Keeping an engine reporting exactly the declared minimum supported version fully usable with no compatibility warning or refusal.
- Pixel-identical reproduction of Claude Code's screen or full feature parity beyond the agreed 20/80 slice.
- Changing the declared minimum supported engine version, lowering or raising the supported floor, or moving the boundary to hide the defect.
- Changing the engine's behaviour in this task; only the client's side of the interaction is in scope here.
- Moving model access, sandbox execution, independent QA, review, or release control into the client.
- Removing or changing the non-interactive parameterised command surface used by scripts.
- Reworking the terminal input layer, Markdown rendering or persisted conversation history beyond keeping them working in the presence of live actions and pending decisions.
- Assigning a version, writing release records, tagging or publishing.
- Repeating or reopening the cancelled machine-readable-failures work.

## Risks

- If the engine at the declared minimum does not report actions when they begin, or does not hold the request open for a proposal decision, the client cannot meet these requirements by itself and either the declared minimum or the engine must change; the task would then produce only a partial result.
- The audit finding was recorded without a person at a terminal actually holding the session, so the underlying gaps are inferred; the real defect may sit in a different part of the session than the reports suggest.
- If the session does not take in the engine's reports as they happen at all, the change is larger than a display fix.
- A judge of live terminal behaviour may settle nothing, as happened earlier in this release; the acceptance here is deliberately bounded to concrete session observations.
- Presenting a proposal as awaiting a decision may overlap with how the engine already reports its own confirmations, producing two confirmations for one change.
- Long answers with many actions and several proposals in flight may degrade the display or leave the input line unusable, which would contradict this task's own acceptance.
- Correcting the display while earlier findings remain open may leave the owner without a usable copy of the client even after the behaviour is right.

## Open Questions

- None.

## Assumptions

- The audit clause about an engine at the declared minimum is read as context that the floor is inclusive: the required behaviour is that such an engine starts the session with no compatibility warning and supports the full session, not that a warning is added there. No recorded release requirement promises a notice at the minimum, and an engine at the minimum is supported by definition; adding a warning there would be a false negative.
- The engine tells the session what happens during a request, including when an action begins and when it ends, or reports an action once only; therefore the required display can be produced without the engine changing.
- The engine keeps a request open after reporting a proposal, so the session can show the diff, ask for the decision and deliver the answer on that same request.
- Where the engine reports a change without waiting for an answer, the client's obligation is the one written here: it must not present a change as applied before the owner's in-session acceptance, and what it shows must match what the engine reported.
- The gap is in what the session shows and asks of the owner, not in the absence of a channel from the engine.
- Keeping the session open and usable while a decision is pending is compatible with the engine keeping that request open.

## Related Documents

- docs/engine-contract.md
- releases/0.4.0/observation.md

## Revision History

- 1.0.0 — initial specification of the release-audit finding: live action display and in-session confirm-before-apply on an engine at the declared minimum supported version.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages, removed implementation detail from the descriptive sections, and kept the specification free of test commands and automated checks.
- 1.2.0 — gave every work package an explicit title and restated the risks without process or runtime steps.


## Summary

Release-audit rework for the interactive session, against the recorded engine contract.

What was already in place and is now judged by the gate for the first time: the interactive session already reads the engine's request as events (a started action is shown with its target, settles in place on the same entry, and never duplicates), and a proposal of file changes is already shown as a per-file diff with distinguishable additions and removals and decided inside the session (accept/reject delivered as the answer to the same request; nothing presented as applied before that). The declared minimum supported engine version was already inclusive, with no compatibility notice at the minimum.

What was defective and is fixed: ending the session while a proposal waited for the decision did not end it. The session kept waiting for a decision it could no longer receive until the request timed out, then dropped the proposal without a word. The session's ending path now leaves such a proposal undecided — no answer is sent, so nothing is applied, and the waiting request is stopped instead of holding the session open — and states it with new wording in all four session languages (`decision_ended`). Cancelling and abandoning now share one path (`leave_undecided`).

Evidence added to the gate:
- `tests/test_minimum_engine.py`: the stand-in reports exactly the declared minimum and the client confirms it; an ordinary client start at the minimum answers a sentence with no compatibility notice, refusal or interruption; the full session (live action settled in place, diff shown, decision taken in-session, engine outcome shown) works unchanged at the minimum; one version step below the minimum is still refused naming the declared minimum and the install action.
- `tests/test_actions.py`: an action the engine reports once appears exactly once, as its final outcome, with its reported target and no invented entry.
- `tests/test_proposal.py`: ending the session while the decision waits is prompt, sends no answer, and presents nothing as applied.

Test gate: `python3 -m unittest discover -s tests` — 595 tests, OK (588 before, 7 added).

## Files Changed

- `forgel_code/interactive.py`
- `tests/test_actions.py`
- `tests/test_minimum_engine.py`
- `tests/test_proposal.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_minimum_engine", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_minimum_engine", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposal.EndingDuringDecisionTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_proposal.EndingDuringDecisionTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_proposal.EndingDuringDecisionTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposal", "tests.test_actions", "tests.test_minimum_engine", "tests.test_interactive", "tests.test_localization", "tests.test_session_stream", "tests.test_conversation", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_minimum_engine", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_minimum_engine", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
...................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 595 tests in 459.279s

OK

```

## Actions

- read_files: 4 file(s) — Understand the audit finding, engine contract and current session implementation.
- list_files — List client modules.
- read_files: 2 file(s) — Check minimum version and stream event handling.
- search_files: MIN_ENGINE_VERSION|compat\.|supported\(|numeric_version @ forgel_code — Find version gating in the client.
- bash: cd /Users/okalistratov/Documents/sites/code && python3 -m unittest discover -s tests 2>&1 | tail -20 — Establish the current test gate state.
- search_files: def _on_event|ACTION_STARTED|ACTION_DONE|deciding|def _decide|PROPOSAL @ forgel_code/interactive.py — Locate live action and decision handling in the session.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Establish the current test gate state.
- read_file: forgel_code/interactive.py — Read event handling for actions and proposals.
- read_file: forgel_code/screen.py — Understand screen blocks and rendering.
- read_file: tests/test_actions.py — Check existing action display test coverage.
- read_file: tests/test_proposal.py — Check existing proposal/decision test coverage.
- read_file: forgel_code/interactive.py — Read composition helpers for actions and proposals.
- read_file: forgel_code/interactive.py — Read the proposal decision flow.
- search_files: MIN_ENGINE_VERSION|0\.1\.0 @ tests — Find existing coverage of the declared minimum.
- search_files: def test_.*(live|while|before|outcome|once|order|scrollback) @ tests — Find live-action and ordering coverage.
- read_file: tests/stream_engine.py — Understand the streaming stand-in engine.
- search_files: minimum|outdated|startup_failure|engine_ready|FORGEL_STUB_VERSION @ tests/test_interactive.py — Check interactive session version coverage.
- search_files: def report_action @ forgel_code/screen.py — Inspect how a started action is settled in place.
- read_file: forgel_code/screen.py — Read action entry settlement and proposal composition.
- read_file: tests/test_actions.py — Review action tests for live display and scrollback coverage.
- read_file: tests/test_actions.py — Finish reviewing action tests.
- read_file: tests/test_proposal.py — Review proposal test coverage for diff and decision behaviours.
- read_file: tests/test_proposal.py — Read remaining proposal tests to find uncovered acceptance criteria.
- read_file: forgel_code/interactive.py — Read offer_proposal fully.
- read_file: forgel_code/interactive.py — Check session constructor and startup state handling.
- search_files: warn|older|too old|newer than @ forgel_code — Check for any compatibility warning path.
- search_files: class |def session|VERSION|stub @ tests/test_interactive.py — See how interactive tests stand up their engine.
- read_file: tests/test_interactive.py — Read the engine-trouble tests to see version coverage in the session.
- read_file: tests/test_interactive.py — Read interactive test harness and stub engine.
- search_files: def leave|def submit|def interrupt|leave_requested @ forgel_code/interactive.py — Find session control methods used in tests.
- read_file: forgel_code/interactive.py — Read leave, submit and interrupt handling.
- read_file: forgel_code/interactive.py — Read dispatch including decision keys and leave.
- search_files: LEAVE_WORDS|def resolve @ forgel_code/interactive.py — Check how a leave message is recognised.
- read_file: forgel_code/interactive.py — Read session constructor fields.
- write_file: tests/test_minimum_engine.py — Add the acceptance tests for a session on an engine at the declared minimum.
- run: ['python3', '-m', 'unittest', 'tests.test_minimum_engine', '-v'] — Run the new minimum-engine acceptance tests.
- edit_file: tests/test_minimum_engine.py — Point the version confirmation at the stand-in configured by the case.
- edit_file: tests/test_minimum_engine.py — Avoid evaluating the log content when the log does not exist.
- run: ['python3', '-m', 'unittest', 'tests.test_minimum_engine', '-v'] — Re-run the minimum-engine tests after the fixes.
- edit_file: tests/test_actions.py — Add the acceptance test for an action the engine reports only once.
- edit_file: tests/test_proposal.py — Add the acceptance test for ending the session while a decision is pending.
- run: ['python3', '-m', 'unittest', 'tests.test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome', '-v'] — Run the new single-report action test.
- run: ['python3', '-m', 'unittest', 'tests.test_proposal.EndingDuringDecisionTest', '-v'] — Run the new ending-during-decision test.
- read_file: forgel_code/interactive.py — Read the exact ending block before editing it.
- edit_file: forgel_code/interactive.py — Cancel a decision that can no longer be taken when the session ends.
- run: ['python3', '-m', 'unittest', 'tests.test_proposal.EndingDuringDecisionTest', '-v'] — Verify ending the session during a pending decision is prompt and applies nothing.
- read_file: forgel_code/terminal.py — Understand how end of input is detected for non-terminal input.
- read_file: tests/test_localization.py — Check the rules every session message must satisfy.
- search_files: MESSAGES @ tests — Find tests that constrain the session message table.
- read_file: tests/test_localization.py — Read the message table constraints.
- search_files: decision_cancelled|decision_hint|proposal_ @ tests/test_loc — Check wording-related assertions on decision messages.
- edit_file: forgel_code/interactive.py — Add the wording for a proposal left undecided because the session ended.
- edit_file: forgel_code/interactive.py — Share the undecided-proposal path between cancelling and ending.
- edit_file: None — Add the ending wait that abandons a decision the session can no longer take.
- edit_file: forgel_code/interactive.py — Add the ending wait that abandons a decision the session can no longer take.
- edit_file: forgel_code/interactive.py — Use the ending wait in the session loop's cleanup.
- read_file: forgel_code/interactive.py — Verify the edited ending block reads correctly.
- edit_file: tests/test_proposal.py — Expect the ending wording the session now uses.
- run: ['python3', '-m', 'unittest', 'tests.test_proposal.EndingDuringDecisionTest', '-v'] — Verify the session now ends promptly during a pending decision.
- run: ['python3', '-m', 'unittest', 'tests.test_proposal', 'tests.test_actions', 'tests.test_minimum_engine', 'tests.test_interactive', 'tests.test_localization', 'tests.test_session_stream', 'tests.test_conversation', '-v'] — Run the session, proposal, action and localization suites affected by the change.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the whole repository test gate.
- read_file: forgel_code/interactive.py — Review the refactored undecided-proposal path.
- read_file: forgel_code/interactive.py — Review the ending wait helper.
- edit_file: tests/test_minimum_engine.py — Separate applying the case environment from opening the session.
- edit_file: tests/test_minimum_engine.py — Use the environment helper in the version test.
- run: ['python3', '-m', 'unittest', 'tests.test_minimum_engine', '-v'] — Re-run the minimum-engine tests after the helper refactor.
- read_file: tests/test_minimum_engine.py — Final review of the minimum-engine acceptance tests.
- edit_file: tests/test_minimum_engine.py — Cover the ordinary client start against an engine at the declared minimum.
- run: ['python3', '-m', 'unittest', 'tests.test_minimum_engine', '-v'] — Run the extended minimum-engine tests.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Final run of the whole repository test gate.
