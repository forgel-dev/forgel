# Release plan 20261231164412301846_the-engine-owns-one-settings-catalog-covering-ev

- Project: `forgel-1d2bf685`
- Request: The engine owns one settings catalog covering every runtime setting it reads: canonical key, value type and validation, default, scope (engine-wide, project, secret), description, secret flag, immediate-or-restart, and the environment-variable aliases the engine already understands; only catalog settings can be set and arbitrary environment variables are rejected; test-only internal variables are not listed. The engine exposes list (catalog, effective values, source, masked secrets), get, set (validate, persist, apply) and unset through its normal daemon interface, for local and remote engines alike; precedence stays environment variable over stored value over default, an overriding environment variable is visible to the user, and a restart-requiring setting says so; secrets live in the engine secret store and are never returned, echoed or written to transcript or input history; setting a secret from Forgel Code asks for the value without echo. Forgel Code offers a /config panel (grouped settings, key/value/source/description, masked secrets, edit and reset) and list/get/set/unset text subcommands plus the equivalent CLI command, all through the client library, never reading or writing configuration files or setting its own process environment; bootstrap and connection settings stay with the CLI and installer and no connection command is added. An unconfigured engine (no model key) shows a clear state — not configured, the minimal data to set, which commands to use — and only /config, /help and /exit work, other free text gets an explanation that it was not sent to the model and the client stays usable. Configured means a model key is present, with defaults or stored values for endpoint and model name; a key/endpoint pair that does not work produces a clear explanation naming the broken pair from a real failing model call, not a generic failure.
- Class: minor
- Status: planned
- Created: 2026-12-31T18:19:51+00:00
- Plan: `20261231164521_the-engine-owns-one-settings-catalog-cov`

## Release scope

The whole recorded request.

## Request

The engine owns one settings catalog covering every runtime setting it reads: canonical key, value type and validation, default, scope (engine-wide, project, secret), description, secret flag, immediate-or-restart, and the environment-variable aliases the engine already understands; only catalog settings can be set and arbitrary environment variables are rejected; test-only internal variables are not listed. The engine exposes list (catalog, effective values, source, masked secrets), get, set (validate, persist, apply) and unset through its normal daemon interface, for local and remote engines alike; precedence stays environment variable over stored value over default, an overriding environment variable is visible to the user, and a restart-requiring setting says so; secrets live in the engine secret store and are never returned, echoed or written to transcript or input history; setting a secret from Forgel Code asks for the value without echo. Forgel Code offers a /config panel (grouped settings, key/value/source/description, masked secrets, edit and reset) and list/get/set/unset text subcommands plus the equivalent CLI command, all through the client library, never reading or writing configuration files or setting its own process environment; bootstrap and connection settings stay with the CLI and installer and no connection command is added. An unconfigured engine (no model key) shows a clear state — not configured, the minimal data to set, which commands to use — and only /config, /help and /exit work, other free text gets an explanation that it was not sent to the model and the client stays usable. Configured means a model key is present, with defaults or stored values for endpoint and model name; a key/endpoint pair that does not work produces a clear explanation naming the broken pair from a real failing model call, not a generic failure.

## Repositories

- `code` — pending, preset python, base 0.17.0
- `sdk` — pending, preset python, base 0.2.0
- `main` — pending, preset python, base 0.26.0

## Tasks

- `20261231181951_add-a-working-help-command-and-an-exit-c` — Add a working help command and an exit command to Forgel Code (code, pending)
- `20261231181951_add-the-forgel-code-configuration-comman` — Add the Forgel Code configuration command: panel, text subcommands and CLI command (code, pending)
- `20261231181951_add-the-settings-operations-to-the-clien` — Add the settings operations to the client library (sdk, pending)
- `20261231181951_expose-settings-list-get-set-and-unset-t` — Expose settings list, get, set and unset through the daemon API (main, pending)
- `20261231181951_give-the-engine-one-settings-catalog-and` — Give the engine one settings catalog and a validated settings store (main, pending)
- `20261231181951_prove-configuration-from-the-client-and-` — Prove configuration from the client and the broken key/endpoint explanation in declared real-terminal scenarios (main, pending)
- `20261231181951_report-the-configured-state-and-explain-` — Report the configured state and explain a broken key/endpoint pair from a real model call (main, pending)
- `20261231181951_show-the-unconfigured-engine-state-and-t` — Show the unconfigured engine state and the broken key/endpoint explanation in Forgel Code (code, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
