# Task Spec: Verify Enter-to-send and no-project behaviour in the real-terminal gate

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify Enter-to-send and no-project behaviour in the real-terminal gate |
| Project | — |
| Task | `20261215165428_verify-enter-to-send-and-no-project-beha` |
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

The immediate Forgel Code defects are being repaired and the three named no-project scenarios failed in the audit of release 20261214184720470682, but the real-terminal end-to-end gate does not yet prove either repaired behaviour on the real installed client. Without that gate, Enter-to-send and the unfiltered no-project mode are trusted from unit-level checks only, and the three named scenarios stay unverified against a real terminal session.

**Outcome:** The real-terminal end-to-end gate drives the real Forgel Code client in a real terminal session against the locally running engine and proves that pressing Enter sends the typed message while pasting multi-line text only fills the input, and that the three named no-project scenarios pass. Any regression in either behaviour makes the gate fail. Every other scenario of the gate, the parameterized engine command surface and the two project modes stay unchanged, and no scenario is skipped, weakened or replaced by stand-in evidence.

## Product Intent

The owner's recorded intent is that Forgel Code must handle its own input correctly — Enter sends the typed message, pasted multi-line text only fills the input — and that the no-project mode, where every project's state is shown unfiltered while the session states that no project is set, is real behaviour proven in a real terminal rather than assumed. Real-terminal verification is mandatory and must fail on regression; stand-in verification is never accepted.

## User Experience

The owner launches the real Forgel Code client in a real terminal, types a message and presses Enter: the message is sent. The owner pastes multi-line text: it fills the input and is not sent. With no project set by the folder or a command, every project's own state appears unfiltered, the session states that no project is set and names no project of its own, and changes in either project's work appear for that project without hiding or dropping the other project's state. The same gate run shows all of this and turns red if it stops being true.

## Roadmap

—

## Goals

- Prove in the real-terminal gate that Enter sends the typed message and pasted multi-line text only fills the input on the real Forgel Code client.
- Repair and prove the three named no-project scenarios so they pass in a real terminal session and fail when filtering or message dropping returns.
- Keep the gate honest: real client interface, real terminal session, locally running engine, no stand-ins, no skipped or weakened scenarios.
- Leave the parameterized engine commands, the two project modes and all other scenarios unchanged.

## Non-Goals

- Changing Forgel Code's delivered project modes, slash-command behaviour, rendering, progress or question surfaces beyond the repaired behaviours verified here.
- Changing release-audit rules, the audit result format, auditor re-invocation, subagent diff splitting, recorded-question enforcement or failure-context truncation — these belong to other tasks or later releases.
- Removing or changing the parameterized engine command surface, or removing the old no-command interactive client (owned by another task).
- Modifying the Forgel Code client; this task's change is limited to the real-terminal gate, which consumes the delivered client as is.
- Skipping, weakening, deleting or rewriting a failing scenario instead of fixing what it checks.
- Replacing real terminal interaction with stand-ins, fake screens, simulated input or recorded transcripts.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-073: In Forgel Code, pressing Enter in the input window must send the typed message; the current failure to send is a defect to fix. | Owner's message 'Новые замечания в работу', item 1; docs/program/decisions.md |
| — | D-043: A pasted text with a line break must not send the message; it only fills the input. | Owner message 'New message, item 2'; docs/program/decisions.md |
| — | D-075: The three named no-project terminal end-to-end scenarios that failed in the audit of release 20261214184720470682 must be fixed. | Owner's message 'Новые замечания в работу', item 3; docs/program/decisions.md |
| — | D-047 and D-052: exactly two project modes — an explicitly set project (by command or from the folder), or no project where every daemon message is shown unfiltered; project inheritance from the engine is removed. | Owner message 'New message, item 4' and 'Вариант 1…'; docs/program/decisions.md |
| — | D-019, D-020, D-051, D-071 and D-112: real-terminal end-to-end verification is mandatory, must exercise the real product interface, must fail on regression, and never accepts stand-ins such as stubs, fake screens, simulated input or recorded transcripts as evidence. | Owner messages of 2026-12-02 and recorded decisions D-019, D-020, D-051, D-071, D-112; docs/program/decisions.md and FORGEL.md |
| — | D-003 and D-007: the parameterized engine command line stays in the engine and is the client's only entry point; it is not removed or changed by this task. | Owner accepted proposal, 2026-11-16; docs/program/decisions.md |

## Functional Requirements

- **FR-1**: [Enter sends, paste fills] Pressing Enter in Forgel Code's input window sends the typed message to the engine and the message appears as the owner's submitted message.
- **FR-2**: [Enter sends, paste fills] Pasting text that contains line breaks fills the input window without submitting any message.
- **FR-3**: [Enter sends, paste fills] Sending is triggered only by a real Enter key press; a line break arriving as part of pasted text never submits the input.
- **FR-4**: [Enter sends, paste fills] The real-terminal gate fails if Enter stops sending or if pasted multi-line text starts sending; it never passes, skips or downgrades those cases.
- **FR-5**: [No-project scenarios] With no project set by the folder or a command, the session states that no project is set and names no project of its own, while every project's own state is shown unfiltered.
- **FR-6**: [No-project scenarios] With no project set by the folder or a command, a change to one project's work appears for that project and leaves the other project's state in place.
- **FR-7**: [No-project scenarios] With no project set by the folder or a command, the other project's own change appears as well, so no project's message is hidden or dropped.
- **FR-8**: [No-project scenarios] The three no-project behaviours are exercised by the real-terminal gate on the real client session, and the gate fails when project filtering, project naming or message dropping returns.
- **FR-9**: [Gate integrity] Every behaviour this task verifies is exercised through the real client's terminal interface in a real terminal session against the locally running engine; stand-in evidence such as a stub, fake screen, simulated input or recorded transcript never counts.
- **FR-10**: [Gate integrity] A failure of any touched behaviour makes the gate fail; no scenario is skipped, marked as passed, weakened or removed.
- **FR-11**: [Gate integrity] Only the behaviours declared as touched are exercised for this task, while the full real-terminal gate remains runnable as a whole and untouched scenarios keep their current behaviour.
- **FR-12**: [Preservation] The parameterized engine commands, the two delivered project modes, slash-command behaviour and other client behaviour verified by the remaining scenarios stay unchanged.
- **FR-13**: [Preservation] The no-project mode stays as recorded: when neither the folder nor a command sets a project, every message arriving from the engine is shown unfiltered, and project inheritance from the engine is absent.

## User Stories

- As the owner, I want the real-terminal gate to prove that Enter sends my typed message in Forgel Code, so that the defect I reported is fixed and stays fixed.
- As the owner, I want the gate to prove that pasting multi-line text only fills the input, so that the fix does not regress the paste rule I decided.
- As the owner, I want the three no-project scenarios to pass in a real terminal run, so that the unfiltered no-project mode is demonstrated on the real client rather than assumed.
- As the owner, I want the gate to fail when either behaviour regresses, so that a green gate means real working behaviour and not a weakened check.

## Acceptance Criteria

- **AC-1**: [Enter sends, paste fills] A real-terminal run of the client shows a typed message submitted to the engine when Enter is pressed and visible as the owner's message.
- **AC-2**: [Enter sends, paste fills] In the same run, pasted multi-line text stays unsent in the input window and remains editable for later sending.
- **AC-3**: [Enter sends, paste fills] With Enter-to-send broken, or with pasted multi-line text triggering a send, the real-terminal gate reports failure rather than success or a skip.
- **AC-4**: [No-project scenarios] The first named no-project scenario shows the session stating that no project is set and naming no project of its own, while every project's own state appears unfiltered.
- **AC-5**: [No-project scenarios] The second and third named no-project scenarios show a change in one project's work appearing for that project with the other project's state left in place, and the other project's own change appearing too, with no project's message hidden or dropped.
- **AC-6**: [No-project scenarios] All three named no-project scenarios pass in the real-terminal run of the real client, and the gate fails if filtering, project naming or message dropping returns.
- **AC-7**: [Gate integrity] The gate's recorded run evidence shows a real terminal session of the real client with the locally running engine; stand-in evidence does not satisfy this criterion (judged by review of the run evidence).
- **AC-8**: [Gate integrity] No touched scenario is skipped or weakened, and a failing touched behaviour produces a gate failure.
- **AC-9**: [Preservation] Parameterized engine commands and the other real-terminal scenarios continue to behave as before, and the full real-terminal gate remains runnable.
- **AC-10**: [Preservation] No-project behaviour matches the recorded rule — unfiltered messages when no project is set by folder or command, with no inheritance from the engine.

## Work Packages

### 1. Enter-to-send and paste behaviour in the real-terminal gate
- [Enter sends, paste fills] Pressing Enter in Forgel Code's input window sends the typed message to the engine and the message appears as the owner's submitted message.
- [Enter sends, paste fills] Pasting text that contains line breaks fills the input window without submitting any message.
- [Enter sends, paste fills] Sending is triggered only by a real Enter key press; a line break arriving as part of pasted text never submits the input.
- [Enter sends, paste fills] The real-terminal gate fails if Enter stops sending or if pasted multi-line text starts sending; it never passes, skips or downgrades those cases.
- [Enter sends, paste fills] A real-terminal run of the client shows a typed message submitted to the engine when Enter is pressed and visible as the owner's message.
- [Enter sends, paste fills] In the same run, pasted multi-line text stays unsent in the input window and remains editable for later sending.
- [Enter sends, paste fills] With Enter-to-send broken, or with pasted multi-line text triggering a send, the real-terminal gate reports failure rather than success or a skip.

### 2. The three named no-project scenarios
- [No-project scenarios] With no project set by the folder or a command, the session states that no project is set and names no project of its own, while every project's own state is shown unfiltered.
- [No-project scenarios] With no project set by the folder or a command, a change to one project's work appears for that project and leaves the other project's state in place.
- [No-project scenarios] With no project set by the folder or a command, the other project's own change appears as well, so no project's message is hidden or dropped.
- [No-project scenarios] The three no-project behaviours are exercised by the real-terminal gate on the real client session, and the gate fails when project filtering, project naming or message dropping returns.
- [No-project scenarios] The first named no-project scenario shows the session stating that no project is set and naming no project of its own, while every project's own state appears unfiltered.
- [No-project scenarios] The second and third named no-project scenarios show a change in one project's work appearing for that project with the other project's state left in place, and the other project's own change appearing too, with no project's message hidden or dropped.
- [No-project scenarios] All three named no-project scenarios pass in the real-terminal run of the real client, and the gate fails if filtering, project naming or message dropping returns.

### 3. Gate integrity and preservation of existing behaviour
- [Gate integrity] Every behaviour this task verifies is exercised through the real client's terminal interface in a real terminal session against the locally running engine; stand-in evidence such as a stub, fake screen, simulated input or recorded transcript never counts.
- [Gate integrity] A failure of any touched behaviour makes the gate fail; no scenario is skipped, marked as passed, weakened or removed.
- [Gate integrity] Only the behaviours declared as touched are exercised for this task, while the full real-terminal gate remains runnable as a whole and untouched scenarios keep their current behaviour.
- [Preservation] The parameterized engine commands, the two delivered project modes, slash-command behaviour and other client behaviour verified by the remaining scenarios stay unchanged.
- [Preservation] The no-project mode stays as recorded: when neither the folder nor a command sets a project, every message arriving from the engine is shown unfiltered, and project inheritance from the engine is absent.
- [Gate integrity] The gate's recorded run evidence shows a real terminal session of the real client with the locally running engine; stand-in evidence does not satisfy this criterion (judged by review of the run evidence).
- [Gate integrity] No touched scenario is skipped or weakened, and a failing touched behaviour produces a gate failure.
- [Preservation] Parameterized engine commands and the other real-terminal scenarios continue to behave as before, and the full real-terminal gate remains runnable.
- [Preservation] No-project behaviour matches the recorded rule — unfiltered messages when no project is set by folder or command, with no inheritance from the engine.

## End-to-end Scope

—

## Scope Boundaries

- Make the real-terminal end-to-end gate exercise the real Forgel Code client for the Enter-to-send behaviour and for paste-multi-line-fills-only, with outcomes that fail on regression.
- Repair the three named no-project scenarios of the real-terminal gate so they pass against the real client and the real engine message stream, and fail when filtering or message dropping returns.
- Keep the gate driven through the real client terminal interface in a real terminal session on the full local stack, with the touched behaviours declared as affected and no skipped, weakened or stand-in evidence.
- Preserve the parameterized engine command surface, the two project modes, slash-command behaviour and all other real-terminal scenarios unchanged.
- Changing Forgel Code's delivered project modes, slash-command behaviour, rendering, progress or question surfaces beyond the repaired behaviours verified here.
- Changing release-audit rules, the audit result format, auditor re-invocation, subagent diff splitting, recorded-question enforcement or failure-context truncation — these belong to other tasks or later releases.
- Removing or changing the parameterized engine command surface, or removing the old no-command interactive client (owned by another task).
- Modifying the Forgel Code client; this task's change is limited to the real-terminal gate, which consumes the delivered client as is.
- Skipping, weakening, deleting or rewriting a failing scenario instead of fixing what it checks.
- Replacing real terminal interaction with stand-ins, fake screens, simulated input or recorded transcripts.

## Risks

- Terminal timing could make the real-terminal checks unreliable; checks must key on visible client output rather than fixed delays.
- An Enter-to-send check could pass vacuously if it only confirms that text appeared instead of confirming that the message was actually submitted to the engine.
- If the delivered client lacks the repairs, the gate fails — that is the intended signal, and the task must not pass by weakening the check.
- The no-project repair could be satisfied by relaxing what the scenarios accept instead of fixing the behaviour; review must reject that.
- Running only the narrowed coverage for this task leaves the rest of the gate to the release audit, so a regression elsewhere could escape this task's own run.

## Open Questions

- None.

## Assumptions

- The three named no-project checks are the failing ones from the audit of the named release; repairing them fixes the real-terminal verification of that behaviour without removing any check.
- The delivered Forgel Code client already carries the Enter-to-send and unfiltered no-project behaviour; this task's gate verifies it in a real terminal session rather than re-implementing client behaviour.
- The Enter-to-send behaviour is exercised within the gate's existing input coverage for multi-line typing and pasted text, and any needed check belongs to that coverage.
- The gate runs the real client against the locally running engine, so no external service is involved.
- The real-terminal coverage narrowed to for this task is the gate's input coverage for multi-line typing and pasted text plus its no-project coverage.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- tests/e2e/README.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — Initial specification for the task verifying Enter-to-send and no-project behaviour in the real-terminal gate.
- 1.1.0 — Grouped requirements and acceptance into work packages, removed implementation details from the behaviour fields, and kept the document functional.
