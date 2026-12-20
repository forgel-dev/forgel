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
