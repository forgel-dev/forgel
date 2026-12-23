# Task Spec: Prove in a declared real end-to-end scenario that long command output reaches the reading roles

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove in a declared real end-to-end scenario that long command output reaches the reading roles |
| Project | — |
| Task | `20261223163325_prove-in-a-declared-real-end-to-end-scen` |
| Plan | `20261223162001_user-messages-handled-inside-the-daemon-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T19:50:15+00:00 |
| Source | Plan `20261223162001_user-messages-handled-inside-the-daemon-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A single observation of one step — command output, file content, search results — can be larger than the model's context window. Handing it to the model whole overflows the context and leads to a repeated session handoff; shortening it loses the tail. The product must deliver such an observation page by page through the same standard pagination it already uses for its other contexts: first and tail page plus a manifest in the prompt, any page obtainable without running the command again, the full output kept and reachable page by page, reading an earlier step back by character range, and a state handed to the next session that never carries an observation larger than the context budget. What is missing is a declared real end-to-end proof that this holds on the real product and that a regression makes the run fail.

**Outcome:** The declared end-to-end set contains a deterministic, order-independent scenario in which one step produces output larger than the context window and the real product is exercised. The scenario observes, as the input actually received: the prompt carries the first page, the tail page and a manifest giving the full size, the page count and how to ask for any page, within the context budget; the distinctive end of the output is reachable by asking for a page without running the command again, and by reading the observation back over a requested character range; the complete output stays kept and reachable page by page; the state handed to the next session carries no observation larger than the context budget; and the oversized output never produces a repeated handoff. The scenario is reported failed — never passed or skipped — whenever any of that does not hold.

## Product Intent

Long single-step observations reach the model completely and within the context budget by pagination: first page, tail page and manifest in the prompt, any page on request without repeating the command, reading back by character range, and a bounded handoff state that cannot loop on an oversized observation. The release proves this in a real run, not only in unit-level checks, and guards it in the project's declared end-to-end set.

## User Experience

A reviewer of the declared end-to-end set sees a scenario whose reported observations state, for a step whose output exceeds the context window, the pages and the manifest the model received, the page asked for and the tail it returned, the character range reading back returned, and that the run continued past the oversized observation without a second handoff. Running that scenario alone proves this on the current product. If a later change hands the oversized observation whole to the model, carries it into the state handed to the next session, shortens it, or loops the handoff, the scenario is reported failed with the broken property named, never passed or skipped.

## Roadmap

—

## Goals

- Prove in a declared real end-to-end run that a single step observation larger than the context window is delivered to the model page by page: first page, tail page and manifest within the context budget.
- Prove the end of that output is reachable by asking for a page without running the command again and by reading the observation back over a character range, with the complete output kept and pageable.
- Prove the state handed to the next session never carries an observation larger than the context budget and that an output larger than the context window never causes a repeated handoff.
- Keep the proof deterministic, order-independent and runnable on its own, and make it fail on regression.

## Non-Goals

- Implementing paginated delivery of long single-step observations, keeping the complete output of commands, reading observations back by character range and bounding the state handed to the next session, and the unit-level checks for them — delivered by other tasks of this release.
- Handing a long single-step observation whole to the model or carrying it whole into the state handed to the next session — the rejected option.
- Correcting project documentation to describe paginated delivery, reading back by character range and the bounded handoff state — a separate task of this release.
- Correcting the roles that read command output and rewriting checks that assert output truncation — another task of this release.
- Removing or changing the recorded outcome of previously declared end-to-end scenarios.
- Any change on the client side of the product.
- Changing release audit rules, review rules, verdict gates, the planning process or the watchdog.
- Introducing a new character limit, cap or bounded excerpt anywhere in order to make the scenario pass.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | New shared requirement for long single-step observations: any observation of one step (command output, file content, search results) exceeding one page is delivered to the model page by page through the same standard pagination mechanism used for the other contexts; the prompt receives the first and the tail page plus a manifest (full size, page count, how to ask for any page); any page is obtained by asking for it without running the command again; the full output stays kept and reachable page by page; reading observations back works page by page by character range, not only by step count; the state handed to the next session never carries an observation larger than the context budget; an output larger than the context window never causes an endless handoff. | Owner respec message to this task: «Новое общее требование ко всем четырём задачам…» |
| — | Task-specific work: the end-to-end scenario must include output larger than the context window and prove paginated delivery, reachability of the tail and the absence of a repeated handoff. The previously chosen option of handing the whole observation of one step to the model is rejected. | Same owner respec message, task-specific part |
| — | D-155: hard character-based shortening of command output is removed; a failed command's full output is kept as an artifact; checks verify the end of the output reaches the roles that read it and do not lock in shortening. The newer respec narrows a single oversized observation from «in full or paged» to page-by-page delivery and rejects whole-in-prompt delivery. | Owner message replanning the release (D-155), superseded in part by the newer respec |
| — | D-122 / D-142: every end-to-end scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal; otherwise the criterion changes or the scenario is removed with recorded justification. | Binding end-to-end rules from earlier owner messages |
| — | D-019 / D-020 / D-071: verification is a real end-to-end run of the real product path; user behaviour is never replaced by a stand-in, fake screen, recorded transcript or simulated input; stand-ins are allowed only for genuinely external calls. | Binding end-to-end rules from earlier owner messages |
| — | D-143 / D-023: automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | Binding project rules from earlier owner messages |
| — | D-141 / D-121: the engine may be changed where that is required to reach the agreed behaviour. | Earlier owner messages |

## Functional Requirements

- **FR-1**: Any single observation of one step — command output, file content, search results — that exceeds one page is delivered to the model page by page through the same standard pagination mechanism the product already uses for its other contexts.
- **FR-2**: For such an observation the prompt carries the first page and the tail page together with a manifest stating the full size, the page count and how to ask for any page, and the prompt stays within the context budget the product gives the model.
- **FR-3**: Any page of a kept observation is obtained by asking for it, without running again the command that produced the observation.
- **FR-4**: The complete output of a step stays kept and reachable page by page, including its end.
- **FR-5**: Reading an earlier step's observation back returns it page by page by character range, not only by step count.
- **FR-6**: The state handed to the next model session never carries an observation larger than the context budget.
- **FR-7**: An observation larger than the context window never causes an endless handoff: the work continues within the context budget.
- **FR-8**: The declared end-to-end set includes a scenario in which a single step produces output larger than the context window — larger than the context budget the product gives the model for one prompt.
- **FR-9**: The scenario proves paginated delivery, reachability of the end of that output and the absence of a repeated handoff; when any of them does not hold it is reported as failed with the broken property named, and it is never reported as passed or skipped.
- **FR-10**: The scenario exercises the product's own command execution, observation pagination, page requests, reading back of earlier steps and handoff; only the genuinely external model service is answered deterministically, and no stage under test is replaced by a stand-in, a faked result, a recorded transcript or simulated input.
- **FR-11**: The scenario has a deterministic outcome that can be verified reliably; where any part of its outcome cannot be verified reliably its criterion is changed to one that can be, and where that is not possible the scenario is removed from the declared end-to-end set with the reason recorded instead of being dropped silently.
- **FR-12**: The scenario starts from fully reset state, so neither state left by another scenario nor the order in which the declared scenarios run can change its outcome, at a reset cost proportionate to what it proves.
- **FR-13**: The scenario is part of the declared end-to-end set and can be run on its own; every previously declared scenario keeps its declared presence and its recorded outcome, and no existing check is removed or weakened.

## User Stories

- As the owner I want a declared real-run scenario proving that an observation of one step larger than the context window is delivered page by page with its end reachable and without a repeated handoff, so that a regression returning to whole-in-prompt delivery, shortening it, or looping the handoff is caught before a release is published.
- As a reviewer I want the scenario to state what the model actually received, which page it asked for and how much the state handed to the next session carried, so that the proof is evidence rather than an assumption.

## Acceptance Criteria

- **AC-1**: Running the declared end-to-end scenario against the current product finishes successfully, and its reported observations show that for a single step observation exceeding one page the prompt the model received carried the first page, the tail page and a manifest naming the full size, the page count and how to ask for any page, while the prompt stayed within the context budget.
- **AC-2**: The scenario's observations show a page obtained by asking for it, carrying the distinctive end marker of the output at its end, and show that the command was not run a second time to obtain it.
- **AC-3**: The scenario's observations show reading the observation back returning the requested character range of the output, including its end, with the complete output still kept and reachable page by page.
- **AC-4**: Review confirms the scenario records what the model actually received at each relevant step, that the recorded end text is exact and distinguishable from shortened output, that the recorded state handed to the next session carried no observation larger than the context budget, and that the run did not hand off a second time.
- **AC-5**: Running the scenario on its own passes, and running the declared set with the scenarios in a different order gives this scenario the same result.
- **AC-6**: Review confirms the scenario fails — never passes or skips — when the end of the output is withheld, when an observation larger than one page is handed whole to the model or carried into the state handed to the next session, or when a repeated handoff occurs.
- **AC-7**: Review confirms the product's own command execution, observation pagination, page request, reading back of earlier steps and handoff run inside the scenario, with only the external model service answered deterministically and no stage replaced by a stand-in, a transcript or simulated input.
- **AC-8**: The declared end-to-end set still declares every scenario it declared before, and the project's unit-level checks pass with none removed or weakened.

## Work Packages

### 1. A single long step observation reaches the model page by page, never as one oversized piece
- Any single observation of one step — command output, file content, search results — that exceeds one page is delivered to the model page by page through the same standard pagination mechanism the product already uses for its other contexts.
- For such an observation the prompt carries the first page and the tail page together with a manifest stating the full size, the page count and how to ask for any page, and the prompt stays within the context budget the product gives the model.
- Any page of a kept observation is obtained by asking for it, without running again the command that produced the observation.
- The complete output of a step stays kept and reachable page by page, including its end.
- Reading an earlier step's observation back returns it page by page by character range, not only by step count.
- The state handed to the next model session never carries an observation larger than the context budget.
- An observation larger than the context window never causes an endless handoff: the work continues within the context budget.
- Running the declared end-to-end scenario against the current product finishes successfully, and its reported observations show that for a single step observation exceeding one page the prompt the model received carried the first page, the tail page and a manifest naming the full size, the page count and how to ask for any page, while the prompt stayed within the context budget.
- The scenario's observations show a page obtained by asking for it, carrying the distinctive end marker of the output at its end, and show that the command was not run a second time to obtain it.
- The scenario's observations show reading the observation back returning the requested character range of the output, including its end, with the complete output still kept and reachable page by page.
- Review confirms the scenario records what the model actually received at each relevant step, that the recorded end text is exact and distinguishable from shortened output, that the recorded state handed to the next session carried no observation larger than the context budget, and that the run did not hand off a second time.

### 2. The proof is a declared, deterministic, real-path scenario that fails on regression
- The declared end-to-end set includes a scenario in which a single step produces output larger than the context window — larger than the context budget the product gives the model for one prompt.
- The scenario proves paginated delivery, reachability of the end of that output and the absence of a repeated handoff; when any of them does not hold it is reported as failed with the broken property named, and it is never reported as passed or skipped.
- The scenario exercises the product's own command execution, observation pagination, page requests, reading back of earlier steps and handoff; only the genuinely external model service is answered deterministically, and no stage under test is replaced by a stand-in, a faked result, a recorded transcript or simulated input.
- The scenario has a deterministic outcome that can be verified reliably; where any part of its outcome cannot be verified reliably its criterion is changed to one that can be, and where that is not possible the scenario is removed from the declared end-to-end set with the reason recorded instead of being dropped silently.
- The scenario starts from fully reset state, so neither state left by another scenario nor the order in which the declared scenarios run can change its outcome, at a reset cost proportionate to what it proves.
- The scenario is part of the declared end-to-end set and can be run on its own; every previously declared scenario keeps its declared presence and its recorded outcome, and no existing check is removed or weakened.
- Running the scenario on its own passes, and running the declared set with the scenarios in a different order gives this scenario the same result.
- Review confirms the scenario fails — never passes or skips — when the end of the output is withheld, when an observation larger than one page is handed whole to the model or carried into the state handed to the next session, or when a repeated handoff occurs.
- Review confirms the product's own command execution, observation pagination, page request, reading back of earlier steps and handoff run inside the scenario, with only the external model service answered deterministically and no stage replaced by a stand-in, a transcript or simulated input.
- The declared end-to-end set still declares every scenario it declared before, and the project's unit-level checks pass with none removed or weakened.

## End-to-end Scope

—

## Scope Boundaries

- Extending the declared real end-to-end scenario so that a single step in its run produces output larger than the context budget the product gives the model for one prompt.
- Assertions and observations in that scenario proving: paginated delivery (first page, tail page and a manifest stating the full size, the page count and how to ask for any page, with the prompt within the context budget); reachability of the end of the output by asking for a page without running the command again and by reading the observation back over a character range; the complete output kept and reachable page by page; no observation larger than the context budget in the state handed to the next session; no repeated handoff.
- Making the scenario deterministic, fully state-reset so run order cannot affect its outcome, and red — never passed or skipped — when any proved property does not hold.
- Driving the real product: its own command execution, observation pagination, page requests, reading back of earlier steps and handoff; only the genuinely external model service is answered deterministically.
- Implementing paginated delivery of long single-step observations, keeping the complete output of commands, reading observations back by character range and bounding the state handed to the next session, and the unit-level checks for them — delivered by other tasks of this release.
- Handing a long single-step observation whole to the model or carrying it whole into the state handed to the next session — the rejected option.
- Correcting project documentation to describe paginated delivery, reading back by character range and the bounded handoff state — a separate task of this release.
- Correcting the roles that read command output and rewriting checks that assert output truncation — another task of this release.
- Removing or changing the recorded outcome of previously declared end-to-end scenarios.
- Any change on the client side of the product.
- Changing release audit rules, review rules, verdict gates, the planning process or the watchdog.
- Introducing a new character limit, cap or bounded excerpt anywhere in order to make the scenario pass.

## Risks

- The proof depends on paginated observation delivery, reading back by character range and the bounded handoff state landing from the neighbouring tasks of this release; if that work is incomplete the scenario is red — the intended signal, but it blocks acceptance here.
- A scenario that inspects kept artifacts instead of the input each role actually received would not prove delivery; acceptance requires observing the received prompt, the page asked for and the state handed over.
- A deterministic answerer for the external model service that cannot answer a request for a page would measure the stand-in rather than the product.
- An end marker that is not unique or not deterministic could let the scenario pass while output is still shortened; the distinctive end marker must be chosen so shortened output cannot match it.
- If the whole oversized observation is again handed to the model or carried into the state handed to the next session, the run could loop through handoff indefinitely; the scenario must detect a repeated handoff, not only a missing end.
- An earlier owner decision allowed delivery of a long command output «in full or paged»; the newest owner decision narrows a single oversized observation to page-by-page delivery and rejects whole-in-prompt delivery. Checks that still assert whole delivery of one step must be rewritten, not kept as a contradiction.
- Adding this proof to an existing declared gate lengthens the full declared run; a heavy reset strategy would grow out of proportion and must be replaced.

## Open Questions

- None.

## Assumptions

- «One page» is the page size of the standard pagination the product already uses for its other contexts; the scenario relies on the product's own page size and adds no pagination of its own.
- «Output larger than the context window» means output whose size exceeds the context budget the product gives the model for a single prompt; the scenario builds such output through a real step of the run.
- The declared scenario that already exercises a long command output is the natural carrier of this proof; its internal structure, how the long output is produced and which steps of the real run are observed are left to the developer.
- The external model service is answered by the deterministic offline answerer the project's other declared gates already use, extended to answer a request for a page; everything inside the product is real.
- Implementation of the shared paginated-delivery behaviour is delivered by the other tasks of this release; this task adds the declared real-run proof and nothing of the implementation.
- Documentation changes are not part of this task; the wider documentation correction belongs to a separate task of the same release.

## Related Documents

- AGENTS.md
- FORGEL.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of the declared real end-to-end scenario proving the end of long command output reaches the roles that read it.
- 1.1.0 — split into cohesive work packages with at most four acceptance criteria each; implementation details removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — work packages given titles as required by review.
- 1.3.0 — implementation wording removed from the constraints; the declared set described as scenarios only.
- 1.4.0 — the documentation acceptance and its matching requirement narrowed to describing the new scenario and what it proves where the declared end-to-end set is described.
- 2.0.0 — rewritten from the owner's respec: governed only by the shared requirement for long single-step observations and by the task-specific work of proving it in a declared real end-to-end scenario with output larger than the context window; requirements not restated by the owner are removed and whole-in-prompt delivery is explicitly rejected.
- 2.1.0 — requirements and acceptance split into two cohesive work packages of four acceptance criteria each with integer indices; every remaining implementation mention (commands, decision identifiers, provider wording) removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
