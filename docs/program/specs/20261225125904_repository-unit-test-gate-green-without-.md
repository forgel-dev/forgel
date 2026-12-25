# Task Spec: Repository unit test gate green without external network access

## Document Information

| Field | Value |
|-------|-------|
| Feature | Repository unit test gate green without external network access |
| Project | — |
| Task | `20261225125904_repository-unit-test-gate-green-without-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-25T13:03:20+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

On a machine that already carries credentials for the external repository hosting service, the engine's unit checks for adopting a local folder as a linked repository and for moving a project's control state into its own repository try to reach that external service. The repository's test environment treats any connection that leaves the machine as a failure, so the repository unit gate turns red for reasons unrelated to the change under work; without that check the same checks would create and modify real remote repositories as a side effect. In addition, when credentials exist but the service cannot be used, adopting a local folder that has no remote origin fails outright instead of completing as a local project, so the flow depends on the machine's credentials and connectivity.

**Outcome:** Adopting a linked repository and extracting a project's control folder both complete in the engine's unit test environment with no external network access and regardless of whether hosting-service credentials are present on the machine; the repository unit gate is green under those conditions; and on a machine whose credentials cannot use the service the adoption still finishes as a local project with the reason stated.

## Product Intent

Forgel's own quality gate must be deterministic and independent of the machine it runs on: a developer running the engine's unit checks sees the same result with or without hosting credentials and with or without network access. A local project must be adoptable and splittable into its own control repository without depending on any external service being reachable.

## User Experience

A maintainer runs the engine's unit checks on a signed-in laptop that is offline: the suite passes, nothing waits on the network, and nothing is created in the hosting service. A user who adopts a local folder with no remote origin on such a machine gets a working local project together with a plain statement that no remote was created and why, instead of an error. When the service is reachable and permits it, the remote is still created and recorded exactly as before.

## Roadmap

—

## Goals

- Make linked-repository adoption and control-folder extraction complete on a machine whose hosting credentials cannot use the service, with the outcome recorded as local and the reason stated.
- Keep the successful remote-creation behaviour and its coverage intact.
- Make the repository unit gate deterministic: the same result with or without hosting credentials and with or without external network.
- Ensure no check and no declared end-to-end scenario affected by this change reaches a host outside the machine.

## Non-Goals

- Changing or removing the product's ability to create and record a remote in the hosting service when credentials exist and the service is reachable.
- Changing which credential sources exist or how credentials are resolved.
- Relaxing the test environment's refusal of anything that leaves the machine while keeping local and loopback work allowed.
- Adding checks that need a live hosting service or real credentials.
- Removing, skipping or weakening existing checks that cover adoption, control extraction or remote creation.
- Changing release publication, change-request flow or any other hosting-service interaction outside adoption and control extraction.
- Documentation work beyond keeping existing text accurate; correctness of documentation text is judged by reading it.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-125: unit checks belong to each repository's own gate; the environment contract declares build, setup and end-to-end gates only. | Owner decision log, D-125 (project rule: unit tests belong to the repository gate) |
| — | D-122 / D-142: every end-to-end scenario has a deterministic, verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner decision log, D-122 and D-142 (binding end-to-end rules) |
| — | D-123 / D-143: automated checks that read documentation are forbidden; correctness of documentation is established by reviewing the text. | Owner decision log, D-123 and D-143 |
| — | D-144: any check at any stage runs through the single internal wrapper that emits structured real-time progress for the watchdog. | Owner decision log, D-144 |
| — | D-141: the engine may be changed where that is required to reach the goal. | Owner decision log, D-141 |

## Functional Requirements

- **FR-1**: Adoption without a usable service: when hosting credentials are configured on the machine but the service cannot be reached or refuses the request, adopting a local folder that has no remote origin completes; the project is created and usable, its repository is recorded as local, and the adoption outcome states that no remote was created and why. An unreachable or refusing service never ends the adoption in an unhandled failure.
- **FR-2**: Control extraction without a usable service: under the same conditions, moving a project's control state into its own repository completes; the control folder ends up as a local repository at the chosen target, the project points at it, and the state moves as it otherwise does. An unusable hosting service neither prevents nor breaks the move.
- **FR-3**: Successful remote creation preserved: when the hosting service is reachable and the credentials permit it, the created remote is recorded on the project and used exactly as before; only the outcome for a service that cannot be used changes, and the reason stated on the unusable path stays accurate so a real misconfiguration is not hidden.
- **FR-4**: Suite independent of host credentials: the engine's unit checks produce the same result whether or not hosting credentials are configured on the machine, and no check creates, modifies or deletes anything in an external service.
- **FR-5**: No external reach from the affected flows: with hosting credentials present on the machine, adopting a linked repository and extracting a project's control folder complete with no attempt to reach a host outside the machine, and their results equal those on a machine without credentials.
- **FR-6**: Repository unit gate green offline: the repository's unit gate passes with external network unavailable, including the flows that adopt a linked repository and that extract a project's control folder into a separate repository, and passing does not depend on the absence of credentials on the machine.
- **FR-7**: Both outcomes verified without a real external request: the behaviour for a successful remote creation and for an unusable service is verified without any request leaving the machine, the success path showing that the created remote is recorded and the unusable path showing that the flow completes locally and states the reason.
- **FR-8**: Declared control-extraction scenario under the same conditions: the declared real end-to-end scenario for control-folder extraction completes with hosting credentials present and external network unavailable — control is moved into a separate repository and the acceptance repository is created — reports the same outcomes as before, and reaches no host outside the machine.

## User Stories

- As the engine's maintainer I want adopting a linked repository and extracting a project's control folder to complete in the unit test environment without reaching any external service, so the repository unit gate is green on every machine regardless of its hosting credentials.
- As a user adopting a local folder with no remote origin on a machine whose hosting service cannot be reached, I want the project created locally with a clear statement of why no remote was created, so I can keep working offline.

## Acceptance Criteria

- **AC-1**: Adoption with credentials and an unusable service: with hosting credentials present and the service unreachable or refusing, linked adoption completes, the project's repository is recorded as local, the reason is stated in the adoption outcome, and no unhandled error escapes — judged by the repository unit gate.
- **AC-2**: Extraction with credentials and an unusable service: under the same conditions control extraction completes, the control folder is a valid local repository at the target, and the project points at it — judged by the repository unit gate.
- **AC-3**: Success path kept and covered: the checks that describe a created remote still exist, are not weakened, and pass without any real external request, alongside the covered unusable-service path — judged by the repository unit gate and by review.
- **AC-4**: Unit gate on a credentialed offline machine: the repository unit gate passes with hosting credentials configured on the machine and external network unavailable, and nothing fails because of an attempt to reach a host outside the machine — judged by the repository unit gate.
- **AC-5**: No external reach from the affected flows: with host credentials present, linked adoption and control-folder extraction complete with no attempt to leave the machine and with the same results as on a machine without credentials — judged by the repository unit gate.
- **AC-6**: Control-extraction scenario offline: the declared control-extraction end-to-end scenario passes with credentials present and external network unavailable and reports all of its outcomes satisfied — judged by review of the declared scenario run.

## Work Packages

### 1. Adoption and control extraction complete when the hosting service cannot be used
- Adoption without a usable service: when hosting credentials are configured on the machine but the service cannot be reached or refuses the request, adopting a local folder that has no remote origin completes; the project is created and usable, its repository is recorded as local, and the adoption outcome states that no remote was created and why. An unreachable or refusing service never ends the adoption in an unhandled failure.
- Control extraction without a usable service: under the same conditions, moving a project's control state into its own repository completes; the control folder ends up as a local repository at the chosen target, the project points at it, and the state moves as it otherwise does. An unusable hosting service neither prevents nor breaks the move.
- Successful remote creation preserved: when the hosting service is reachable and the credentials permit it, the created remote is recorded on the project and used exactly as before; only the outcome for a service that cannot be used changes, and the reason stated on the unusable path stays accurate so a real misconfiguration is not hidden.
- Adoption with credentials and an unusable service: with hosting credentials present and the service unreachable or refusing, linked adoption completes, the project's repository is recorded as local, the reason is stated in the adoption outcome, and no unhandled error escapes — judged by the repository unit gate.
- Extraction with credentials and an unusable service: under the same conditions control extraction completes, the control folder is a valid local repository at the target, and the project points at it — judged by the repository unit gate.
- Success path kept and covered: the checks that describe a created remote still exist, are not weakened, and pass without any real external request, alongside the covered unusable-service path — judged by the repository unit gate and by review.

### 2. Repository unit gate independent of host credentials and network
- Suite independent of host credentials: the engine's unit checks produce the same result whether or not hosting credentials are configured on the machine, and no check creates, modifies or deletes anything in an external service.
- No external reach from the affected flows: with hosting credentials present on the machine, adopting a linked repository and extracting a project's control folder complete with no attempt to reach a host outside the machine, and their results equal those on a machine without credentials.
- Repository unit gate green offline: the repository's unit gate passes with external network unavailable, including the flows that adopt a linked repository and that extract a project's control folder into a separate repository, and passing does not depend on the absence of credentials on the machine.
- Both outcomes verified without a real external request: the behaviour for a successful remote creation and for an unusable service is verified without any request leaving the machine, the success path showing that the created remote is recorded and the unusable path showing that the flow completes locally and states the reason.
- Unit gate on a credentialed offline machine: the repository unit gate passes with hosting credentials configured on the machine and external network unavailable, and nothing fails because of an attempt to reach a host outside the machine — judged by the repository unit gate.
- No external reach from the affected flows: with host credentials present, linked adoption and control-folder extraction complete with no attempt to leave the machine and with the same results as on a machine without credentials — judged by the repository unit gate.

### 3. Declared control-extraction scenario under the same conditions
- Declared control-extraction scenario under the same conditions: the declared real end-to-end scenario for control-folder extraction completes with hosting credentials present and external network unavailable — control is moved into a separate repository and the acceptance repository is created — reports the same outcomes as before, and reaches no host outside the machine.
- Control-extraction scenario offline: the declared control-extraction end-to-end scenario passes with credentials present and external network unavailable and reports all of its outcomes satisfied — judged by review of the declared scenario run.

## End-to-end Scope

—

## Scope Boundaries

- Linked-repository adoption of a local folder that has no remote origin, when hosting credentials exist but the service cannot be reached or refuses the request.
- Extraction of a project's control state into its own repository under the same conditions.
- Independence of the engine's unit checks from the host's hosting credentials and from external network availability.
- Verification of both outcomes of remote creation — remote created, and service unusable — without any real external request.
- The declared real end-to-end control-extraction scenario under the same conditions.
- Changing or removing the product's ability to create and record a remote in the hosting service when credentials exist and the service is reachable.
- Changing which credential sources exist or how credentials are resolved.
- Relaxing the test environment's refusal of anything that leaves the machine while keeping local and loopback work allowed.
- Adding checks that need a live hosting service or real credentials.
- Removing, skipping or weakening existing checks that cover adoption, control extraction or remote creation.
- Changing release publication, change-request flow or any other hosting-service interaction outside adoption and control extraction.
- Documentation work beyond keeping existing text accurate; correctness of documentation text is judged by reading it.

## Risks

- Isolating the checks without fixing the adoption failure path would leave the product broken on a credentialed offline machine while the gate looks green.
- Isolating the checks too aggressively could hide a genuine regression in remote creation; the success path must stay verified without a real external request.
- Isolating only the currently failing areas leaves the defect open for any future check that adopts or extracts; a shared, hard-to-forget arrangement is safer.
- Today a run outside the protected environment on a credentialed, connected machine would create real remote repositories as a side effect of the suite; the fix must remove that side effect, not only silence it.
- Existing checks may assert that an error escapes when the service is unusable; such checks must be rewritten to the new expected behaviour rather than weakened or deleted.
- The declared control-extraction scenario currently avoids remote creation by turning it off; changing the extraction flow may invalidate that arrangement, so the scenario must stay green without any external network access.
- Stating the reason a remote was not created must stay accurate; swallowing every hosting failure silently would hide a real misconfiguration from the user.

## Open Questions

- None.

## Assumptions

- A local folder that already has a remote origin never needs the hosting service during adoption, so the defect is confined to a folder without an origin and to control extraction, which creates a control repository without an origin.
- Control extraction already treats a failed remote creation as non-fatal by intent, while adoption lets a hosting-service error escape, so making the two flows behave consistently is part of completing adoption offline.
- The repository's test environment treats any attempt to reach a host outside the machine as a failure, so a green run proves nothing left the machine.
- The repository hosting service is the only external service these two flows talk to; no other external service participates.
- The declared end-to-end fixtures use local origins, so the only repository without an origin created there is the control repository produced by extraction.
- Existing checks elsewhere in the engine already describe remote creation and release behaviour without a live service; the same approach is the intended way to keep the success path covered.
- Removing credentials from the environment is not acceptable as the only fix, because the checks must also be correct on a developer machine where those credentials are legitimately present.

## Related Documents

- FORGEL.md
- AGENTS.md
- environment.yaml
- docs/engine-behaviour.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — 2026-12-26 — Initial specification for the engine repository unit gate without external network access.
- 1.1.0 — 2026-12-26 — Grouped requirements and acceptance into cohesive work packages and removed implementation detail.
- 1.2.0 — 2026-12-26 — Gave each work package its title and removed the remaining implementation detail.
- 1.3.0 — 2026-12-26 — Removed the remaining implementation detail from the constraints.
