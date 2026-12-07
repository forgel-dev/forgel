# Task Spec: Make the test suite terminate and the real-terminal run able to drive a terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the test suite terminate and the real-terminal run able to drive a terminal |
| Project | — |
| Task | `20261207235245_make-the-test-suite-terminate-and-the-re` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-07T23:52:45+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Two defects make the project's own checks unreliable. First, when a controller decision cannot get a readable answer from the model service, the same request keeps being sent and the decision never ends, so the daemon and controller tests can wait forever and the repository's own suite never produces a result. Second, the real-terminal verification run cannot exercise a terminal at all in its isolated environment because the graphics client library its terminal driver needs is not present to the run, so the run stops with a missing-library error before the client is driven.

**Outcome:** A controller decision always ends: either with the operation the model service returned, or with a reported failure stating that no answer was obtained, and never by asking the model service again for that decision. The daemon and controller tests cover both endings, so the repository's own suite completes and reports pass or fail. The isolated environment of the real-terminal verification carries the graphics client library its terminal driver needs, so that run drives the installed client in a real terminal session and reports its named outcomes instead of stopping on a missing library.

## Product Intent

The project's own gates must be trustworthy: a check that can hang forever, or that stops on a capability its environment does not provide, gives no answer about the product and leaves the owner unable to tell a proven change from an unproven one. The controller's failure path must be a real ending with a stated reason, and the real-terminal gate must actually run a terminal so the client's terminal behaviour is proven rather than assumed.

## User Experience

The owner asks for the project's checks and receives a verdict — pass or fail — instead of a check that never returns. When a controller decision cannot be answered, the recorded result names that failure and the state of the affected work instead of leaving it silently waiting. When the real-terminal verification runs, it opens a terminal of its own, drives the installed client through it and reports each named outcome; a capability it lacks shows up as an honest failure of that run rather than as an error before anything was exercised.

## Roadmap

—

## Goals

- Make every controller decision terminate with either an operation or a reported failure
- Make the daemon stop the affected work on such a failure instead of repeating the same decision
- Make the repository's own test suite complete and report pass or fail
- Make the real-terminal verification able to open a terminal of its own in its isolated environment
- Prove that the real-terminal verification drives an installed client in a real terminal and reports its named outcomes

## Non-Goals

- Changing the client's terminal interface, screen layout, colours, logo, work-state section or keyboard navigation
- Changing which operations the controlling agent may choose or how a chosen operation is carried out
- Replacing the scripted model service used by the verification runs with a live model provider
- Adding a new check that reads documentation text
- Changing the release, versioning or publication process
- Adding a second client, a second interactive surface or a web interface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is unusable in a real terminal and the reported terminal defects must be fixed rather than worked around. | docs/program/decisions.md D-018 (owner message, 2026-12-02) |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios: typing text, entering commands, scrolling, selection and copying, and the different answer formats. | docs/program/decisions.md D-019 (owner message, 2026-12-02) |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | docs/program/decisions.md D-020 (owner message, 2026-12-02) |
| — | Checks that read documentation text are forbidden; documentation correctness is judged by reading it. | docs/program/decisions.md D-023 |
| — | The client remarks are the next part of the same client work, and the previously delivered screen, colour and real-terminal requirements stay in force. | docs/program/decisions.md D-041 |

## Functional Requirements

- **FR-1**: When a controller decision cannot get a readable answer from the model service, that decision attempt ends and the same request is not sent to the model service again for that decision.
- **FR-2**: The ending is reported as a failure stating that no answer could be obtained, so the reason is visible in the recorded result of the affected work.
- **FR-3**: The failure reaches the caller that requested the decision, and the daemon stops the affected work with that failure recorded instead of waiting on or repeating the decision.
- **FR-4**: A decision whose answer can be read still yields the same operation as before; ending on failure does not change the successful path.
- **FR-5**: The repository's own test suite always completes and reports pass or fail; no controller or daemon test waits without end on the model service.
- **FR-6**: The daemon and controller tests cover both an answer obtained and an answer not obtained, and the unanswerable case asserts that the decision ended with the reported failure instead of a repeated request.
- **FR-7**: The isolated environment of the real-terminal verification supplies the graphics client library its terminal driver needs, alongside the display and the terminal window that run already relies on, so the run can open a display of its own and drive a real terminal.
- **FR-8**: The real-terminal verification drives the installed client inside a real terminal session and reports each of its named outcomes instead of stopping with a missing-library error before the client is exercised.
- **FR-9**: A capability the run needs but does not have is a failure of that run; no named outcome is skipped, substituted or reduced.

## User Stories

- As the owner, I want a controller decision to end with a stated reason when the model service cannot answer, so that the affected work is reported as failed instead of waiting without end.
- As the owner, I want the repository's own suite to finish and tell me pass or fail, so that I can trust the checks guarding my product.
- As the owner, I want the real-terminal verification to actually drive a terminal in its isolated environment, so that the client's terminal behaviour is proven rather than assumed.

## Acceptance Criteria

- **AC-1**: A controller decision whose model service returns no readable answer ends, and that decision is never asked of the model service a second time — judged by the repository test gate.
- **AC-2**: The ended decision surfaces a failure stating that no answer could be obtained, visible in the recorded result of the affected work — judged by the repository test gate.
- **AC-3**: The daemon stops the affected work with the failure recorded and does not restart the same decision on its own — judged by the repository test gate.
- **AC-4**: A decision whose answer can be read still yields the operation it names, with the previously delivered behaviour unchanged — judged by the repository test gate.
- **AC-5**: Running the repository's own test suite reaches completion and reports pass or fail, with no test left waiting on the model service — judged by the repository test gate.
- **AC-6**: The daemon and controller tests include a case where no answer can be obtained and assert that the decision ended with the reported failure rather than a repeated request — judged by the repository test gate.
- **AC-7**: The environment prepared for the real-terminal verification provides the graphics client library, the display and the terminal window the driver needs — judged by the repository test gate.
- **AC-8**: The real-terminal verification drives the installed client in a real terminal session and reports its named outcomes, including typing, pointer selection with copying, and scrolling, all proven by that run — judged by the declared end-to-end gate for the terminal surface.
- **AC-9**: When a needed capability is absent the run fails and names what is missing; the run never reports success for an outcome it did not exercise — judged by review of the run's reported behaviour.

## Work Packages

### 1. A controller decision ends when the model service cannot answer
- When a controller decision cannot get a readable answer from the model service, that decision attempt ends and the same request is not sent to the model service again for that decision.
- The ending is reported as a failure stating that no answer could be obtained, so the reason is visible in the recorded result of the affected work.
- The failure reaches the caller that requested the decision, and the daemon stops the affected work with that failure recorded instead of waiting on or repeating the decision.
- A decision whose answer can be read still yields the same operation as before; ending on failure does not change the successful path.
- A controller decision whose model service returns no readable answer ends, and that decision is never asked of the model service a second time — judged by the repository test gate.
- The ended decision surfaces a failure stating that no answer could be obtained, visible in the recorded result of the affected work — judged by the repository test gate.
- The daemon stops the affected work with the failure recorded and does not restart the same decision on its own — judged by the repository test gate.
- A decision whose answer can be read still yields the operation it names, with the previously delivered behaviour unchanged — judged by the repository test gate.

### 2. The repository's own suite always finishes and covers both endings
- The repository's own test suite always completes and reports pass or fail; no controller or daemon test waits without end on the model service.
- The daemon and controller tests cover both an answer obtained and an answer not obtained, and the unanswerable case asserts that the decision ended with the reported failure instead of a repeated request.
- Running the repository's own test suite reaches completion and reports pass or fail, with no test left waiting on the model service — judged by the repository test gate.
- The daemon and controller tests include a case where no answer can be obtained and assert that the decision ended with the reported failure rather than a repeated request — judged by the repository test gate.

### 3. The real-terminal verification can drive a real terminal and reports its outcomes
- The isolated environment of the real-terminal verification supplies the graphics client library its terminal driver needs, alongside the display and the terminal window that run already relies on, so the run can open a display of its own and drive a real terminal.
- The real-terminal verification drives the installed client inside a real terminal session and reports each of its named outcomes instead of stopping with a missing-library error before the client is exercised.
- A capability the run needs but does not have is a failure of that run; no named outcome is skipped, substituted or reduced.
- The environment prepared for the real-terminal verification provides the graphics client library, the display and the terminal window the driver needs — judged by the repository test gate.
- The real-terminal verification drives the installed client in a real terminal session and reports its named outcomes, including typing, pointer selection with copying, and scrolling, all proven by that run — judged by the declared end-to-end gate for the terminal surface.
- When a needed capability is absent the run fails and names what is missing; the run never reports success for an outcome it did not exercise — judged by review of the run's reported behaviour.

## End-to-end Scope

—

## Scope Boundaries

- Ending a controller decision when the model service cannot return a readable answer, and reporting that ending
- Carrying that ending to the caller so the affected work stops with the failure instead of the same decision being repeated
- Leaving the successful decision path unchanged
- Covering both the answered and the unanswerable outcome in the daemon and controller tests
- Making the repository's own test suite always terminate and report pass or fail
- Making the graphics client library the terminal driver needs available to the isolated environment of the real-terminal verification
- Proving that the real-terminal verification drives an installed client in a real terminal session and reports its named outcomes
- Treating a missing capability of that run as a failure, never as a skip
- Changing the client's terminal interface, screen layout, colours, logo, work-state section or keyboard navigation
- Changing which operations the controlling agent may choose or how a chosen operation is carried out
- Replacing the scripted model service used by the verification runs with a live model provider
- Adding a new check that reads documentation text
- Changing the release, versioning or publication process
- Adding a second client, a second interactive surface or a web interface

## Risks

- A layer above the controlling agent may repeat the request on its own, so ending the decision at the controller may not stop the daemon from looping unless the whole ask-and-decide path ends.
- An ending the runtime still regards as retryable could be requeued and loop again, so the recorded ending must be one the runtime does not silently resume.
- Making the library available to the isolated run may need a capability fetched while that environment is prepared; the verification itself must not need anything fetched at run time.
- Adding a capability without proving the run exercises it would leave the original defect hidden; the only acceptable proof is the run's own reported outcomes.
- Tests that previously waited without end may have hidden further waiting points, so the suite could reveal another one once the first is fixed.
- Loosening an existing daemon or controller assertion to make the suite finish would meet the letter of this task while removing the evidence it needs; existing assertions must remain.
- The client's terminal behaviour is only as trustworthy as the run that exercises it: a capability added but never used by a judged outcome leaves that behaviour unproven.

## Open Questions

- None.

## Assumptions

- The graphics client library is not new to the product: the terminal driver already depends on it, and what is missing is only that the isolated environment of the verification makes it available to the run.
- The display and the terminal window available to that run remain sufficient; only the client library was absent.
- An answer that cannot be obtained covers both a refusal raised while asking and an answer that carries no readable decision.
- Ending the decision means the failure is recorded against the affected work and reported; the runtime's own retry policy above the decision stays as it is.
- The real-terminal verification keeps all of its existing named outcomes and their expected observable behaviour; only the availability of the terminal changes.

## Related Documents

- environment.yaml
- tests/e2e/README.md
- docs/engine-behaviour.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification: a controller decision terminates when the model service cannot answer and reports the failure, the daemon and controller tests cover that ending so the suite finishes, and the isolated environment of the real-terminal verification provides the graphics client library so the run drives a real terminal and reports its named outcomes.
- 1.1.0 — Grouped requirements and acceptance criteria into three cohesive work packages, and removed implementation detail (commands, paths, package and tool names, environment variables) from requirements, acceptance, constraints, goals, user stories, assumptions and risks, leaving observable behaviour only.
- 1.2.0 — Removed the last implementation wording from the constraints and restated the verification-capability goal in behavioural terms.
