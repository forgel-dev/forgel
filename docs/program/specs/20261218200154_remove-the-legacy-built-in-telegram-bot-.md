# Task Spec: Remove the legacy built-in Telegram bot from the engine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the legacy built-in Telegram bot from the engine |
| Project | — |
| Task | `20261218200154_remove-the-legacy-built-in-telegram-bot-` |
| Plan | `20261218194220_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T20:01:55+00:00 |
| Source | Plan `20261218194220_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel engine still ships its own embedded Telegram bot: its gateway logic and the entry point that starts it, its configuration and credential handling, its status and health reporting, its deployment settings, its documentation and its tests. Telegram integration is being moved to a separate bot that will talk to the daemon through a documented API, so the embedded bot is legacy: it keeps a second, undocumented Telegram integration inside the engine, carries credentials and deployment surface the product no longer wants, and would become the starting point of the future bot instead of a clean engine.

**Outcome:** The engine has no built-in Telegram bot. The gateway and the entry point that started it, the Telegram configuration and credential handling, the Telegram entry in status and health reporting, the bot service in deployment settings, the current documentation that advertises it, and the tests that existed only for it are all removed. The removal is complete rather than switched off: no dormant path, hidden switch or compatibility alias remains, and no engine behaviour or test needs a Telegram credential. The daemon and its own start, stop and status, and every other engine capability current clients rely on, behave exactly as before.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on: the interactive terminal client Forgel Code, an SDK package, and a standalone Telegram bot. The built-in Telegram bot inside the engine is legacy and disappears; the engine keeps only the daemon and its own life-cycle commands. Clients stop depending on the engine's command line and its text output, and instead speak a versioned protocol with streaming, questions and interruption.

## User Experience

The owner no longer has a Telegram bot inside the engine: no engine operation connects to Telegram, installation and deployment need no Telegram credential or bot service, and engine status no longer mentions a Telegram component. Starting, stopping and checking the status of the daemon remain direct operations, and every other engine capability — free-text requests, project and session handling, task and release views — works unchanged. Telegram support itself is absent from the engine until the replacement bot arrives as separate later work and talks to the daemon through the documented API.

## Roadmap

—

## Goals

- The engine no longer contains or runs any built-in Telegram bot.
- No Telegram configuration, credential, status reporting entry, deployment setting or current documentation reference describes a built-in bot.
- No engine behaviour or test depends on a Telegram credential or on reaching the Telegram service.
- The daemon's own start, stop and status and all other engine capabilities remain unchanged for the owner and for current clients.

## Non-Goals

- Delivering the documented daemon API contract (operations, results, error envelopes, real-time event stream, questions and answers, interruption, protocol versioning)
- Delivering the SDK, rewriting Forgel Code, or delivering the replacement Telegram bot
- Any replacement Telegram behaviour inside the engine, and any Telegram delivery mode beyond relaying messages and streaming answers back
- Migrating Telegram chats, history or user data into another channel
- Keeping a deprecated or disabled Telegram entry point, alias or compatibility shim
- Changes to the release, planning, review or verification process beyond the removal itself
- Adding any web interface or other new client surface
- Adding a stand-in, simulated or embedded Telegram service to the engine or its tests

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The built-in Telegram bot in the engine is legacy and must be removed; it will be replaced by a new bot living in its own separate repository. | D-110 — owner message, item 1 and the closing note. |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | D-112 — owner message, item 2. |
| — | The base parameterized command surface stays in the engine, the single free-text entry stays, and the active project is an engine-side session with the default key local. | D-003 and D-007 — owner accepted proposals, 2026-11-16. |
| — | Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023 — owner message about the README test violating the process. |
| — | The replacement Telegram bot is a simple, explicitly started process in its own new repository that talks to the daemon through the SDK; it is separate from this removal work. | D-115 — owner message, item 5. |

## Functional Requirements

- **FR-1**: The engine provides no built-in Telegram bot: no engine operation, interactive entry or background activity starts, configures, polls or replies through Telegram.
- **FR-2**: The bot is removed completely rather than switched off: no hidden switch, compatibility alias or dormant path can bring it back, and the former Telegram entry point is refused with a clear unknown-operation message instead of starting anything.
- **FR-3**: No shipped engine behaviour implements Telegram message handling, interactive Telegram handling, Telegram message parsing, chat mapping or Telegram background activity.
- **FR-4**: Telegram settings are removed from the engine's configuration surface and from the configuration samples it ships; the engine neither reads nor requires an enable setting, a bot credential or a chat list.
- **FR-5**: Engine status and health reporting no longer include a Telegram bot component; starting, stopping and checking the status of the daemon remain available directly to the owner and report only components the engine still has.
- **FR-6**: Absent Telegram settings never surface as an error or warning, and leftover Telegram settings are tolerated: the engine starts, runs and behaves identically whether they are present or absent.
- **FR-7**: Engine deployment settings contain no Telegram bot service, process, credential entry, stored data or health check; they describe only components the engine still runs and remain valid deployments.
- **FR-8**: Documentation that presents a built-in Telegram bot as an engine capability — installation, usage, configuration, behaviour notes and product statements — is removed or corrected, so no current document advertises a built-in engine bot.
- **FR-9**: Whether the documentation is correct is established by reading it; the change neither adds nor keeps an automated check that reads documentation text.
- **FR-10**: Tests whose only purpose is the built-in Telegram bot are removed, while tests of shared or other engine behaviour stay; no remaining engine test needs a Telegram credential.
- **FR-11**: No shipped engine capability, bundled dependency or configuration remains whose only purpose was to serve the built-in Telegram bot.
- **FR-12**: Removal leaves other engine behaviour unchanged: the daemon's own start, stop and status and the client-facing engine operations — free-text requests, project and session handling, task and release views — work as before.

## User Stories

- As the owner, I want the engine to no longer carry a built-in Telegram bot, so that Telegram integration exists once, separately from the engine.
- As an operator, I want installing and deploying the engine to need no Telegram credential or bot service, so that nothing secret or unnecessary ships with the engine.
- As the maintainer, I want the bot's logic, settings, status reporting and deployment entries gone together, so that no half-configured remnant remains in the engine.
- As the developer of the future Telegram bot, I want a clean engine with no leftover Telegram wiring, so that the new bot starts from the documented daemon API alone.
- As a user of other engine features, I want their behaviour unchanged, so that removing the bot does not disturb my work.

## Acceptance Criteria

- **AC-1**: Attempting the former Telegram entry point fails with a clear unknown or unsupported operation message, judged by the repository's unit tests.
- **AC-2**: With a leftover Telegram credential present, the engine starts and every other operation behaves exactly as it does without it, and no Telegram component is reported, judged by the repository's unit tests.
- **AC-3**: No shipped engine behaviour implements Telegram polling, message parsing, chat mapping or reply delivery, judged by review of the change.
- **AC-4**: Engine status and health name no Telegram bot component, while starting, stopping and checking the status of the daemon still work, judged by the repository's unit tests.
- **AC-5**: Shipped configuration samples contain no Telegram credential, chat list or enable setting, judged by review.
- **AC-6**: Engine startup and the existing engine unit suite pass with no Telegram settings present, and a leftover Telegram setting produces no failure, judged by the repository's unit tests.
- **AC-7**: Deployment settings list no Telegram bot service, credential or health check, and the engine deployment remains valid, judged by review.
- **AC-8**: No current documentation advertises a built-in engine Telegram bot; remaining mentions are historical records of already published releases or references to the planned external bot, judged by reading the documents.
- **AC-9**: Current documentation about the built-in bot is judged correct by reading the text, and the change introduces no automated check of documentation text, judged by review.
- **AC-10**: The engine unit suite passes with no Telegram credentials present, and review of the change confirms the shipped engine contains no Telegram integration path or configuration that could reach the Telegram service.
- **AC-11**: No test of non-Telegram engine behaviour is removed, weakened or skipped, and the removed tests served only the built-in bot, judged by review of the change.
- **AC-12**: Representative existing engine operations — daemon start, stop and status, free-text request handling, project and session handling, task and release views — behave as they did before the removal, judged by the repository's unit tests.

## Work Packages

### 1. The built-in Telegram gateway and its entry point are gone
- The engine provides no built-in Telegram bot: no engine operation, interactive entry or background activity starts, configures, polls or replies through Telegram.
- The bot is removed completely rather than switched off: no hidden switch, compatibility alias or dormant path can bring it back, and the former Telegram entry point is refused with a clear unknown-operation message instead of starting anything.
- No shipped engine behaviour implements Telegram message handling, interactive Telegram handling, Telegram message parsing, chat mapping or Telegram background activity.
- Attempting the former Telegram entry point fails with a clear unknown or unsupported operation message, judged by the repository's unit tests.
- With a leftover Telegram credential present, the engine starts and every other operation behaves exactly as it does without it, and no Telegram component is reported, judged by the repository's unit tests.
- No shipped engine behaviour implements Telegram polling, message parsing, chat mapping or reply delivery, judged by review of the change.

### 2. Telegram settings, credentials and status reporting are gone and tolerated when left over
- Telegram settings are removed from the engine's configuration surface and from the configuration samples it ships; the engine neither reads nor requires an enable setting, a bot credential or a chat list.
- Engine status and health reporting no longer include a Telegram bot component; starting, stopping and checking the status of the daemon remain available directly to the owner and report only components the engine still has.
- Absent Telegram settings never surface as an error or warning, and leftover Telegram settings are tolerated: the engine starts, runs and behaves identically whether they are present or absent.
- Engine status and health name no Telegram bot component, while starting, stopping and checking the status of the daemon still work, judged by the repository's unit tests.
- Shipped configuration samples contain no Telegram credential, chat list or enable setting, judged by review.
- Engine startup and the existing engine unit suite pass with no Telegram settings present, and a leftover Telegram setting produces no failure, judged by the repository's unit tests.

### 3. Deployment settings and documentation no longer describe a built-in bot
- Engine deployment settings contain no Telegram bot service, process, credential entry, stored data or health check; they describe only components the engine still runs and remain valid deployments.
- Documentation that presents a built-in Telegram bot as an engine capability — installation, usage, configuration, behaviour notes and product statements — is removed or corrected, so no current document advertises a built-in engine bot.
- Whether the documentation is correct is established by reading it; the change neither adds nor keeps an automated check that reads documentation text.
- Deployment settings list no Telegram bot service, credential or health check, and the engine deployment remains valid, judged by review.
- No current documentation advertises a built-in engine Telegram bot; remaining mentions are historical records of already published releases or references to the planned external bot, judged by reading the documents.
- Current documentation about the built-in bot is judged correct by reading the text, and the change introduces no automated check of documentation text, judged by review.

### 4. Bot-only tests and leftover bot components are gone while the rest of the engine behaves as before
- Tests whose only purpose is the built-in Telegram bot are removed, while tests of shared or other engine behaviour stay; no remaining engine test needs a Telegram credential.
- No shipped engine capability, bundled dependency or configuration remains whose only purpose was to serve the built-in Telegram bot.
- Removal leaves other engine behaviour unchanged: the daemon's own start, stop and status and the client-facing engine operations — free-text requests, project and session handling, task and release views — work as before.
- The engine unit suite passes with no Telegram credentials present, and review of the change confirms the shipped engine contains no Telegram integration path or configuration that could reach the Telegram service.
- No test of non-Telegram engine behaviour is removed, weakened or skipped, and the removed tests served only the built-in bot, judged by review of the change.
- Representative existing engine operations — daemon start, stop and status, free-text request handling, project and session handling, task and release views — behave as they did before the removal, judged by the repository's unit tests.

## End-to-end Scope

—

## Scope Boundaries

- Complete removal of the engine's embedded Telegram gateway and of the entry point that started it
- Removal of Telegram configuration, credential and enablement settings from the engine's configuration surface and from the configuration samples it ships
- Removal of the Telegram bot from engine status and health reporting
- Removal of the Telegram bot service, its credential entries, stored data and health checks from engine deployment settings
- Removal or correction of current documentation that presents a built-in engine Telegram bot as a capability
- Removal of tests that existed only for the built-in Telegram bot
- Preservation of the daemon life cycle and of all other engine behaviour
- Delivering the documented daemon API contract (operations, results, error envelopes, real-time event stream, questions and answers, interruption, protocol versioning)
- Delivering the SDK, rewriting Forgel Code, or delivering the replacement Telegram bot
- Any replacement Telegram behaviour inside the engine, and any Telegram delivery mode beyond relaying messages and streaming answers back
- Migrating Telegram chats, history or user data into another channel
- Keeping a deprecated or disabled Telegram entry point, alias or compatibility shim
- Changes to the release, planning, review or verification process beyond the removal itself
- Adding any web interface or other new client surface
- Adding a stand-in, simulated or embedded Telegram service to the engine or its tests

## Risks

- If a declared end-to-end scenario starts or asserts the built-in Telegram bot, removing it changes that scenario; it must be corrected or removed with a recorded justification instead of being left failing or silently disabled.
- Documentation is verified by review only, so a residual claim of a built-in bot could slip through; review must cover the product introduction, product plan, behaviour notes, deployment and installation guides and configuration samples.
- Leaving historical release records untouched could be read against a strict interpretation of 'no residual documentation'; this specification treats published history as history and current-facing documents as the surface to correct.
- Absence of any path that could reach the Telegram service is judged by review rather than by an automated stand-in, so review must confirm that no Telegram credential use, Telegram service reference or Telegram configuration remains anywhere in the shipped engine.
- Shared helpers make over-removal possible: something that looks Telegram-related but serves other behaviour could be deleted and regress unrelated features; the unit suite and review of the removal must catch that.
- Removing the bot service from shared deployment settings could leave those settings invalid for the remaining engine and daemon components; deployment validity must be confirmed.
- A leftover Telegram setting in an existing installation could trip strict configuration validation if the engine still validates it; the engine must tolerate it silently.
- Keeping Telegram logic while removing only its entry point would look removed while leaving dead wiring; review must confirm the gateway logic itself is gone, not only the entry point.

## Open Questions

- None.

## Assumptions

- The removal covers the gateway's entry point, configuration and credential handling, status and health reporting, deployment settings, documentation references and its tests, as the task intent states.
- No declared end-to-end scenario of the engine depends on the built-in Telegram bot; this task's surface is the engine's own commands, status and configuration, proven by the repository's unit tests plus review, so no declared end-to-end command or scenario is affected. If any scenario turns out to start or assert the bot, it is corrected or removed with a recorded justification rather than left failing or disabled.
- Because no Telegram integration code or configuration remains in the shipped engine, the Telegram service is never contacted by engine behaviour or by the engine suite; this absence is confirmed by reviewing the change rather than by exercising a stand-in service.
- Historical records of already published releases that mention the bot are kept as history and are not treated as a claim that the engine currently offers a bot; current-facing documents — product introduction, product plan, behaviour notes, deployment and installation guides, configuration samples — are the surface to correct.
- Mentions of the decision to move Telegram support into separate later work, and of the roadmap entry for the future bot, do not advertise a built-in engine capability and may remain.
- Leftover Telegram settings in an operator's existing setup are ignored rather than rejected, because the engine no longer reads them.
- The daemon API contract, the SDK, the Forgel Code rewrite and the replacement bot are separate later work and do not constrain this removal beyond leaving the engine clean.
- Engine status and health reporting is the place where a Telegram component could appear; the bot's own health check belongs to the removed deployment settings.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- README.md
- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/deploy.md
- docs/install.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for removing the legacy built-in Telegram bot from the engine.
- 1.1.0 — requirements and acceptance grouped into four cohesive work packages of three acceptance criteria each; implementation wording removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package titled explicitly; wording of requirements and constraints aligned with observable behaviour only.
- 1.3.0 — remaining implementation wording removed from constraints, non-goals, assumptions and acceptance.
- 1.4.0 — documentation correctness expressed as reading-based review only; the maintainer story no longer couples documentation with tests.
- 1.5.0 — the consumed-by-nothing Telegram Bot API external dependency entry and its inline stub are removed; the absence of any path reaching the Telegram service is now stated as a review of the removal rather than a test against a stand-in, and a constraint records that no simulated Telegram service is added.
- 1.6.0 — work packages restored as explicit groups covering every requirement and acceptance criterion with integer indices and no more than four acceptance criteria per package; wording of the Telegram-reachability acceptance tightened to observable terms.
