# Release audit 20261215162341502079_deliver-the-owner-s-new-work-items-fix-forgel-co

- Round: 1
- Verdict: fail
- At: 2026-12-17T14:18:03+00:00

## Release scope

Release 1 of 3: Fix immediate Forgel Code and release-audit defects and remove the legacy client — Fix Enter-to-send in Forgel Code; re-invoke the release auditor when any unit or end-to-end test exits non-zero despite a PASS verdict; repair the three failing no-project terminal end-to-end scenarios from the audit of release 20261214184720470682; and remove the old interactive Forgel client started by invoking the engine without a command.
Later releases, in recorded order, out of scope for this release:
- Harden audit and failure-context handling — Split oversized audit diffs among reviewer subagents with stated chunk scopes, aggregate their findings and re-verify each concrete finding against the full diff; require resolution of request ambiguities through recorded owner questions and answers checked by planning and release audit; and remove tail truncation from QA, test and respec failure contexts so complete text reaches prompts, with long-context tests proving the tail arrives.
- Move the end-to-end launch contract into the acceptance repository — On control extraction, carry the e2e launch declaration and scenarios into the acceptance repository, run end-to-end commands from there against an installed engine version rather than working-repository sources, and keep QA stage logic in the engine.

## Summary

Audited release 1 of 3 ("Fix immediate Forgel Code and release-audit defects and remove the legacy client") against the owner's full instruction set, including the replan that added the two binding end-to-end rules, the removal of local ordinary-text interception in Forgel Code, the removal of the unstable no-project scenarios, and the daemon restart on install/update. The delivered change set matches the owner's requests almost everywhere: Enter-to-send including the empty /tasks follow-up, the auditor reinvocation on a contradicted PASS (deliberately without a limit, as the recorded decisions and docs state), the removal of the local text parsing, the legacy client removal, the two e2e rules in the code-owned rules block reaching every role, the removal of the two unstable scenarios with a recorded justification, and the daemon restart on engine and combined installs are all delivered, reviewed and proven by the real-terminal gate (46 scenarios, all green, state reset 10.44s of a 715.9s run against an 1800s budget). Three blocking findings remain: the two binding rules were not reflected in FORGEL.md although the owner named it, the engine repository's unit suite exited non-zero in the audit run (one failure in the empty-streamed-answer re-ask case), and the engine installer signals the daemon-lock pid without verifying that the process is the Forgel daemon. The real-terminal e2e set is green and the vendor-reported scenario-removal concern does not hold: no_inheritance is still declared and passing; only the two unstable no-project scenarios were dropped, as the owner instructed.

## Findings

- [major] [requirement_gap] main: The two binding end-to-end rules the owner required were not reflected in FORGEL.md; only AGENTS.md and docs/prompts.md carry them. — Bring the binding end-to-end instruction documents in line so every one of them states both obligations.
- [major] [code_defect] main: The engine repository's unit suite exited non-zero in the audit run: the empty-streamed-answer re-ask case recorded three model requests where two are expected. — Make the empty streamed answer be asked again exactly once so the suite is green on a clean run.
- [major] [code_defect] main: The engine installer sends SIGTERM (and a forced kill) to the pid found in the daemon lock without verifying that the process is the Forgel daemon. — Identify the target process as this engine home's daemon before signalling it, and treat a lock whose pid is not that daemon as stale.
- [minor] [process_defect] code: The record still shows the task the owner asked to cancel ("Restore the no-project real-terminal scenarios in the client") as done, and its client change and its recorded temporary probe files remain attributed to it. — Record the cancelled task as cancelled and attribute the surviving client behaviour to the reviewed task that owns it (the review and the real-terminal gate currently exercise it).
