# Task Spec: Remove the deploy capability from the engine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the deploy capability from the engine |
| Project | — |
| Task | `20261231122826_remove-the-deploy-capability-from-the-en` |
| Plan | `20261231114501_deploy-is-deleted-everywhere-the-console` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-31T12:28:26+00:00 |
| Source | Plan `20261231114501_deploy-is-deleted-everywhere-the-console` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine still ships a remote deployment capability: a deployment operation in its command surface, the behaviour behind it, material that exists only for remote deployment (the remote production deployment definition, deploy-only container startup material, a deployment settings example and the automated image publication step), a deployment guide and repository documentation that advertise it, deployment-only user-facing messages, and tests and a recorded command comparison that cover it. The declared real-terminal command-surface scenario drives the installed engine's command surface from a real interactive terminal session and compares every command it exercises with a recorded outcome, so the offered command set is an end-to-end observed surface for this change. The owner decided the capability is deleted everywhere, and the remaining work of this release aligns help, diagnostics and documentation with the capabilities that actually exist, so the deployment capability and everything that exists only for it must go first.

**Outcome:** The engine has no remote deployment capability of any kind: no operation, sub-action or option, no behaviour that reaches a remote host, no deployment-only material, no deployment-only user-facing messages, no documentation that instructs or advertises remote deployment, and no test or recorded command comparison that names it. The engine's command surface is observed end-to-end from a real interactive terminal session against the installed engine, and that declared scenario passes against the command set that exists after the removal with every remaining command's recorded outcome unchanged. The engine's own container image and its local container demo keep working, the check that the image build input carries every source the image copies keeps its coverage against the repository's own image build, and staging and production release approval keeps its current meaning unchanged.

## Product Intent

The owner is preparing Forgel and its terminal client for a public launch and wants a clean, truthful surface: obsolete task-acceptance and deployment operations disappear completely, nothing advertises or accepts what does not exist, and the engine remains installable and runnable locally through its own container image and its local container demo. Deployment may be added again later.

## User Experience

An operator who reads the engine's help, uses its command line, asks it to deploy or reads its documentation sees no deployment operation and no instruction for deploying the engine to a remote host: nothing to type, no settings to create, no image publication step and no prerequisite check for a remote host. The commands that remain behave exactly as they did before, including when they are driven from a real terminal session of the installed engine, where each command keeps the outcome it had before. The local path is unaffected: the engine's own container image still builds from the repository and starts the engine as before, and the local container demo still brings the product up locally. Release approval remains the human decision it is: the owner still approves staging and production, and the engine still never deploys on its own.

## Roadmap

—

## Goals

- The engine no longer offers, accepts or documents remote deployment in any form.
- Material and messages that existed only for remote deployment are gone from the repository.
- The engine's own container image and its local container demo keep working, and the image build-input check keeps its coverage against the remaining build path.
- The engine's command surface, the real-terminal command-surface scenario and the recorded comparison describe only capabilities that exist, with every remaining command's recorded outcome unchanged.
- Staging and production release approval, the compliance acknowledgement and reconciliation and proposal decisions remain unchanged.

## Non-Goals

- Removing the dead deployment entry from the engine's interactive console command list, its suggestions and completion, and aligning console help, diagnostics output and console command documentation with the capabilities that exist — that alignment belongs to a later task of the same release so console commands have a single owning task.
- Cleaning the agent action vocabulary and prompt instructions that list missing actions, the declared-but-unhandled reject action, the controlling agent's obsolete accept operation and unknown-operation handling, and dead rejection helper code — these belong to a later task of the same release.
- Any change in the separate terminal client repository, which has no deployment operation.
- Any change to staging and production release approval gates, the jurisdiction compliance acknowledgement, reconciliation decisions, file-proposal decisions, or the meaning of acceptance criteria.
- Any change to the process description of deployment as a human approval gate.
- Rewriting historical decision records that describe the deployment utility as a past decision, or a general documentation rewrite beyond material that advertises or points at the removed capability.
- Re-adding deployment or any replacement remote deployment path in this task.
- Adding any automated check that reads documentation text.
- Adding end-to-end scenarios, removing declared scenarios, or changing the expectations of any declared scenario other than the command-surface expectations this change makes obsolete.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-169: Delete deploy everywhere — the client command, the engine command-line capability, handlers, documentation and tests. | Owner request, Decisions section and section 4.2 |
| — | D-171: Quick dead-command fixes are included in this request. | Owner request, Decisions section and section 4.3 |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Owner messages on the rule prohibiting documentation tests |
| — | D-174: This is one request covering the engine repository and the terminal client repository (this task covers the engine side only). | Owner request, opening paragraph |

## Functional Requirements

- **FR-1**: R1: The engine offers no remote deployment capability: its command surface, help and handling expose no deployment operation, sub-action or option, and a request to deploy is rejected the way any unknown request is rejected, leaving no settings, no image and no remote state behind.
- **FR-2**: R2: No engine behaviour reaches a remote host for deployment: no remote session, no checking or installing of container tooling on a remote host, no building or publishing of the engine image for a remote host, no writing of remote runtime configuration, no reporting of a remote service's status or logs, no restarting of a remote service and no archive of a remote deployment.
- **FR-3**: R3: Messages and defaults that existed only for the removed deployment capability are gone, while messages bound to staging and production release approval keep their current wording and meaning.
- **FR-4**: R4: The engine's forwarded-command surface and its recorded comparison carry no deployment entry, and every remaining command's recorded outcome is unchanged.
- **FR-5**: R5: The declared real-terminal command-surface scenario exercises the installed engine's command surface from a real interactive terminal session and compares each command it drives with its recorded outcome; after this change its recorded expectations name only commands that exist, every command it exercises keeps its recorded outcome unchanged, it passes as part of the declared end-to-end run, and none of its other checks is removed or weakened.
- **FR-6**: R6: The engine's own container image still builds from the repository and starts the engine with the same behaviour as before — preparing the data location and then running the engine under an unprivileged account — and copies only material that remains in the repository.
- **FR-7**: R7: Material that existed only for remote deployment is removed: the remote production deployment definition, the deploy-only container startup material, the deployment settings example and the automated image publication step; the engine's own image definition and its local container demo remain and stay consistent with each other.
- **FR-8**: R8: The existing check that the image build input carries every source the image copies keeps its coverage against the repository's own image build instead of the removed deployment code: it still fails when a copied source is missing from the repository or excluded from the build input, and it still covers the same set of sources.
- **FR-9**: R9: Repository documentation contains no instruction to deploy the engine to a remote host and no mention of the removed deployment operation, its sub-actions, its settings or image publication of the engine, and the deployment guide is gone; statements that a human approves staging and production deployment keep their meaning.
- **FR-10**: R10: Documentation that remains describes the engine's local container image and its local container demo accurately, and any operator note that pointed at removed deployment material points only at material that exists.
- **FR-11**: R11: Staging and production release approval, the jurisdiction compliance acknowledgement, reconciliation decisions, file-proposal decisions and the meaning of acceptance criteria keep exactly their current behaviour.
- **FR-12**: R12: The repository's test suite stays green: tests that existed only for the removed deployment capability are gone, and no remaining test is deleted, skipped or weakened.

## User Stories

- As an owner preparing a public launch, I want the deployment capability and everything that exists only for it gone from the engine, so that the product shows only capabilities that really exist.
- As an operator reading the engine's help and documentation, I want none of it to offer remote deployment I cannot perform, so that I am never sent down a path that does not exist.
- As an operator driving the installed engine from a real terminal session, I want every command I can run to behave exactly as recorded and to be listed only if it exists, so that the terminal experience is truthful.
- As a developer of the engine, I want the image build-input check to keep its coverage against the repository's own image build, so that removing deployment code does not quietly remove a real guard.
- As the owner, I want staging and production release approval to keep its meaning, so that removing deployment does not touch the human gate that decides releases.

## Acceptance Criteria

- **AC-1**: A1: Asking the engine to deploy fails as an unknown request and the engine's help offers no deployment operation or sub-action.
- **AC-2**: A2: No message or default that existed only for the removed capability is produced any more, while the release-approval messages are unchanged.
- **AC-3**: A3: The forwarded-command comparison passes for every remaining command with its recorded outcome unchanged and with no deployment entry present.
- **AC-4**: A4: The declared real-terminal command-surface scenario passes against the installed engine in the declared end-to-end run for this task, its recorded expectations name only commands that exist after the removal, every command it exercises keeps its recorded outcome, and no other check of that scenario was removed or weakened.
- **AC-5**: A5: The image definition copies only sources present in the repository and not excluded from its build input, and keeps the same startup sequence and unprivileged account as before.
- **AC-6**: A6: The repository contains no remote production deployment definition, no deployment-only startup material, no deployment settings example and no automated image publication step, while the engine's image definition and its local container demo remain and describe the same runtime layout.
- **AC-7**: A7: The build-input check runs as part of the suite, fails when a copied source is missing or excluded from the build input, and covers the same sources as before.
- **AC-8**: A8: Review of the repository documentation confirms that none of it advertises or instructs the removed deployment capability, that the deployment guide is gone, and that the local container image, the local container demo and any corrected operator notes are described accurately.
- **AC-9**: A9: Release approval for staging and production, the compliance acknowledgement, reconciliation decisions and file-proposal decisions behave exactly as before this change.
- **AC-10**: A10: The full suite passes, no remaining test was removed, skipped or weakened, and the deployment-only tests no longer exist.

## Work Packages

### 1. Deployment capability absent from the engine's command surface, behaviour, messages and recorded command outcomes
- R1: The engine offers no remote deployment capability: its command surface, help and handling expose no deployment operation, sub-action or option, and a request to deploy is rejected the way any unknown request is rejected, leaving no settings, no image and no remote state behind.
- R2: No engine behaviour reaches a remote host for deployment: no remote session, no checking or installing of container tooling on a remote host, no building or publishing of the engine image for a remote host, no writing of remote runtime configuration, no reporting of a remote service's status or logs, no restarting of a remote service and no archive of a remote deployment.
- R3: Messages and defaults that existed only for the removed deployment capability are gone, while messages bound to staging and production release approval keep their current wording and meaning.
- R4: The engine's forwarded-command surface and its recorded comparison carry no deployment entry, and every remaining command's recorded outcome is unchanged.
- A1: Asking the engine to deploy fails as an unknown request and the engine's help offers no deployment operation or sub-action.
- A2: No message or default that existed only for the removed capability is produced any more, while the release-approval messages are unchanged.
- A3: The forwarded-command comparison passes for every remaining command with its recorded outcome unchanged and with no deployment entry present.

### 2. The declared real-terminal command-surface scenario passes with recorded expectations naming only commands that exist
- R5: The declared real-terminal command-surface scenario exercises the installed engine's command surface from a real interactive terminal session and compares each command it drives with its recorded outcome; after this change its recorded expectations name only commands that exist, every command it exercises keeps its recorded outcome unchanged, it passes as part of the declared end-to-end run, and none of its other checks is removed or weakened.
- A4: The declared real-terminal command-surface scenario passes against the installed engine in the declared end-to-end run for this task, its recorded expectations name only commands that exist after the removal, every command it exercises keeps its recorded outcome, and no other check of that scenario was removed or weakened.

### 3. Deployment-only material removed while the engine's own image, local demo and build-input check keep working
- R6: The engine's own container image still builds from the repository and starts the engine with the same behaviour as before — preparing the data location and then running the engine under an unprivileged account — and copies only material that remains in the repository.
- R7: Material that existed only for remote deployment is removed: the remote production deployment definition, the deploy-only container startup material, the deployment settings example and the automated image publication step; the engine's own image definition and its local container demo remain and stay consistent with each other.
- R8: The existing check that the image build input carries every source the image copies keeps its coverage against the repository's own image build instead of the removed deployment code: it still fails when a copied source is missing from the repository or excluded from the build input, and it still covers the same set of sources.
- A5: The image definition copies only sources present in the repository and not excluded from its build input, and keeps the same startup sequence and unprivileged account as before.
- A6: The repository contains no remote production deployment definition, no deployment-only startup material, no deployment settings example and no automated image publication step, while the engine's image definition and its local container demo remain and describe the same runtime layout.
- A7: The build-input check runs as part of the suite, fails when a copied source is missing or excluded from the build input, and covers the same sources as before.

### 4. Documentation aligned with the capabilities that exist
- R9: Repository documentation contains no instruction to deploy the engine to a remote host and no mention of the removed deployment operation, its sub-actions, its settings or image publication of the engine, and the deployment guide is gone; statements that a human approves staging and production deployment keep their meaning.
- R10: Documentation that remains describes the engine's local container image and its local container demo accurately, and any operator note that pointed at removed deployment material points only at material that exists.
- A8: Review of the repository documentation confirms that none of it advertises or instructs the removed deployment capability, that the deployment guide is gone, and that the local container image, the local container demo and any corrected operator notes are described accurately.

### 5. Release approval, reconciliation, proposal decisions and suite integrity preserved
- R11: Staging and production release approval, the jurisdiction compliance acknowledgement, reconciliation decisions, file-proposal decisions and the meaning of acceptance criteria keep exactly their current behaviour.
- R12: The repository's test suite stays green: tests that existed only for the removed deployment capability are gone, and no remaining test is deleted, skipped or weakened.
- A9: Release approval for staging and production, the compliance acknowledgement, reconciliation decisions and file-proposal decisions behave exactly as before this change.
- A10: The full suite passes, no remaining test was removed, skipped or weakened, and the deployment-only tests no longer exist.

## End-to-end Scope

—

## Scope Boundaries

- Removal of the engine's remote deployment operation, its sub-actions, options, behaviour behind it and every path that exists only to reach a remote host for deployment.
- Removal of material that exists only for remote deployment: the remote production deployment definition, deploy-only container startup material, any deployment settings example and the automated image publication step.
- Removal of deployment-only user-facing messages and of the deployment guide, and alignment of the remaining documentation and operator notes so nothing advertises or points at the removed capability or material.
- Preservation of the engine's own container image (same copied sources, same startup behaviour, same unprivileged account) and of its local container demo.
- Re-pointing, not weakening, of the existing check that the image build input carries every source the image copies.
- Removal of the deployment entry from the forwarded-command surface and from its recorded comparison, with every other recorded outcome left untouched.
- Keeping the declared real-terminal command-surface scenario passing against the installed engine, with its recorded expectations naming only commands that exist after the removal and every remaining command's recorded outcome unchanged.
- Removal of the tests that exist only for the removed capability, with the rest of the suite staying green.
- Removing the dead deployment entry from the engine's interactive console command list, its suggestions and completion, and aligning console help, diagnostics output and console command documentation with the capabilities that exist — that alignment belongs to a later task of the same release so console commands have a single owning task.
- Cleaning the agent action vocabulary and prompt instructions that list missing actions, the declared-but-unhandled reject action, the controlling agent's obsolete accept operation and unknown-operation handling, and dead rejection helper code — these belong to a later task of the same release.
- Any change in the separate terminal client repository, which has no deployment operation.
- Any change to staging and production release approval gates, the jurisdiction compliance acknowledgement, reconciliation decisions, file-proposal decisions, or the meaning of acceptance criteria.
- Any change to the process description of deployment as a human approval gate.
- Rewriting historical decision records that describe the deployment utility as a past decision, or a general documentation rewrite beyond material that advertises or points at the removed capability.
- Re-adding deployment or any replacement remote deployment path in this task.
- Adding any automated check that reads documentation text.
- Adding end-to-end scenarios, removing declared scenarios, or changing the expectations of any declared scenario other than the command-surface expectations this change makes obsolete.

## Risks

- The startup material the engine's own container image relies on lives with the removed deployment material; deleting it without preserving the image's startup behaviour would break the image or leave the engine running with elevated privileges.
- The image build-input check currently depends on the removed deployment code; removing that code without re-pointing the check would break the suite or silently drop its coverage.
- The declared real-terminal command-surface scenario observes the installed engine's offered commands and their recorded outcomes; leaving a deployment expectation there, or carelessly editing the recorded outcomes of the commands that remain, makes the declared end-to-end run red or hides a real regression.
- The recorded command comparison contains a deployment outcome; leaving it makes the comparison fail, while careless editing of other recorded outcomes could hide a real regression.
- The change touches many tests and documents at once; there is a risk of weakening or skipping unrelated checks to get the suite green instead of removing only what described the removed capability.
- Removing the automated image publication step removes automated publication of the engine image; if automatic publication is still expected, that expectation would be unmet.
- The interactive console and the agent action vocabulary still name deployment after this task by design of the release order; later tasks of the same release close them, so they are not defects of this task.

## Open Questions

- None.

## Assumptions

- The declared real-terminal scenario daemon_command_surface drives the installed engine's command surface from a real interactive terminal session and compares each command it exercises with a recorded expected outcome, so this task's change to the offered command set is observed by that scenario; the task therefore declares exactly that run and that single scenario and keeps its recorded expectations aligned with the commands that exist after the removal, without touching its other checks or the recorded outcomes of the commands that remain.
- The recorded comparison of forwarded commands is a separate, repository-suite comparison of each command's outcome with its recorded baseline; its deployment entry goes, and nothing else in it changes.
- The startup material the engine's own container image uses currently lives with the removed deployment material and may be kept in an equivalent form where the image still needs it; where it lives is a developer decision as long as the image keeps the same startup behaviour and unprivileged account.
- The automated image publication step counts as deployment-only material and is removed; no image publication remains afterwards.
- Assembling a remote image build input belongs to the removed deployment code; the image build-input check is re-pointed to the repository's own image build and its exclusion rules.
- No deployment settings example exists in the repository today; if any material serves only as one it is removed, and exclusion rules that merely mention deployment settings are harmless.
- An operator note that referenced the removed production deployment definition points instead at the local container demo, which already carries the sandbox profile.
- Historical decision records that describe the deployment utility as a past decision are not rewritten; only material that advertises or instructs the capability is aligned.
- The owner's recorded answer about next-release selection criteria (only already recorded information decides, otherwise the existing queue order decides) settles nothing in this task and is not re-opened; the deployment removal is fully decided by the owner's recorded decisions.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the engine-side deployment removal task (release 2, task 1).
- 1.1.0 — requirements and acceptance grouped into cohesive work packages; implementation details and tool names removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; documentation correctness set to review only.
- 1.2.0 — every work package given a title; remaining implementation wording removed from assumptions.
- 1.3.0 — completeness defect fixed: the specification now states that the declared real-terminal command-surface scenario observes the installed engine's offered command set and its recorded outcomes, declares exactly that run with the single scenario daemon_command_surface, and makes keeping it green with its recorded expectations aligned — every remaining command's recorded outcome unchanged and no other check removed or weakened — part of this task; scope, outcome, user experience, assumptions, risks, goals, one requirement, one acceptance criterion and the work packages were updated accordingly.
- 1.4.0 — work packages regrouped: the declared real-terminal command-surface scenario and its recorded expectations now form their own work package carrying requirement index 4 (R5) together with acceptance index 3 (A4), the deployment-absence package carries requirements 0-3 with acceptance 0-2, and every requirement and acceptance index belongs to exactly one work package; no other scope changed.
