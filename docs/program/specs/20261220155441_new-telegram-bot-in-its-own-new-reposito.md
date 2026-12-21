<!-- forgel:cancelled -->

> **Cancelled.** This task was cancelled. The runtime does not accept this requirements document for work.

# Task Spec: New Telegram bot in its own new repository

## Document Information

| Field | Value |
|-------|-------|
| Feature | New Telegram bot in its own new repository |
| Project | — |
| Task | `20261220155441_new-telegram-bot-in-its-own-new-reposito` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T16:18:13+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The legacy embedded Telegram bot has been removed, so Telegram access now requires a separate relay bot in its own new project repository. This task is assigned to the engine repository, but one task can change only one repository, and the required new repository and public client library do not exist yet; implementing a bot in the engine would violate the product's repository separation.

**Outcome:** This task ends with no Telegram bot implemented in the engine and with the standalone bot — explicit owner startup as a separate process, fetching Telegram updates, forwarding of messages and commands, streamed answers and live progress, and its real-daemon end-to-end verification — explicitly recorded as undelivered and requiring its own new repository. No engine change is accepted as satisfying that bot requirement.

## Product Intent

After removal of the built-in bot, Telegram should return as a deliberately started separate process in its own repository: it fetches Telegram updates, forwards user messages and commands to the daemon only as an external client using the project's public client library, streams replies and live progress back into the chat, and contains no engine logic. The engine, its daemon and Forgel Code remain independent of Telegram.

## User Experience

Intended experience: the owner starts a separate Telegram bot process explicitly, writes to the bot in Telegram, and sees the daemon's answers and live progress appear in the chat while the engine itself does not start, host or expose any bot. Delivery gap: this engine task cannot produce that experience, so Telegram access remains unavailable until work is assigned to the bot's own repository after the needed client library exists.

## Roadmap

—

## Goals

- Keep the engine free of any embedded Telegram bot.
- Do not record the standalone Telegram bot as delivered through an engine change; keep it open for its own repository.
- Preserve existing engine behavior and tests while surfacing the scope mismatch.

## Non-Goals

- Implementing Telegram update fetching, message or command relay, streamed answers, live progress or any bot behavior inside the engine repository.
- Creating, simulating or nesting the new bot repository inside the engine repository.
- Delivering the separate public client library for the daemon contract or changing Forgel Code.
- Reintroducing the removed built-in Telegram bot or any Telegram configuration, secrets, health reporting, deployment references or documentation claiming an embedded bot.
- Telegram delivery modes other than periodic fetching of updates, extra Telegram bot features beyond relaying messages and commands and streaming answers and live progress, or any additional client surface.
- Changing daemon behavior, test-progress reporting, watchdog behavior or other release work.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-110: The built-in Telegram bot in the engine is legacy and must be removed; it will be replaced by a new bot living in its own separate repository. | Current message, item 1 and the closing note. |
| — | D-113: An SDK for the daemon API is delivered in a separate new repository of the project. | Current message, item 3. |
| — | D-116: The built-in Telegram bot in the engine is legacy and must be removed; it is replaced by a new bot living in its own separate repository. | Current request, item 1. |
| — | D-122: Every end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | Earlier owner message introducing the binding e2e rules. |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier owner messages on the rule prohibiting documentation tests. |
| — | D-126: A new Telegram bot is delivered in a separate new repository of the project: a simple process started explicitly, fetching updates from Telegram, talking to the daemon through the SDK, forwarding user messages and commands and streaming answers back; the old built-in bot is removed. | Owner message, refactor request item 5. |

## Functional Requirements

- **FR-1**: [Scope integrity] The engine repository must gain no Telegram bot capability: no Telegram update fetching, message or command relay, bot configuration, bot startup path or embedded bot behavior is added, and the legacy embedded bot stays removed.
- **FR-2**: [Scope integrity] No engine change may claim or stand in for the standalone bot's required outcomes — explicit owner startup as a separate process, periodic fetching of Telegram updates, forwarding user messages and commands to the daemon, streamed answers and live progress in the chat, and dependence only on the project's public client contract and Telegram — because that bot belongs to its own new project repository.
- **FR-3**: [Scope integrity] The task must leave the engine's existing product behavior and test expectations unchanged and must not introduce a nested repository or an additional startable component that presents itself as the new bot repository.

## User Stories

- As the owner, I want the replacement Telegram bot to be an explicitly started separate process in its own repository, so that Telegram access never becomes embedded engine logic again.
- As a maintainer, I want the engine to stay independent of Telegram update fetching and bot configuration, so that the daemon remains separate from Telegram.
- As a reviewer, I want the undelivered standalone bot and its verification to stay visibly open, so that the release is not credited with a bot that does not exist.

## Acceptance Criteria

- **AC-1**: [Scope integrity] Review confirms the engine repository contains no added Telegram bot behavior, bot configuration, bot startup path or bot runtime path, and the legacy embedded bot remains absent.
- **AC-2**: [Scope integrity] Review of the task and release records confirms the standalone bot's required outcomes, including explicit separate-process startup, periodic fetching of Telegram updates, relay of messages and commands, streamed answers and live progress, and its real-daemon end-to-end verification with only Telegram stubbed, remain marked undelivered and are not satisfied by any engine change.
- **AC-3**: [Scope integrity] The engine repository's existing test gate passes with no existing test removed, skipped or weakened.
- **AC-4**: [Scope integrity] Review confirms no nested repository and no additional startable component in the engine repository presents itself as the new bot repository.

## Work Packages

### 1. Scope integrity of the standalone Telegram bot
- [Scope integrity] The engine repository must gain no Telegram bot capability: no Telegram update fetching, message or command relay, bot configuration, bot startup path or embedded bot behavior is added, and the legacy embedded bot stays removed.
- [Scope integrity] No engine change may claim or stand in for the standalone bot's required outcomes — explicit owner startup as a separate process, periodic fetching of Telegram updates, forwarding user messages and commands to the daemon, streamed answers and live progress in the chat, and dependence only on the project's public client contract and Telegram — because that bot belongs to its own new project repository.
- [Scope integrity] The task must leave the engine's existing product behavior and test expectations unchanged and must not introduce a nested repository or an additional startable component that presents itself as the new bot repository.
- [Scope integrity] Review confirms the engine repository contains no added Telegram bot behavior, bot configuration, bot startup path or bot runtime path, and the legacy embedded bot remains absent.
- [Scope integrity] Review of the task and release records confirms the standalone bot's required outcomes, including explicit separate-process startup, periodic fetching of Telegram updates, relay of messages and commands, streamed answers and live progress, and its real-daemon end-to-end verification with only Telegram stubbed, remain marked undelivered and are not satisfied by any engine change.
- [Scope integrity] The engine repository's existing test gate passes with no existing test removed, skipped or weakened.
- [Scope integrity] Review confirms no nested repository and no additional startable component in the engine repository presents itself as the new bot repository.

## End-to-end Scope

—

## Scope Boundaries

- Recording the scope mismatch: the replacement Telegram bot belongs to its own new project repository, not to the engine repository.
- Confirming that no Telegram bot functionality, configuration or bot runtime path is added to the engine, and that the legacy embedded bot remains removed.
- Keeping the standalone bot, its dependence on the project's public client contract, and its end-to-end verification visibly open for delivery in the correct repository.
- Implementing Telegram update fetching, message or command relay, streamed answers, live progress or any bot behavior inside the engine repository.
- Creating, simulating or nesting the new bot repository inside the engine repository.
- Delivering the separate public client library for the daemon contract or changing Forgel Code.
- Reintroducing the removed built-in Telegram bot or any Telegram configuration, secrets, health reporting, deployment references or documentation claiming an embedded bot.
- Telegram delivery modes other than periodic fetching of updates, extra Telegram bot features beyond relaying messages and commands and streaming answers and live progress, or any additional client surface.
- Changing daemon behavior, test-progress reporting, watchdog behavior or other release work.

## Risks

- Critical: implementing the bot in the engine would violate the binding separation of the bot into its own repository and recreate the legacy embedded bot under a new form.
- The required new bot repository does not exist in the task's scope, so the bot and its real end-to-end verification cannot be delivered by this task.
- The separate public client library over the daemon contract is not yet delivered; even in a new repository the bot cannot depend on it until that work exists.
- If this task is marked complete merely because the engine remains free of Telegram, the standalone bot requirement would be falsely closed while Telegram access is still absent.
- No end-to-end verification surface for the new bot exists in the engine repository; the required verification against a real local daemon with only Telegram stubbed cannot be run here and must not be recorded as passed.
- Release sizing places the new bot in a later release; keeping it in the current release can stall or misstate that release.
- If the future bot scope includes agent questions, interruption and project or command routing beyond messages, commands, answers and progress, a fresh specification in the bot repository must state them; they are not delivered here.

## Open Questions

- None.

## Assumptions

- Only the engine and client repositories are available to this task; no repository for a Telegram bot is present or mounted.
- The project's public client library for the daemon contract is a later deliverable and does not exist for this task.
- A coding agent cannot create a new project repository; repository creation is a project-level action outside this task.
- Because the binding decision places the bot in its own repository, this task as attached to the engine is a planning mismatch and should be rehomed or deferred rather than implemented in place.
- The intended bot is a simple standalone process matching the project stack.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/daemon-api.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification; recorded the planning mismatch that the standalone bot belongs to its own new repository and cannot be delivered by this engine task.
- 1.0.1 — Removed delivery-mode implementation detail from scope boundaries and grouped requirements and acceptance into work packages.
- 1.0.2 — Gave the work package a title and removed the remaining tool-specific wording from assumptions.
