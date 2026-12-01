# Task Spec: Propose a session request's file changes and apply them only after confirmation

## Document Information

| Field | Value |
|-------|-------|
| Feature | Propose a session request's file changes and apply them only after confirmation |
| Project | — |
| Task | `20261201123012_propose-a-session-request-s-file-changes` |
| Plan | `20261201121303_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T12:30:12+00:00 |
| Source | Plan `20261201121303_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A request made in a session currently takes effect inside the engine without the owner ever seeing what it will do to the project's files. The client that is being built must be able to show the intended file changes inside the session and let the owner confirm or reject them there, and it can only do that if the engine produces such a reviewable proposal, holds the session open while the owner decides, applies the changes only on an explicit confirmation, and treats a rejection as an ordinary outcome. Without this, the client would have to invent diffs and confirmations of its own, which the split between client and engine forbids.

**Outcome:** A request made in a session that would change files produces, before anything is written, a proposal that shows every affected file and the content added and removed. The owner can read it inside the same session and explicitly confirm or reject it. Confirmation applies exactly what was shown and nothing else; rejection changes nothing and leaves the session usable for the next message. The engine keeps running the work and recording its result, and the session survives client restarts with the pending decision still readable and decidable.

## Product Intent

Forgel Code is a thin terminal client over the Forgel engine whose dialogue, tool/action display, file-change diffs, Markdown replies and history must reach Claude Code-level usefulness for the core daily loop (D-008, D-009, D-011). File changes being shown as diffs and confirmed inside the session is one of the core loop items, and the engine must supply the proposal and the decision so that the client only renders and forwards it (D-002, D-012). This release may change the engine where the client cannot deliver that behaviour alone (D-017).

## User Experience

The owner asks the agent for a change and is shown, in the same session, exactly which files the change would touch and what would be added and removed, with additions and removals distinguishable. Nothing in the project has changed yet. The owner can keep reading the dialogue, scroll back through earlier turns, and then either confirm or reject the proposal from the session. On confirmation the owner sees that exactly the shown change was carried out and the session continues with the next message. On rejection the owner sees that nothing was applied, treated as a normal answer rather than an error, and continues in the same conversation. If the owner restarts the client before deciding, the pending proposal is still there to read and decide.

## Roadmap

—

## Goals

- Make the engine present the file changes a session request intends to make, as a reviewable proposal, before anything is applied.
- Hold the session open while the owner decides, and apply the changes only on an explicit confirmation of exactly what was shown.
- Treat a rejection as a normal outcome that applies nothing and continues the session.
- Keep a pending proposal readable and decidable after a client restart.
- Preserve the split where the engine owns the work, the checks and the recorded result, and the client only renders and forwards the decision.

## Non-Goals

- Pixel-identical reproduction of any reference product's screen
- A minimal one-line console or single input-output flow
- Moving model access, sandbox execution, independent QA, review or release control into the client
- Removing the parameterized engine command surface used by scripts
- Terminal rendering, keyboard handling, streaming display or Markdown markup (separate tasks of this release)
- Per-file or partial confirmation inside one proposal
- Editing files directly from the session outside a presented proposal
- Replacing or duplicating the existing approval decisions the owner takes for staging and production
- Inventing requirements outside the owner's feature document, in particular the cancelled machine-readable-failure work

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Forgel Code must become a full interactive agent environment like Claude Code; the existing one-stream console is rejected. | D-008 in the project user-decision log |
| — | The 20/80 requirement means a real working slice of Claude Code functionality, not the roughly 1% delivered by earlier iterations. | D-009 |
| — | The dialog must show tool calls and actions, diffs, Markdown-highlighted replies and context/history, and must not be a single-threaded I/O loop. | D-011 (recorded request FR-7, AC-9) |
| — | Forgel Code is a thin UI client over the engine; model access, sandbox, independent QA, review and release approval stay in the engine and the client does not call the model or read project files itself. | D-002 and D-012 |
| — | The base parameterized command line stays in the engine; the client replaces the interactive chat mode. | D-003 |
| — | The engine may be changed in this release where required to deliver the Claude Code-level environment. | D-017 |
| — | The blocked release must be replanned into small, independently verifiable tasks rather than one oversized task. | D-016 |

## Functional Requirements

- **FR-1**: Package A — Proposal before any change. R1: When a request made in a session would change the project's files, the engine presents those intended changes as one reviewable proposal for review before any of them takes effect. R2: The proposal names every file it would affect and states for each whether the file is created, modified or deleted, together with the content that would be added and the content that would be removed, so that additions and removals are distinguishable. R3: The proposal is attached to the session and to the request it came from, states that it is awaiting the owner's decision, and one request produces at most one pending proposal. R4: While the proposal awaits a decision no part of it is applied and the request is not reported as done.
- **FR-2**: Package B — Decision and exact application. R5: The owner confirms or rejects a pending proposal from inside the same session, and a decision taken in one session is never silently repeated as a new decision by a later message. R6: On an explicit confirmation of the whole proposal the engine applies exactly the files and the content the proposal showed — no file, no addition and no removal outside it — and reports the request as done only after the shown change is in effect. R7: A proposal whose intended changes no longer match what the session would apply is not applied on confirmation; instead the owner is shown a fresh proposal for the same request and nothing from the outdated one takes effect. R8: A second decision on an already decided proposal changes nothing and does not apply the change twice; the owner sees the outcome already recorded.
- **FR-3**: Package C — Rejection, continuity and failure. R9: A rejection applies nothing, leaves the project's files as they were, is recorded as a normal outcome of the request rather than an error, and is visible to the owner in the same session. R10: After either decision the session stays open and usable for the next message, and a proposal still awaiting a decision remains readable and decidable inside the session after the client restarts and returns to the same conversation. R11: If applying a confirmed proposal fails, the engine keeps the session open, states in the session what failed and what the owner can do next, and never reports the request as done; the files left by the failed attempt are reported as they actually are.
- **FR-4**: Package D — Engine ownership. R12: The client's confirmation only expresses the owner's decision; running the work, applying the change, checking it and recording the accepted result stay with the engine, and no decision taken in a session lets the session write to the project other than through the confirmed proposal. R13: The parameterized command surface used by scripts keeps working as before, and the new proposal-and-confirmation behaviour is an addition that does not change the outcome a script gets from those commands.
- **FR-5**: Package E — Documentation of the behaviour. R14: The engine's behaviour documentation states the proposal-and-confirmation behaviour a client depends on: a proposal precedes application, confirmation applies exactly what was shown, rejection is a normal outcome, a pending proposal outlives a client restart, and a failed application keeps the session open. Documentation is text and is judged by reading.

## User Stories

- As the owner, I want to see exactly which files a request will change and what will be added and removed before it happens, so that nothing is written to my project without my agreement.
- As the owner, I want to confirm or reject the change from inside the same session, so that I stay in one conversation instead of switching tools.
- As the owner, I want a rejection to be an ordinary answer that leaves my files untouched and lets me continue, so that changing my mind costs nothing.
- As the owner, I want a pending change to still be there after I restart the client, so that I can decide later without losing the proposal.

## Acceptance Criteria

- **AC-1**: Package A — A1: A session request whose intent is to change files produces, before the project's files change, a presented proposal that names each affected file with its nature and shows the content added and removed distinguishably; judged by the repository test gate. A2: While the proposal is undecided, the project's files are unchanged and the request is not reported as done, and the session still shows its dialogue and can be read; judged by the repository test gate. A3: A request that only asks a question or reads state produces no proposal and behaves as before; judged by the repository test gate.
- **AC-2**: Package B — A4: An explicit confirmation of the whole proposal applies exactly the files, additions and removals that were shown, with nothing outside them, and the request is reported as done only then; judged by the repository test gate. A5: Confirming a proposal whose intended changes no longer match what the session would apply applies none of the outdated content and shows a fresh proposal for the same request; judged by the repository test gate. A6: A repeated decision on an already decided proposal leaves the project unchanged, applies nothing twice, and reports the outcome already recorded; judged by the repository test gate.
- **AC-3**: Package C — A7: A rejection changes no file, is reported as a normal outcome rather than an error, and the session accepts the next message; judged by the repository test gate. A8: A proposal left undecided before the client restarts is, after the restart returns to the same conversation, still readable and decidable, and its later confirmation applies the shown change; judged by the repository test gate. A9: An application failure after confirmation leaves the session open, states what failed and the next step, never reports the request as done and reports the files as they actually are; judged by the repository test gate. A10: The behaviour documentation states that a proposal precedes application, that confirmation applies exactly what was shown, that rejection is a normal outcome continuing the session, that a pending proposal survives a client restart, and that a failed application keeps the session open; judged by review.
- **AC-4**: Package D — A11: With a repository under observation, a scripted non-interactive command still produces its previous outcome while a session request now requires confirmation before any change; judged by the repository test gate. A12: No confirmation inside a session produces a write of project files beyond the confirmed proposal, and the applied result is recorded by the engine as its own work; judged by review of the behaviour and the recorded outcome of a scripted scenario.

## Work Packages

### 1. All requirements
- Package A — Proposal before any change. R1: When a request made in a session would change the project's files, the engine presents those intended changes as one reviewable proposal for review before any of them takes effect. R2: The proposal names every file it would affect and states for each whether the file is created, modified or deleted, together with the content that would be added and the content that would be removed, so that additions and removals are distinguishable. R3: The proposal is attached to the session and to the request it came from, states that it is awaiting the owner's decision, and one request produces at most one pending proposal. R4: While the proposal awaits a decision no part of it is applied and the request is not reported as done.
- Package B — Decision and exact application. R5: The owner confirms or rejects a pending proposal from inside the same session, and a decision taken in one session is never silently repeated as a new decision by a later message. R6: On an explicit confirmation of the whole proposal the engine applies exactly the files and the content the proposal showed — no file, no addition and no removal outside it — and reports the request as done only after the shown change is in effect. R7: A proposal whose intended changes no longer match what the session would apply is not applied on confirmation; instead the owner is shown a fresh proposal for the same request and nothing from the outdated one takes effect. R8: A second decision on an already decided proposal changes nothing and does not apply the change twice; the owner sees the outcome already recorded.
- Package C — Rejection, continuity and failure. R9: A rejection applies nothing, leaves the project's files as they were, is recorded as a normal outcome of the request rather than an error, and is visible to the owner in the same session. R10: After either decision the session stays open and usable for the next message, and a proposal still awaiting a decision remains readable and decidable inside the session after the client restarts and returns to the same conversation. R11: If applying a confirmed proposal fails, the engine keeps the session open, states in the session what failed and what the owner can do next, and never reports the request as done; the files left by the failed attempt are reported as they actually are.
- Package D — Engine ownership. R12: The client's confirmation only expresses the owner's decision; running the work, applying the change, checking it and recording the accepted result stay with the engine, and no decision taken in a session lets the session write to the project other than through the confirmed proposal. R13: The parameterized command surface used by scripts keeps working as before, and the new proposal-and-confirmation behaviour is an addition that does not change the outcome a script gets from those commands.
- Package E — Documentation of the behaviour. R14: The engine's behaviour documentation states the proposal-and-confirmation behaviour a client depends on: a proposal precedes application, confirmation applies exactly what was shown, rejection is a normal outcome, a pending proposal outlives a client restart, and a failed application keeps the session open. Documentation is text and is judged by reading.
- Package A — A1: A session request whose intent is to change files produces, before the project's files change, a presented proposal that names each affected file with its nature and shows the content added and removed distinguishably; judged by the repository test gate. A2: While the proposal is undecided, the project's files are unchanged and the request is not reported as done, and the session still shows its dialogue and can be read; judged by the repository test gate. A3: A request that only asks a question or reads state produces no proposal and behaves as before; judged by the repository test gate.
- Package B — A4: An explicit confirmation of the whole proposal applies exactly the files, additions and removals that were shown, with nothing outside them, and the request is reported as done only then; judged by the repository test gate. A5: Confirming a proposal whose intended changes no longer match what the session would apply applies none of the outdated content and shows a fresh proposal for the same request; judged by the repository test gate. A6: A repeated decision on an already decided proposal leaves the project unchanged, applies nothing twice, and reports the outcome already recorded; judged by the repository test gate.
- Package C — A7: A rejection changes no file, is reported as a normal outcome rather than an error, and the session accepts the next message; judged by the repository test gate. A8: A proposal left undecided before the client restarts is, after the restart returns to the same conversation, still readable and decidable, and its later confirmation applies the shown change; judged by the repository test gate. A9: An application failure after confirmation leaves the session open, states what failed and the next step, never reports the request as done and reports the files as they actually are; judged by the repository test gate. A10: The behaviour documentation states that a proposal precedes application, that confirmation applies exactly what was shown, that rejection is a normal outcome continuing the session, that a pending proposal survives a client restart, and that a failed application keeps the session open; judged by review.
- Package D — A11: With a repository under observation, a scripted non-interactive command still produces its previous outcome while a session request now requires confirmation before any change; judged by the repository test gate. A12: No confirmation inside a session produces a write of project files beyond the confirmed proposal, and the applied result is recorded by the engine as its own work; judged by review of the behaviour and the recorded outcome of a scripted scenario.

## Scope Boundaries

- Presenting the intended file changes of a session request as a reviewable proposal before anything is applied
- Confirming and rejecting a presented proposal from inside the same session
- Applying exactly the content shown in the proposal, and only after an explicit confirmation
- Treating rejection as a normal outcome that applies nothing and keeps the session going
- Keeping a pending proposal readable and decidable while the session is open and after a client restart
- Reporting an application failure without closing the session and without leaving a partially reported result
- Preserving the engine's ownership of running the work and recording its result
- Pixel-identical reproduction of any reference product's screen
- A minimal one-line console or single input-output flow
- Moving model access, sandbox execution, independent QA, review or release control into the client
- Removing the parameterized engine command surface used by scripts
- Terminal rendering, keyboard handling, streaming display or Markdown markup (separate tasks of this release)
- Per-file or partial confirmation inside one proposal
- Editing files directly from the session outside a presented proposal
- Replacing or duplicating the existing approval decisions the owner takes for staging and production
- Inventing requirements outside the owner's feature document, in particular the cancelled machine-readable-failure work

## Risks

- The central risk is shipping a confirmation that is decorative: the change takes effect before or without the owner's decision, or the shown diff is not what is applied.
- A client that renders diffs from its own reading of the repository would violate the thin-client split; the proposal must therefore be complete enough that the client only displays and forwards it.
- Coupling the new in-session decision to the existing release approval decisions could make one gate silently satisfy the other.
- Large proposals, many files or long conversations could degrade the session or lose the pending decision.
- A restart path that does not restore the pending proposal makes the durability requirement unmet in practice.
- A failed application can leave a mixed state; if it is reported as success, the owner is told the request is done when it is not.
- Scripts relying on the parameterized command surface could change behaviour unintentionally.
- Docum
- Acceptance evidence that depends on an unbounded reading of a large change set has blocked this release before; the criteria here must stay bounded and concrete.

## Open Questions

- None.

## Assumptions

- The release under discussion is the blocked Forgel Code release being replanned, not a new product.
- A session request is the free-text entry point a client submits on the owner's behalf; the durable session that remembers the selected project is the conversation this decision belongs to.
- One request yields one whole-proposal decision; per-file confirmation is treated as a later refinement and is out of scope here.
- The proposal lives with the engine's session record so that a client restart can show it again, since the client is stateless between calls.
- The existing engine confirmation for release gates is a different decision for a different purpose and is neither reused nor bypassed.
- Where a change cannot be expressed as file content (for example an action with no file effect), no proposal is required and existing behaviour stands.
- The engine already owns writing the work's result, so this task adds the decision that gates it rather than a new write path.
- The engine may be changed in this release to support the client, per the owner's decision.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification for the engine-side proposal and confirmation of a session request's file changes.
