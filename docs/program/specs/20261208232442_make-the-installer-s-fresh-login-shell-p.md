# Task Spec: Make the installer's fresh-login-shell PATH check complete and pass

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the installer's fresh-login-shell PATH check complete and pass |
| Project | — |
| Task | `20261208232442_make-the-installer-s-fresh-login-shell-p` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-08T23:24:42+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

After the client is installed, the installer's own post-install verification of a fresh login shell is cut off after roughly a second, before that shell has answered. The installer therefore never learns what a new terminal session resolves, records nothing about it, cannot let the check pass, and the project's own checks do not finish clean. The owner is left with a client that a new terminal does not find while the installer gives no usable account of why.

**Outcome:** A newly opened terminal session finds the installed client by name with no action by the owner. The installer's verification waits for the shell's real answer, records what that session resolved, and reports a truthful pass or a clear failure; a run whose verification failed never claims a successful installation. The project's own checks finish with no failures, and the installation instructions read correctly.

## Product Intent

The delivered installation must work as shipped: after installing, the owner opens a new terminal and the client is simply there. A check the installer performs must produce real evidence rather than an assumed or silent result.

## User Experience

The owner runs the installation, sees the installer state what the new terminal session resolved for the client, and — when it succeeded — opens a new terminal, types the client's name and it starts, with no configuration editing. If the verification fails, the installer says plainly that the installation is not usable yet, which configuration change it made, where the client was placed, what the new session resolved and what to do next.

## Roadmap

—

## Goals

- Make the installer's fresh-session verification wait for and use the shell's real answer so that it completes and can pass.
- Make the installer state what the new terminal session resolved and make its final result truthful on both success and failure.
- Keep the installation working as shipped, with no hand editing, and safe to repeat.
- Bring the project's own checks to a clean finish without weakening any existing check and without any automated check whose subject is documentation text.

## Non-Goals

- Changing the client or its terminal behaviour
- Changing where the client is installed or how it is packaged
- Adding a second installation entry point, a skip-verification option or an interactive prompt
- Requiring the owner to edit configuration or repair the installation by hand
- Publishing, tagging or releasing anything
- Removing, skipping or relaxing any check unrelated to this verification in order to get a green run
- Adding or keeping an automated check whose subject is documentation text

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The owner will not hand-edit configuration or otherwise repair a misbehaving installer by hand; the delivered installation must work as shipped. | docs/program/decisions.md D-024 — owner message: «Я НЕ БУДУ НИЧЕГО ДОПИСЫВАТЬ ЭТО НЕПРАВИЛЬНО СРАБОТАВШИЙ УСТАНОВЩИК — НУЖНО ЕГО ЧИНИТЬ» |
| — | The installation must work as shipped, including from a new terminal after install; a stable installed copy is required rather than running from a working copy of the product. | docs/program/decisions.md D-027 |
| — | Automated checks whose subject is documentation text are forbidden by the project process; documentation is judged by reading it. | docs/program/decisions.md D-023; FORGEL.md and AGENTS.md (D-106) forbid such checks |
| — | Verification on stubs or simulated input does not count; real behaviour must be exercised. | docs/program/decisions.md D-020, applied here to the shell the installer starts |

## Functional Requirements

- **FR-1**: The installer's post-install verification of a fresh login shell runs until that shell finishes answering, instead of being abandoned while the shell is still starting up because a short fixed amount of time has passed.
- **FR-2**: The verdict of that verification is decided only by what the fresh login shell reports: it passes when that shell resolves the installed client and fails when it does not.
- **FR-3**: The verification may be limited by an upper bound, but reaching that bound counts as a failure of the check — never as a pass and never as silence.
- **FR-4**: Every run of the verification records what the fresh login shell resolved: the location at which the client was found, or a plain statement that it was not found, present on success and on failure and shown in the installer's own output.
- **FR-5**: When the verification fails, the installer's message states the configuration change it made, where the client was placed, what the fresh session resolved and a concrete next step.
- **FR-6**: The installer's final result is truthful: a run whose verification failed never reports a successful installation, and a run whose verification passed reports success.
- **FR-7**: The installation keeps its existing behaviour: the client is placed in the same location, the configuration change is applied once, and running the installation again changes nothing else in the owner's configuration.
- **FR-8**: After a successful installation a newly opened login shell finds the client by name with no configuration editing by the owner, including when the shell that was checked is not the session that performed the installation.
- **FR-9**: The project's own checks finish with no failures: the checks covering this verification describe the corrected behaviour, and no existing check is deleted, skipped or weakened to achieve that.
- **FR-10**: Correctness of the installation instructions is established by reading them; no automated check has documentation text as its subject.

## User Stories

- As the owner, I want a newly opened terminal to find the installed client by name without my editing anything, so that the installation is actually usable as shipped.
- As the owner, I want the installer to tell me what the new terminal session resolved, so that I can see whether the installation worked and why it did not if it failed.
- As the owner, I want a failed verification to state the configuration change made, where the client went and what the new session resolved, so that I do not have to reconstruct it myself.

## Acceptance Criteria

- **AC-1**: A login shell that takes considerably longer than a second to start still yields a verdict based on its own answer, and the run does not end with the check abandoned.
- **AC-2**: When the installed client is reachable from a fresh login shell, the verification passes and the run reports a successful installation.
- **AC-3**: When a fresh login shell does not resolve the client, the verification fails and the run reports a failed installation rather than a success.
- **AC-4**: A shell that never answers makes the check fail with a message that the shell did not answer; the installation neither hangs nor passes.
- **AC-5**: The installer's output, on both success and failure, states what the fresh login shell resolved for the client — the location found, or that it was not found.
- **AC-6**: A failing verification's message shows the configuration change the installer made, where the client was placed and what the fresh session resolved, together with a concrete next step.
- **AC-7**: A newly opened login shell finds the client by name after a successful run without the owner changing any configuration; review confirms that the reported success matches that outcome.
- **AC-8**: Running the installation again leaves the configuration change applied once and leaves the rest of the owner's configuration unchanged.
- **AC-9**: The project's own checks complete with no failures, and review confirms that no existing check was deleted, skipped or weakened.
- **AC-10**: Review confirms that the installation instructions agree with what the installer actually does, and that no automated check has documentation text as its subject.

## Work Packages

### 1. Verification completes and decides from the shell's own answer
- The installer's post-install verification of a fresh login shell runs until that shell finishes answering, instead of being abandoned while the shell is still starting up because a short fixed amount of time has passed.
- The verdict of that verification is decided only by what the fresh login shell reports: it passes when that shell resolves the installed client and fails when it does not.
- The verification may be limited by an upper bound, but reaching that bound counts as a failure of the check — never as a pass and never as silence.
- A login shell that takes considerably longer than a second to start still yields a verdict based on its own answer, and the run does not end with the check abandoned.
- When the installed client is reachable from a fresh login shell, the verification passes and the run reports a successful installation.
- When a fresh login shell does not resolve the client, the verification fails and the run reports a failed installation rather than a success.
- A shell that never answers makes the check fail with a message that the shell did not answer; the installation neither hangs nor passes.

### 2. Recorded evidence and a truthful reported result
- Every run of the verification records what the fresh login shell resolved: the location at which the client was found, or a plain statement that it was not found, present on success and on failure and shown in the installer's own output.
- When the verification fails, the installer's message states the configuration change it made, where the client was placed, what the fresh session resolved and a concrete next step.
- The installer's final result is truthful: a run whose verification failed never reports a successful installation, and a run whose verification passed reports success.
- The installer's output, on both success and failure, states what the fresh login shell resolved for the client — the location found, or that it was not found.
- A failing verification's message shows the configuration change the installer made, where the client was placed and what the fresh session resolved, together with a concrete next step.

### 3. A working installation that survives being repeated
- The installation keeps its existing behaviour: the client is placed in the same location, the configuration change is applied once, and running the installation again changes nothing else in the owner's configuration.
- After a successful installation a newly opened login shell finds the client by name with no configuration editing by the owner, including when the shell that was checked is not the session that performed the installation.
- A newly opened login shell finds the client by name after a successful run without the owner changing any configuration; review confirms that the reported success matches that outcome.
- Running the installation again leaves the configuration change applied once and leaves the rest of the owner's configuration unchanged.

### 4. Honest project checks and instructions judged by reading
- The project's own checks finish with no failures: the checks covering this verification describe the corrected behaviour, and no existing check is deleted, skipped or weakened to achieve that.
- Correctness of the installation instructions is established by reading them; no automated check has documentation text as its subject.
- The project's own checks complete with no failures, and review confirms that no existing check was deleted, skipped or weakened.
- Review confirms that the installation instructions agree with what the installer actually does, and that no automated check has documentation text as its subject.

## End-to-end Scope

—

## Scope Boundaries

- How long the installer's fresh-session verification waits and what decides its verdict
- What the installer records and shows about what the fresh login shell resolved
- The message and the final result the installer reports on success and on failure
- Keeping the existing installation behaviour and repeated-run behaviour intact
- Making the project's own checks consistent with the corrected behaviour and green
- Correctness of the installation instructions as text, judged by reading
- Changing the client or its terminal behaviour
- Changing where the client is installed or how it is packaged
- Adding a second installation entry point, a skip-verification option or an interactive prompt
- Requiring the owner to edit configuration or repair the installation by hand
- Publishing, tagging or releasing anything
- Removing, skipping or relaxing any check unrelated to this verification in order to get a green run
- Adding or keeping an automated check whose subject is documentation text

## Risks

- The verdict may be limited in more than one place; lifting only one limit can still cut the check off before the shell answers.
- The shell the installer starts may apply different configuration than the installer updates, so a genuine pass requires the installer to update configuration a fresh terminal session actually applies — resolved by understanding, not by waiting longer.
- A longer wait without an enforced upper bound could hang the installation; such a bound must always count as failure.
- Slow machines make tight timing assumptions flaky, so the behaviour can regress again.
- Unrelated changes risk the change set being rejected as out of scope.
- A green run might be bought by weakening the checks that currently encode the short limit, removing the evidence the owner asked for.
- A simulated or stand-in shell would satisfy the letter of the check while leaving the real new-terminal case unproven.

## Open Questions

- None.

## Assumptions

- The installer under change is the one shipped with this project and installs the client alongside the engine.
- Being stopped after about a second describes the currently observed limit; the requirement is that the verdict comes from the shell's own answer whatever that limit is.
- The record of what the shell resolved is shown in the installer's own output; no separate reporting convention is required.
- A bounded wait is acceptable for a shell that has genuinely stopped responding, provided it fails loudly and never passes.
- Delivering a working installation includes the installer updating the configuration a fresh login shell actually applies; that is part of the installation, not a change to the client.
- The installation instructions are corrected by reading when the verification's behaviour changes.

## Related Documents

- docs/install.md
- README.md
- FORGEL.md
- AGENTS.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification for making the installer's fresh-session verification complete, record the shell's answer, pass on a working installation, and leave the project's own checks green.
- 1.1.0 — grouped requirements and acceptance into four titled work packages; removed implementation detail from every behaviour list; kept instruction correctness as review-only.
- 1.2.0 — gave every work package a title; restated the fresh-session result in plain, user-visible terms.
