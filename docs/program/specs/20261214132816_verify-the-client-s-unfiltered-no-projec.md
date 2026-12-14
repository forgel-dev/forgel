# Task Spec: Verify the client's unfiltered no-project mode on a real terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify the client's unfiltered no-project mode on a real terminal |
| Project | — |
| Task | `20261214132816_verify-the-client-s-unfiltered-no-projec` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T14:22:03+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The real-terminal verification of the installed interactive client still asserts a superseded expectation — that a session with no project set shows no task at all — and does not establish the recorded project modes: a session with no project set must show the work the daemon holds for every project, unfiltered and attributed to no project of its own, while a session whose project comes from the startup folder or from the owner's command must show only that project's work. The verification can therefore stay green while the recorded modes are broken, or turn red while the product is correct.

**Outcome:** The real-terminal verification of the installed client judges the recorded project modes as recorded: a no-project session shows every project's work unfiltered, names no project of its own and attributes each item to its real project; a project-scoped session shows only its project's work; the verification turns red when either mode stops holding; no expectation of it any longer requires a no-project session to show no task; and it still fails if the engine's project is inherited again.

## Product Intent

The owner recorded that the interactive client has exactly two project modes and that inheriting the engine's project is removed: with an explicitly set project only that project's messages are shown and everything is attributed to it; with no project every message the daemon holds is shown unfiltered. Real-terminal verification is the project's mandatory proof of the client's behaviour and must fail on regression. This task makes that proof honest for the recorded project modes, so a regression is caught and the removed behaviour is no longer demanded.

## User Experience

The owner runs the project's declared real-terminal verification of the installed client and reads, mode by mode, the expected and observed screen evidence: in a session started where neither the folder nor a command names a project, the terminal shows the work the daemon holds for every project with nothing filtered out, no project named by the session and no item labelled with a project it does not belong to; in sessions whose project comes from the startup folder or from the owner's command only that project's work appears and no task of another project; and a red outcome names the mode that stopped holding.

## Roadmap

—

## Goals

- The real-terminal verification of the installed client judges the recorded project modes truthfully.
- The superseded expectation that a session with no project set shows no task is gone from the verification.
- A regression of either project mode, or the return of inheritance of the engine's project, makes the verification red.

## Non-Goals

- Changing the client's project-mode behaviour, its rendering, its commands or its question mechanism.
- Changing the engine's session project handling, its command surface or its project modes.
- Adding real-terminal evidence for capabilities outside the project modes, such as questions, diffs, slash commands, paste, resize, interrupt or copying.
- Keeping or reintroducing inheritance of the engine's project.
- Roadmap sizing, release planning, real-time chat interaction, release versions or tags.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-047: Exactly two project modes — an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every message the daemon holds is shown unfiltered. | Owner message, item 4 of the Forgel Code remarks; docs/program/decisions.md |
| — | D-048: Inheriting the project from the engine's current project is removed. | Owner message, item 4 of the Forgel Code remarks; docs/program/decisions.md |
| — | D-052: Inheritance of the engine's project is dropped and replaces the earlier rule — when the project is set neither by the folder nor by a command, Forgel Code shows every message the daemon holds, unfiltered. | Owner: «Вариант 1. Убираем старое решение D-038 и заменяем его новым…»; docs/program/decisions.md |
| — | D-019: Verification must be a full end-to-end run in a real terminal covering the main usage scenarios. | Owner message, 2026-12-02; docs/program/decisions.md |
| — | D-020: Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02; docs/program/decisions.md |
| — | D-051: Real-terminal end-to-end verification remains mandatory and must fail on a regression. | docs/program/decisions.md |
| — | D-002 and D-013: The interactive client is a thin UI over the engine's parameterized commands and lives in the project's public second repository; the engine's parameterized command surface stays. | Owner messages, 2026-11-16; docs/program/decisions.md |

## Functional Requirements

- **FR-1**: A session of the installed interactive client started on a real terminal where neither the working folder nor a command names a project shows the work the daemon holds for every project; nothing is filtered out of that session and no project's work is withheld from it.
- **FR-2**: In that same session the screen names no project of its own, each item of work shown is attributed to the project it actually belongs to, and no project's work is ever presented under another project's name.
- **FR-3**: No expectation of the real-terminal verification requires a session with no project set to show no task at all; that expectation is removed, and a no-project session that shows the work of every project leaves the verification passing.
- **FR-4**: A session whose project is set by the startup folder and a session whose project is set by the owner's command each show only that project's work, and no task of another project appears in either.
- **FR-5**: The real-terminal verification fails when either mode stops holding: when a no-project session withholds any project's work or attributes it to a project of its own, and when a project-scoped session shows work of another project.
- **FR-6**: The real-terminal verification keeps failing, as it does today, when a session started outside every repository attached to a project inherits the project the engine is running.

## User Stories

- As the owner, I want the real-terminal verification to show me that a session with no project set displays every project's work unfiltered and misattributes nothing, so that I can trust the recorded project modes.
- As the owner, I want the same verification to prove that a project-scoped session shows only its own project's work, so that work of one project never appears under another.
- As the owner, I want the verification to turn red when either mode stops holding, so that a regression is caught before I meet it in the terminal.
- As the owner, I want the verification to stop demanding the behaviour I removed — that a session with no project set shows no task — so that a correct client is not reported as broken.
- As the owner, I want the check that the engine's project is no longer inherited to stay in place, so that the removed inheritance does not come back unnoticed.

## Acceptance Criteria

- **AC-1**: The declared real-terminal verification of the installed client passes an observation in which a session started where neither the folder nor a command names a project shows the work the daemon holds for every project, with none filtered out.
- **AC-2**: In that same observation the session names no project of its own and every item of work shown carries the name of the project it belongs to, with no item carrying another project's name.
- **AC-3**: No step of the verification requires a session with no project set to show no task at all, and such a session showing the work of every project leaves the verification passing.
- **AC-4**: The declared real-terminal verification passes observations in which a session with its project set by the startup folder and a session with its project set by the owner's command each show only that project's work, with no task of another project shown.
- **AC-5**: The declared real-terminal verification reports a failed outcome when a no-project session withholds any project's work or attributes it to a project of its own, and when a project-scoped session shows work of another project.
- **AC-6**: The declared real-terminal verification still reports a failed outcome when a session started outside every repository attached to a project inherits the project the engine is running.

## Work Packages

### 1. Unfiltered no-project mode on the real terminal
- A session of the installed interactive client started on a real terminal where neither the working folder nor a command names a project shows the work the daemon holds for every project; nothing is filtered out of that session and no project's work is withheld from it.
- In that same session the screen names no project of its own, each item of work shown is attributed to the project it actually belongs to, and no project's work is ever presented under another project's name.
- The declared real-terminal verification of the installed client passes an observation in which a session started where neither the folder nor a command names a project shows the work the daemon holds for every project, with none filtered out.
- In that same observation the session names no project of its own and every item of work shown carries the name of the project it belongs to, with no item carrying another project's name.

### 2. Removed superseded expectation and project-scoped mode
- No expectation of the real-terminal verification requires a session with no project set to show no task at all; that expectation is removed, and a no-project session that shows the work of every project leaves the verification passing.
- A session whose project is set by the startup folder and a session whose project is set by the owner's command each show only that project's work, and no task of another project appears in either.
- No step of the verification requires a session with no project set to show no task at all, and such a session showing the work of every project leaves the verification passing.
- The declared real-terminal verification passes observations in which a session with its project set by the startup folder and a session with its project set by the owner's command each show only that project's work, with no task of another project shown.

### 3. Regression failure and the retained no-inheritance check
- The real-terminal verification fails when either mode stops holding: when a no-project session withholds any project's work or attributes it to a project of its own, and when a project-scoped session shows work of another project.
- The real-terminal verification keeps failing, as it does today, when a session started outside every repository attached to a project inherits the project the engine is running.
- The declared real-terminal verification reports a failed outcome when a no-project session withholds any project's work or attributes it to a project of its own, and when a project-scoped session shows work of another project.
- The declared real-terminal verification still reports a failed outcome when a session started outside every repository attached to a project inherits the project the engine is running.

## End-to-end Scope

—

## Scope Boundaries

- The real-terminal verification of the installed interactive client's project modes: the unfiltered no-project mode, the project-scoped mode, and the retained check that the engine's project is not inherited.
- The expectations the verification asserts for those modes, including removal of the superseded expectation that a session with no project set shows no task.
- The preparation of work in more than one project that the verification needs in order to tell an unfiltered no-project session from a filtered one and to observe attribution.
- Changing the client's project-mode behaviour, its rendering, its commands or its question mechanism.
- Changing the engine's session project handling, its command surface or its project modes.
- Adding real-terminal evidence for capabilities outside the project modes, such as questions, diffs, slash commands, paste, resize, interrupt or copying.
- Keeping or reintroducing inheritance of the engine's project.
- Roadmap sizing, release planning, real-time chat interaction, release versions or tags.

## Risks

- The client may not in fact show every project's work in a no-project session; the verification then turns red for a real product defect that this task cannot fix, because the client is changed only on the client's own side.
- An earlier recorded decision said a task section with no project selected says so instead of showing tasks of other projects; it is superseded by the later project-mode decisions and by the owner's explicit instruction that the removed expectation must go, but a literal reading of the older wording could reject the change.
- Removing the old expectation can be taken for weakening verification; the replacement must keep both modes proven so the verification stays at least as strict.
- Attribution is judged from the terminal screen, so narrow windows or long project names may truncate the evidence and make the observation unreliable.
- If the prepared work exists in only one project, an unfiltered session becomes indistinguishable from a filtered one and the verification would pass for the wrong reason.

## Open Questions

- None.

## Assumptions

- The client's released version already implements the two recorded project modes; this task brings the real-terminal verification in line with that behaviour, and any client defect it uncovers is a separate client-side task.
- The verification can hold work in at least two projects, so that an unfiltered no-project session is distinguishable from a filtered one and attribution can be observed on the terminal screen.
- The unfiltered and the project-scoped expectations are expressed inside the real-terminal observations already declared for those modes, without adding a new declared observation.
- The model's answers continue to arrive from outside the stack as they do today, so the run needs no live model service.
- Attribution is judged from what the terminal draws, so the project names involved are readable at the window size the run uses.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- tests/e2e/README.md
- environment.yaml

## Revision History

- 1.0.0 — initial specification: real-terminal verification of the client's unfiltered no-project mode, the project-scoped mode and the retained no-inheritance check; the superseded expectation that a no-project session shows no task is removed.
- 1.0.1 — requirements and acceptance grouped into three titled work packages; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
