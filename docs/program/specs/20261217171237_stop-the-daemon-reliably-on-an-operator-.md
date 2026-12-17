# Task Spec: Stop the daemon reliably on an operator interrupt regardless of inherited signal disposition

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stop the daemon reliably on an operator interrupt regardless of inherited signal disposition |
| Project | — |
| Task | `20261217171237_stop-the-daemon-reliably-on-an-operator-` |
| Plan | `20261215193224_native-tool-calling-for-the-controlling-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T17:12:37+00:00 |
| Source | Plan `20261215193224_native-tool-calling-for-the-controlling-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine's background daemon accepts a stop request only from the terminate signal. A daemon started from an environment that already ignores the interrupt keeps running after an operator interrupts it, keeps holding the live work slot, and work that arrives afterwards waits instead of being picked up.

**Outcome:** An operator interrupt and an operator terminate both stop a running daemon promptly and free the live work slot it holds, even when the environment the daemon was started from had the interrupt ignored before startup. The signal behaviour that was in force before the daemon took over the interrupt and the terminate is restored when that handling ends. The repository's tests prove that an interrupt stops the daemon and frees the work slot, including when the interrupt was ignored before startup.

## Product Intent

An operator must be able to stop the engine daemon with either the interrupt or the terminate and rely on the engine becoming free immediately, so no leftover process keeps the work slot and later owner messages are answered instead of waiting.

## User Experience

The operator interrupts the running daemon and it stops at once, freeing the work slot, so the next engine run picks up the work. Before this change the same action left the daemon alive and holding the slot, and messages sent afterwards were deferred.

## Roadmap

—

## Goals

- An interrupt stops the daemon as reliably as a terminate does.
- The live work slot is freed whenever the daemon stops, whichever signal stopped it.
- An inherited ignored interrupt no longer prevents the daemon from being stopped.
- The signal behaviour of the process is returned to what it inherited once the stop handling ends.
- The behaviour is proven by the repository's tests, including the inherited-ignored case.

## Non-Goals

- Changing how the work slot is owned, renewed or judged stale
- Changing what the daemon does during a normal working cycle or how projects and tasks are selected
- Handling any signal other than the interrupt and the terminate
- Changing the engine's client-facing command surface or any other surface
- Adding or changing end-to-end scenarios

## User Decisions

| — | No explicit user decisions were recorded in this conversation. | — |

## Functional Requirements

- **FR-1**: A running daemon that receives an operator interrupt stops promptly instead of continuing to run.
- **FR-2**: Whenever a running daemon stops through an interrupt or through a terminate, the live work slot it holds is freed, so the slot is available as soon as the daemon is gone.
- **FR-3**: After the daemon has stopped, work that arrives for the engine is picked up by a later run instead of waiting because a stopped daemon still holds the slot.
- **FR-4**: Both the interrupt and the terminate stop the daemon; neither signal is the only way to stop it.
- **FR-5**: A daemon whose environment had the interrupt ignored before it started still stops on an interrupt.
- **FR-6**: The daemon accepts the stop request on the interrupt and on the terminate regardless of what each signal did in the environment before the daemon started.
- **FR-7**: When the daemon's stop handling ends, the signal behaviour that was in force before it started is restored for both the interrupt and the terminate.
- **FR-8**: Normal daemon operation is unchanged: a daemon that receives neither an interrupt nor a terminate keeps working as before, and the existing rules of the work slot still apply.
- **FR-9**: The repository's tests prove that an interrupt stops a daemon and frees the work slot, and that this also holds when the interrupt was ignored before startup.
- **FR-10**: Existing daemon and work-slot tests remain in force and are not removed or weakened.

## User Stories

- As an operator, I want an interrupt to stop the engine daemon so that I do not have to hunt for a process that keeps running.
- As an operator, I want the work slot freed as soon as the daemon stops so that messages I send afterwards are answered instead of waiting.
- As an operator, I want the daemon to stop on an interrupt even when the environment I started it from ignored that signal so that the startup environment does not matter.

## Acceptance Criteria

- **AC-1**: A running daemon that holds the work slot stops with a successful outcome promptly after an interrupt is delivered to it, judged by the repository's own checks.
- **AC-2**: Immediately after an interrupt stops the daemon, no live work slot is held and a later run can take it, judged by the repository's own checks.
- **AC-3**: A terminate delivered to a running daemon still stops it and frees the work slot, exactly as before this change, judged by the repository's own checks.
- **AC-4**: A daemon started from an environment where the interrupt was ignored before startup stops promptly on the interrupt and frees the work slot, judged by the repository's own checks.
- **AC-5**: After the daemon's stop handling ends, the interrupt and terminate behaviour it inherited is restored, judged by the repository's own checks.
- **AC-6**: The repository's own checks include and pass proof that an interrupt stops the daemon and frees the work slot, for both the ordinary case and the case where the interrupt was ignored before startup, judged by the repository's own checks.
- **AC-7**: Existing behaviour is preserved: a daemon does not start while a live slot is held elsewhere, the slot keeps being renewed, a failed renewal keeps being retried, and the stale window is unchanged, judged by the repository's own checks.

## Work Packages

### 1. Interrupt stops a running daemon and frees its work slot
- A running daemon that receives an operator interrupt stops promptly instead of continuing to run.
- Whenever a running daemon stops through an interrupt or through a terminate, the live work slot it holds is freed, so the slot is available as soon as the daemon is gone.
- After the daemon has stopped, work that arrives for the engine is picked up by a later run instead of waiting because a stopped daemon still holds the slot.
- Both the interrupt and the terminate stop the daemon; neither signal is the only way to stop it.
- A running daemon that holds the work slot stops with a successful outcome promptly after an interrupt is delivered to it, judged by the repository's own checks.
- Immediately after an interrupt stops the daemon, no live work slot is held and a later run can take it, judged by the repository's own checks.
- A terminate delivered to a running daemon still stops it and frees the work slot, exactly as before this change, judged by the repository's own checks.

### 2. Stop behaviour independent of the inherited signal state, and restoration of that state
- A daemon whose environment had the interrupt ignored before it started still stops on an interrupt.
- The daemon accepts the stop request on the interrupt and on the terminate regardless of what each signal did in the environment before the daemon started.
- When the daemon's stop handling ends, the signal behaviour that was in force before it started is restored for both the interrupt and the terminate.
- A daemon started from an environment where the interrupt was ignored before startup stops promptly on the interrupt and frees the work slot, judged by the repository's own checks.
- After the daemon's stop handling ends, the interrupt and terminate behaviour it inherited is restored, judged by the repository's own checks.

### 3. Proof of the new behaviour and preservation of existing behaviour
- Normal daemon operation is unchanged: a daemon that receives neither an interrupt nor a terminate keeps working as before, and the existing rules of the work slot still apply.
- The repository's tests prove that an interrupt stops a daemon and frees the work slot, and that this also holds when the interrupt was ignored before startup.
- Existing daemon and work-slot tests remain in force and are not removed or weakened.
- The repository's own checks include and pass proof that an interrupt stops the daemon and frees the work slot, for both the ordinary case and the case where the interrupt was ignored before startup, judged by the repository's own checks.
- Existing behaviour is preserved: a daemon does not start while a live slot is held elsewhere, the slot keeps being renewed, a failed renewal keeps being retried, and the stale window is unchanged, judged by the repository's own checks.

## End-to-end Scope

—

## Scope Boundaries

- Stopping a running daemon promptly on the interrupt as well as on the terminate
- Freeing the live work slot the daemon holds whenever it stops through either signal
- Accepting the stop request on both signals regardless of whether the environment had the interrupt ignored before startup
- Restoring the signal behaviour that was in force before the daemon took over the interrupt and the terminate when that handling ends
- Repository tests that prove an interrupt stops the daemon and frees the work slot, including when the interrupt was ignored before startup
- Changing how the work slot is owned, renewed or judged stale
- Changing what the daemon does during a normal working cycle or how projects and tasks are selected
- Handling any signal other than the interrupt and the terminate
- Changing the engine's client-facing command surface or any other surface
- Adding or changing end-to-end scenarios

## Risks

- If the interrupt is taken over only when it was not already ignored, the inherited-ignored case still leaves the daemon running.
- If the inherited signal behaviour is not restored, the environment that started the daemon keeps an altered signal state after the stop handling ends.
- If the work slot is freed only on the terminate path, an interrupt stops the daemon but leaves the slot occupied.
- Proof that relies on live behaviour can make the repository's checks slow or unstable if it is not kept lean.

## Open Questions

- None.

## Assumptions

- Freeing the work slot is part of the daemon's normal stop path, so having the interrupt take the same stop path is what frees it.
- The behaviour of the declared end-to-end surface is not touched by this change, so the repository's own checks suffice as proof.
- The change already prepared for the engine repository carries the intended behaviour; this specification states what that behaviour must deliver.

## Related Documents

- `docs/program/decisions.md`

## Revision History

- 1.0.0 — initial specification
- 1.1.0 — grouped the requirements and acceptance criteria into cohesive work packages and removed implementation detail from the specification
- 1.2.0 — gave every work package a title
