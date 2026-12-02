# Task Spec: Release audit: The owner cannot see a short recorded observation of a fresh installed client in

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner cannot see a short recorded observation of a fresh installed client in |
| Project | — |
| Task | `20261202071007_release-audit-the-owner-cannot-see-a-sho` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T10:10:14+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release audit found that nothing the owner can look at shows the delivered interactive client actually working. The behaviours the milestone is judged by — an answer arriving while typing remains possible, actions and diffs shown and decided inside the session, markdown rendered, and the same conversation continuing after a restart — exist only as claims inside internal checks and the engine's own gate. The owner has no short, honest record of one real session with an installed client, so the release cannot be judged on the behaviour it promises.

**Outcome:** One short, human-readable record of a single session exists where a freshly installed copy of the client was used in a working project against an engine that actually answered, and that record shows, in that one session, an answer arriving while the owner kept typing, the agent's actions in order, a file change as a diff decided inside the session, a markdown reply rendered as marked-up text, and the earlier conversation visible and continued after a client restart. The record states its conditions, claims nothing it did not observe, and is reachable from the materials of the release in progress. Client behaviour and the existing automated verification are unchanged.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, comparable to Claude Code at the 20/80 level, not a console wrapper around one ask-answer flow. The owner has repeatedly rejected deliverables that exist only as internal claims: the result must be something the owner can see and judge. The client stays a thin user interface; the engine remains the execution harness.

## User Experience

The owner opens the materials of the release in progress, follows one lead, and reads a few-minute record of one session. In it the owner sees a freshly installed client used in a real project with an engine answering: an answer appearing while the owner keeps typing and the typed message being taken, the actions the agent performed in order with what each acted on and how it ended, a file change shown as a diff and accepted or refused inside the session, a reply rendered as marked-up markdown, and, after the client is restarted, the earlier conversation still there and continued in the same context. Where something did not appear as expected, the record says so instead of smoothing it over.

## Roadmap

—

## Goals

- Give the owner one short, honest, readable observation of a freshly installed client working as an interactive agent environment in a real project.
- Demonstrate inside that single record: an answer arriving while typing remains possible, ordered actions with target and result, a diff decided inside the session, rendered markdown, and continuation of the same conversation after a restart.
- Close the release-audit finding that these behaviours were only inferred from internal checks.
- Leave client behaviour, the engine and the existing automated verification untouched.

## Non-Goals

- Changing client behaviour, adding or altering interactive features, or reworking the terminal interface.
- Changing the engine, its command surface, or its version compatibility behaviour.
- Publishing, tagging, releasing or deploying anything; version assignment and publication belong to the release process.
- A pixel-identical reproduction of another product's screen; the record shows behaviour, not visual cloning.
- Adding any automated check that reads documentation, or any assertion over documentation text.
- Removing, skipping or weakening existing automated verification.
- Reproducing the previously cancelled machine-readable-failures work.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Rework Forgel Code into a full interactive agent environment like Claude Code; the existing console utility with one input-output stream is explicitly rejected. | D-008 — owner: 'Сейчас `forgel-code` это просто консольная утилита с вводом. Это не то что планировалось изначально: должна быть полноценная интерактивная агентская среда по типу Claude Code.' |
| — | The 20/80 requirement means a real working slice of Claude Code functionality, not the roughly 1% delivered by earlier console iterations. | D-009 — owner: 'ИСХОДНОЕ ТРЕБОВАНИЕ БЫЛО ФУНКЦИОНАЛ CLAUDE CODE ПО ПАРЕТО-ПРИНЦИПУ 20/80 - НИ РАЗУ ОНО НЕ БЫЛО УДОВЛЕТВОРЕНО...' |
| — | The client must provide non-linear input and output, keyboard handling such as arrows, unlimited input length and markdown highlighting. | D-010 — owner statement recorded in the decision log |
| — | The agent dialog must show tool calls and actions, diffs, markdown-highlighted replies and context and history, and must not be a single-threaded input-output loop. | D-011 — owner statement recorded in the decision log |
| — | Forgel Code is a thin user interface over the Forgel engine; the parameterized engine surface remains and the chat mode is what gets replaced. | D-002 and D-012 — owner statements recorded in the decision log |
| — | The client lives alongside the engine, in the second public product of the same owner organisation. | D-005 and D-013 — owner statements recorded in the decision log |
| — | The blocked Forgel Code release must be replanned repeatedly if necessary rather than left as one oversized task. | D-016 — owner repeated 'Перепланируй релиз' |
| — | The Forgel engine may be changed in this release if required; it is not required for this task, so the engine is left alone. | D-017 — owner: 'Да можешь менять движок в этом релизе если это требуется' |
| — | The invented machine-readable-failures work is cancelled and is not part of this milestone. | D-015 — owner cancellation recorded in the decision log |

## Functional Requirements

- **FR-1**: The materials of the release in progress carry one short, human-readable record of a single observation session.
- **FR-2**: The observation is made with a copy of the client installed for ordinary use rather than a development copy, in a working project, in an ordinary terminal, against an engine that actually answers.
- **FR-3**: The record states the conditions of the observation — installed copy, working project, engine answering, ordinary terminal — and says nothing about the machine beyond what a reader needs to judge it.
- **FR-4**: The record is short enough to read in a few minutes and is organised so that each demonstrated behaviour is easy to locate.
- **FR-5**: The record shows an answer arriving while the input line remained usable, and a further message typed during that answer being accepted in the same session.
- **FR-6**: In the same session, the record shows the actions the agent performed in the order they occurred, each with what it acted on and how it ended.
- **FR-7**: In the same session, the record shows a file change as a diff whose added and removed content are distinguishable, and shows the decision to keep or refuse that change being taken inside the session.
- **FR-8**: In the same session, the record shows a reply rendered as marked-up text with a heading, a list, emphasis, inline code, a code block, a table and a quote, rather than as raw characters.
- **FR-9**: The record shows that after the client was restarted the earlier conversation was visible, and that a new message continued that same conversation with its earlier context.
- **FR-10**: The record reports what was observed and not what was expected: behaviour that did not appear or that deviated is stated explicitly, and no behaviour that failed is presented as working.
- **FR-11**: If the observation could not be made, the record says so plainly and claims no behaviour, and the gap is reported rather than filled from internal checks.
- **FR-12**: The owner-facing instructions for starting and using the client stay consistent with what the record shows; that text is settled by reading it.
- **FR-13**: The client's behaviour is unchanged, and no existing automated verification is removed, skipped or weakened.

## User Stories

- As the owner, I want one short record of a real session with an installed client so that I can see the promised interactive behaviour instead of being told about it.
- As the owner, I want that record to show, in one session, an answer arriving while I keep typing, the agent's actions and a change decided inside the session, a rendered markdown reply, and my conversation continuing after a restart, so that I can judge the 20/80 benchmark myself.
- As the owner, I want the record to say plainly what did not work, so that I am never again handed a claim that turns out to be inferred from internal checks.

## Acceptance Criteria

- **AC-1**: A reader of the materials of the release in progress finds one short record of a single session in which an installed copy of the client was used in a working project against an engine that actually answered, and the record states those conditions.
- **AC-2**: The whole record reads in a few minutes and each required behaviour is easy to locate within it.
- **AC-3**: The record shows an answer arriving while the input line stayed usable, and a message typed during that answer being accepted in the same session.
- **AC-4**: The record shows the agent's actions in the order they occurred, each with what it acted on and how it ended.
- **AC-5**: The record shows a file change as a diff with distinguishable additions and removals, and the decision on that change taken inside the session.
- **AC-6**: The record shows a reply rendered as marked-up text, and after a client restart the earlier conversation visible and continued in the same context.
- **AC-7**: Nothing in the record presents an unobserved or failed behaviour as working, and where the observation could not be made the record says so and claims no behaviour.
- **AC-8**: The owner-facing instructions for starting and using the client read consistently with the record, and no automated check that reads documentation was added.
- **AC-9**: All existing automated verification still passes, and none of it was removed, skipped or weakened.

## Work Packages

### 1. A recorded observation made with an installed client
- The materials of the release in progress carry one short, human-readable record of a single observation session.
- The observation is made with a copy of the client installed for ordinary use rather than a development copy, in a working project, in an ordinary terminal, against an engine that actually answers.
- The record states the conditions of the observation — installed copy, working project, engine answering, ordinary terminal — and says nothing about the machine beyond what a reader needs to judge it.
- The record is short enough to read in a few minutes and is organised so that each demonstrated behaviour is easy to locate.
- A reader of the materials of the release in progress finds one short record of a single session in which an installed copy of the client was used in a working project against an engine that actually answered, and the record states those conditions.
- The whole record reads in a few minutes and each required behaviour is easy to locate within it.

### 2. An answer that arrives while the owner keeps typing
- The record shows an answer arriving while the input line remained usable, and a further message typed during that answer being accepted in the same session.
- The record shows an answer arriving while the input line stayed usable, and a message typed during that answer being accepted in the same session.

### 3. Visible agent actions and in-session decisions on changes
- In the same session, the record shows the actions the agent performed in the order they occurred, each with what it acted on and how it ended.
- In the same session, the record shows a file change as a diff whose added and removed content are distinguishable, and shows the decision to keep or refuse that change being taken inside the session.
- The record shows the agent's actions in the order they occurred, each with what it acted on and how it ended.
- The record shows a file change as a diff with distinguishable additions and removals, and the decision on that change taken inside the session.

### 4. Marked-up replies and a conversation that survives a restart
- In the same session, the record shows a reply rendered as marked-up text with a heading, a list, emphasis, inline code, a code block, a table and a quote, rather than as raw characters.
- The record shows that after the client was restarted the earlier conversation was visible, and that a new message continued that same conversation with its earlier context.
- The record shows a reply rendered as marked-up text, and after a client restart the earlier conversation visible and continued in the same context.

### 5. Honest reporting, consistent instructions and untouched behaviour
- The record reports what was observed and not what was expected: behaviour that did not appear or that deviated is stated explicitly, and no behaviour that failed is presented as working.
- If the observation could not be made, the record says so plainly and claims no behaviour, and the gap is reported rather than filled from internal checks.
- The owner-facing instructions for starting and using the client stay consistent with what the record shows; that text is settled by reading it.
- The client's behaviour is unchanged, and no existing automated verification is removed, skipped or weakened.
- Nothing in the record presents an unobserved or failed behaviour as working, and where the observation could not be made the record says so and claims no behaviour.
- The owner-facing instructions for starting and using the client read consistently with the record, and no automated check that reads documentation was added.
- All existing automated verification still passes, and none of it was removed, skipped or weakened.

## Scope Boundaries

- One recorded observation of a single session with a freshly installed copy of the client used in a working project against an engine that answers.
- The record demonstrates, in that one session, streaming answers with typing still possible, ordered actions with target and result, a diff decided inside the session, rendered markdown, and continuation of the same conversation after a restart.
- The record states the conditions of the observation and reports honestly anything that did not appear or deviated.
- The record is short and reachable from the materials of the release in progress.
- Keeping the owner-facing instructions for starting and using the client consistent with the record, with that text judged by reading it.
- Changing client behaviour, adding or altering interactive features, or reworking the terminal interface.
- Changing the engine, its command surface, or its version compatibility behaviour.
- Publishing, tagging, releasing or deploying anything; version assignment and publication belong to the release process.
- A pixel-identical reproduction of another product's screen; the record shows behaviour, not visual cloning.
- Adding any automated check that reads documentation, or any assertion over documentation text.
- Removing, skipping or weakening existing automated verification.
- Reproducing the previously cancelled machine-readable-failures work.

## Risks

- The central risk is repeating the failure this task exists to fix: producing another internal claim, or a record assembled from expectations and internal checks instead of a session actually run.
- No engine may be reachable where the observation is made, in which case the honest result is a record stating the observation could not be made and the release-audit gap stays open; the record must never be filled with simulation.
- An interactive terminal session may be hard to drive where the work runs; substituting a non-interactive run would leave streaming, typing during an answer, in-session decisions and restart continuation undemonstrated.
- The record could grow long and detailed enough to re-create the earlier failure where judging evidence exhausted the inspection it was given; brevity is a requirement, not a preference.
- A record that truthfully shows one behaviour failing may still block the release; that is preferable to a fabricated pass but should be expected.
- Continuing the same conversation after a restart depends on the session state surviving restarts; if it does not, the record exposes a real defect that this task does not fix.
- Existing owner-facing instructions may already promise behaviour the record shows differently, which turns this into a correction of that text rather than only a recording task.
- A cancelled earlier release of the same product and old blocked audit work can keep the release process looping even after this record exists.

## Open Questions

- None.

## Assumptions

- The established release materials of the release in progress are the natural home for such an observation, so the record is placed there rather than in a new top-level area.
- An answering engine is available in the environment where the observation is made; if it is not, the honest 'could not be observed' record is the acceptable outcome and the gap is reported, not hidden.
- A short written walkthrough is enough to be 'recorded'; a video or images are neither required nor forbidden.
- Where a file change needs a decision, the engine's existing confirmation step is surfaced inside the session rather than duplicated by the client.
- The owner-facing instructions for starting and using the client are the only documentation that must stay consistent with the record.
- The record describes one session only; it is not a test plan and not a regression report.
- The record is judged by reading it, so it avoids detail a reader cannot settle from the text alone.

## Related Documents

- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for the release-audit finding that no visible observation of a freshly installed client exists.
- 1.1.0 — respec: grouped requirements and acceptance criteria into cohesive work packages capped at four acceptance criteria each, removed implementation and process detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions, and dropped the carried test command from acceptance.
- 1.2.0 — respec: gave every work package an explicit title and kept the remaining content unchanged.
- 1.3.0 — respec: removed remaining implementation wording from constraints (version-control and repository references) and restated the untouched-verification requirement in behaviour terms.
