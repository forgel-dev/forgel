# Task Spec: Confirm a file change inside the request

## Document Information

| Field | Value |
|-------|-------|
| Feature | Confirm a file change inside the request |
| Project | — |
| Task | `20261130195813_confirm-a-file-change-inside-the-request` |
| Plan | `20261130194202_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T19:58:13+00:00 |
| Source | Plan `20261130194202_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A request that changes files applies those changes as it goes: the owner cannot see a change before it lands, cannot read it as a difference, and cannot refuse it. The engine has no way to hold a file change back, show it, wait for the owner's decision inside the same running request, apply it only when accepted, and then carry on. Because the client is a thin interface that never touches project files itself, the confirmation must live in the engine; until the engine can hold back and decide a change, an interface cannot present or confirm a difference.

**Outcome:** A request whose work the owner follows holds a file-changing action back, presents it as a readable difference of added and removed content with its target, waits for the owner's decision within the same running request, applies exactly the presented change when accepted, leaves every file byte-identical when refused, then continues from where it stopped and ends with its one closing answer, with the decision and its outcome recorded for that request. Every caller that does not follow the work keeps today's behaviour and today's single closing answer.

## Product Intent

Forgel Code must behave like an interactive agent environment in which file changes are presented and confirmed inside the interface rather than applied invisibly. The engine and the client stay one working pair; the client stays a thin interface that never reads, writes or checks project files, so the ability to hold a change, show it as a difference, and have the owner accept or refuse it before it is applied belongs to the engine.

## User Experience

While the agent works on a request the owner follows, the owner sees the change the agent wants to make as a difference in which added and removed content are distinguishable, together with the file it touches, and decides there and then: accept, and exactly that change is applied and the work continues; refuse, and nothing on disk changes and the work still continues. The session never appears silently stalled — it says it is waiting for a decision. The owner still gets one closing answer for the request, and can see afterwards which changes were accepted and which were refused.

## Roadmap

—

## Goals

- A file change can be held back, shown as a readable difference with its target, and decided by the owner inside the same running request.
- Acceptance applies exactly the presented change; refusal leaves every file byte-identical.
- The request continues after the decision and still ends with one closing answer that accounts for the outcome.
- The decision and its outcome are recorded with the request and readable afterwards.
- Callers that do not follow the work keep today's behaviour and today's single closing answer.

## Non-Goals

- The client's terminal screen, keyboard input, rendering of formatted text or session layout
- An editor that lets the owner rewrite the presented difference; the owner accepts or refuses it
- A permission or policy model, remembered approvals, per-target rules or role-based restrictions
- Re-releasing or re-versioning the engine beyond what this change requires
- Changing the closing answer of callers that do not follow the work
- Gating actions that do not change files, such as reading, searching and checking
- Gating changes the engine already refuses for its own reasons

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001 — the interactive client moves to a separate public repository in the same organisation as the engine. | User decision log D-001, 2026-11-16 21:14 |
| — | D-002 — the client is a thin interface over the engine's parameterised operations; it does not call the model, read project files or run checks itself. Model access, the sandbox, independent verification, review and release approval stay in the engine. | User decision log D-002, 2026-11-16 18:31 |
| — | D-003 — the base parameterised operation surface stays in the engine; the separate client replaces the interactive chat mode. | User decision log D-003, 2026-11-16 18:31 |
| — | D-004 — the client's working name is Forgel Code; it follows a Pareto 20/80 scope and imports nothing from the engine. | User decision log D-004, 2026-11-16 18:34 |
| — | D-007 — one free-text entry point stays the only free-form way into the engine; every client-facing operation is parameterised and returns an optional single machine-readable result; the active project is an engine-side session with a default key. | User decision log D-007, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: A file-changing action of a request whose work the owner follows is not written before a decision; it is first presented as a readable difference with distinguishable added and removed content and an identifiable target file.
- **FR-2**: The presented difference is complete enough for the owner to decide from it alone, without inspecting the working copy.
- **FR-3**: Creating a file, modifying a file and deleting a file are each presented and decided as a change; replacing a file's content is presented as removed and added content.
- **FR-4**: While a presented change awaits a decision the request does not finish and no further file-changing action of that request is written.
- **FR-5**: The owner's acceptance or refusal is delivered into the same running request, which reports that it is waiting for that decision for as long as it does rather than appearing stalled or finished.
- **FR-6**: Acceptance applies exactly the change that was presented and nothing else, so the content on disk after acceptance matches the presented added content and the presented removed content is gone.
- **FR-7**: A decision that does not correspond to the change currently awaiting a decision is refused and applies nothing; that change remains awaiting or is reported as not applied, never applied on a mismatched decision.
- **FR-8**: Refusal leaves every file byte-identical to its state before the change was presented, including files that would have been created, modified or deleted.
- **FR-9**: After a decision — accepted or refused — the request continues from the point where it stopped, without redoing the work already done and without presenting the same change a second time.
- **FR-10**: The request still ends with one closing answer whether the change was accepted or refused, and that closing answer accounts for what happened to the change.
- **FR-11**: If the content of the target file changed after the difference was presented, acceptance does not overwrite the newer content; the owner is told the presented change no longer applies and the request continues with that outcome recorded.
- **FR-12**: For every request, the change that was presented, its target, the decision and the resulting outcome — applied, refused or not applied — are recorded with that request and readable afterwards.
- **FR-13**: A change that ends without a decision is recorded as not applied, and no file it would have touched is left changed by it.
- **FR-14**: A caller that does not ask to follow the work sees today's behaviour: its file-changing actions are written as today, it is asked for no decision, and it receives the same single closing answer it receives today.
- **FR-15**: A caller that does not ask to follow the work can never be left waiting for a decision, and its closing answer never depends on a decision nobody was asked for.
- **FR-16**: When several file-changing actions happen in one followed request, each is presented and decided in the order the agent performs them, and a long request with many changes stays usable rather than presenting them all at once.
- **FR-17**: If the caller following the work stops before deciding, the presented change is not applied, the files stay as they were, and that request is recorded with the change as not applied.

## User Stories

- As the owner, I want to see the change the agent wants to make as a difference with its target before it is applied, so that nothing lands on disk without my knowing.
- As the owner, I want to accept or refuse that change inside the same running request, so that the work continues instead of starting over.
- As the owner, I want a refused change to leave my files exactly as they were, so that refusing is always safe.
- As the owner, I want to see afterwards which changes were accepted and which were refused, so that I can trust what the request did.
- As a caller that runs requests without following the work, I want today's behaviour and today's single closing answer, so that automation never hangs on a decision I was never asked for.

## Acceptance Criteria

- **AC-1**: In a followed request whose agent changes a file, the difference appears with its target and the added and removed content while the file on disk still holds its previous content.
- **AC-2**: A creation and a deletion each appear as a change in the same readable form, and before the decision the new file does not exist and the old file is still present.
- **AC-3**: After acceptance the file's content matches the presented added content, the presented removed content is absent, and no other file changed.
- **AC-4**: While the change awaits a decision the request reports that it is waiting, and a decision aimed at a different change applies nothing and is refused.
- **AC-5**: After refusal every file is byte-identical to its state before the change was presented, the same change is not presented again, and the request ends with one closing answer that accounts for the refusal.
- **AC-6**: When the target file changes between presentation and acceptance, acceptance does not overwrite the newer content, the owner is told the change no longer applies, and the request continues.
- **AC-7**: Afterwards the request shows each presented change with its target and whether it was applied, refused or not applied, including a change left undecided when the followed request ended before deciding.
- **AC-8**: A caller that does not follow the work has its file changes applied as today, is asked nothing, is never left waiting, and receives the answer it receives today.
- **AC-9**: A followed request with several changes presents and decides them one at a time in the order performed, and a request stopped before deciding leaves the files untouched and records the change as not applied.
- **AC-10**: Reading the recorded behaviour of a followed request shows a proposal-then-decision pattern on file changes rather than silent application, and what the engine provides is enough for a thin interface to present and confirm such a change inside itself.

## Work Packages

### 1. Hold a change back and show it as a difference
- A file-changing action of a request whose work the owner follows is not written before a decision; it is first presented as a readable difference with distinguishable added and removed content and an identifiable target file.
- The presented difference is complete enough for the owner to decide from it alone, without inspecting the working copy.
- Creating a file, modifying a file and deleting a file are each presented and decided as a change; replacing a file's content is presented as removed and added content.
- While a presented change awaits a decision the request does not finish and no further file-changing action of that request is written.
- In a followed request whose agent changes a file, the difference appears with its target and the added and removed content while the file on disk still holds its previous content.
- A creation and a deletion each appear as a change in the same readable form, and before the decision the new file does not exist and the old file is still present.

### 2. Decide the change inside the same running request
- The owner's acceptance or refusal is delivered into the same running request, which reports that it is waiting for that decision for as long as it does rather than appearing stalled or finished.
- Acceptance applies exactly the change that was presented and nothing else, so the content on disk after acceptance matches the presented added content and the presented removed content is gone.
- A decision that does not correspond to the change currently awaiting a decision is refused and applies nothing; that change remains awaiting or is reported as not applied, never applied on a mismatched decision.
- After acceptance the file's content matches the presented added content, the presented removed content is absent, and no other file changed.
- While the change awaits a decision the request reports that it is waiting, and a decision aimed at a different change applies nothing and is refused.

### 3. Refuse safely and continue the request
- Refusal leaves every file byte-identical to its state before the change was presented, including files that would have been created, modified or deleted.
- After a decision — accepted or refused — the request continues from the point where it stopped, without redoing the work already done and without presenting the same change a second time.
- The request still ends with one closing answer whether the change was accepted or refused, and that closing answer accounts for what happened to the change.
- After refusal every file is byte-identical to its state before the change was presented, the same change is not presented again, and the request ends with one closing answer that accounts for the refusal.

### 4. Protect newer content and record the outcome
- If the content of the target file changed after the difference was presented, acceptance does not overwrite the newer content; the owner is told the presented change no longer applies and the request continues with that outcome recorded.
- For every request, the change that was presented, its target, the decision and the resulting outcome — applied, refused or not applied — are recorded with that request and readable afterwards.
- A change that ends without a decision is recorded as not applied, and no file it would have touched is left changed by it.
- When the target file changes between presentation and acceptance, acceptance does not overwrite the newer content, the owner is told the change no longer applies, and the request continues.
- Afterwards the request shows each presented change with its target and whether it was applied, refused or not applied, including a change left undecided when the followed request ended before deciding.

### 5. Keep every caller that does not follow the work unchanged
- A caller that does not ask to follow the work sees today's behaviour: its file-changing actions are written as today, it is asked for no decision, and it receives the same single closing answer it receives today.
- A caller that does not ask to follow the work can never be left waiting for a decision, and its closing answer never depends on a decision nobody was asked for.
- A caller that does not follow the work has its file changes applied as today, is asked nothing, is never left waiting, and receives the answer it receives today.

### 6. Order, early ending and the overall shape of the behaviour
- When several file-changing actions happen in one followed request, each is presented and decided in the order the agent performs them, and a long request with many changes stays usable rather than presenting them all at once.
- If the caller following the work stops before deciding, the presented change is not applied, the files stay as they were, and that request is recorded with the change as not applied.
- A followed request with several changes presents and decides them one at a time in the order performed, and a request stopped before deciding leaves the files untouched and records the change as not applied.
- Reading the recorded behaviour of a followed request shows a proposal-then-decision pattern on file changes rather than silent application, and what the engine provides is enough for a thin interface to present and confirm such a change inside itself.

## Scope Boundaries

- Holding a file-changing action of a request back before anything is written
- Presenting the held-back change as a readable difference of added and removed content with its target
- Waiting for the owner's decision inside the same running request and showing that the request is waiting
- Applying exactly the presented change on acceptance and applying nothing on refusal
- Continuing the same request after the decision and ending it with its closing answer
- Recording, per request, which change was presented and whether it was accepted, refused or not applied
- Leaving actions that do not change files undecided so the request does not stall on them
- Protecting newer file content when the target changed after the difference was presented
- Keeping today's behaviour and today's closing answer for callers that do not follow the work
- The client's terminal screen, keyboard input, rendering of formatted text or session layout
- An editor that lets the owner rewrite the presented difference; the owner accepts or refuses it
- A permission or policy model, remembered approvals, per-target rules or role-based restrictions
- Re-releasing or re-versioning the engine beyond what this change requires
- Changing the closing answer of callers that do not follow the work
- Gating actions that do not change files, such as reading, searching and checking
- Gating changes the engine already refuses for its own reasons

## Risks

- The engine may treat a request as a closed unit that ends without waiting; holding it open for a decision is a real change of shape and must not leak into callers that do not follow the work.
- If holding a change back leaked to a caller that does not follow the work, that caller would wait for a decision nobody was ever asked for.
- Accepting against content that moved after presentation can silently overwrite newer work; without the protection requirement this is data loss.
- Presenting a whole large difference, or many changes at once, can make a followed request unusable; order and volume are a real risk, not cosmetics.
- The interface side is out of reach for this task; if what the engine provides does not make the target, the difference and the outcome clear enough, a thin interface cannot present or confirm the change and the milestone feature fails while this task passes.
- Recording the outcome on the request's own account may end up as a second account of a decision the engine already records.
- A change left undecided when a followed caller disappears must not become an implicit acceptance or refusal attributed to the owner.
- The recorded request names no confirmation channel between the engine and a following caller; the shape of that channel is left to the developer and may mismatch the interface work that depends on it.

## Open Questions

- None.

## Assumptions

- A caller either follows the work of a request or does not; following is what makes a decision possible, and the interactive client always follows.
- A caller that does not follow the work keeps exactly today's behaviour, including applying file changes without a decision, because it has no channel in which to decide.
- The decision is accept or refuse only; the owner cannot edit the presented difference, which keeps the client a thin interface.
- File-changing actions are creations, modifications, deletions and content replacements; reading, searching and checking are not gated.
- When the target content moved after presentation, protecting it and telling the owner is preferable to overwriting it.
- The recorded outcome belongs to the request's own account, which the existing reporting already covers.
- A change left undecided at the end of a followed request counts as not applied rather than as implicit acceptance.
- Resemblance to a mature terminal agent product means the behaviour described here, not a copy of that product's permission model.

## Related Documents

- PLAN.md
- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification for holding a file change back, presenting it as a difference, deciding it inside the same running request, applying only on acceptance, leaving files untouched on refusal, continuing with the outcome recorded, and keeping today's single closing answer for callers that do not follow the work.
- 1.1.0 — 2026-11-30 — Grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions.
- 1.2.0 — 2026-11-30 — Gave every work package a title and a short description so no package is unnamed.
- 1.3.0 — 2026-11-30 — Removed implementation detail from the constraints: the language rule now speaks of project documents and artefacts, and the task-scope rule speaks of one change inside the repository that depends on nothing performed outside it.
