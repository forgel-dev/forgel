# Task Spec: Verify the daemon single command surface in a real end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify the daemon single command surface in a real end-to-end run |
| Project | — |
| Task | `20261218143701_verify-the-daemon-single-command-surface` |
| Plan | `20261218141512_both-installers-create-their-own-isolate` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T14:37:01+00:00 |
| Source | Plan `20261218141512_both-installers-create-their-own-isolate` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Command handling has moved into the daemon and the delivered client installation relies on the engine reporting and stopping its daemon, but without a real run of the installed engine together with the delivered client installation, the delivered command surface could pass unit-level checks while failing in an actual terminal session, bypassing the daemon, diverging from documented results, breaking daemon lifecycle operations, or leaving the delivered installation failing on daemon operations the real engine does not provide.

**Outcome:** One named real end-to-end scenario runs the installed engine from an interactive terminal session and runs the delivered client installation against that real installed engine as part of the local product stack: operations invoked through the command surface are handled by a running daemon (one is started when none runs), reporting on and stopping the daemon stay direct lifecycle operations, the delivered installation reports the worker state, stops the running worker that belongs to the engine and starts a worker without meeting an unsupported operation, every exercised outcome is compared with the documented behaviour or recorded outcome of the previous direct handling path, what program callers receive is preserved, state is reset between scenarios, the scenario fails on regression, and it is recorded in the declared end-to-end set with its justification.

## Product Intent

One engine daemon owns command handling: the command surface only forwards work into the daemon, while starting, stopping and reporting on the daemon remain direct lifecycle operations. This task proves in a real installed run that the delivered command surface works and that the engine provides the daemon capabilities the delivered client installation already relies on, so the delivered installation works against the real engine instead of a substitute.

## User Experience

The owner runs the installed engine from an interactive terminal session. The first command, sent while no daemon runs, starts one daemon and completes through it; later commands are answered by that same running daemon. Reporting on and stopping the daemon behave as direct lifecycle operations and identify the installed engine the daemon runs from. Running the delivered client installation against that same installed engine, its worker handling reports the current worker state, stops the running worker that belongs to the engine and starts a worker, without encountering an operation the engine does not provide. Program callers receive the same documented results and outcomes as before command handling moved into the daemon.

## Roadmap

—

## Goals

- Prove from a real interactive terminal session with the installed engine that operations invoked through the command surface are answered by a running daemon, which is started when none runs.
- Prove that reporting on and stopping the daemon remain direct lifecycle operations.
- Prove that the delivered client installation, executed against the real installed engine, reports the worker state, stops the engine's own worker and starts a worker without meeting an unsupported operation.
- Prove that exercised operations keep their documented or recorded baseline outcomes, including what program callers receive, without relying on a live directly processed path.
- Deliver that proof as one deterministic, state-isolated, regression-failing named scenario recorded in the declared end-to-end set with its justification.

## Non-Goals

- Implementing or redesigning forwarding behaviour, daemon reporting and stopping, or the client installation beyond what the scenario verifies.
- Changing the delivered client installation, the checks it performs, or the capabilities it expects from the engine.
- Later user-message work: interrupting background work at a step boundary and routing a message through the chat agent.
- Redesigning the interactive client's screen behaviour.
- Changing the command surface, its arguments, or the documented results program callers receive.
- Changing the roadmap, pipeline stages or published releases.
- Adding or claiming more than the one named end-to-end scenario affected by this task.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The delivered client installation expects the engine to support daemon status and stop operations while the real engine only implements starting the daemon; this is a bug to fix so the delivered installation works with the real engine. | Recorded decision D-106, owner's message item 1 |
| — | All commands that currently go through the command line must also live inside the daemon: all direct processing happens inside the daemon, and the command interface only forwards the call to it. | Recorded decision D-109, owner's message item 3 |
| — | A forwarded command always runs inside the daemon; when none is running the engine starts one first and the command completes through it, while starting, stopping and reporting on the daemon itself remain direct operations because they control the daemon rather than being served by it. | Recorded owner answer to planner question q-8399274988fb |
| — | Every client-facing operation is a parameterized command whose result a program caller can read, and the active project is an engine-side session. | Recorded decision D-007 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | Recorded decision D-051 |
| — | Verification on substitutes or simulated input does not count; the real delivered product's handling must be exercised. | Recorded decision D-020 |

## Functional Requirements

- **FR-1**: The scenario drives the installed engine from a real interactive terminal session as the owner would; no simulated user input, fake screen, recorded transcript or substitute replacing the daemon or the engine is used, and only genuinely external calls may be substituted.
- **FR-2**: When no daemon is running and an operation is invoked through the command surface, exactly one daemon is started and the operation completes through that running daemon, which remains available afterwards.
- **FR-3**: When a daemon is already running, every operation invoked through the command surface is answered by that same daemon; no second daemon starts and no such operation completes outside it.
- **FR-4**: Reporting on and stopping the daemon remain direct lifecycle operations rather than forwarded work: reporting states whether a daemon runs and which installed engine it runs from, stopping ends only the engine's own daemon, and starting yields one daemon.
- **FR-5**: The delivered client installation, run against the real installed engine as part of the local product stack, reports the daemon worker state, stops the running worker that is the engine's own and starts a worker, without failing on an operation the engine does not provide.
- **FR-6**: The client side of the run is the delivered installation and the checks it performs, not a stand-in that implements daemon operations the real engine lacks.
- **FR-7**: For every operation the scenario exercises, the expected outcome comes from documented behaviour or the recorded outcome of the previous direct handling path, and the scenario never needs a live directly processed execution to establish that expectation.
- **FR-8**: An operation that fails preserves the documented or recorded failure outcome of the previous direct handling path and leaves the daemon running and usable for later operations.
- **FR-9**: For the worker operations the delivered installation performs, the engine's real answers match what that installation already relies on: reporting identifies the running worker and the installed engine it runs from, stopping ends only the engine's own worker, and starting yields a worker.
- **FR-10**: The scenario has an outcome that is deterministic and can be verified reliably across repeated runs.
- **FR-11**: State is fully reset between the scenario and the other scenarios or related groups, so execution order cannot affect any outcome, and the cost of that reset stays proportionate to the goal it serves.
- **FR-12**: The scenario reports failure when the guaranteed behaviour regresses: an operation is not answered by a running daemon, a daemon is not started when none runs, a lifecycle operation is treated as forwarded work, daemon reporting or stopping is wrong, the delivered installation meets an unsupported or wrongly shaped worker operation, or an observed outcome diverges from the baseline.
- **FR-13**: The scenario is recorded in the product's declared end-to-end set under its own name with a justification of the behaviour it guards, and this task adds or changes only that scenario and claims no other declared scenario.

## User Stories

- As a project owner, I want a real terminal run of the installed engine to prove my commands are handled through the daemon, so I can trust the delivered command surface outside unit-level checks.
- As a project owner, I want a daemon to start automatically when none is running, so my first command works without a separate manual step.
- As a project owner, I want reporting on and stopping the daemon to stay direct lifecycle operations, so I can always inspect or end the daemon even when it is busy.
- As a user of the delivered client installation, I want the installation itself, run against the real installed engine, to report the worker state, stop the engine's own worker and start a worker, so installation and update work against the real engine instead of a substitute.
- As a release auditor, I want every exercised operation compared with its documented or recorded baseline, so parity is proven even though no live directly processed path remains.

## Acceptance Criteria

- **AC-1**: The named scenario passes on the full local product stack when the installed engine is driven from a real interactive terminal session, and reports failure if user input was simulated or the daemon or engine was replaced by a substitute.
- **AC-2**: From a session with no daemon, the first operation invoked through the command surface starts one daemon and completes through it; reporting then shows that daemon running from the installed engine; a later operation is served by the same daemon without starting another.
- **AC-3**: Reporting and stopping behave as direct lifecycle operations: reporting neither starts a daemon nor becomes forwarded work, stopping ends only the engine's own daemon, and no daemon remains after stopping.
- **AC-4**: The delivered client installation, run against the real installed engine, reports the worker state, stops the running worker determined to be the engine's own and starts a worker without failing on an unknown operation; the run uses the delivered installation and the checks it performs rather than a stand-in.
- **AC-5**: For every operation exercised, the scenario's expected outcome comes from documented behaviour or the recorded baseline of the previous direct handling path, and the run does not depend on a live directly processed execution existing in the delivered release.
- **AC-6**: The outcome observed and what a program caller receives match the baseline for every exercised operation, including a failing operation after which the daemon remains running and usable.
- **AC-7**: For the worker operations of the delivered installation, the engine's real answers match what that installation relies on — the running worker identified together with the installed engine it runs from, only the engine's own worker ended, a worker present after starting — with no unsupported operation reported.
- **AC-8**: The scenario yields the same outcome when run alone and when run after other scenarios of the declared set, showing that earlier state does not leak into its result, and the reset cost stays proportionate.
- **AC-9**: When any guarded behaviour regresses — including an operation not answered by a running daemon, a daemon not started when none runs, a lifecycle operation treated as forwarded work, or the delivered installation meeting an unsupported or wrongly shaped worker operation — the scenario reports failure instead of success.
- **AC-10**: Independent review confirms that the declared end-to-end set names the scenario this task adds with its justification, that this task adds or changes only that scenario and claims no other declared scenario, and that the scenario exercises the delivered client installation against the real installed engine instead of a stand-in.

## Work Packages

### 1. Real terminal run of the delivered command surface and delivered client installation
- The scenario drives the installed engine from a real interactive terminal session as the owner would; no simulated user input, fake screen, recorded transcript or substitute replacing the daemon or the engine is used, and only genuinely external calls may be substituted.
- When no daemon is running and an operation is invoked through the command surface, exactly one daemon is started and the operation completes through that running daemon, which remains available afterwards.
- When a daemon is already running, every operation invoked through the command surface is answered by that same daemon; no second daemon starts and no such operation completes outside it.
- Reporting on and stopping the daemon remain direct lifecycle operations rather than forwarded work: reporting states whether a daemon runs and which installed engine it runs from, stopping ends only the engine's own daemon, and starting yields one daemon.
- The delivered client installation, run against the real installed engine as part of the local product stack, reports the daemon worker state, stops the running worker that is the engine's own and starts a worker, without failing on an operation the engine does not provide.
- The client side of the run is the delivered installation and the checks it performs, not a stand-in that implements daemon operations the real engine lacks.
- The named scenario passes on the full local product stack when the installed engine is driven from a real interactive terminal session, and reports failure if user input was simulated or the daemon or engine was replaced by a substitute.
- From a session with no daemon, the first operation invoked through the command surface starts one daemon and completes through it; reporting then shows that daemon running from the installed engine; a later operation is served by the same daemon without starting another.
- Reporting and stopping behave as direct lifecycle operations: reporting neither starts a daemon nor becomes forwarded work, stopping ends only the engine's own daemon, and no daemon remains after stopping.
- The delivered client installation, run against the real installed engine, reports the worker state, stops the running worker determined to be the engine's own and starts a worker without failing on an unknown operation; the run uses the delivered installation and the checks it performs rather than a stand-in.

### 2. Parity with the documented baseline
- For every operation the scenario exercises, the expected outcome comes from documented behaviour or the recorded outcome of the previous direct handling path, and the scenario never needs a live directly processed execution to establish that expectation.
- An operation that fails preserves the documented or recorded failure outcome of the previous direct handling path and leaves the daemon running and usable for later operations.
- For the worker operations the delivered installation performs, the engine's real answers match what that installation already relies on: reporting identifies the running worker and the installed engine it runs from, stopping ends only the engine's own worker, and starting yields a worker.
- For every operation exercised, the scenario's expected outcome comes from documented behaviour or the recorded baseline of the previous direct handling path, and the run does not depend on a live directly processed execution existing in the delivered release.
- The outcome observed and what a program caller receives match the baseline for every exercised operation, including a failing operation after which the daemon remains running and usable.
- For the worker operations of the delivered installation, the engine's real answers match what that installation relies on — the running worker identified together with the installed engine it runs from, only the engine's own worker ended, a worker present after starting — with no unsupported operation reported.

### 3. Deterministic, isolated and declared scenario
- The scenario has an outcome that is deterministic and can be verified reliably across repeated runs.
- State is fully reset between the scenario and the other scenarios or related groups, so execution order cannot affect any outcome, and the cost of that reset stays proportionate to the goal it serves.
- The scenario reports failure when the guaranteed behaviour regresses: an operation is not answered by a running daemon, a daemon is not started when none runs, a lifecycle operation is treated as forwarded work, daemon reporting or stopping is wrong, the delivered installation meets an unsupported or wrongly shaped worker operation, or an observed outcome diverges from the baseline.
- The scenario is recorded in the product's declared end-to-end set under its own name with a justification of the behaviour it guards, and this task adds or changes only that scenario and claims no other declared scenario.
- The scenario yields the same outcome when run alone and when run after other scenarios of the declared set, showing that earlier state does not leak into its result, and the reset cost stays proportionate.
- When any guarded behaviour regresses — including an operation not answered by a running daemon, a daemon not started when none runs, a lifecycle operation treated as forwarded work, or the delivered installation meeting an unsupported or wrongly shaped worker operation — the scenario reports failure instead of success.
- Independent review confirms that the declared end-to-end set names the scenario this task adds with its justification, that this task adds or changes only that scenario and claims no other declared scenario, and that the scenario exercises the delivered client installation against the real installed engine instead of a stand-in.

## End-to-end Scope

—

## Scope Boundaries

- One new or changed named real end-to-end scenario covering the delivered daemon-owned command surface together with the delivered client installation run against the real installed engine.
- Real installed-engine verification from an interactive terminal session of automatic daemon start, forwarding to a running daemon, and direct lifecycle reporting and stopping.
- Running the delivered client installation and the checks it performs against the real installed engine as part of the local product stack, proving worker state reporting, stopping the engine's own worker and starting a worker.
- Parity comparison with the documented behaviour or recorded baseline of the previous direct handling path, including failing operations and what program callers receive.
- A deterministic, reliably verifiable outcome, full state reset between scenarios or related groups, failure on regression, and declaration of the scenario with justification.
- Implementing or redesigning forwarding behaviour, daemon reporting and stopping, or the client installation beyond what the scenario verifies.
- Changing the delivered client installation, the checks it performs, or the capabilities it expects from the engine.
- Later user-message work: interrupting background work at a step boundary and routing a message through the chat agent.
- Redesigning the interactive client's screen behaviour.
- Changing the command surface, its arguments, or the documented results program callers receive.
- Changing the roadmap, pipeline stages or published releases.
- Adding or claiming more than the one named end-to-end scenario affected by this task.

## Risks

- A missing recorded baseline for an exercised operation could lead to an invented expectation; the scenario must stay within operations whose documented or recorded baseline outcome exists.
- The delivered client installation performs its own checks and may expect a particular setup; if it cannot be run against a locally installed engine without changing the client, the gap must be recorded honestly instead of replacing the installation with a stand-in.
- Real interactive terminal sessions can be timing-sensitive; when an outcome cannot be made reliably verifiable, the criterion must change or the scenario be removed with recorded justification.
- Incomplete state reset between scenarios could make the outcome order-dependent and hide a regression.
- The engine may still lack a daemon worker capability the delivered installation relies on, or answer it with a different shape; the scenario then fails honestly instead of proving the installation works.

## Open Questions

- None.

## Assumptions

- The work that moved command handling into the daemon recorded or documented a parity baseline for each operation this scenario exercises, so no live directly processed path is needed.
- Daemon reporting, stopping and the single daemon-owned command handling are already delivered by earlier work in this release; this task verifies them in a real run and does not reimplement them.
- The verification environment provides a real interactive terminal session, an installed engine, and the delivered client installation available locally, so the installation and the checks it performs can be run against the real installed engine without changing the client.
- The daemon worker capabilities the delivered client installation relies on — reporting whether a worker runs and from which engine copy, stopping the engine's own worker, starting a worker — are the authoritative expectation the engine must meet.
- An operation that fails through the daemon still preserves the baseline failure outcome and leaves the daemon usable.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — 2026-12-18 — Initial specification for the real end-to-end verification of the daemon-owned command surface.
- 1.1.0 — 2026-12-18 — Split into three cohesive work packages with at most four acceptance criteria each, and rewrote requirements, acceptance, constraints, goals, user stories, risks and assumptions in product terms only.
- 1.2.0 — 2026-12-18 — Titled each work package explicitly and kept every requirement and acceptance criterion in exactly one package.
- 1.3.0 — 2026-12-18 — Extended the declared scenario so it also runs the delivered client installation and the checks it performs against the real installed engine as part of the local product stack; added the worker state, stop and start requirements and acceptance criteria, kept the deterministic, isolated, regression-failing and baseline-parity properties, and kept the single declared scenario unchanged.
- 1.4.0 — 2026-12-18 — Titled every work package explicitly, removed implementation wording from constraints, risks and assumptions, and kept every requirement and acceptance criterion in exactly one package.
