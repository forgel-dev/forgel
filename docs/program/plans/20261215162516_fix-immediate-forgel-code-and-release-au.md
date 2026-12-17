# Plan: Fix immediate Forgel Code and release-audit defects and remove the legacy client

- Plan: `20261215162516_fix-immediate-forgel-code-and-release-au`
- Project: `forgel-1d2bf685`
- Created: 2026-12-15T16:54:28+00:00
- Tasks: 5
- Release: 1 of 3 — Fix immediate Forgel Code and release-audit defects and remove the legacy client
- Release scope: Make Enter send the typed client message; re-invoke the auditor when any unit or end-to-end test exits non-zero despite a PASS verdict; repair the three failing no-project terminal scenarios from the 20261214184720470682 release audit; and remove the old interactive engine client launched with no arguments.

## Notes

Product intent:
Forgel Code must handle its own input correctly — Enter sends the typed message while pasted multi-line text still only fills the input. The release audit must never let failing unit or end-to-end tests pass behind a model's PASS verdict, and must handle audit input larger than its model context by delegating parts to subagents whose findings are verified against the full diff, without changing the audit's rules or result format. The engine must have one interactive product story: the obsolete no-argument interactive client is gone. Owner ambiguities must be settled by the owner's recorded answers and verified at planning and audit. Control extraction must produce an acceptance repository that owns and runs its end-to-end scenarios against an installed engine. Model prompts must carry failure context whole.

User experience:
In Forgel Code the owner types a message and presses Enter to send it; pasting multi-line text still fills the input without sending. During a release audit, if a unit or end-to-end test fails while the auditor says PASS, the auditor is asked again with the failing result. The real-terminal run of the client's no-project behaviour shows the three named scenarios pass. Launching the engine without a command no longer opens an old interactive chat session; the parameterized engine commands keep working. After control extraction, the end-to-end commands and scenarios live and run in the acceptance repository against an installed engine. When an audit diff is too large for the auditor's context, the auditor splits it among subagents and verifies every finding against the full diff before giving the verdict. When the planner needs a decision, the owner is asked as a recorded question, answers, and the plan continues; planning and audit checks can see every recorded question and answer. Long failure output reaches the model prompt through its end.

Roadmap:
- Send the typed message when Enter is pressed in Forgel Code.
- Re-invoke the auditor when any unit or end-to-end test exited non-zero while the auditor's verdict was PASS.
- Repair the three failing no-project real-terminal end-to-end scenarios from the audit of release 20261214184720470682.
- Remove the old interactive Forgel client started by invoking the engine without a command.
- Carry the end-to-end launch declaration together with the scenarios into the acceptance repository when the controlling layer is extracted, with QA stage logic staying in the engine.
- Split an audit diff that exceeds the auditor's context among reviewer subagents, aggregate their findings and re-verify each concrete finding against the full diff.
- Resolve every ambiguity through a recorded owner question and answer, make recorded questions and answers available to planning and audit, and verify ambiguities at the planning gate and the release audit.
- Stop tail-truncating failure contexts so the full error text reaches the model prompt.
- Verify the fixed client input behaviour and the no-project behaviour in the real-terminal end-to-end run.

Release sizing (binding): the request is several releases. Plan only its first release: Fix immediate Forgel Code and release-audit defects and remove the legacy client — Make Enter send the typed client message; re-invoke the auditor when any unit or end-to-end test exits non-zero despite a PASS verdict; repair the three failing no-project terminal scenarios from the 20261214184720470682 release audit; and remove the old interactive engine client launched with no arguments.. The later releases are already sized and are out of scope for this plan; they must not become tasks.

This plan delivers only the first of the three sized releases: the immediate Forgel Code and release-audit defects plus removal of the legacy no-argument interactive engine client. The later releases (subagent-split audit diffs, un-truncated failure contexts, recorded owner questions at the planning gate and audit, the end-to-end launch contract moving into the acceptance repository) are recorded on the roadmap and are deliberately not planned here. Assumption recorded: the three named no-project terminal scenarios are client behaviour (the session states that no project is set, names no project of its own, inherits none from the engine, and shows every project's own state unfiltered and kept current as work changes), so their repair is a `code` change; the real-terminal gate that exercises them and the client's Enter-to-send behaviour lives in `main`'s e2e folder, so the final verification task is in `main` and drives the installed client from the sibling `code` repository. Ordering: the two independent defects come first (Enter-to-send in `code`, auditor re-invocation in `main`), then the no-project repair in `code`, then removal of the obsolete engine client, and the real-terminal verification gate last, once every behaviour it checks exists. Both repositories already exist, so none is listed under repositories and the tasks refer to them by their ids.

## Release review findings

task 0 [coverage]: Task 0 changes client input behaviour — Enter sends the typed message — yet its declared end-to-end scope is "none: proven by unit tests only" (spec:0 page 2). The plan notes state that "the real-terminal gate that exercises them and the client's Enter-to-send behaviour lives in `main`'s e2e folder" and task 4 exists precisely to run that gate. A task whose change is covered by a declared real-terminal scenario must name exactly the command and the affected scenario in its own e2e list (never an empty list); the real-terminal proof of the owner-reported Enter defect is therefore not bound to the task that delivers the fix, only to a later gate. The e2e list must name the affected real-terminal command and the Enter-to-send scenario only.; task 2 [defect]: The owner requirement D-075 is to repair "the three named no-project terminal end-to-end scenarios that failed in the audit of release 20261214184720470682", but the plan notes settle where the repair belongs by the planner's own assumption: "Assumption recorded: the three named no-project terminal scenarios are client behaviour (the session states that no project is set, names no project of its own, inherits none from the engine, and shows every project's own state unfiltered and kept current as work changes), so their repair is a `code` change". The request has two plausible readings — the scenarios themselves (which live in `main`'s tests/e2e folder, per the e2e location rule) or the client behaviour they check — and the plan resolves that ambiguity by assumption instead of by the recorded failure of that audit or a recorded owner answer. The fault side must be established from the recorded audit of release 20261214184720470682 (or a recorded owner decision), and the task title "Restore the no-project real-terminal scenarios in the client" scoped to `code` corrected accordingly, since the real-terminal scenarios cannot live in the client repository.

## Release review

The release review found defects in the set:
- task 0 [coverage]: Task 0 changes client input behaviour — Enter sends the typed message — yet its declared end-to-end scope is "none: proven by unit tests only" (spec:0 page 2). The plan notes state that "the real-terminal gate that exercises them and the client's Enter-to-send behaviour lives in `main`'s e2e folder" and task 4 exists precisely to run that gate. A task whose change is covered by a declared real-terminal scenario must name exactly the command and the affected scenario in its own e2e list (never an empty list); the real-terminal proof of the owner-reported Enter defect is therefore not bound to the task that delivers the fix, only to a later gate. The e2e list must name the affected real-terminal command and the Enter-to-send scenario only.
- task 2 [defect]: The owner requirement D-075 is to repair "the three named no-project terminal end-to-end scenarios that failed in the audit of release 20261214184720470682", but the plan notes settle where the repair belongs by the planner's own assumption: "Assumption recorded: the three named no-project terminal scenarios are client behaviour (the session states that no project is set, names no project of its own, inherits none from the engine, and shows every project's own state unfiltered and kept current as work changes), so their repair is a `code` change". The request has two plausible readings — the scenarios themselves (which live in `main`'s tests/e2e folder, per the e2e location rule) or the client behaviour they check — and the plan resolves that ambiguity by assumption instead of by the recorded failure of that audit or a recorded owner answer. The fault side must be established from the recorded audit of release 20261214184720470682 (or a recorded owner decision), and the task title "Restore the no-project real-terminal scenarios in the client" scoped to `code` corrected accordingly, since the real-terminal scenarios cannot live in the client repository.

## Repositories

- none

## Backlog

1. `20261215165428_send-the-typed-message-when-enter-is-pre` Send the typed message when Enter is pressed in Forgel Code
   - repo: code
   - spec: `docs/program/specs/20261215165428_send-the-typed-message-when-enter-is-pre.md`
   - summary: In the client's input window, pressing Enter must send the typed message instead of leaving the text in place; pasted multi-line text must still only fill the input and never send, and arrow navigation, in-line editing and the slash suggestion list must keep working, including Enter accepting a suggestion while a list is open. Needed because the owner reports that a typed message never leaves the input window on Enter.

   - blocked: the release review correction returned no respec changes
2. `20261215165428_re-invoke-the-auditor-when-a-test-exited` Re-invoke the auditor when a test exited non-zero behind a PASS verdict
   - repo: main
   - spec: `docs/program/specs/20261215165428_re-invoke-the-auditor-when-a-test-exited.md`
   - summary: After the auditor model returns its verdict, the release audit compares it with the recorded unit and end-to-end test results for the release and, when any test command exited non-zero while the verdict was PASS, calls the auditor again pointing at the failing result, so a failing suite can never be published behind a PASS. Needed because a failed audit gate currently publishes when the model says PASS.

   - blocked: the release review correction returned no respec changes
3. `20261215165428_restore-the-no-project-real-terminal-sce` Restore the no-project real-terminal scenarios in the client
   - repo: code
   - spec: `docs/program/specs/20261215165428_restore-the-no-project-real-terminal-sce.md`
   - summary: With no project set by the startup folder or by a command, the client must state plainly that no project is set, name no project as its own and inherit none from the engine, and show every project's own state unfiltered and kept current when another project's work changes, so the three named no-project scenarios of the terminal end-to-end gate pass again. Needed because those three scenarios failed in the audit of release 20261214184720470682.

   - blocked: the release review correction returned no respec changes
4. `20261215165428_remove-the-old-interactive-forgel-client` Remove the old interactive Forgel client started with no arguments
   - repo: main
   - spec: `docs/program/specs/20261215165428_remove-the-old-interactive-forgel-client.md`
   - summary: Launching the engine with no command must no longer open the legacy interactive console chat session; the parameterized engine commands the client drives stay exactly as they are, and every documented command keeps working. Needed because the separate interactive client replaced that mode and one product story must remain.

   - blocked: the release review correction returned no respec changes
5. `20261215165428_verify-enter-to-send-and-no-project-beha` Verify Enter-to-send and no-project behaviour in the real-terminal gate
   - repo: main
   - spec: `docs/program/specs/20261215165428_verify-enter-to-send-and-no-project-beha.md`
   - summary: The real-terminal end-to-end gate must exercise the installed client for the fixed input behaviour (Enter sends a typed message, pasted multi-line text only fills the input) and for the no-project behaviour (no project named, every project's state shown unfiltered and following work changes), failing when either regresses. Needed so the two repaired behaviours are proven on the real terminal instead of being trusted from unit tests.

   - blocked: the release review correction returned no respec changes
