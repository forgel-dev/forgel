# Feature: Confine replanning to one release, finish native tool calling for all roles, and make installation self-contained

## Document Information

| Field | Value |
|-------|-------|
| Feature | Confine replanning to one release, finish native tool calling for all roles, and make installation self-contained |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-17T23:35:39+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner adds three requirements. First, replanning an existing release must be strictly confined to that release: no volume sizing is started, and the roadmap, the product description, the sizing of other requests and every other release stay untouched; the requirements the owner supplies during the replan belong to the replanned release and must enter its new plan. Second, native tool calling must be completed for every model-using role that is still text-only — the product agent, planner, requirements writer, the planner gates that filter review findings and judge specification deviations, the question-and-answer handling they use, the release auditor, task reviewer, release train roles, prerelease, adoption, repository initialisation, dependency roles, watchdog judge, next-release selection agent, quality check and completeness decision — each role declaring only the actions allowed at its stage, executing structured calls and keeping a JSON/text fallback for models and services without tool support, with per-role tests and a real end-to-end check that fails when any role falls back to tool markup or JSON in free text. Third, the engine and client installers must set up all dependencies in a dedicated environment they create themselves, point every installed executable and launcher — engine, client and daemon — at it, and work immediately after install and update without any manual dependency, environment or system-wide Python steps.

## Product Intent

The owner wants three things from the product. Release replanning must be a local, contained operation on one release, so that refining a running release never creates new plans, reshuffles the roadmap or disturbs the product description and other releases. Every model-using role of the studio must speak to the model through its native tool-calling capability the same way the coding agent does, so no role depends on the model guessing JSON or markup in plain text, while models and services without that capability still work. And installing the engine or the client must give a self-contained installation that carries its own dependencies, including the GitHub integration and token counting, so a fresh machine works right after install with no manual setup.

## User Experience

The owner replans a running release by adding requirements to it and sees only that release's plan change: no sizing step, no roadmap edit, no change to the product description or to other releases. The owner watches the studio work and sees each role — from turning a request into work through audit, review and release — act through the model's declared actions instead of emitting markup in text, and sees a declared end-to-end check catch any role that regresses to markup or free-text JSON. The owner runs the engine and client installer on a machine whose system Python has none of the product dependencies, opens a new terminal session, and the engine, the client and the daemon all work without any manual dependency or environment step.

## Roadmap

- Confine release replanning to the single replanned release: no sizing, no roadmap, product-description or other-release change, and the owner's added requirements enter the new plan of that release.
- Give every remaining model-using role native tool calling with stage-specific actions, structured execution, JSON/text fallback, per-role tests, and a declared real-run check that fails when a role falls back to tool markup or JSON in free text.
- Make the engine and client installation self-contained: all dependencies installed into a dedicated environment by the installer, every installed executable and launcher (engine, client, daemon) switched to it, nothing relying on system Python or globally installed packages.
- Verify the new behaviour end-to-end in the declared real-run scenarios: a confined replan, roles using native calls in a real run with the regression check failing on fallback, and a fresh install working from a new terminal session.

## Goals

- A replan of an active release cannot start sizing and cannot touch the roadmap, the product description, other requests' sizing or other releases, while still carrying the owner's new requirements into that release's plan.
- Every remaining model-using role reaches the model through native tool calling with stage-specific action declarations, executes structured calls when the model supports them and falls back to the text path otherwise.
- A real end-to-end check proves roles do not fall back to tool markup or free-text JSON when native tool calling is available, and fails on regression.
- Installing or updating the engine and the client yields a working installation with its own dedicated dependency environment and no reliance on system Python or globally installed packages.

## Non-Goals

- Changing the already delivered native tool-calling paths of the coding agent, the controlling agent and the chat agent.
- Changing roadmap entries, the product description or other releases as part of a replan.
- Introducing hard limits or retry counters that interrupt the development loop.
- Replacing the text path for models or services without tool-calling support.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-103 | Replanning an existing release is fully confined to that release: no sizing, no recalculation or change of the roadmap, the product description, other requests' sizing or any other release; the requirements added during the replan belong to the replanned release and must enter its new plan; roadmap entries and the sizing of other requests stay untouched. | Owner's current message, requirement 1 |
| D-104 | Native tool calling must cover every remaining model-using role by analogy with the coding agent: product agent, planner, requirements writer, the planner gates that filter review findings and judge specification deviations, the question-and-answer handling they use, the release auditor, task reviewer, release train, prerelease, adoption, repository initialisation, dependency roles, watchdog judge, selection agent, quality check and completeness decision declare the actions allowed at their stage through the native tool API and execute structured calls, with JSON/text fallback kept; each role needs tests; a real run and an end-to-end check must prove no role falls back to tool markup or fixed JSON in text when native tools are available and fail on regression; no hard limit or retry counter that interrupts the development loop may be introduced; the existing native paths of the coding agent, controller and chat agent stay in force. | Owner's current message, requirement 2 |
| D-105 | The engine and client installers must automatically install all dependencies into a separate isolated environment they create and switch every installed executable and launcher — engine, client and daemon — to it; nothing may rely on system Python or globally installed packages; installation and update are one self-contained action with no manual dependency or environment steps and must work right after install, including the dependencies the engine and client need such as the GitHub integration and token counting. | Owner's current message, requirement 3 |

## Functional Requirements

- **FR-1**: Replanning an existing release is confined to that release: it does not start volume sizing, and it does not change the roadmap, the product description, the sizing of other requests or any other release.
- **FR-2**: The requirements the owner adds while replanning an existing release belong to the replanned release and appear in its new plan, with no roadmap entry and no other request's sizing altered.
- **FR-3**: Every model-using role that turns an owner request into work — the product agent, the planner, the requirements writer, the planner gates that filter review findings and judge specification deviations, and the question-and-answer handling these roles use — declares the actions allowed at its stage to the model through the model provider's native tool-calling capability and executes the structured calls the model returns instead of depending on JSON or markup in free text.
- **FR-4**: The remaining model-using roles — release auditor, task reviewer, release train roles, prerelease, adoption, repository initialisation, dependency roles, watchdog judge, next-release selection agent, quality check and completeness decision — declare their actions to the model through the native tool-calling capability and execute the structured calls returned, keeping a JSON or text fallback.
- **FR-5**: Each role declares to the model only the actions that are permitted at its own stage.
- **FR-6**: A model or service without tool-calling support still reaches the result through the text path.
- **FR-7**: No hard limit or counter of repeated attempts that interrupts the development loop is introduced.
- **FR-8**: The already delivered native tool-calling behaviour of the coding agent, the controlling agent and the chat agent is preserved unchanged.
- **FR-9**: Each role covered by this request has tests proving its structured call path and its text fallback.
- **FR-10**: Real runs verify that when native tool calling is available no role falls back to tool markup or fixed JSON in free text, and a declared end-to-end check fails when such a regression happens.
- **FR-11**: Installing or updating the engine and the client installs all their dependencies into a dedicated environment that the installer creates itself, and points every installed executable and launcher — engine, client and daemon — at that environment.
- **FR-12**: Nothing in the installed engine or client depends on a system-wide Python installation or on globally installed packages; installation and update complete in one step with no manual dependency, package or environment procedure and work immediately after install.
- **FR-13**: The dependencies the engine and the client require, including the GitHub integration and token counting, are installed automatically by the installer.

## User Stories

- As the owner, I want replanning a running release to affect only that release so that my refinement does not disturb the roadmap, the product description or other releases.
- As the owner, I want every role of the studio to use the model's native tool calling so that no role stalls on markup or free-text JSON.
- As the owner, I want each role to declare only its own stage's actions so that a role cannot invoke work outside its responsibility.
- As the owner, I want a text fallback so that a model or service without tool support still finishes the work.
- As the owner, I want a real end-to-end check that fails when a role regresses to markup or free-text JSON so that the capability stays in place.
- As the owner, I want one installer step to bring a self-contained engine and client installation so that a fresh machine works immediately with no manual dependency or environment steps.

## Acceptance Criteria

- **AC-1**: Adding requirements through a release replan changes only the replanned release's plan: the roadmap, the product description, the sizing of other requests and every other release remain identical before and after the replan.
- **AC-2**: Each role listed in this request, given a model that supports native tool calling, receives its stage-specific action declarations and executes the structured calls it returns; given a model or service without tool support, the same role reaches the same result through the text path.
- **AC-3**: No role introduces a hard limit or retry counter that interrupts the development loop.
- **AC-4**: A declared end-to-end run shows the roles acting through structured calls rather than markup or free-text JSON, and that run fails if a role regresses to markup or free-text JSON.
- **AC-5**: On a machine whose system Python lacks the product's dependencies, one installer run for the engine and one for the client produce working installations: a new terminal session launches the engine, the client and the daemon, and each runs with its own installed dependencies without any manual step.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- Changing the already delivered native tool-calling paths of the coding agent, the controlling agent and the chat agent.
- Changing roadmap entries, the product description or other releases as part of a replan.
- Introducing hard limits or retry counters that interrupt the development loop.
- Replacing the text path for models or services without tool-calling support.
- Replanning never edits the roadmap or the product description and never re-runs request sizing.
- The text path stays available for every role so a model or service without tool-calling support keeps working.
- No hard limits or repeat counters that interrupt the development loop.
- Real-terminal end-to-end verification remains mandatory and must fail on a regression.
- Every declared end-to-end scenario must have a deterministic, reliably verifiable outcome and full state reset between scenarios.
- Requirements and acceptance state observable behaviour only; documentation is judged by review and never by an automated check that reads it.

## Risks

- A role's model may still answer with plain text markup; the fallback must not hide a regression from the end-to-end check.
- Role-by-role native tool conversion touches many stages at once; a partially converted role can break its stage if the text fallback is dropped.
- Installer changes span both the engine and the client repositories and the daemon launcher; a missed launcher leaves part of the installation tied to system packages.
- The work spans many roles and two installation surfaces, so one release may be large; the planner may need to order it carefully.

## Open Questions

- None.

## Assumptions

- The earlier binding decisions that every model-using agent uses native tool calling and that no hard limit or retry counter interrupts the development loop remain in force; this request completes the roles that are still text-only.
- Replanning treats the owner's added text as a clarification of the running release, never as a new product request for sizing.
- The daemon launcher is one of the installed launchers that must point at the dedicated dependency environment.
- The GitHub integration and token counting are among the dependencies the installer must bring without a manual step.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-17 — Initial request recorded.
