# Release plan 20261230205430765711_prepare-forgel-code-and-the-engine-for-a-public-

- Project: `forgel-1d2bf685`
- Request: Remove task acceptance everywhere in the engine and client
- Class: minor
- Status: running
- Created: 2026-12-30T21:43:03+00:00
- Plan: `20261230205816_remove-task-acceptance-everywhere-in-the`

## Release scope

Release 1 of 4: Remove task acceptance everywhere in the engine and client — Task acceptance is removed completely and everywhere: no acceptance command, action, prompt instruction, help text, schema entry, CLI option or documentation mention of accepting or rejecting a task; rework / sending work back stays. All legacy acceptance machinery is deleted without a compatibility window: cleanup of parked review-green tasks, reconciliation of previously accepted tasks, the acceptance resume stage, acceptance ledger events and reporting, stale doctor wording, stale cost-report acceptance section; old acceptance state is not migrated. Other meanings stay untouched: release approval/reject gates, reconciliation accept, file-proposal accept/reject and task acceptance criteria. Forgel Code keeps rework and has no accept command. Both repository unit suites and declared end-to-end checks stay green.
Later releases, in recorded order, out of scope for this release:
- Remove deploy and clean the obsolete command layer — Deploy is deleted everywhere: the console deploy command, the engine command-line deploy capability, handlers, documentation and tests. The command layer is cleaned so nothing advertises or accepts what does not exist: chat actions and prompt instructions no longer list missing actions; a declared reject action is either removed or actually handled; task acceptance actions are gone; the controlling agent does not accept an obsolete accept operation and an unknown operation never silently becomes rework; dead unused rejection helper code is removed; the engine console command list, command help, doctor output and command documentation match the commands that actually exist; dead console commands are removed and live commands appear in help and in the console's suggestion/completion list. Release approval gates, reconciliation decisions, file-proposal decisions and acceptance criteria are unchanged.
- Engine-owned runtime settings and configuration from Forgel Code — The engine owns one settings catalog covering every runtime setting it reads: canonical key, value type and validation, default, scope (engine-wide, project, secret), description, secret flag, immediate-or-restart, and the environment-variable aliases the engine already understands; only catalog settings can be set and arbitrary environment variables are rejected; test-only internal variables are not listed. The engine exposes list (catalog, effective values, source, masked secrets), get, set (validate, persist, apply) and unset through its normal daemon interface, for local and remote engines alike; precedence stays environment variable over stored value over default, an overriding environment variable is visible to the user, and a restart-requiring setting says so; secrets live in the engine secret store and are never returned, echoed or written to transcript or input history; setting a secret from Forgel Code asks for the value without echo. Forgel Code offers a /config panel (grouped settings, key/value/source/description, masked secrets, edit and reset) and list/get/set/unset text subcommands plus the equivalent CLI command, all through the client library, never reading or writing configuration files or setting its own process environment; bootstrap and connection settings stay with the CLI and installer and no connection command is added. An unconfigured engine (no model key) shows a clear state — not configured, the minimal data to set, which commands to use — and only /config, /help and /exit work, other free text gets an explanation that it was not sent to the model and the client stays usable. Configured means a model key is present, with defaults or stored values for endpoint and model name; a key/endpoint pair that does not work produces a clear explanation naming the broken pair from a real failing model call, not a generic failure.
- Forgel Code command surface, model-handled secrets and real-terminal proof — In Forgel Code a slash command receives the arguments typed after its name instead of leaving them in the input, and free text not starting with a command stays a normal message. A help command lists the available commands with their syntax and a short description, and every command shown in help works. While a slash command is typed, suggestions show command name, argument and description visually distinguished by colour, with a cap of 8 suggestions; for a project or task argument the owner sees a list of choices — projects from available projects, tasks only from the current release, capped at 10 — and can always type arbitrary text instead. The command set includes working commands for help, configuration, exit (alongside the existing session-ending words), listing projects, session history, adopting a repository, creating a new project, status, listing tasks, task actions cancel/retry/review/rework with a task identity, planning a goal, selecting the active project, pause and resume; task acceptance is not added. Invalid or incomplete commands explain what is wrong and what to do next instead of doing nothing or sending the text to the model. The runtime no longer intercepts, blocks or classifies secrets in free text; the model is instructed to reply that the secret was passed incorrectly and is compromised, must be regenerated and passed through the configuration command, without repeating or using it; the client's display-side masking stays as it is. A real-terminal end-to-end run proves the coloured suggestions, caps and argument choices, argument-taking commands, the unconfigured state with only /config /help /exit and the free-text explanation, the transition after setting a valid model key, the broken key/endpoint explanation from a real model call, and a secret-like message reaching the model with the required reply.

## Request

Prepare Forgel Code and the engine for a public launch: a complete, working command surface with help and colour-distinguished suggestion lists, engine-owned runtime configuration editable from the client with a clear unconfigured state and a clear explanation when a model key/endpoint pair does not work, secrets in free-text messages handled by the model instead of the runtime, and complete removal of task acceptance and deploy together with their legacy machinery.

## Repositories

- `main` — pending, preset python, base 0.24.0, releases 0.25.0
- `code` — pending, preset python, base 0.16.0, releases 0.17.0

## Tasks

- `20261230214302_remove-task-acceptance-completely-from-t` — Remove task acceptance completely from the engine and re-point the declared real-terminal acceptance scenario (main, pending)
- `20261230214302_remove-the-accept-command-from-forgel-co` — Remove the accept command from Forgel Code and keep rework (code, pending)
- `20261230214302_tighten-the-declared-real-terminal-scena` — Tighten the declared real-terminal scenario to prove the client refuses a task-accept request itself (main, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
