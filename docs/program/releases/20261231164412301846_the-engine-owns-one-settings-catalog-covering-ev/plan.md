# Release plan 20261231164412301846_the-engine-owns-one-settings-catalog-covering-ev

- Project: `forgel-1d2bf685`
- Request: Engine-owned runtime settings and configuration from Forgel Code
- Class: minor
- Status: planned
- Created: 2026-12-31T18:19:51+00:00
- Plan: `20270101144603_engine-owned-runtime-settings-and-config`

## Release scope

The whole recorded request.

## Request

The engine owns one settings catalog covering every runtime setting it reads: canonical key, value type and validation, default, scope (engine-wide, project, secret), description, secret flag, immediate-or-restart, and the environment-variable aliases the engine already understands; only catalog settings can be set and arbitrary environment variables are rejected; test-only internal variables are not listed. The engine exposes list (catalog, effective values, source, masked secrets), get, set (validate, persist, apply) and unset through its normal daemon interface, for local and remote engines alike; precedence stays environment variable over stored value over default, an overriding environment variable is visible to the user, and a restart-requiring setting says so; secrets live in the engine secret store and are never returned, echoed or written to transcript or input history; setting a secret from Forgel Code asks for the value without echo. Forgel Code offers a /config panel (grouped settings, key/value/source/description, masked secrets, edit and reset) and list/get/set/unset text subcommands plus the equivalent CLI command, all through the client library, never reading or writing configuration files or setting its own process environment; bootstrap and connection settings stay with the CLI and installer and no connection command is added. An unconfigured engine (no model key) shows a clear state — not configured, the minimal data to set, which commands to use — and only /config, /help and /exit work, other free text gets an explanation that it was not sent to the model and the client stays usable. Configured means a model key is present, with defaults or stored values for endpoint and model name; a key/endpoint pair that does not work produces a clear explanation naming the broken pair from a real failing model call, not a generic failure.

Requirements added to this release during the replan:
Re-plan the current active release with these changes, and record one new product decision.

1. Keep all existing and audit-created tasks and their recorded results unchanged, except the task that was reopened only because the client-terminal end-to-end suite exceeded the duration budget: drop the budget-driven rework of "Prove the Forgel Code configuration surfaces on the full stack". Leave its already delivered result in place as done; do not reopen or rework it for duration, and do not remove or weaken any of its delivered behaviour. Keep all other tasks, including the rework of "Prove configuration from the client and the broken key/endpoint explanation in declared real-terminal scenarios" and the new tasks "Explain a broken model key and endpoint pair from a real client session", "Keep Forgel Code typing responsive in every session condition", "Keep the work-state area and its selection intact on the real terminal", and "Take owner messages up at the step boundary of every agent, deterministically".

2. Remove the duration budget completely from the code and from the release requirements: delete the hard 1800-second duration budget and the 25% reset-share limit together with the check that fails the declared real-terminal client end-to-end run when they are exceeded, and remove the duration-budget wording from the gate documentation. Do not remove or weaken any scenario. No requirement, acceptance criterion, task or audit rule may require the end-to-end run or the state reset to fit a duration budget, and the release audit must not fail the release for exceeding a duration budget.

3. Record a new product decision: in addition to the rule that no retry limits or retry counters interrupting the development loop may be introduced, NO duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, tests, gates or code. All duration protection is already covered by the watchdog; any new duration limit is redundant and harmful.

4. Fix the recurring leak of orphaned processes from end-to-end and test runs. The investigation found: the client-terminal e2e runner cleans up only in its finally block and installs no signal handlers, so SIGTERM/SIGINT/SIGKILL skips cleanup and leaves its temporary home, engine daemon, Xvfb and xterm running; test-spawned Xvfb, xterm and engine daemons are started in new sessions, so the test wrapper's and watchdog's process-group kill does not reach them and they reparent to PID 1; there is no reaper for stale temporary homes and orphaned test processes from previous aborted runs; and stopping the main engine daemon in the middle of a task does not terminate the subprocess tree of that task. Requirement: every end-to-end/test run must clean up all processes and temporary homes it started both on normal exit and on SIGTERM/SIGINT/SIGHUP; test-spawned processes must not escape cleanup; stopping a wrapper or the watchdog must terminate all descendants including those in new sessions; stopping the engine daemon must terminate the subprocess tree of its active task; and stale temporary homes and orphaned test processes from earlier aborted runs must be cleaned up. This is resource cleanup only, not a duration or time limit and not a new deterministic gate.

## Repositories

- `code` — pending, preset python, base 0.17.0, releases 0.18.0
- `sdk` — pending, preset python, base 0.2.0, releases 0.3.0
- `main` — pending, preset python, base 0.26.0, releases 0.27.0

## Tasks

- `20261231181951_add-a-working-help-command-and-an-exit-c` — Add a working help command and an exit command to Forgel Code (code, done)
- `20261231181951_add-the-forgel-code-configuration-comman` — Add the Forgel Code configuration command: panel, text subcommands and CLI command (code, done)
- `20261231181951_add-the-settings-operations-to-the-clien` — Add the settings operations to the client library (sdk, done)
- `20261231181951_expose-settings-list-get-set-and-unset-t` — Expose settings list, get, set and unset through the daemon API (main, done)
- `20261231181951_give-the-engine-one-settings-catalog-and` — Give the engine one settings catalog and a validated settings store (main, done)
- `20261231181951_prove-configuration-from-the-client-and-` — Prove configuration from the client and the broken key/endpoint explanation in declared real-terminal scenarios (main, cancelled)
- `20261231181951_report-the-configured-state-and-explain-` — Report the configured state and explain a broken key/endpoint pair from a real model call (main, done)
- `20261231181951_show-the-unconfigured-engine-state-and-t` — Show the unconfigured engine state and the broken key/endpoint explanation in Forgel Code (code, done)
- `20270101000844_prove-the-forgel-code-configuration-surf` — Prove the Forgel Code configuration surfaces on the full stack (main, cancelled)
- `20270101140103_explain-a-broken-model-key-and-endpoint-` — Explain a broken model key and endpoint pair from a real client session (main, cancelled)
- `20270101140103_keep-forgel-code-typing-responsive-in-ev` — Keep Forgel Code typing responsive in every session condition (code, cancelled)
- `20270101140103_keep-the-work-state-area-and-its-selecti` — Keep the work-state area and its selection intact on the real terminal (main, cancelled)
- `20270101140103_take-owner-messages-up-at-the-step-bound` — Take owner messages up at the step boundary of every agent, deterministically (main, cancelled)
- `20270101171658_record-the-owner-s-prohibition-on-durati` — Record the owner's prohibition on duration and time budgets as a recorded product decision (main, paused)
- `20270101171659_explain-a-broken-model-key-and-endpoint-` — Explain a broken model key and endpoint pair from a real client session (code, paused)
- `20270101171659_fix-the-leak-of-processes-and-temporary-` — Fix the leak of processes and temporary homes left behind by end-to-end and test runs (main, done)
- `20270101171659_keep-forgel-code-typing-responsive-in-ev` — Keep Forgel Code typing responsive in every session condition (code, done)
- `20270101171659_keep-the-work-state-area-and-its-selecti` — Keep the work-state area and its selection intact on the real terminal (code, done)
- `20270101171659_remove-the-duration-budget-from-the-decl` — Remove the duration budget from the declared end-to-end runs, the gate rules and the documentation (main, paused)
- `20270101171659_take-owner-messages-up-at-the-step-bound` — Take owner messages up at the step boundary of every agent, deterministically (main, done)
- `20270101171700_prove-configuration-from-the-client-and-` — Prove configuration from the client and the broken key/endpoint explanation in declared real-terminal scenarios (main, paused)
- `20270101172353_keep-every-model-request-inside-the-mode` — Keep every model request inside the model's context window, including carried-over work context and long role sessions (main, pending)
- `20270101180641_send-the-engine-s-model-request-to-the-c` — Send the engine's model request to the configured address and explain a broken key/endpoint pair in the real client session (main, pending)
- `20270101221527_show-only-the-settings-the-engine-report` — Show only the settings the engine reports as missing in the unconfigured state (code, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
