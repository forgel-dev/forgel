# Agent Run: Remove the legacy built-in Telegram bot from the engine

- Task: `20261219004119_remove-the-legacy-built-in-telegram-bot-`
- Status: `failed`
- Repository: `main`
- Steps: 4
- Finished: 2026-12-20T11:20:01+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 4
- Estimated input tokens (all calls): 195706
- Provider input/output tokens: 106216 / 1935
- Provider cache hit/miss tokens: 89600 / 16616
- Estimated prompt at the end: 107229 tokens
- State: not needed

## Specification (`docs/program/specs/20261219004119_remove-the-legacy-built-in-telegram-bot-.md`)

# Task Spec: Remove the legacy built-in Telegram bot from the engine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the legacy built-in Telegram bot from the engine |
| Project | — |
| Task | `20261219004119_remove-the-legacy-built-in-telegram-bot-` |
| Plan | `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-19T00:41:19+00:00 |
| Source | Plan `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine still carries a built-in Telegram bot that acts as a chat gateway and doubles as the process hosting the daemon. The owner declared that bot legacy: Telegram support moves to a later release delivered outside the engine. Until the bot is removed, the engine keeps a second undocumented client inside itself, keeps asking for bot configuration and secrets, keeps reporting a bot health item, and keeps shipping a bot deployment mode, which blocks the documented daemon surface and the replacement bot.

**Outcome:** The engine contains, starts and describes no built-in Telegram bot anywhere: the capability is unknown to the engine, nothing in the engine contacts the Telegram service, bot settings and secrets are no longer recognised, the health report has no Telegram item, the shipped deployment definitions run the engine's daemon instead of a bot, the checks that tested the removed bot are gone with it, and every remaining engine capability — daemon life cycle, background loop, interactive chat, live progress and parametrised operations — behaves exactly as before with no Telegram configuration present.

## Product Intent

Forgel's engine is a daemon that turns product requests into reviewed, audited and published releases, and every client surface talks to it through one documented contract. The bot embedded in the engine duplicated the command surface as a second client with its own undocumented transport; keeping it would block the documented daemon surface and the replacement bot that lives outside the engine. Removing it leaves the daemon and its own life-cycle operations as the engine's sole surface.

## User Experience

An owner who runs the engine sees no built-in Telegram bot: there is no bot capability to start, nothing asks for bot credentials or a list of allowed chats, the health report shows no Telegram item, and the shipped server deployment starts the engine's daemon instead of a bot. Everything the owner did before with the daemon, the interactive chat, the console, live progress and the parametrised operations keeps working, and the engine runs with no Telegram configuration at all. Telegram is unavailable from the engine until the separate replacement in a later release arrives; the owner accepted this by naming the built-in bot legacy and asking for its removal.

## Roadmap

—

## Goals

- The engine contains and offers no built-in Telegram bot in any form.
- No Telegram setting, secret, health item, deployment service or deployment setting of the engine survives, and stale stored values are inert.
- Every remaining engine capability — daemon and its life cycle, background loop, interactive chat, live progress and parametrised operations — works unchanged with no Telegram configuration present.
- The engine documentation describes the engine as it now is, with the bot absent and the server deployment still explained.
- The engine's declared end-to-end checks still pass and no longer depend on the removed bot.

## Non-Goals

- Delivering the replacement Telegram bot as part of this work; it belongs to a later release.
- Any Telegram integration in the engine: no webhook delivery, no alternative delivery mode, no compatibility path, no optional or disabled-by-default bot.
- Introducing or documenting the daemon API contract, the live event stream, user questions and answers, or request interruption; those are sibling tasks of this release.
- Changing the daemon life-cycle operations, the daemon's single command surface, step-level preemption, roadmap, selection or planning behaviour.
- Changing the observable behaviour of any engine operation other than the removed bot capability.
- Expanding the documentation beyond aligning it with the removal, for example by adding new guides or new deployment modes.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-110: The built-in Telegram bot in the engine is legacy and must be removed; it is replaced by a new bot living in its own separate repository. | Owner message on refactoring client–daemon interaction, item 1, recorded as D-110. |
| — | D-116: The built-in Telegram bot in the engine is legacy and must be removed; it is replaced by a new bot living in its own separate repository. | Current recorded product request, item 1, recorded as D-116. |
| — | D-115: The new Telegram bot lives in a separate new repository as an explicitly started process that polls Telegram and talks to the daemon through the SDK; the old built-in bot is removed. The replacement is out of scope for this task. | Owner message on refactoring client–daemon interaction, item 5, recorded as D-115. |
| — | D-112: The daemon's own life cycle stays a direct command-line operation; all client operations work through the daemon API. | Owner message on refactoring client–daemon interaction, item 2, recorded as D-112. |
| — | D-120: User messages and all command-line commands are processed inside the daemon's single main loop; the command line only forwards the call. | Earlier owner message on moving user-message and command-line command handling into the daemon, recorded as D-120. |
| — | D-122: Binding end-to-end rules — every scenario has a deterministic verifiable outcome (change the criterion or delete the scenario with justification) and state is fully reset between scenarios or groups with proportionate reset cost. | Earlier owner message introducing the binding end-to-end rules, recorded as D-122. |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier owner messages on the rule prohibiting documentation tests, recorded as D-123. |

## Functional Requirements

- **FR-1**: The engine no longer offers a built-in Telegram bot: requesting that capability fails with a clear message that the requested capability is unknown, and the attempt starts nothing, contacts nothing and changes no project state.
- **FR-2**: No Telegram bot behaviour remains reachable in the engine: the bot's update polling, its update handling, its restriction to allowed chats, its message delivery and its interactive button handling are absent from every engine entry point.
- **FR-3**: The automated checks that existed only for the removed bot are removed together with the behaviour; no other check is removed, skipped or weakened, and the engine's remaining checks still pass.
- **FR-4**: The engine's configuration and secret handling no longer recognise Telegram entries: a Telegram setting or secret can neither be read, set nor reported, and asking for one is refused as unknown with a clear reason.
- **FR-5**: The engine's health report contains no Telegram item, and every other health item still reports the same result as before.
- **FR-6**: A Telegram setting or secret still held on an owner's machine after the removal is inert: the engine starts, reports its status and runs normally while such a stale value is present.
- **FR-7**: The deployment definitions the engine ships no longer declare, configure or start a Telegram bot, and what those definitions run is the engine's own daemon; the deployment operations and their reports keep working as before.
- **FR-8**: The capability the bot used to host is preserved without it: the daemon starts, reports its status and stops, works its queue in the background, and the daemon-level settings that remain take effect, all with no Telegram configuration present, while the observable behaviour of the daemon and of the engine's other operations stays unchanged.
- **FR-9**: Documentation change: the engine documentation no longer describes a built-in Telegram bot, its capability, its configuration, its secrets, its health item, its deployment service or its always-on bot mode, while the remaining engine surface and the server deployment are described accurately.

## User Stories

- As the owner I want the engine to have no built-in Telegram bot any more, so that the bot is not a second undocumented client living inside the engine.
- As the owner I want the engine's bot settings, bot secret and bot health item gone, so that nothing asks me for bot credentials or a chat list when I run or deploy the engine.
- As the owner I want the shipped server deployment to start the engine's daemon instead of a bot, so that the always-on mode keeps working after the removal.
- As the owner I want the daemon, the interactive chat, the console, live progress and the parametrised operations to behave exactly as before, so that removing the bot costs me no capability.

## Acceptance Criteria

- **AC-1**: Asking the engine for the removed bot capability fails with a message that the capability is unknown, and nothing is started, contacted or changed by the attempt.
- **AC-2**: Review of the change confirms that no Telegram bot behaviour remains reachable in the engine — polling, update handling, allowed-chat restriction, delivery and button handling are gone — and the engine's remaining automated checks pass.
- **AC-3**: The automated checks that existed only for the removed bot are removed and no other check is removed, skipped or weakened; the engine's full remaining check suite passes.
- **AC-4**: Asking the engine for a Telegram setting or secret is refused as unknown with a clear reason, and the secret status report lists no Telegram entry.
- **AC-5**: A machine that still holds a stored Telegram secret or setting starts the engine, reports its status and runs normally.
- **AC-6**: The engine's health report lists no Telegram item, while every other health item still appears with its usual result.
- **AC-7**: The deployment definitions shipped with the engine contain no Telegram service and no Telegram configuration and start the engine's daemon; the deployment operations still report the deployed engine's status and health.
- **AC-8**: With no Telegram configuration present, the daemon starts, reports its status, stops, works its queue in the background, and the daemon-level settings that remain take effect; the engine's other operations behave as before.
- **AC-9**: The engine's declared end-to-end checks pass after the removal and none of them depends on the removed bot.
- **AC-10**: By review of the text: a reviewer reading the engine documentation finds no description of a built-in Telegram bot, its capability, its configuration, its secrets, its health item, its deployment service or its always-on bot mode, and finds the remaining engine surface and the server deployment described accurately.

## Work Packages

### 1. Removal of the bot from the engine
- The engine no longer offers a built-in Telegram bot: requesting that capability fails with a clear message that the requested capability is unknown, and the attempt starts nothing, contacts nothing and changes no project state.
- No Telegram bot behaviour remains reachable in the engine: the bot's update polling, its update handling, its restriction to allowed chats, its message delivery and its interactive button handling are absent from every engine entry point.
- The automated checks that existed only for the removed bot are removed together with the behaviour; no other check is removed, skipped or weakened, and the engine's remaining checks still pass.
- Asking the engine for the removed bot capability fails with a message that the capability is unknown, and nothing is started, contacted or changed by the attempt.
- Review of the change confirms that no Telegram bot behaviour remains reachable in the engine — polling, update handling, allowed-chat restriction, delivery and button handling are gone — and the engine's remaining automated checks pass.
- The automated checks that existed only for the removed bot are removed and no other check is removed, skipped or weakened; the engine's full remaining check suite passes.

### 2. Settings, secrets and health without Telegram
- The engine's configuration and secret handling no longer recognise Telegram entries: a Telegram setting or secret can neither be read, set nor reported, and asking for one is refused as unknown with a clear reason.
- The engine's health report contains no Telegram item, and every other health item still reports the same result as before.
- A Telegram setting or secret still held on an owner's machine after the removal is inert: the engine starts, reports its status and runs normally while such a stale value is present.
- Asking the engine for a Telegram setting or secret is refused as unknown with a clear reason, and the secret status report lists no Telegram entry.
- A machine that still holds a stored Telegram secret or setting starts the engine, reports its status and runs normally.
- The engine's health report lists no Telegram item, while every other health item still appears with its usual result.

### 3. Deployment and the preserved daemon
- The deployment definitions the engine ships no longer declare, configure or start a Telegram bot, and what those definitions run is the engine's own daemon; the deployment operations and their reports keep working as before.
- The capability the bot used to host is preserved without it: the daemon starts, reports its status and stops, works its queue in the background, and the daemon-level settings that remain take effect, all with no Telegram configuration present, while the observable behaviour of the daemon and of the engine's other operations stays unchanged.
- The deployment definitions shipped with the engine contain no Telegram service and no Telegram configuration and start the engine's daemon; the deployment operations still report the deployed engine's status and health.
- With no Telegram configuration present, the daemon starts, reports its status, stops, works its queue in the background, and the daemon-level settings that remain take effect; the engine's other operations behave as before.
- The engine's declared end-to-end checks pass after the removal and none of them depends on the removed bot.

### 4. Documentation of the engine without the bot
- Documentation change: the engine documentation no longer describes a built-in Telegram bot, its capability, its configuration, its secrets, its health item, its deployment service or its always-on bot mode, while the remaining engine surface and the server deployment are described accurately.
- By review of the text: a reviewer reading the engine documentation finds no description of a built-in Telegram bot, its capability, its configuration, its secrets, its health item, its deployment service or its always-on bot mode, and finds the remaining engine surface and the server deployment described accurately.

## End-to-end Scope

—

## Scope Boundaries

- Removal of the built-in Telegram bot capability and all of its runtime behaviour from the engine.
- Removal of Telegram settings, the Telegram secret entry and the Telegram health item from what the engine recognises and reports, with stale stored values left inert.
- Removal of the Telegram bot from the deployment definitions the engine ships, with the engine's daemon remaining what those definitions run.
- Removal of the automated checks that existed only for the removed bot.
- Bringing the engine documentation in line with the removal, judged by reading the text.
- Keeping every other engine capability, including the daemon and its life cycle, working unchanged.
- Delivering the replacement Telegram bot as part of this work; it belongs to a later release.
- Any Telegram integration in the engine: no webhook delivery, no alternative delivery mode, no compatibility path, no optional or disabled-by-default bot.
- Introducing or documenting the daemon API contract, the live event stream, user questions and answers, or request interruption; those are sibling tasks of this release.
- Changing the daemon life-cycle operations, the daemon's single command surface, step-level preemption, roadmap, selection or planning behaviour.
- Changing the observable behaviour of any engine operation other than the removed bot capability.
- Expanding the documentation beyond aligning it with the removal, for example by adding new guides or new deployment modes.

## Risks

- If the bot was in practice the process hosting the daemon, removing it without confirming the daemon hosts the queue itself would break background work; the engine's declared end-to-end checks are the guard.
- A declared end-to-end check may have launched the bot only to obtain a running daemon; if it is not re-pointed at the daemon, the release would fail on that check.
- An owner's machine may still hold a stored Telegram secret or setting; if the engine rejects the whole stored state instead of ignoring the stale entry, the engine stops starting for that owner.
- Removing the bot from the documentation risks deleting the description of the always-on server deployment together with it, leaving that mode undocumented.
- The removal overlaps with sibling tasks of this release that reshape the daemon's command surface, so edits to the same daemon and deployment surfaces must be reconciled without regressing either.

## Open Questions

- None.

## Assumptions

- The removal covers the bot capability the engine offered, the behaviour implementing it, the bot's configuration section, its secret entry, its health item and the Telegram aspects of the deployment definitions the engine ships; the developer confirms the exact surfaces from the current code.
- Because the bot also hosted the daemon between its own work cycles, the daemon itself remains the host, so no hosting capability is lost and no scenario needs the bot to run.
- A Telegram secret or setting left in an owner's stored data is treated as inert rather than as an error, so the engine never stops working for an owner who previously configured the bot.
- The engine's declared end-to-end set is expected to remain as declared; a scenario that previously relied on the bot merely as the process hosting the daemon drives the daemon itself instead, and any scenario that cannot be made deterministic and reliably verifiable would be removed only with recorded justification.
- Telegram configuration and secret entries are removed rather than accepted and ignored, so a caller that still supplies them fails clearly instead of appearing to succeed.
- Server deployment of the engine remains supported and now runs the engine's daemon without a bot.

## Related Documents

- README.md
- docs/deploy.md
- PLAN.md
- docs/prompts.md
- compose.yaml
- deploy/compose.yaml
- environment.yaml

## Revision History

- 1.0.0 — initial specification for removing the legacy built-in Telegram bot from the engine.
- 1.1.0 — grouped requirements and acceptance into four work packages with integer indices, removed remaining implementation detail from observable requirements and acceptance, and kept documentation verification review-only.
- 1.2.0 — titled the work packages and kept the same four-package grouping, requirements and acceptance.
- 1.3.0 — removed remaining implementation wording from the non-goals and constraints.
- 1.4.0 — restated the documentation constraint as review of the text only and dropped the non-goal phrasing about documentation automation.


## Summary

task cancelled by the runtime

## Files Changed

This task's own work only; work another task recorded is not part of it.

No change of this task's own work: this task has no change of its own.

## Commands

- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-5"]` → exit 0
- `["git", "grep", "-l", "-i", "telegram"]` → exit 0
- `["git", "grep", "-n", "-i", "telegram", "--", "src", "tests", "compose.yaml", "deploy", ".env.example", ".env.deploy.example", "README.md", "docs", "PLAN.md", "CONTRIBUTING.md", "Makefile", "environment.yaml"]` → exit 0

## Final Test Output

```
not run
```

## Actions

- bash: git status --short; echo "---"; git log --oneline -5; echo "---"; git grep -l -i telegram | head -100 — Inspect working tree state and locate all Telegram references
- run: ['git', 'status', '--short'] — Inspect working tree state
- run: ['git', 'log', '--oneline', '-5'] — Inspect recent commits
- run: ['git', 'grep', '-l', '-i', 'telegram'] — Locate all Telegram references
- run: ['git', 'grep', '-n', '-i', 'telegram', '--', 'src', 'tests', 'compose.yaml', 'deploy', '.env.example', '.env.deploy.example', 'README.md', 'docs', 'PLAN.md', 'CONTRIBUTING.md', 'Makefile', 'environment.yaml'] — Get line-level Telegram references
