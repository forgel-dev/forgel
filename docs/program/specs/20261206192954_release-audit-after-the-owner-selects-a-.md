# Task Spec: Release audit: After the owner selects a project through the client's own interface, asking to

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: After the owner selects a project through the client's own interface, asking to |
| Project | — |
| Task | `20261206192954_release-audit-after-the-owner-selects-a-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-06T20:06:53+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release audit found a gap on the path where the owner first picks a project through the Forgel Code client itself and then asks to resume: the engine can answer that request as invalid instead of continuing the session of the picked project, and nothing in the product's real-terminal verification drives that path, so the regression can ship unseen and the owner cannot continue the work on the project they chose.

**Outcome:** After the owner picks a project through the client's own interface, asking to resume continues that project's session with its earlier conversation intact and is never answered as an invalid request; the product's real-terminal end-to-end verification covers this path and turns red when resume is rejected or the session cannot be continued.

## Product Intent

Forgel Code must behave like a polished terminal agent environment over the Forgel engine: choosing a project and then resuming must simply continue the work on that project. Refusing a legitimate continuation with a blanket 'invalid request' breaks the core loop, and a verification that never drives that loop in a real terminal cannot be trusted to protect it.

## User Experience

The owner opens Forgel Code in a terminal, picks the project they want through the client itself, and asks to resume. The session continues for that project, with the earlier conversation of that project still there, and work carries on where it stopped. When continuation genuinely cannot happen, the owner is told why instead of being told the request is invalid, and the project they picked stays in force so the request can simply be repeated.

## Roadmap

—

## Goals

- Resuming after picking a project through the client's own interface continues that project's session and is never answered as an invalid request.
- The picked project stays in force when continuation fails, so the request can simply be repeated.
- The real-terminal end-to-end verification proves the path and turns red when resume is rejected or the session cannot be continued.

## Non-Goals

- Changing the client's screen layout, logo, versions display, work-state section, colours or input border
- Changing how the engine records, orders or counts tasks and projects
- Adding capabilities or changing the behaviour of any other operation the owner performs
- Changing what the owner sees outside the interactive session
- Redesigning the dialog, answers, diffs or markdown rendering
- Continuing a project the owner has not picked through the client's own interface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; model access, the sandbox, independent checks and session authority stay in the engine. | docs/program/decisions.md D-002 |
| — | Every client-facing operation is a parameterized command with an optional single machine-readable answer, and the active project is an engine-side session. | docs/program/decisions.md D-007 |
| — | Forgel Code is a thin UI client over the Forgel engine; the parameterized engine command line stays and the chat mode is what gets replaced. | docs/program/decisions.md D-012 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, and the different answer formats. | docs/program/decisions.md D-019 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | docs/program/decisions.md D-020 |
| — | Changing the engine itself is permitted when that is required to reach the agreed experience. | docs/program/decisions.md D-022 |

## Functional Requirements

- **FR-1**: After the owner picks a project through the client's own interface and then asks to resume, the session of that same project is continued rather than a fresh session or another project's session.
- **FR-2**: A resume request that follows picking a project through the client's own interface is never answered as an invalid request; when the session cannot be continued, the answer names the reason for the failure.
- **FR-3**: A continued session keeps the earlier conversation of that project available, so work goes on in the same context rather than in an empty session.
- **FR-4**: When continuation fails, the project picked through the client's own interface remains the chosen project, so repeating the request targets the same project.
- **FR-5**: The product's real-terminal end-to-end verification covers picking a project through the client's own interface followed by asking to resume.
- **FR-6**: That verification passes only while the session of the picked project is continued, and turns red when the resume request is answered as an invalid request.
- **FR-7**: That verification turns red when the session cannot be continued, including when the earlier conversation of the picked project is absent after resuming.
- **FR-8**: That verification draws its evidence from the owner's real interaction with the product in a terminal; a canned answer, a recorded transcript or simulated input never stands in for it.

## User Stories

- As the owner, I want picking a project in Forgel Code and then asking to resume to continue that project's session with its earlier conversation, so that I can pick up work where I left it instead of being told my request is invalid.
- As the owner, I want a failed continuation to tell me why and keep my project chosen, so that I can retry without picking the project again.
- As the owner, I want the real-terminal verification to turn red when resume is rejected or the session cannot be continued, so that this path cannot silently break again.

## Acceptance Criteria

- **AC-1**: Picking a project through the client's own interface and then asking to resume continues that project's session, and the earlier conversation of that project is present in the continued session.
- **AC-2**: The answer to such a resume request is never an invalid-request rejection, and when continuation fails the answer names the reason.
- **AC-3**: After a failed continuation the picked project is unchanged, and a repeated resume request targets the same project.
- **AC-4**: The product's real-terminal end-to-end verification covers picking a project through the client's own interface and then asking to resume, and reports success only while that project's session is continued.
- **AC-5**: That verification turns red when the resume request is answered as an invalid request, and turns red when the session is not continued with its earlier conversation.
- **AC-6**: The real-terminal verification keeps the coverage it already provides with nothing removed, weakened or skipped — no repeated status output, a selection that stays and can be copied, and typed characters echoed without delay — and its evidence comes from the owner's real interaction rather than a stand-in.

## Work Packages

### 1. Resuming after picking a project continues that project's session and never answers an invalid request
- After the owner picks a project through the client's own interface and then asks to resume, the session of that same project is continued rather than a fresh session or another project's session.
- A resume request that follows picking a project through the client's own interface is never answered as an invalid request; when the session cannot be continued, the answer names the reason for the failure.
- A continued session keeps the earlier conversation of that project available, so work goes on in the same context rather than in an empty session.
- Picking a project through the client's own interface and then asking to resume continues that project's session, and the earlier conversation of that project is present in the continued session.
- The answer to such a resume request is never an invalid-request rejection, and when continuation fails the answer names the reason.

### 2. The picked project stays chosen when continuation fails
- When continuation fails, the project picked through the client's own interface remains the chosen project, so repeating the request targets the same project.
- After a failed continuation the picked project is unchanged, and a repeated resume request targets the same project.

### 3. Real-terminal proof of picking a project and then resuming
- The product's real-terminal end-to-end verification covers picking a project through the client's own interface followed by asking to resume.
- That verification passes only while the session of the picked project is continued, and turns red when the resume request is answered as an invalid request.
- That verification turns red when the session cannot be continued, including when the earlier conversation of the picked project is absent after resuming.
- The product's real-terminal end-to-end verification covers picking a project through the client's own interface and then asking to resume, and reports success only while that project's session is continued.
- That verification turns red when the resume request is answered as an invalid request, and turns red when the session is not continued with its earlier conversation.

### 4. The real-terminal verification keeps its existing coverage and its real evidence
- That verification draws its evidence from the owner's real interaction with the product in a terminal; a canned answer, a recorded transcript or simulated input never stands in for it.
- The real-terminal verification keeps the coverage it already provides with nothing removed, weakened or skipped — no repeated status output, a selection that stays and can be copied, and typed characters echoed without delay — and its evidence comes from the owner's real interaction rather than a stand-in.

## End-to-end Scope

—

## Scope Boundaries

- Resuming the session of a project picked through the client's own interface, including that project's earlier conversation
- The answer given when continuation fails: it states a reason and is never an invalid-request rejection
- Keeping the picked project in force so a repeated resume targets the same project
- Real-terminal proof of pick-then-resume, driven by the owner's own interaction with the product, that turns red when the behaviour regresses
- Changing the client's screen layout, logo, versions display, work-state section, colours or input border
- Changing how the engine records, orders or counts tasks and projects
- Adding capabilities or changing the behaviour of any other operation the owner performs
- Changing what the owner sees outside the interactive session
- Redesigning the dialog, answers, diffs or markdown rendering
- Continuing a project the owner has not picked through the client's own interface

## Risks

- The rejection may originate from how the resume request is validated rather than from missing session state; addressing only one side leaves the path broken.
- A real-terminal proof can be unstable across machines, and an unstable proof is never a pass while also capable of hiding a genuine regression.
- Loosening the resume path to accept anything would remove the guard for genuinely malformed requests — a regression in the opposite direction.
- If the real-terminal proof is changed by removing or weakening behaviour it already covered, later regressions in typing, selection and repeated status output would stop being caught.
- The owner sees continuity only if the engine reports the picked project's own session; a stale or wrong session lets the owner continue the wrong work with no visible sign.
- The gap is reported as already present, so a task that only restates it without a proof that fails before and passes after closes nothing.

## Open Questions

- None.

## Assumptions

- Resume means continuing the session of the project the owner picked in the client, keeping that project's earlier conversation available for further work.
- The picked project already has a session when resume is asked; the continued session is that one, not a newly created one.
- An invalid-request rejection is distinguishable from a failure answer that names why the session could not be continued.
- The guarantee applies to a resume request that follows a selection made in the client; a genuinely malformed request may still be answered as invalid.
- The reported gap is treated as present-but-unproven: the task closes only when the real-terminal proof demonstrates the behaviour, never on the strength of the report alone.
- The wording of the failure answer, the reason it names and how a session's conversation is held are choices within the stated behaviour.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- environment.yaml

## Revision History

- 1.0.0 — 2026-12-06 — Initial specification for the release-audit gap on resuming the session of a project picked through the client's own interface.
- 1.1.0 — 2026-12-06 — Split into four cohesive work packages within the acceptance limit; removed verification mechanics and interface detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — 2026-12-06 — Titled every work package and re-indexed requirements and acceptance so each index appears in exactly one package.
