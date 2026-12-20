# Agent Run: Remove the legacy built-in Telegram bot from the engine

- Task: `20261220111927_remove-the-legacy-built-in-telegram-bot-`
- Status: `done`
- Repository: `main`
- Steps: 166
- Finished: 2026-12-20T13:49:44+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Tracked example environment templates are any file named `.env.*.example`; real env files such as `.env`, `.env.local` and `.env.deploy` stay secret-like.
- The `.env.deploy.example` edit and the guard/allowlist changes remain uncommitted for the runtime completion step, which uses the repository's updated guard.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 166
- Estimated input tokens (all calls): 27764179
- Provider input/output tokens: 32231479 / 111944
- Provider cache hit/miss tokens: 31410688 / 820791
- Estimated prompt at the end: 77798 tokens
- State: not needed

## Specification (`docs/program/specs/20261220111927_remove-the-legacy-built-in-telegram-bot-.md`)

# Task Spec: Remove the legacy built-in Telegram bot from the engine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the legacy built-in Telegram bot from the engine |
| Project | — |
| Task | `20261220111927_remove-the-legacy-built-in-telegram-bot-` |
| Plan | `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T11:19:27+00:00 |
| Source | Plan `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine still offers a legacy built-in messaging bot as an engine capability, together with its own message handling, configuration, health reporting, deployment references, verification material and documentation. That surface is obsolete because clients are moving to the documented way of reaching the engine, and the replacement bot will live in its own product. Keeping the legacy bot leaves a second, unsupported client path inside the engine and creates ambiguity about the supported way to reach work.

**Outcome:** The engine no longer offers or runs a built-in messaging bot. Every surface that exists only to support that bot is gone from the engine: the operation, message handling, configuration and credential handling, health reporting, deployment and service references, verification material and documentation. The daemon, the documented way clients reach it, the remaining engine operations, the local console, project, task and release behaviour, sandbox behaviour, installer behaviour and deployment of the daemon continue without regression.

## Product Intent

Forgel should expose one stable, documented way for clients to reach the engine as the single surface every client builds on. The embedded messaging bot is legacy and is removed; a new standalone bot will live in its own product and use the client software. The engine keeps the daemon and its own life-cycle operations, and no longer carries a second client.

## User Experience

An operator using the engine sees no built-in bot operation among the operations the engine offers and no bot configuration, health reporting or deployment instruction. The daemon still starts, stops and reports status as before; the documented way clients reach the engine and the remaining engine operations behave unchanged. A user who previously configured a bot credential sees that the setting no longer enables any engine capability, because the bot is gone rather than disabled. Documentation offers no built-in bot path.

## Roadmap

—

## Goals

- The engine contains no built-in messaging bot capability.
- No bot-only configuration, credential, health, deployment or documentation surface remains inside the engine.
- Existing daemon, client-visible behaviour, console, engine-operation, project, task, release, sandbox, installer and deployment behaviour is unchanged.
- The project's standard verification passes with no bot-specific prerequisite or external messaging service.

## Non-Goals

- Delivering the replacement standalone messaging bot; it belongs to a later release in its own product.
- Delivering the client software or rewriting the separate terminal client on it.
- Changing the documented way clients reach the engine beyond what this removal requires.
- Removing the local console or the engine's own chat drive operations.
- Changing daemon start, stop or status semantics.
- Introducing a webhook or any other new delivery mode for an external messaging service.
- Adding any compatibility shim or disabled mode for the old bot.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-116: The built-in messaging bot in the engine is legacy and must be removed; it is replaced by a new bot living in its own separate product. | User decision log, D-116; same content recorded as D-110 and in the current refactor request item 1. |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123. |
| — | D-118: Client operations reach the engine through its documented client-facing layer; the direct operation surface is left with the daemon's life-cycle operations. | User decision log, D-118; informs why the built-in bot path is removed rather than retained as a client entry. |

## Functional Requirements

- **FR-1**: The engine offers no built-in messaging bot operation for an external messaging service; starting such an operation is not possible and the engine does not present it among the operations it offers.
- **FR-2**: The engine exposes no way to run or reach a built-in messaging bot: no engine startup path starts a bot, receives external chat messages or handles chat callbacks.
- **FR-3**: Configuring the former bot settings cannot enable any engine capability; the engine exposes no disabled-but-present bot mode and requires no external messaging service to operate.
- **FR-4**: Bot-specific configuration entries, credential entries, daemon settings, health and diagnostic reporting are removed; configuring the former values has no effect on the engine and does not make a bot available.
- **FR-5**: Deployment and service definitions no longer define, launch, configure or address a built-in bot service or its settings; the daemon deployment path remains intact.
- **FR-6**: No project documentation describes, instructs or advertises the built-in bot as an engine capability, and no bot-only verification material or helper remains; documentation correctness is established by review of the text.
- **FR-7**: Remaining engine verification that covers shared behaviour previously exercised through the bot is preserved without weakened coverage; no unrelated verification is deleted or weakened.
- **FR-8**: The daemon, its life-cycle behaviour, the client-visible behaviour offered by the engine, the local console, the remaining engine operations, project, task and release flows, sandbox behaviour, installer behaviour and deployment of the daemon continue with unchanged user-visible results.
- **FR-9**: The engine operates with no dependency on the removed external messaging service or on removed bot-only components; the project's standard verification passes without bot-specific prerequisites or external messaging services.

## User Stories

- As the owner, I want the engine to stop offering a built-in messaging bot so that clients have one supported path to the daemon and I am not asked to configure a removed client.
- As an operator, I want bot-only configuration, health reporting and deployment references removed so that I cannot believe a disabled bot is still running or supported.
- As a maintainer, I want bot-only verification and documentation removed without weakening shared coverage so that the repository reflects the product and still proves the remaining engine behaviour.

## Acceptance Criteria

- **AC-1**: Review and the engine's offered-operation behaviour confirm the former bot operation is absent from every list of operations the engine presents and cannot be started through any engine startup path.
- **AC-2**: Attempting to use the former built-in bot path fails as an unknown or unavailable operation rather than starting a background activity, contacting an external messaging service or serving a chat.
- **AC-3**: Review confirms that bot-only configuration, credential entries, daemon settings, health and diagnostic reporting and deployment references are removed; setting the former values has no observable effect on engine status or behaviour.
- **AC-4**: The daemon and its deployment definition still start and report status without requiring any bot-specific setting.
- **AC-5**: Review of documentation confirms no remaining text describes or instructs the built-in bot as available, and confirms that documentation correctness is established by review of the text.
- **AC-6**: The project's standard verification passes, and review confirms that non-bot verification was not deleted or weakened and that no bot-specific verification material or helper remains.
- **AC-7**: The project's standard verification passes for non-bot behaviour, covering daemon lifecycle, the client-visible behaviour offered by the engine, local console, remaining engine operations, projects, tasks, releases and sandbox behaviour.
- **AC-8**: Review confirms that no remaining engine operation depends on removed bot-only components or on the external messaging service.

## Work Packages

### 1. Legacy bot capability removed
- The engine offers no built-in messaging bot operation for an external messaging service; starting such an operation is not possible and the engine does not present it among the operations it offers.
- The engine exposes no way to run or reach a built-in messaging bot: no engine startup path starts a bot, receives external chat messages or handles chat callbacks.
- Configuring the former bot settings cannot enable any engine capability; the engine exposes no disabled-but-present bot mode and requires no external messaging service to operate.
- Review and the engine's offered-operation behaviour confirm the former bot operation is absent from every list of operations the engine presents and cannot be started through any engine startup path.
- Attempting to use the former built-in bot path fails as an unknown or unavailable operation rather than starting a background activity, contacting an external messaging service or serving a chat.

### 2. Bot-only configuration and operational surface removed
- Bot-specific configuration entries, credential entries, daemon settings, health and diagnostic reporting are removed; configuring the former values has no effect on the engine and does not make a bot available.
- Deployment and service definitions no longer define, launch, configure or address a built-in bot service or its settings; the daemon deployment path remains intact.
- Review confirms that bot-only configuration, credential entries, daemon settings, health and diagnostic reporting and deployment references are removed; setting the former values has no observable effect on engine status or behaviour.
- The daemon and its deployment definition still start and report status without requiring any bot-specific setting.

### 3. Documentation and verification coverage cleaned
- No project documentation describes, instructs or advertises the built-in bot as an engine capability, and no bot-only verification material or helper remains; documentation correctness is established by review of the text.
- Remaining engine verification that covers shared behaviour previously exercised through the bot is preserved without weakened coverage; no unrelated verification is deleted or weakened.
- Review of documentation confirms no remaining text describes or instructs the built-in bot as available, and confirms that documentation correctness is established by review of the text.
- The project's standard verification passes, and review confirms that non-bot verification was not deleted or weakened and that no bot-specific verification material or helper remains.

### 4. Remaining engine behaviour preserved
- The daemon, its life-cycle behaviour, the client-visible behaviour offered by the engine, the local console, the remaining engine operations, project, task and release flows, sandbox behaviour, installer behaviour and deployment of the daemon continue with unchanged user-visible results.
- The engine operates with no dependency on the removed external messaging service or on removed bot-only components; the project's standard verification passes without bot-specific prerequisites or external messaging services.
- The project's standard verification passes for non-bot behaviour, covering daemon lifecycle, the client-visible behaviour offered by the engine, local console, remaining engine operations, projects, tasks, releases and sandbox behaviour.
- Review confirms that no remaining engine operation depends on removed bot-only components or on the external messaging service.

## End-to-end Scope

—

## Scope Boundaries

- Removing the legacy built-in messaging bot operation from the engine.
- Removing bot-only message handling, callback handling, polling behaviour and any bot-specific startup path.
- Removing bot-only configuration and credential handling, including access allowlists and polling settings.
- Removing bot-specific health and diagnostic reporting and deployment or service references that launch or configure the built-in bot.
- Removing verification material, supporting data and documentation that exist only for the built-in bot.
- Keeping the daemon, the documented way clients reach it, life-cycle operations, local console, remaining engine operations, project, task and release flows, sandbox behaviour, installer behaviour and deployment of the daemon unchanged.
- Delivering the replacement standalone messaging bot; it belongs to a later release in its own product.
- Delivering the client software or rewriting the separate terminal client on it.
- Changing the documented way clients reach the engine beyond what this removal requires.
- Removing the local console or the engine's own chat drive operations.
- Changing daemon start, stop or status semantics.
- Introducing a webhook or any other new delivery mode for an external messaging service.
- Adding any compatibility shim or disabled mode for the old bot.

## Risks

- Historically the bot could also host background work; removing it must not remove the daemon's ability to start, stop or report status.
- Shared message routing is exercised by both the bot and the local console; deleting bot verification without preserving equivalent coverage could weaken console coverage.
- Bot configuration is mixed into shared credential and daemon configuration surfaces; removing only the bot operation while leaving its settings would leave a misleading half-removed capability.
- Deployment definitions and documentation may still mention the bot after the operation is gone, leaving an operator-facing contradiction.
- The set of operations the engine presents and coverage expectations will change when the bot operation is removed; treating that expected change as a regression would block the task.
- Because documentation is reviewed and not checked automatically, stale prose can survive a green quality gate.

## Open Questions

- None.

## Assumptions

- The local console and the engine's own chat drive operations are not part of the legacy bot and stay in place.
- The daemon life-cycle operations and the parameterized engine surface remain the supported engine surface after removal.
- The replacement messaging bot and its client software are delivered by later releases in their own products and are not required to complete this task.
- Bot-only components are removed rather than disabled because the task removes the legacy capability outright.
- Any non-bot verification coverage that happened to live beside bot verification is preserved with equivalent coverage.

## Related Documents

- docs/daemon-api.md
- docs/deploy.md
- docs/install.md
- docs/prompts.md
- README.md
- PLAN.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — Initial specification for removing the legacy built-in messaging bot from the engine.


## Summary

Completed the remaining reviewer feedback for removing the legacy built-in Telegram bot from the engine. In the working tree, removed the two former bot settings (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_ALLOWED_CHAT_IDS`) from the tracked deployment example `.env.deploy.example`; widened the example-template allowlist in `src/forgel/git_ops.py` (`secret_like`) and `src/forgel/agent.py` (`_unsafe_name`) so tracked `.env.*.example` templates (including the deployment example) are accepted and visible while real `.env`/`.env.deploy`/`.env.local` files and keys remain refused/hidden; added regression tests in `tests/test_git_ops.py`, `tests/test_agent.py` and `tests/test_coding_agent.py` proving both sides (example templates accepted/readable, real secret-like env files refused/hidden). The earlier removal of the bot capability itself (operation, module, config/health/deploy references, documentation, verification material) is already committed in this repository. Verified the declared task test command (260 tests, all passing), which includes the new regression tests and the existing non-bot coverage. The change to `.env.deploy.example` and the allowlist updates are uncommitted in the working tree for the runtime completion step; the repository's `secret_like` guard now permits `.env.deploy.example`.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `.env.deploy.example`
- `.env.example`
- `CONTRIBUTING.md`
- `Makefile`
- `PLAN.md`
- `README.md`
- `compose.yaml`
- `deploy/compose.yaml`
- `docs/deploy.md`
- `docs/engine-behaviour.md`
- `src/forgel/agent.py`
- `src/forgel/chat.py`
- `src/forgel/cli.py`
- `src/forgel/client_cli.py`
- `src/forgel/coding_agent.py`
- `src/forgel/config_store.py`
- `src/forgel/console.py`
- `src/forgel/control.py`
- `src/forgel/daemon_config.py`
- `src/forgel/forwarding.py`
- `src/forgel/git_ops.py`
- `src/forgel/local_env.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/outcome.py`
- `src/forgel/projects.py`
- `src/forgel/scenario.py`
- `src/forgel/secrets.py`
- `src/forgel/telegram.py`
- `src/forgel/templates/env.local.example`
- `tests/fixtures/daemon_command_baseline.json`
- `tests/test_agent.py`
- `tests/test_chat_router.py`
- `tests/test_cli_entry.py`
- `tests/test_client.py`
- `tests/test_coding_agent.py`
- `tests/test_command_forwarding.py`
- `tests/test_config_store.py`
- `tests/test_console.py`
- `tests/test_deploy.py`
- `tests/test_doctor.py`
- `tests/test_git_ops.py`
- `tests/test_local_env.py`
- `tests/test_secrets.py`
- `tests/test_telegram.py`

## Commands

- `["grep", "-rIl", "-i", "telegram", "--exclude-dir=.git", "--exclude-dir=.pytest_cache", "--exclude-dir=docs", "."]` → exit 0
- `["grep", "-rIn", "-i", "telegram", "src/forgel", "tests"]` → exit 0
- `["grep", "-rIn", "-i", "telegram", "docs", "--exclude-dir=program", "--exclude=engine-behaviour-audit.md"]` → exit 0
- `["grep", "-n", "^class \\|^    def test_", "tests/test_telegram.py"]` → exit 0
- `["grep", "-rIn", "-i", "telegram", "README.md", "CONTRIBUTING.md", "PLAN.md", "Makefile", "compose.yaml", "deploy", ".env.example", ".env.deploy.example", "Dockerfile", "CHANGELOG.md"]` → exit 0
- `["grep", "-rn", "callback_text\\|delete_source\\|handle_callback\\|callback_data", "src/forgel", "tests"]` → exit 0
- `["grep", "-rn", "telegram\\|Telegram", "src/forgel/chat.py", "src/forgel/console.py", "src/forgel/agent.py", "src/forgel/daemon.py", "src/forgel/approvals.py", "src/forgel/api_requests.py", "src/forgel/daemon_api.py"]` → exit 0
- `["grep", "-n", "-E", "reply_markup|callback|handle_callback|delete_source|production", "src/forgel/console.py"]` → exit 1
- `["grep", "-rn", "-E", "reply_markup|callback_text", "src/forgel", "tests", "--exclude=test_telegram.py", "--exclude=telegram.py"]` → exit 0
- `["grep", "-rn", "-E", "tg_staging_url|tg_status|tg_delete_warning|chat_callback_|chat_button_|chat_secret_note|chat_secret_restart|cli_telegram", "src/forgel", "tests"]` → exit 0
- `["grep", "-rn", "-i", "telegram", "src/forgel/config_store.py", "src/forgel/cli.py", "src/forgel/daemon.py", "src/forgel/api_requests.py", "src/forgel/daemon_api.py", "src/forgel/e2e_layout.py"]` → exit 0
- `["grep", "-rn", "-E", "CommandRouter|handle_callback|reply_markup|delete_source|chat_secret_note|chat_secret_restart|chat_secret_saved|chat_secret_looks|production_requires|production_prompt", "tests", "--exclude=test_telegram.py"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["grep", "-rn", "-i", "telegram", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "docs/daemon-api.md", "docs/install.md", "docs/agent-context.md", "docs/liveness.md", "docs/program/adoption.md"]` → exit 1
- `["grep", "-rn", "telegram", "tests/test_client.py", "tests/test_command_forwarding.py", "tests/test_config_store.py", "tests/test_console.py", "tests/test_deploy.py", "tests/test_doctor.py", "tests/test_local_env.py", "tests/test_secrets.py"]` → exit 0
- `["grep", "-rn", "-i", "telegram", "src/forgel/deploy.py", "src/forgel/install.py", "src/forgel/config_store.py", "src/forgel/env.py"]` → exit 2
- `["ls", "src/forgel"]` → exit 0
- `["grep", "-rIn", "-i", "-E", "telegram|bot token|chat gateway|inline button", "docs", "--exclude-dir=program", "README.md", "CONTRIBUTING.md", "PLAN.md", "CHANGELOG.md"]` → exit 0
- `["grep", "-n", "-E", "_t\\(|tg_|chat_callback|chat_button|chat_secret", "src/forgel/telegram.py"]` → exit 0
- `["grep", "-rn", "-E", "secret set|chat_secret|being deleted|deleted after|Telegram|telegram", "tests", "--exclude=test_telegram.py"]` → exit 0
- `["grep", "-rn", "-E", "approve.*production|chat_production|compliance_ack|accept-compliance", "tests", "--exclude=test_telegram.py"]` → exit 0
- `["grep", "-rn", "telegram\\|Telegram", "tests", "--include=*.py", "--exclude=test_telegram.py"]` → exit 0
- `["grep", "-rn", "record_baseline", "tests", "src"]` → exit 0
- `["grep", "-rIn", "-i", "gateway", "README.md", "CONTRIBUTING.md", "docs", "--exclude-dir=program", "--exclude=engine-behaviour-audit.md"]` → exit 0
- `["grep", "-rIn", "-i", "-E", "telegram|bot token|chat gateway", "docs", "--exclude-dir=program"]` → exit 0
- `["grep", "-rn", "-E", "compose\\.yaml|\\[\"demo\"\\]|command:|forgel demo|cmd_demo", "tests", "src", "deploy"]` → exit 0
- `["grep", "-rIn", "-i", "-E", "telegram|TELEGRAM|bot token|chat gateway|inline button", "README.md", "CONTRIBUTING.md", "docs", "--exclude-dir=program", "--exclude=engine-behaviour-audit.md", "Makefile", "compose.yaml", "deploy", ".env.example", ".env.deploy.example", "src", "tests", "--exclude=test_telegram.py"]` → exit 0
- `["mv", "tests/test_telegram.py", "tests/test_chat_router.py"]` → exit 0
- `["grep", "-rIn", "-i", "-E", "telegram|TELEGRAM|chat gateway|inline button", "src", "tests", "README.md", "CONTRIBUTING.md", "docs", "--exclude-dir=program", "--exclude=engine-behaviour-audit.md"]` → exit 0
- `["grep", "-rIn", "-i", "telegram", "PLAN.md"]` → exit 0
- `["grep", "-rIn", "-i", "telegram", "PLAN.md", "src", "README.md", "CONTRIBUTING.md", "docs", "--exclude-dir=program", "--exclude=engine-behaviour-audit.md"]` → exit 0
- `["grep", "-rIn", "-i", "gateway", "src", "README.md", "docs", "--exclude-dir=program", "--exclude=engine-behaviour-audit.md"]` → exit 0
- `["grep", "-rIn", "-i", "-E", "telegram|TELEGRAM", "src", "README.md", "CONTRIBUTING.md", "docs", "PLAN.md", "compose.yaml", "deploy", ".env.example", ".env.deploy.example", "Makefile", "--exclude-dir=program", "--exclude=engine-behaviour-audit.md"]` → exit 1
- `["grep", "-rIn", "-i", "telegram", "tests"]` → exit 0
- `["grep", "-rIn", "-i", "telegram", "tests/test_chat_router.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_chat_router", "tests.test_config_store", "tests.test_doctor", "tests.test_deploy", "tests.test_local_env", "tests.test_secrets", "tests.test_cli_entry", "tests.test_console", "tests.test_client", "tests.test_i18n", "tests.test_secrets", "tests.test_config", "tests.test_pending_messages"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_command_forwarding", "tests.test_daemon_command_surface_gate", "tests.test_daemon_lifecycle", "tests.test_engine_version", "tests.test_protocol"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_chat_router", "tests.test_config_store", "tests.test_doctor", "tests.test_deploy", "tests.test_local_env", "tests.test_secrets", "tests.test_cli_entry", "tests.test_client", "tests.test_console", "tests.test_command_forwarding"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "--", ".env.deploy.example", ".env.example"]` → exit 0
- `["grep", "-rIn", "-E", "\\.env\\.deploy\\.example|\\.env\\.example", ".", "--exclude-dir=.git", "--exclude-dir=docs/program"]` → exit 0
- `["git", "diff", "--", "tests/", "src/", "Makefile", "compose.yaml", "deploy/compose.yaml"]` → exit 0
- `["git", "grep", "-n", "env.deploy.example"]` → exit 0
- `["git", "grep", "-n", "-i", "-E", "telegram|TELEGRAM", "--", "docs/deploy.md", "docs/install.md", "CONTRIBUTING.md", "Makefile", "README.md", "docs/daemon-api.md", "docs/engine-behaviour.md", "PLAN.md"]` → exit 1
- `["git", "grep", "-n", "secret_like\\|look like secrets\\|commit_paths", "tests"]` → exit 0
- `["python3", "-c", "import forgel, sys; print(forgel.__file__)"]` → exit 0
- `["git", "diff", "--stat", "--", ".env.deploy.example"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_chat_router", "tests.test_config_store", "tests.test_doctor", "tests.test_deploy", "tests.test_local_env", "tests.test_secrets", "tests.test_cli_entry", "tests.test_client", "tests.test_console", "tests.test_command_forwarding"]` → exit 0
- `["git", "grep", "-n", "-i", "telegram", "--", "src", "tests", "compose.yaml", "deploy", ".env.example", "Makefile", "README.md", "CONTRIBUTING.md", "docs"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_chat_router", "tests.test_config_store", "tests.test_doctor", "tests.test_deploy", "tests.test_local_env", "tests.test_secrets", "tests.test_cli_entry", "tests.test_client", "tests.test_console", "tests.test_command_forwarding"]` → exit 0
- `["git", "diff", "--stat", "--", ".env.deploy.example"]` → exit 0
- `["git", "grep", "-n", "-E", "_unsafe_name|unsafe_name|env\\.example|git_ops", "tests"]` → exit 0
- `["git", "grep", "-n", "-E", "\\.env\\.|\\.env\\b", "--", "src/forgel/coding_agent.py", "src/forgel/agent.py", "src/forgel/adopt.py"]` → exit 0
- `["git", "grep", "-n", "_is_secret_name", "src/forgel/coding_agent.py"]` → exit 0
- `["git", "grep", "-n", "-E", "_unsafe_name|_workspace_tree", "src/forgel/agent.py", "tests"]` → exit 0
- `["git", "grep", "-n", "env", "--", ".gitignore"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["git", "grep", "-n", "workspace_tree\\|_unsafe_name\\|read_file.*\\.env", "tests/test_agent.py"]` → exit 1
- `["git", "grep", "-n", "^class \\|def test_.*tree\\|def test_.*context", "tests/test_agent.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_git_ops", "tests.test_agent", "tests.test_deploy", "tests.test_local_env", "tests.test_config_store", "tests.test_doctor"]` → exit 0
- `["git", "diff", "--", ".env.deploy.example", "src/forgel/git_ops.py", "src/forgel/agent.py"]` → exit 0
- `["git", "grep", "-n", "^class ", "tests/test_coding_agent.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_chat_router", "tests.test_config_store", "tests.test_doctor", "tests.test_deploy", "tests.test_local_env", "tests.test_secrets", "tests.test_cli_entry", "tests.test_client", "tests.test_console", "tests.test_command_forwarding"]` → exit 0
- `["git", "grep", "-n", "def test_", "tests/test_coding_agent.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets"]` → exit 0
- `["git", "grep", "-n", "-i", "telegram", "--", "src", "tests", "compose.yaml", "deploy", ".env.example", ".env.deploy.example", "Makefile", "README.md", "CONTRIBUTING.md", "docs", "PLAN.md", ":(exclude)docs/program"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-3"]` → exit 0
- `["git", "grep", "-c", "telegram", "--", "src/forgel/cli.py"]` → exit 1
- `["ls", "src/forgel/telegram.py"]` → exit 1
- `["git", "show", "--name-only", "--format=%h %s", "5cc1609"]` → exit 0
- `["git", "show", "--name-only", "--format=%h %s", "5e9382b"]` → exit 0
- `["git", "show", "--name-only", "--format=%h %s", "5681c75"]` → exit 0
- `["git", "ls-files", "tests/test_telegram.py", "tests/test_chat_router.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_chat_router", "tests.test_config_store", "tests.test_doctor", "tests.test_deploy", "tests.test_local_env", "tests.test_secrets", "tests.test_cli_entry", "tests.test_client", "tests.test_console", "tests.test_command_forwarding", "tests.test_git_ops", "tests.test_agent", "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-5"]` → exit 0
- `["git", "diff", "--", ".env.deploy.example", "src/forgel/git_ops.py", "src/forgel/agent.py", "tests/test_agent.py", "tests/test_coding_agent.py", "tests/test_git_ops.py"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["python3", "-c", "import forgel; print(forgel.__file__)"]` → exit 0
- `["git", "grep", "-n", "env.example", "--", "src", "tests"]` → exit 0
- `["git", "grep", "-n", "-E", "startswith\\(\"\\.env\"\\)|\\.env\\.", "--", "src/forgel"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_chat_router", "tests.test_config_store", "tests.test_doctor", "tests.test_deploy", "tests.test_local_env", "tests.test_secrets", "tests.test_cli_entry", "tests.test_client", "tests.test_console", "tests.test_command_forwarding", "tests.test_git_ops", "tests.test_agent", "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets"]` → exit 0
- `["git", "log", "--oneline", "-40"]` → exit 0
- `["git", "show", "--name-only", "--format==", "5681c75"]` → exit 128
- `["git", "show", "--name-only", "--format==", "5e9382b"]` → exit 128
- `["git", "show", "--name-only", "--format==", "a704bc9"]` → exit 128
- `["git", "show", "--name-only", "--pretty=format:", "5681c75"]` → exit 0
- `["git", "show", "--name-only", "--pretty=format:", "5e9382b"]` → exit 0
- `["git", "show", "--name-only", "--pretty=format:", "a704bc9"]` → exit 0
- `["git", "show", "--name-only", "--pretty=format:", "5cc1609", "f763c57"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_chat_router", "tests.test_config_store", "tests.test_doctor", "tests.test_deploy", "tests.test_local_env", "tests.test_secrets", "tests.test_cli_entry", "tests.test_client", "tests.test_console", "tests.test_command_forwarding", "tests.test_git_ops", "tests.test_agent", "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets"]` → exit 0

## Final Test Output

```
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (0.950s)
FORGEL_TEST_EVENT {"duration": 0.949825, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.396s)
FORGEL_TEST_EVENT {"duration": 0.395777, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086994, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013329, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.533s)
FORGEL_TEST_EVENT {"duration": 0.5328, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013582, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_help
passed tests.test_chat_router.RouterTest.test_help (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009739, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_list_and_status
passed tests.test_chat_router.RouterTest.test_list_and_status (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020363, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_creates_a_project
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017682, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036773, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017391, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.032s)
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
FORGEL_TEST_EVENT {"duration": 0.03228, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033119, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.065s)
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
FORGEL_TEST_EVENT {"duration": 0.065185, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016288, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016687, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030209, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008326, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079864, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.112s)
FORGEL_TEST_EVENT {"duration": 0.111632, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.073231, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.073s)
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067003, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.074s)
FORGEL_TEST_EVENT {"duration": 0.074053, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00832, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036639, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013892, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062413, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009457, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067447, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01843, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069344, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018538, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015451, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062991, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061771, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063406, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058957, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059648, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.074s)
FORGEL_TEST_EVENT {"duration": 0.07366, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063065, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083279, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015604, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020284, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015896, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011314, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075211, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.134s)
FORGEL_TEST_EVENT {"duration": 12.133779, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075188, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.014s)
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
FORGEL_TEST_EVENT {"duration": 0.013657, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017278, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}
running tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides (0.002s)
running tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off
FORGEL_TEST_EVENT {"duration": 0.002361, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off (0.002s)
running tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file
FORGEL_TEST_EVENT {"duration": 0.002289, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file (0.001s)
running tests.test_config_store.ConfigStoreTest.test_set_valid_project_value
FORGEL_TEST_EVENT {"duration": 0.001247, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_set_valid_project_value", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_set_valid_project_value (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002394, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_set_valid_project_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected
passed tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected (0.001s)
running tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets
FORGEL_TEST_EVENT {"duration": 0.00105, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007474, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_create_missing_section", "type": "test_start"}
running tests.test_config_store.TomlEditTest.test_create_missing_section
passed tests.test_config_store.TomlEditTest.test_create_missing_section (0.001s)
running tests.test_config_store.TomlEditTest.test_insert_into_existing_section
FORGEL_TEST_EVENT {"duration": 0.001395, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_create_missing_section", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_insert_into_existing_section", "type": "test_start"}
passed tests.test_config_store.TomlEditTest.test_insert_into_existing_section (0.001s)
running tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys
FORGEL_TEST_EVENT {"duration": 0.001362, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_insert_into_existing_section", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys", "type": "test_start"}
passed tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001409, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation (0.190s)
FORGEL_TEST_EVENT {"duration": 0.190306, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings
passed tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022179, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_finish"}
running tests.test_deploy.DeployConfigTest.test_invalid_values
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployConfigTest.test_invalid_values", "type": "test_start"}
passed tests.test_deploy.DeployConfigTest.test_invalid_values (0.002s)
running tests.test_deploy.DeployConfigTest.test_parse_filters_deploy_keys
FORGEL_TEST_EVENT {"duration": 0.001698, "status": "passed", "test": "tests.test_deploy.DeployConfigTest.test_invalid_values", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployConfigTest.test_parse_filters_deploy_keys", "type": "test_start"}
passed tests.test_deploy.DeployConfigTest.test_parse_filters_deploy_keys (0.001s)
running tests.test_deploy.DeployConfigTest.test_ssh_user_port_and_key_are_optional
FORGEL_TEST_EVENT {"duration": 0.001024, "status": "passed", "test": "tests.test_deploy.DeployConfigTest.test_parse_filters_deploy_keys", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployConfigTest.test_ssh_user_port_and_key_are_optional", "type": "test_start"}
passed tests.test_deploy.DeployConfigTest.test_ssh_user_port_and_key_are_optional (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001263, "status": "passed", "test": "tests.test_deploy.DeployConfigTest.test_ssh_user_port_and_key_are_optional", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployFlowTest.test_init_and_backup", "type": "test_start"}
running tests.test_deploy.DeployFlowTest.test_init_and_backup
passed tests.test_deploy.DeployFlowTest.test_init_and_backup (0.002s)
running tests.test_deploy.DeployFlowTest.test_local_build_pushes_and_pulls
FORGEL_TEST_EVENT {"duration": 0.002059, "status": "passed", "test": "tests.test_deploy.DeployFlowTest.test_init_and_backup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployFlowTest.test_local_build_pushes_and_pulls", "type": "test_start"}
passed tests.test_deploy.DeployFlowTest.test_local_build_pushes_and_pulls (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001123, "status": "passed", "test": "tests.test_deploy.DeployFlowTest.test_local_build_pushes_and_pulls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployFlowTest.test_local_build_requires_push", "type": "test_start"}
running tests.test_deploy.DeployFlowTest.test_local_build_requires_push
passed tests.test_deploy.DeployFlowTest.test_local_build_requires_push (0.000s)
running tests.test_deploy.DeployFlowTest.test_remote_build_uploads_context_and_starts
FORGEL_TEST_EVENT {"duration": 0.000165, "status": "passed", "test": "tests.test_deploy.DeployFlowTest.test_local_build_requires_push", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployFlowTest.test_remote_build_uploads_context_and_starts", "type": "test_start"}
passed tests.test_deploy.DeployFlowTest.test_remote_build_uploads_context_and_starts (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093206, "status": "passed", "test": "tests.test_deploy.DeployFlowTest.test_remote_build_uploads_context_and_starts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EntrypointTest.test_container_arguments_are_forgel_subcommands", "type": "test_start"}
running tests.test_deploy.EntrypointTest.test_container_arguments_are_forgel_subcommands
passed tests.test_deploy.EntrypointTest.test_container_arguments_are_forgel_subcommands (0.000s)
running tests.test_deploy.EntrypointTest.test_deployment_definitions_launch_the_daemon_not_a_bot
FORGEL_TEST_EVENT {"duration": 0.000331, "status": "passed", "test": "tests.test_deploy.EntrypointTest.test_container_arguments_are_forgel_subcommands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EntrypointTest.test_deployment_definitions_launch_the_daemon_not_a_bot", "type": "test_start"}
passed tests.test_deploy.EntrypointTest.test_deployment_definitions_launch_the_daemon_not_a_bot (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000598, "status": "passed", "test": "tests.test_deploy.EntrypointTest.test_deployment_definitions_launch_the_daemon_not_a_bot", "type": "test_finish"}
running tests.test_deploy.EnvironmentTest.test_installs_compose_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EnvironmentTest.test_installs_compose_only", "type": "test_start"}
passed tests.test_deploy.EnvironmentTest.test_installs_compose_only (0.000s)
running tests.test_deploy.EnvironmentTest.test_installs_docker_with_consent
FORGEL_TEST_EVENT {"duration": 0.000185, "status": "passed", "test": "tests.test_deploy.EnvironmentTest.test_installs_compose_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EnvironmentTest.test_installs_docker_with_consent", "type": "test_start"}
passed tests.test_deploy.EnvironmentTest.test_installs_docker_with_consent (0.000s)
running tests.test_deploy.EnvironmentTest.test_refuses_without_privileges
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_deploy.EnvironmentTest.test_installs_docker_with_consent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EnvironmentTest.test_refuses_without_privileges", "type": "test_start"}
passed tests.test_deploy.EnvironmentTest.test_refuses_without_privileges (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_deploy.EnvironmentTest.test_refuses_without_privileges", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EnvironmentTest.test_requires_consent_without_a_tty", "type": "test_start"}
running tests.test_deploy.EnvironmentTest.test_requires_consent_without_a_tty
passed tests.test_deploy.EnvironmentTest.test_requires_consent_without_a_tty (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_deploy.EnvironmentTest.test_requires_consent_without_a_tty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EnvironmentTest.test_uses_sudo_for_docker_access", "type": "test_start"}
running tests.test_deploy.EnvironmentTest.test_uses_sudo_for_docker_access
passed tests.test_deploy.EnvironmentTest.test_uses_sudo_for_docker_access (0.000s)
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "tests.test_deploy.EnvironmentTest.test_uses_sudo_for_docker_access", "type": "test_finish"}
running tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it", "type": "test_start"}
passed tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001743, "status": "passed", "test": "tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it", "type": "test_finish"}
running tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env", "type": "test_start"}
passed tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001325, "status": "passed", "test": "tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env", "type": "test_finish"}
running tests.test_local_env.LoadEnvTest.test_process_environment_wins
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.LoadEnvTest.test_process_environment_wins", "type": "test_start"}
passed tests.test_local_env.LoadEnvTest.test_process_environment_wins (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000898, "status": "passed", "test": "tests.test_local_env.LoadEnvTest.test_process_environment_wins", "type": "test_finish"}
running tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded", "type": "test_start"}
passed tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000921, "status": "passed", "test": "tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported", "type": "test_start"}
running tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported
passed tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00081, "status": "passed", "test": "tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes", "type": "test_start"}
running tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes
passed tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001007, "status": "passed", "test": "tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes", "type": "test_finish"}
running tests.test_secrets.SecretsTest.test_delete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_delete", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_delete (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002176, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_delete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_environment_wins", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_environment_wins
passed tests.test_secrets.SecretsTest.test_environment_wins (0.001s)
running tests.test_secrets.SecretsTest.test_file_is_private_and_persistent
FORGEL_TEST_EVENT {"duration": 0.001365, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_environment_wins", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_file_is_private_and_persistent", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_file_is_private_and_persistent (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001193, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_file_is_private_and_persistent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_status_reports_file_and_missing", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_status_reports_file_and_missing
passed tests.test_secrets.SecretsTest.test_status_reports_file_and_missing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001185, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_status_reports_file_and_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected
passed tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000442, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails
passed tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021153, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails", "type": "test_finish"}
running tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal (0.326s)
FORGEL_TEST_EVENT {"duration": 0.325868, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session
passed tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session (0.060s)
running tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session
FORGEL_TEST_EVENT {"duration": 0.059733, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020865, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console
passed tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console (0.040s)
running tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations
FORGEL_TEST_EVENT {"duration": 0.040446, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030278, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown
passed tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021217, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project
error: The session could not be continued: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042394, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero
error: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019453, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over (0.011s)
running tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object
FORGEL_TEST_EVENT {"duration": 0.011018, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object", "type": "test_start"}
error: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020018, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation
passed tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation (0.031s)
FORGEL_TEST_EVENT {"duration": 0.03127, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument
passed tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021048, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpnk97jpd9/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpnk97jpd9/model-script.json does not exist
passed tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json (0.044s)
running tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone
FORGEL_TEST_EVENT {"duration": 0.043549, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone (0.022s)
FORGEL_TEST_EVENT {"duration": 0.02232, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project
passed tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019587, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session
passed tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session (0.047s)
running tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request
FORGEL_TEST_EVENT {"duration": 0.04682, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request (0.030s)
running tests.test_client.ClientCommandsTest.test_say_answers_a_question
FORGEL_TEST_EVENT {"duration": 0.029979, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_answers_a_question", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_answers_a_question (0.312s)
FORGEL_TEST_EVENT {"duration": 0.311557, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_answers_a_question", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds (0.316s)
FORGEL_TEST_EVENT {"duration": 0.316047, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself
passed tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself (0.023s)
running tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request
FORGEL_TEST_EVENT {"duration": 0.022865, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request (0.450s)
FORGEL_TEST_EVENT {"duration": 0.449577, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner
[spec] task 1/1: writing
[plan] client-563d77cd: 1 task(s) recorded and queued
passed tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner (0.939s)
FORGEL_TEST_EVENT {"duration": 0.93903, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope", "type": "test_start"}
error: say needs text: --text "..." or a trailing argument
passed tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020455, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session
passed tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session (0.038s)
running tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others
FORGEL_TEST_EVENT {"duration": 0.038372, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others (0.045s)
running tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look
FORGEL_TEST_EVENT {"duration": 0.044699, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.056434, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "type": "test_finish"}
passed tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look (0.056s)
running tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023211, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker
passed tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker (0.031s)
running tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project
FORGEL_TEST_EVENT {"duration": 0.030925, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031136, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions
passed tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions (0.048s)
running tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions
FORGEL_TEST_EVENT {"duration": 0.048252, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031112, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on
passed tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033969, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart
passed tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart (0.023s)
running tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release
FORGEL_TEST_EVENT {"duration": 0.023473, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release (0.028s)
FORGEL_TEST_EVENT {"duration": 0.028414, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running (0.026s)
running tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds
FORGEL_TEST_EVENT {"duration": 0.026087, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds (0.026s)
running tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload
FORGEL_TEST_EVENT {"duration": 0.025566, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021346, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release
passed tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release (0.024s)
running tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task
FORGEL_TEST_EVENT {"duration": 0.024213, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024271, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work
error: task 20261220134650_broken-change is not complete (failed); its state is unchanged
passed tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work (0.024s)
running tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason
FORGEL_TEST_EVENT {"duration": 0.023563, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "type": "test_start"}
error: task 20261220134650_add-a-health-endpoint needs --notes with the reason it is sent back
passed tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023412, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task (0.024s)
running tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.023776, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task (0.024s)
running tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue
FORGEL_TEST_EVENT {"duration": 0.023976, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue (0.024s)
running tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on
FORGEL_TEST_EVENT {"duration": 0.023985, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on (0.154s)
FORGEL_TEST_EVENT {"duration": 0.154475, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply
passed tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024219, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed
passed tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed (0.364s)
FORGEL_TEST_EVENT {"duration": 0.363526, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008049, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.0077, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole
passed tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole (0.016s)
FORGEL_TEST_EVENT {"duration": 0.01573, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked
passed tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked (0.012s)
running tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command
FORGEL_TEST_EVENT {"duration": 0.011551, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008515, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text
passed tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051903, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole
passed tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057435, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008023, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks (0.021s)
running tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported
FORGEL_TEST_EVENT {"duration": 0.02069, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013796, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line
passed tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013339, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner
passed tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059309, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067314, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer
passed tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer (0.036s)
FORGEL_TEST_EVENT {"duration": 0.0364, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_an_accepted_task_in_a_release_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_an_accepted_task_in_a_release_is_reported", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_an_accepted_task_in_a_release_is_reported (0.023s)
FORGEL_TEST_EVENT {"duration": 0.02294, "status": "passed", "test": "tests.test_console.ConsoleTest.test_an_accepted_task_in_a_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_an_accepted_task_reports_only_the_outcome", "type": "test_start"}
running tests.test_console.ConsoleTest.test_an_accepted_task_reports_only_the_outcome
passed tests.test_console.ConsoleTest.test_an_accepted_task_reports_only_the_outcome (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021464, "status": "passed", "test": "tests.test_console.ConsoleTest.test_an_accepted_task_reports_only_the_outcome", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014325, "status": "passed", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_start"}
running tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output
passed tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output (0.007s)
FORGEL_TEST_EVENT {"duration": 0.0075, "status": "passed", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010144, "status": "passed", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_start"}
running tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open
passed tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open (0.241s)
running tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner
FORGEL_TEST_EVENT {"duration": 0.240555, "status": "passed", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.060156, "status": "passed", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_finish"}
passed tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner (0.060s)
running tests.test_console.ConsoleTest.test_help_puts_plain_language_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_help_puts_plain_language_first (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009195, "status": "passed", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_start"}
running tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console
passed tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014258, "status": "passed", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_start"}
running tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request
passed tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022395, "status": "passed", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning
passed tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011137, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work
passed tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work (0.015s)
running tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work
FORGEL_TEST_EVENT {"duration": 0.014863, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014377, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00863, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_start"}
running tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console
passed tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console (0.009s)
running tests.test_console.ConsoleTest.test_starts_with_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.00892, "status": "passed", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_starts_with_a_selected_project (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014002, "status": "passed", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_start"}
running tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause
passed tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014852, "status": "passed", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag
passed tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015019, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered
passed tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053828, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan
passed tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan (0.014s)
running tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens
FORGEL_TEST_EVENT {"duration": 0.014355, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01432, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared
passed tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015969, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (4.978s)
FORGEL_TEST_EVENT {"duration": 4.978459, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (5.640s)
FORGEL_TEST_EVENT {"duration": 5.639516, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (4.462s)
FORGEL_TEST_EVENT {"duration": 4.46163, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (4.523s)
FORGEL_TEST_EVENT {"duration": 4.523128, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (7.714s)
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
FORGEL_TEST_EVENT {"duration": 7.713513, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (9.511s)
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 9.510643, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (46.695s)
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
FORGEL_TEST_EVENT {"duration": 46.694519, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (2.587s)
FORGEL_TEST_EVENT {"duration": 2.587313, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.004s)
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
FORGEL_TEST_EVENT {"duration": 0.003947, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.700s)
FORGEL_TEST_EVENT {"duration": 0.700059, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.623s)
FORGEL_TEST_EVENT {"duration": 0.623076, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.419s)
FORGEL_TEST_EVENT {"duration": 0.418762, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.990s)
FORGEL_TEST_EVENT {"duration": 2.989778, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (4.628s)
FORGEL_TEST_EVENT {"duration": 4.628259, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (2.748s)
FORGEL_TEST_EVENT {"duration": 2.747946, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.225s)
FORGEL_TEST_EVENT {"duration": 0.224549, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.094s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
FORGEL_TEST_EVENT {"duration": 0.094109, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037946, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018134, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.409s)
FORGEL_TEST_EVENT {"duration": 0.40906, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh
passed tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh (0.257s)
FORGEL_TEST_EVENT {"duration": 0.257076, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials
passed tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials (0.275s)
FORGEL_TEST_EVENT {"duration": 0.275241, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token
passed tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token (0.253s)
FORGEL_TEST_EVENT {"duration": 0.25298, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics (0.672s)
running tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file
FORGEL_TEST_EVENT {"duration": 0.671744, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file (0.378s)
FORGEL_TEST_EVENT {"duration": 0.377798, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion
passed tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion (0.440s)
FORGEL_TEST_EVENT {"duration": 0.440039, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error
passed tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error (0.394s)
FORGEL_TEST_EVENT {"duration": 0.394277, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path (0.332s)
FORGEL_TEST_EVENT {"duration": 0.332084, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused (0.397s)
FORGEL_TEST_EVENT {"duration": 0.397333, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated (0.266s)
FORGEL_TEST_EVENT {"duration": 0.265691, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected (0.270s)
FORGEL_TEST_EVENT {"duration": 0.270165, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed (0.294s)
FORGEL_TEST_EVENT {"duration": 0.29438, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036116, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled
passed tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled (0.033s)
running tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned
FORGEL_TEST_EVENT {"duration": 0.032553, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033197, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan
passed tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031943, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context
passed tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032147, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer
passed tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer (0.034s)
running tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer
FORGEL_TEST_EVENT {"duration": 0.034301, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029323, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it
passed tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033689, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded
passed tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded (6.038s)
running tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action
FORGEL_TEST_EVENT {"duration": 6.037727, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052881, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034248, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact
FORGEL_TEST_EVENT {"duration": 0.037751, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_finish"}
passed tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact (0.038s)
running tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01233, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033916, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work
passed tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work (0.033s)
FORGEL_TEST_EVENT {"duration": 0.03297, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer
passed tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007456, "status": "passed", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_start"}
running tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository
passed tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository (0.033s)
running tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering
FORGEL_TEST_EVENT {"duration": 0.032929, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_start"}
passed tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering (0.035s)
running tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued
FORGEL_TEST_EVENT {"duration": 0.034901, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_start"}
passed tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013815, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer
passed tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer (0.029s)
FORGEL_TEST_EVENT {"duration": 0.028953, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_finish"}
running tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_start"}
passed tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt (0.030s)
running tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop
FORGEL_TEST_EVENT {"duration": 0.029739, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_start"}
passed tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053277, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_broken_json_is_not_dumped
passed tests.test_agent.AgentTest.test_broken_json_is_not_dumped (6.039s)
FORGEL_TEST_EVENT {"duration": 6.038636, "status": "passed", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects
passed tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020496, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions
passed tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions (0.028s)
FORGEL_TEST_EVENT {"duration": 0.02779, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker
passed tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker (0.012s)
running tests.test_agent.AgentTest.test_context_reads_only_tracked_documents
FORGEL_TEST_EVENT {"duration": 0.011903, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_reads_only_tracked_documents (0.122s)
FORGEL_TEST_EVENT {"duration": 0.121744, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping
passed tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013314, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_finish"}
running tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_start"}
passed tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007002, "status": "passed", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_finish"}
running tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012969, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_start"}
running tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation
passed tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014038, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_start"}
running tests.test_agent.AgentTest.test_failure_is_explained_to_the_user
passed tests.test_agent.AgentTest.test_failure_is_explained_to_the_user (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013189, "status": "passed", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped
passed tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped (6.398s)
FORGEL_TEST_EVENT {"duration": 6.397575, "status": "passed", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_start"}
running tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash
passed tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash (6.070s)
running tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order
FORGEL_TEST_EVENT {"duration": 6.070488, "status": "passed", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_start"}
passed tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008717, "status": "passed", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_start"}
running tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out
passed tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011702, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_start"}
running tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback
passed tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010034, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_start"}
running tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump
passed tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump (6.019s)
FORGEL_TEST_EVENT {"duration": 6.018873, "status": "passed", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_start"}
running tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text
passed tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048832, "status": "passed", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_start"}
running tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary
passed tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary (0.053s)
running tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action
FORGEL_TEST_EVENT {"duration": 0.052761, "status": "passed", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_start"}
passed tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00918, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_start"}
running tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json
passed tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json (0.010s)
FORGEL_TEST_EVENT {"duration": 0.0101, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_finish"}
running tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_start"}
passed tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed (0.030s)
running tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts
FORGEL_TEST_EVENT {"duration": 0.030376, "status": "passed", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_start"}
passed tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012508, "status": "passed", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_start"}
running tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns
passed tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns (0.091s)
FORGEL_TEST_EVENT {"duration": 0.09137, "status": "passed", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_start"}
running tests.test_agent.AgentTest.test_structured_reply_aliases_are_read
passed tests.test_agent.AgentTest.test_structured_reply_aliases_are_read (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009491, "status": "passed", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_start"}
running tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions
passed tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079091, "status": "passed", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake
passed tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009088, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository
passed tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository (0.079s)
FORGEL_TEST_EVENT {"duration": 0.078662, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan
passed tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070946, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013571, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup
passed tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040245, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase
passed tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01378, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_start"}
running tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user
passed tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008767, "status": "passed", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_finish"}
running tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_start"}
passed tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036326, "status": "passed", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable
passed tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable (0.615s)
FORGEL_TEST_EVENT {"duration": 0.615029, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected (0.862s)
FORGEL_TEST_EVENT {"duration": 0.861523, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets (0.725s)
FORGEL_TEST_EVENT {"duration": 0.725112, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_finish"}

----------------------------------------------------------------------
Ran 260 tests in 158.928s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 260, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['git', 'status', '--porcelain'] — inspect remaining uncommitted changes on retry
- run: ['git', 'log', '--oneline', '-5'] — see what has been committed so far
- run: ['git', 'diff', '--', '.env.deploy.example', 'src/forgel/git_ops.py', 'src/forgel/agent.py', 'tests/test_agent.py', 'tests/test_coding_agent.py', 'tests/test_git_ops.py'] — verify the remaining uncommitted change from the previous attempt
- run: ['git', 'diff', '--stat'] — see overall working tree changes
- bash: ps aux | grep -i -E 'forgel|daemon' | grep -v grep | head -20 — identify which engine copy the running daemon uses before deciding if the commit guard is still stale
- bash: python3 -c "import forgel, inspect; print(forgel.__file__); import forgel.version as v; print(getattr(v,'__version__','?'))" 2>&1 | head -5 — check the installed engine copy version
- run: ['ps', 'aux'] — identify which engine copy the running daemon uses
- run: ['python3', '-c', 'import forgel; print(forgel.__file__)'] — check the installed engine copy path
- run: ['git', 'grep', '-n', 'env.example', '--', 'src', 'tests'] — confirm no other narrow example allowlist remains in product code
- run: ['git', 'grep', '-n', '-E', 'startswith\\("\\.env"\\)|\\.env\\.', '--', 'src/forgel'] — check every env-file safety check covers example templates only
- read_file: src/forgel/coding_agent.py — inspect the coding agent's secret-file check
- read_file: src/forgel/file_changes.py — check the file-changes secret check for env templates
- read_file: src/forgel/repo_tools.py — check repo_tools secret-file filter for env templates
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_chat_router', 'tests.test_config_store', 'tests.test_doctor', 'tests.test_deploy', 'tests.test_local_env', 'tests.test_secrets', 'tests.test_cli_entry', 'tests.test_client', 'tests.test_console', 'tests.test_command_forwarding', 'tests.test_git_ops', 'tests.test_agent', 'tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable', 'tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected', 'tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets'] — run the task's declared test command to verify the change
- run: ['git', 'log', '--oneline', '-40'] — identify commits belonging to this task to assemble the changed file list
- run: ['git', 'show', '--name-only', '--format==', '5681c75'] — collect the files changed by this task's agent commit
- run: ['git', 'show', '--name-only', '--format==', '5e9382b'] — collect files from the earlier attempt commit
- run: ['git', 'show', '--name-only', '--format==', 'a704bc9'] — collect files from the earliest attempt commit
- run: ['git', 'show', '--name-only', '--pretty=format:', '5681c75'] — collect the files changed by this task's agent commit
- run: ['git', 'show', '--name-only', '--pretty=format:', '5e9382b'] — collect files from the earlier attempt commit
- run: ['git', 'show', '--name-only', '--pretty=format:', 'a704bc9'] — collect files from the earliest attempt commit
- run: ['git', 'show', '--name-only', '--pretty=format:', '5cc1609', 'f763c57'] — ensure no additional product files from this task were committed elsewhere
