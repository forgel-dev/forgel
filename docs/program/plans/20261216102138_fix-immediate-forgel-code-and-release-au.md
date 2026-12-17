# Plan: Fix immediate Forgel Code and release-audit defects and remove the legacy client

- Plan: `20261216102138_fix-immediate-forgel-code-and-release-au`
- Project: `forgel-1d2bf685`
- Created: 2026-12-16T11:58:14+00:00
- Tasks: 8
- Release: 1 of 3 — Fix immediate Forgel Code and release-audit defects and remove the legacy client
- Release scope: Fix Enter-to-send in Forgel Code; re-invoke the release auditor when any unit or end-to-end test exits non-zero despite a PASS verdict; repair the three failing no-project terminal end-to-end scenarios from the audit of release 20261214184720470682; and remove the old interactive Forgel client started by invoking the engine without a command.

## Notes

Product intent:
The owner added this requirement to the running release: Re-plan this release with the following changes. Cancel the task "Restore the no-project real-terminal scenarios in the client" — the no-project terminal scenarios are not to be repaired further. In its place add a task that removes from the declared end-to-end set the unstable no_project scenarios (those that intermittently pass and fail in the terminal end-to-end runs of the recent releases), with the justification recorded in the task report; existing unit tests of the no-project behaviour must not be removed. Add two binding end-to-end testing rules that apply to every plan, specification, acceptance criterion, implementation, QA, review and release audit: (1) every tested end-to-end scenario must have a deterministic outcome — when the outcome cannot be verified reliably, the criterion must be changed to a verifiable one, and when that is impossible the scenario must be removed with a justification; (2) state must be reset fully between scenarios or related groups of scenarios so that execution order does not affect the outcome, while the cost of the reset must be proportionate to the goal — for example a full database reset can be slow, and excessive time spent on resetting state means the approach must change. The two rules must be placed in the canonical end-to-end rules block that every role receives (the end-to-end rules block of the runtime process model, runtime_model.py), reflected in FORGEL.md, AGENTS.md (Tests section) and docs/prompts.md, and covered by tests of the process model and its delivered block; they must reach the prompts of every role that plans, writes requirements, implements, verifies and reviews end-to-end work: planner, requirements writer, coder, QA, reviewer, release audit and the controlling agent. The rules are binding for the remaining tasks of this release as well, including the final end-to-end verification, so that new and changed end-to-end scenarios immediately conform to determinism and state isolation. In Forgel Code remove the local client-side check of ordinary text that, when the text contains a task identifier without a named action, replies that the request names a task but no action and does not send the message, and remove any other similar local branches that parse or intercept ordinary text in the client: any owner input is either a command starting with `/`, or a local session-ending command (exit, quit, leave, bye, logout, выход, выйти, пока, хватит, конец, завершить, заверши сеанс — kept as they are), or a request to the model through the engine; no other input-handling branches may exist, and free text always goes to the engine as a model request even when it contains task identifiers or command-like words. Finally, add daemon restart on install and update: when the engine or the client is installed or updated while a daemon is already running, the installation itself must restart that daemon on the newly installed version (or otherwise replace the running process with the currently installed copy), so the new code takes effect without manual actions and the running process never keeps running an older installed copy. The already completed Enter-to-send task is carried into the new plan without losing its result, and the native tool calling release is unaffected.

Release sizing (binding): the request is several releases. Plan only its first release: Fix immediate Forgel Code and release-audit defects and remove the legacy client — Fix Enter-to-send in Forgel Code; re-invoke the release auditor when any unit or end-to-end test exits non-zero despite a PASS verdict; repair the three failing no-project terminal end-to-end scenarios from the audit of release 20261214184720470682; and remove the old interactive Forgel client started by invoking the engine without a command.. The later releases are already sized and are out of scope for this plan; they must not become tasks.

Release sizing is binding: only Release 1 (immediate Forgel Code and release-audit defects, legacy client removal) is planned; the deferred follow-ups (audit diff splitting/subagents, ambiguity questions, tail truncation, acceptance-repo launch contract) stay on the roadmap and must not become tasks. The already completed Enter-to-send task is carried into this plan without re-work and is not listed again. Per the owner's latest instruction the task 'Restore the no-project real-terminal scenarios' is cancelled and replaced by removal of the unstable no_project scenarios from the declared e2e set, while unit tests of no-project behaviour stay. The two binding e2e rules (deterministic outcome, proportionate full state reset) are placed first so every later task in this release, and the final real-terminal gate, adopts them; they are delivered through the canonical runtime process model to every role and mirrored in the instruction documents, with tests covering the code-owned rules block only (documentation is reviewed, never tested). Client input handling is simplified to exactly three paths: a `/` command, a local session-exit command, or a model request through the engine. Daemon restart on install/update is split by repository: the engine installer restarts a running daemon after installing a newer engine, and the combined installer restarts it after installing the engine and client pair. The pending real-terminal gate task is re-scoped to this release's deterministic declared set and placed last as the release gate. Both repositories already exist, so no new repository is declared.

## Release review

The release review found the set sufficient. Covered requirements: 13.

## Repositories

- none

## Backlog

1. `20261216115814_declare-deterministic-outcome-and-state-` Declare deterministic-outcome and state-isolation rules for end-to-end work
   - repo: main
   - spec: `docs/program/specs/20261216115814_declare-deterministic-outcome-and-state-.md`
   - summary: The canonical end-to-end rules block every role receives gains two binding rules: every tested end-to-end scenario must have a verifiable deterministic outcome (the criterion is changed to a verifiable one, or the scenario is removed with a justification), and state is fully reset between scenarios or related groups so execution order cannot affect the outcome while the cost of the reset stays proportionate to the goal. The rules are carried by the code-owned runtime process model so they reach the planner, requirements writer, coder, QA, reviewer, release audit and controlling agent, are reflected in the project instruction documents, and are covered by tests of the process model and its delivered block.

2. `20261216115814_remove-the-unstable-no-project-scenarios` Remove the unstable no_project scenarios from the declared end-to-end set
   - repo: main
   - spec: `docs/program/specs/20261216115814_remove-the-unstable-no-project-scenarios.md`
   - summary: The intermittently passing/failing no_project scenarios are removed from the declared end-to-end set so the release gate stops depending on an unreproducible outcome, and the task report records the justification; existing unit tests of no-project behaviour remain untouched. This replaces the cancelled repair of those scenarios.

3. `20261216115814_re-invoke-the-auditor-when-a-test-failed` Re-invoke the auditor when a test failed despite a PASS verdict
   - repo: main
   - spec: `docs/program/specs/20261216115814_re-invoke-the-auditor-when-a-test-failed.md`
   - summary: After the auditor model returns its verdict, the runtime checks the recorded unit and end-to-end test outcomes; when any of them exited non-zero while the verdict is PASS, the auditor is called again with that failing evidence instead of the passing verdict standing as the audit result.

4. `20261216115814_remove-the-old-interactive-forgel-client` Remove the old interactive Forgel client started without a command
   - repo: main
   - spec: `docs/program/specs/20261216115814_remove-the-old-interactive-forgel-client.md`
   - summary: Launching the engine with no arguments no longer starts the legacy interactive client; the parameterized command surface stays and is the only engine entry, so the interactive experience lives solely in Forgel Code as decided.

5. `20261216115814_remove-local-ordinary-text-interception-` Remove local ordinary-text interception in Forgel Code
   - repo: code
   - spec: `docs/program/specs/20261216115814_remove-local-ordinary-text-interception-.md`
   - summary: The client no longer inspects ordinary owner text: the branch that answers that a request names a task but no action and any other local branch that parses or intercepts plain text are removed. Owner input is limited to a `/` command, a local session-ending command, or a model request forwarded to the engine, even when the text contains task identifiers or command-like words.

6. `20261216115814_restart-a-running-daemon-after-the-engin` Restart a running daemon after the engine is installed or updated
   - repo: main
   - spec: `docs/program/specs/20261216115814_restart-a-running-daemon-after-the-engin.md`
   - summary: Installing or updating the engine while a daemon is already running restarts that daemon on the newly installed engine so the new code takes effect without manual action and no running process keeps serving an older installed copy; repeated installs at the same version are safe.

7. `20261216115814_restart-a-running-daemon-after-the-combi` Restart a running daemon after the combined client install or update
   - repo: code
   - spec: `docs/program/specs/20261216115814_restart-a-running-daemon-after-the-combi.md`
   - summary: The combined installer that places the engine and Forgel Code together restarts an already running daemon on the installed engine version after the update, idempotently, so the pair takes effect without manual steps and a running process never continues on an older installed copy.

8. `20261216115814_verify-the-release-s-client-behaviour-in` Verify the release's client behaviour in the real-terminal gate
   - repo: main
   - spec: `docs/program/specs/20261216115814_verify-the-release-s-client-behaviour-in.md`
   - summary: The declared real-terminal end-to-end gate proves the release's client behaviours in a real interactive terminal session, on the now deterministic scenario set with isolated state: a message typed in the input window is sent by Enter (including after a task-list command with an empty result), and the release's ordinary input, project-mode and terminal behaviours still hold. A missing capability or a skipped scenario is a failure, not a pass.

