# Release audit 20261215162341502079_deliver-the-owner-s-new-work-items-fix-forgel-co

- Round: 2
- Verdict: pass
- At: 2026-12-17T15:46:10+00:00

## Release scope

Release 1 of 3: Fix immediate Forgel Code and release-audit defects and remove the legacy client — Fix Enter-to-send in Forgel Code; re-invoke the release auditor when any unit or end-to-end test exits non-zero despite a PASS verdict; repair the three failing no-project terminal end-to-end scenarios from the audit of release 20261214184720470682; and remove the old interactive Forgel client started by invoking the engine without a command.
Later releases, in recorded order, out of scope for this release:
- Harden audit and failure-context handling — Split oversized audit diffs among reviewer subagents with stated chunk scopes, aggregate their findings and re-verify each concrete finding against the full diff; require resolution of request ambiguities through recorded owner questions and answers checked by planning and release audit; and remove tail truncation from QA, test and respec failure contexts so complete text reaches prompts, with long-context tests proving the tail arrives.
- Move the end-to-end launch contract into the acceptance repository — On control extraction, carry the e2e launch declaration and scenarios into the acceptance repository, run end-to-end commands from there against an installed engine version rather than working-repository sources, and keep QA stage logic in the engine.

## Summary

Release 1 of 3 (bounded scope: Enter-to-send in Forgel Code, auditor re-invocation on failing recorded checks, the no-project terminal scenarios, removal of the legacy interactive engine client, plus the owner's replan of this release) is delivered and verified. Every in-scope item has a delivering task with acceptance and evidence: Enter-to-send (task 3, gate scenarios enter_send/empty_task_list PASS on the real terminal), auditor re-invocation (tasks 0 and 6, unit tests and docs/engine-behaviour.md), the no-project scenarios replaced per the owner's replan by their recorded removal from the declared set with justification while the no-project unit tests remain (task 9), removal of the bare `forgel` interactive client (task 8, pseudo-terminal test plus self-hosting e2e), the two binding end-to-end rules in the canonical rule block with delivery to every named role and reflection in AGENTS.md, docs/prompts.md and — via task 14 — FORGEL.md, the removal of local ordinary-text interception in Forgel Code (task 7, gate free_text/session_exit PASS), and daemon replacement on engine and combined client install/update (tasks 10 and 11). The release-level unit suites (main 1691 OK, code 1131 OK) and every program e2e command (self-hosting, client, session, control, release-session, real-terminal client gate with 46 scenarios in 703.5s of the 1800s budget and reset 8.61s of the 175.88s limit) exited 0. The earlier coverage claim that FORGEL.md was missing is stale and is corrected below. Remaining observations are non-blocking and rooted in the owner's recorded decisions (D-085 forbids retry counters), so no work is routed. Functionality of the later releases (audit diff splitting, ambiguity question-and-answer checks, untruncated failure contexts, e2e launch contract in the acceptance repository, native tool calling) is explicitly out of scope for this release and is not reported as missing.

## Findings

- [minor] [code_defect] main: The reconciliation branch that re-asks the auditor while recorded checks failed has no bound, so a model that keeps answering PASS on the same failing evidence would re-ask indefinitely. — Advisory only: the risk is inherent in the owner's no-counter decision, so no bound is requested while D-085 stands. If the owner later changes that decision, the reconciliation path is the place to revisit it.
