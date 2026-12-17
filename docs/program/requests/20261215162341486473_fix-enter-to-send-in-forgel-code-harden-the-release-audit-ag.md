# Feature: Fix Enter-to-send in Forgel Code, harden the release audit against failing tests, repair no-project terminal scenarios, remove the old interactive engine client and land the deferred engine follow-ups

## Document Information

| Field | Value |
|-------|-------|
| Feature | Fix Enter-to-send in Forgel Code, harden the release audit against failing tests, repair no-project terminal scenarios, remove the old interactive engine client and land the deferred engine follow-ups |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-15T16:23:41+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner reports that Enter in Forgel Code's input window does not send the typed message. The release audit must, after the auditor returns its verdict, check the unit and end-to-end test results and, when any test exited non-zero while the verdict was PASS, call the auditor again with that failure. Three named no-project scenarios of the terminal end-to-end run failed during the audit of release 20261214184720470682 and must be fixed. The old interactive engine client started by invoking the engine without arguments must be removed. Finally the owner hands over four follow-ups deferred after the release: control extraction must carry the end-to-end launch declaration together with the scenarios into the acceptance repository, with the QA stage logic staying in the engine; the auditor must be able to split a diff that exceeds its context among reviewer subagents (overlap allowed), aggregate their findings and re-verify each concrete finding against the full diff before returning the verdict, preserving the audit prompt rules and the audit result format; the planning gate and the release audit must verify that every ambiguity in the owner's request was resolved by a recorded owner question and answer rather than a planner assumption, with recorded questions and answers available to them and planner questions pausing planning until the answer is recorded; and failure contexts for QA output, failed test output and respec issues must stop being tail-truncated so the full text reaches the model prompt.

## Product Intent

Forgel Code must handle its own input correctly — Enter sends the typed message while pasted multi-line text still only fills the input. The release audit must never let failing unit or end-to-end tests pass behind a model's PASS verdict, and must handle audit input larger than its model context by delegating parts to subagents whose findings are verified against the full diff, without changing the audit's rules or result format. The engine must have one interactive product story: the obsolete no-argument interactive client is gone. Owner ambiguities must be settled by the owner's recorded answers and verified at planning and audit. Control extraction must produce an acceptance repository that owns and runs its end-to-end scenarios against an installed engine. Model prompts must carry failure context whole.

## User Experience

In Forgel Code the owner types a message and presses Enter to send it; pasting multi-line text still fills the input without sending. During a release audit, if a unit or end-to-end test fails while the auditor says PASS, the auditor is asked again with the failing result. The real-terminal run of the client's no-project behaviour shows the three named scenarios pass. Launching the engine without a command no longer opens an old interactive chat session; the parameterized engine commands keep working. After control extraction, the end-to-end commands and scenarios live and run in the acceptance repository against an installed engine. When an audit diff is too large for the auditor's context, the auditor splits it among subagents and verifies every finding against the full diff before giving the verdict. When the planner needs a decision, the owner is asked as a recorded question, answers, and the plan continues; planning and audit checks can see every recorded question and answer. Long failure output reaches the model prompt through its end.

## Roadmap

- Send the typed message when Enter is pressed in Forgel Code.
- Re-invoke the auditor when any unit or end-to-end test exited non-zero while the auditor's verdict was PASS.
- Repair the three failing no-project real-terminal end-to-end scenarios from the audit of release 20261214184720470682.
- Remove the old interactive Forgel client started by invoking the engine without a command.
- Carry the end-to-end launch declaration together with the scenarios into the acceptance repository when the controlling layer is extracted, with QA stage logic staying in the engine.
- Split an audit diff that exceeds the auditor's context among reviewer subagents, aggregate their findings and re-verify each concrete finding against the full diff.
- Resolve every ambiguity through a recorded owner question and answer, make recorded questions and answers available to planning and audit, and verify ambiguities at the planning gate and the release audit.
- Stop tail-truncating failure contexts so the full error text reaches the model prompt.
- Verify the fixed client input behaviour and the no-project behaviour in the real-terminal end-to-end run.

## Goals

- Pressing Enter in Forgel Code sends the typed message.
- The release audit re-invokes the auditor and does not accept a PASS verdict while unit or end-to-end tests failed.
- The three named no-project scenarios pass in the real-terminal end-to-end run.
- The old no-command interactive engine client is gone and the parameterized command surface remains.
- Control extraction produces an acceptance repository whose end-to-end declaration and scenarios run there against an installed engine.
- An audit diff larger than the auditor's context is covered by subagents and every finding is verified against the full diff before the verdict.
- Ambiguities are settled by recorded owner answers that planning and audit verify.
- Full failure context reaches model prompts without truncation.

## Non-Goals

- Changing the audit prompt rules or the audit result format.
- Changing the delivered two project modes, slash-command behaviour or other Forgel Code behaviour beyond the Enter-to-send fix and the three named failing scenarios.
- Adding product functionality not listed in the owner's five items.
- Removing or changing the parameterized engine command surface.
- Skipping, weakening or deleting the failing end-to-end scenarios instead of fixing what they check.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-072 | All five items of the current message are new work for Forgel and Forgel Code. | Owner's current message 'Новые замечания в работу' |
| D-073 | In Forgel Code, pressing Enter in the input window must send the typed message; the current failure to send is a defect to fix. | Owner's current message, item 1 |
| D-074 | After the auditor model gives its verdict, if any unit or end-to-end test exited with a non-zero code while the verdict was PASS, the runtime must call the auditor again and point out that failure. | Owner's current message, item 2 |
| D-075 | The three named no-project terminal end-to-end scenarios that failed in the audit of release 20261214184720470682 must be fixed. | Owner's current message, item 3 |
| D-076 | The old interactive Forgel client invoked by launching the engine without arguments must be removed. | Owner's current message, item 4 |
| D-077 | On control extraction, the end-to-end launch declaration must follow the scenarios into the acceptance repository; end-to-end commands must run from there against an installed engine version rather than the working repository's engine sources; the QA stage logic stays in the engine; the current code must be checked before the change. | Owner's current message, item 5a |
| D-078 | The auditor must measure the diff against the model context limit and, when it does not fit, split it among reviewer subagents that receive the same task and rules limited to their chunk; chunks may overlap and no once-only rule applies; each chunk's scope is stated in the subagent's prompt; the auditor aggregates findings and re-verifies each concrete finding against the full diff before returning the audit result; subagent output is evidence, not an accepted verdict; the audit prompt rules and audit result format are preserved; the current code must be checked before the change. | Owner's current message, item 5b |
| D-079 | The planning gate and the release audit must verify that every ambiguity in the owner's request was resolved by a question to the owner and the recorded owner answer, not by a planner assumption; all recorded questions and answers must be in their context; a planner question must pause the plan and continue it from the recorded answer instead of ending in an error; plan notes must cite the recorded owner answer for each ambiguity; the current code must be checked before the change. | Owner's current message, item 5c |
| D-080 | Tail truncation of failure contexts (QA output, failed test output, respec issue) must be removed so full text reaches prompts, and long-context tests must verify the tail reaches the prompt. | Owner's current message, item 5d |
| D-081 | The four items under item 5 are follow-ups deferred after the release and are now handed to work as recorded. | Owner's current message, item 5 |

## Functional Requirements

- **FR-1**: In Forgel Code, pressing the Enter key in the input window sends the message currently typed there to the engine.
- **FR-2**: Pasting multi-line text into Forgel Code still only fills the input and does not send the message.
- **FR-3**: During the release audit, after the auditor model returns its verdict, the runtime checks the results of the unit test run and the end-to-end test run; if any of them exited with a non-zero code while the verdict was PASS, the runtime calls the auditor again, includes the failing test result in that call, and the earlier PASS verdict does not conclude the audit.
- **FR-4**: A release is not reported as having passed the audit while a test run exited non-zero and the auditor has not accounted for it.
- **FR-5**: The following three real-terminal end-to-end scenarios of the no-project mode pass: 'no project: every project's own state appears unfiltered while the session states that no project is set and names no project of its own'; 'no project: a change of one project's work appears for that project and leaves the other project's state in place'; 'no project: the other project's own change appears too, so no project's message is hidden or dropped'.
- **FR-6**: The old interactive engine client started by invoking the engine without a command is removed; invoking the engine without a command no longer starts an interactive session, and the parameterized command surface remains available.
- **FR-7**: When the controlling layer is moved into a separate acceptance repository, the declaration of the end-to-end run moves together with the end-to-end scenarios, so the scenarios' commands are declared in and read from the repository that now holds them.
- **FR-8**: In the extracted layout the declared end-to-end commands find their scenarios and working location in the acceptance repository and run against an installed engine rather than against the engine source tree of the working repository.
- **FR-9**: The QA stage logic remains part of the engine.
- **FR-10**: Before the audit, the auditor compares the diff size with the model's context limit; when the diff fits within about one third of the context — or up to one half when the rest of the context covers all other audit inputs and the room kept for the answer — the audit proceeds directly on the whole diff.
- **FR-11**: When the diff does not fit, the auditor divides it into areas or chunks and gives each chunk to a reviewer subagent with the same task and the same audit rules limited to that chunk; chunks may overlap, the same code may be given to several subagents for different product paths, and each subagent's prompt states its chunk and scope.
- **FR-12**: The auditor aggregates the subagents' findings into one result and re-checks each concrete finding against the full diff before returning the audit result; a subagent's output is evidence to verify, not an accepted verdict.
- **FR-13**: The audit prompt rules and the audit result format are preserved.
- **FR-14**: Every ambiguity in the owner's request is resolved by a question to the owner and the owner's recorded answer, not by a planner assumption.
- **FR-15**: All recorded questions and answers are part of the context of the planning gate and the release audit.
- **FR-16**: When the planner needs the owner's decision, the owner is asked as a recorded question, planning pauses, and after the owner answers, the answer is recorded and planning continues from it instead of ending with an error.
- **FR-17**: The plan notes cite the recorded owner answer for every ambiguity, and the planning gate checks each ambiguity against the recorded questions and answers and the conversation.
- **FR-18**: Before publication the release audit checks that every ambiguity in the owner's request was resolved by a recorded owner answer rather than a planner assumption.
- **FR-19**: Failure context passed to models — including failed QA output, failed test output and a respec issue — is delivered whole without tail truncation, so a long error text reaches the prompt through its end.

## User Stories

- As the owner, I want Enter in Forgel Code to send my message so I can use the client normally.
- As the owner, I want the audit to call the auditor again when tests failed despite PASS so a failing gate never slips through.
- As the owner, I want the no-project terminal scenarios to pass so the unfiltered mode is proven by a real terminal run.
- As the owner, I want the old interactive engine client removed so Forgel Code is the only interactive client.
- As the owner, I want extraction of the controlling layer to carry the end-to-end commands so the acceptance repository's scenarios actually run.
- As the owner, I want the auditor to handle diffs larger than its context without losing findings or accepting subagent verdicts unchecked.
- As the owner, I want ambiguities resolved by my recorded answers and verified at planning and audit rather than guessed by the planner.
- As the owner, I want failure output delivered whole to the model so fixes are not based on truncated errors.

## Acceptance Criteria

- **AC-1**: A real-terminal end-to-end session of Forgel Code shows pressing Enter sends the typed message, while pasting multi-line text does not send it.
- **AC-2**: The three named no-project scenarios pass in the real-terminal end-to-end run.
- **AC-3**: With a unit or end-to-end test exiting non-zero and the auditor returning PASS, the runtime calls the auditor again with the failing output, and the release is not published on the strength of the first PASS verdict.
- **AC-4**: Launching the engine without a command does not start the old interactive client, and parameterized engine commands still work.
- **AC-5**: In an extracted control layout, the end-to-end scenarios in the acceptance repository are declared and run from that repository against an installed engine, without needing the engine source tree in the working repository.
- **AC-6**: An audit diff too large for the auditor's context is divided among reviewer subagents with overlap allowed and stated scopes; aggregated findings are re-verified against the full diff; the audit prompt rules and the audit result format stay unchanged.
- **AC-7**: A planner question pauses planning until the owner's answer is recorded, planning then continues from that answer, the plan notes cite the recorded answer, and both the planning gate and the release audit can see all recorded questions and answers; an ambiguity resolved only by a planner assumption does not pass.
- **AC-8**: A long failure text with a marker at its end (for example a 12,000-character document) reaches the model prompt including its end, for failed QA output, failed test output and a respec issue.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- Changing the audit prompt rules or the audit result format.
- Changing the delivered two project modes, slash-command behaviour or other Forgel Code behaviour beyond the Enter-to-send fix and the three named failing scenarios.
- Adding product functionality not listed in the owner's five items.
- Removing or changing the parameterized engine command surface.
- Skipping, weakening or deleting the failing end-to-end scenarios instead of fixing what they check.
- Real-terminal end-to-end verification is mandatory; stub, simulated input or recorded transcripts are not acceptable evidence (D-019, D-020, D-051, D-071, D-112).
- Pasted multi-line text must still only fill the input and never send the message (D-043).
- The parameterized engine command surface stays available; only the old no-command interactive chat mode is removed (D-003, D-007, D-012).
- The audit prompt rules and the audit result format must remain unchanged.
- The QA stage logic stays in the engine.
- No requirement or change may contradict a recorded product decision; product decisions change only by the owner.
- Requirements documents state observable behaviour only; documentation is judged by reading, never by tests (D-023, D-106).

## Risks

- The Enter fix may interfere with paste handling; sending on a pasted line break would regress D-043.
- Removing the old interactive client may break existing tests, scripts or documentation that still rely on it.
- Re-invoking the auditor can cycle if it keeps returning PASS while tests fail; the flow must end with the failure addressed or the audit not passed.
- Subagent chunking may be costly or miss cross-chunk interactions; verification of findings against the full diff is the safeguard.
- Wiring planner questions through recorded owner answers touches the planning flow and can stall if the answer path is incomplete.
- Moving the end-to-end declaration into the acceptance repository may break the existing single-repository layout and must keep working there.
- The three no-project scenarios may expose a real client defect rather than a flaky check; they must be fixed in the product, not weakened.

## Open Questions

- None.

## Assumptions

- Enter sends on a real Enter key press; pasted text containing line breaks still only fills the input, preserving D-043.
- The runtime gives the re-invoked auditor the failing test result, including its output and non-zero exit status.
- If the auditor again returns PASS without accounting for the failing tests, the release is not reported as having passed the audit until the failure is addressed.
- The failing-test condition covers every unit and end-to-end test command the release audit runs.
- In the extracted layout the end-to-end scenarios run against an installed engine build available to the acceptance repository, not against the engine source tree of the working repository.
- The end-to-end launch declaration may live in and be read from the acceptance repository, while the QA stage logic stays in the engine.
- The currently observed behaviour the owner described is the starting point to verify against the current code before changing it: on extraction the end-to-end commands stay declared in the working repository and assume the engine source tree is present; the auditor's diff reading is already page-based; recorded questions and answers do not yet reach the planning gate and release audit; a planner question currently ends planning with an error; failure contexts are currently cut from the tail; and the auditor's diff input already excludes the control layer.
- The owner's technical notes naming current locations and mechanisms are guidance to verify against the current code, not binding implementation steps; the functional requirements govern.
- The three named no-project scenarios are fixed in the product or its real-terminal end-to-end checks and are not skipped or weakened.
- Removing the old interactive client concerns only launching the engine with no command; parameterized commands and the chat agent surface are unaffected.
- The audit prompt rules and the audit result format remain unchanged; only the orchestration around the auditor changes.
- Work is planned in the usual order, and real-terminal end-to-end verification is part of the client-facing changes.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-15 — Initial request recorded.
