# Agent Run: New Telegram bot in its own new repository

- Task: `20261220155441_new-telegram-bot-in-its-own-new-reposito`
- Status: `done`
- Repository: `main`
- Steps: 20
- Finished: 2026-12-20T16:20:02+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The task's deliverable is the absence of any engine-side Telegram bot capability plus an explicit in-repository record of the scope mismatch and undelivered status; that record lives in the control layer at docs/program/telegram-bot-scope.md.
- No automated test was added for the new document because documentation files are verified by review only (D-106/D-123).
- Only the existing targeted Telegram-absence guard tests were run through the project's test wrapper; the repository-wide suite is owned by the release audit.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 20
- Estimated input tokens (all calls): 1710996
- Provider input/output tokens: 1892999 / 13520
- Provider cache hit/miss tokens: 1763968 / 129031
- Estimated prompt at the end: 134635 tokens
- State: not needed

## Specification (`docs/program/specs/20261220155441_new-telegram-bot-in-its-own-new-reposito.md`)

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


## Summary

Scope-integrity task for the standalone Telegram bot. The engine repository gains no Telegram capability: no update fetching, message or command relay, bot configuration, bot startup path, bot runtime path, embedded bot behavior, nested repository or additional startable component was added, and the legacy embedded bot stays absent (no Telegram module exists in the engine source; the existing guards in tests/test_cli_entry.py and tests/test_doctor.py still prove the removed bot operation is unknown and Telegram settings are ignored). The only change is a documentation record that surfaces the scope mismatch: it states that the standalone Telegram bot is undelivered, belongs to a new project repository of its own, and requires the project's public client contract for the daemon; it also lists the intended bot outcomes (explicit separate-process startup, periodic fetching of Telegram updates, relay of messages and commands through the daemon's public client contract, streamed answers and live progress in the chat, no engine logic, and end-to-end verification against a real locally running daemon with only the external Telegram service stubbed) as still open. The release records already list the Telegram bot as a later, out-of-scope release and mark it not delivered, and this task's record now records the same undelivered status. No product code, configuration, test or startable component changed, and no test was added, removed, skipped or weakened (documentation is review-only per D-106).

## Files Changed

This task's own work only; work another task recorded is not part of it.

No change of this task's own work: this task has no change of its own.

## Commands

- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["ls", "docs/program/requests"]` → exit 0
- `["ls", "docs/program/releases/20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["cat", "Makefile"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "unittest", "--", "python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_cli_entry.py", "-v"]` → exit 0

## Final Test Output

```
not run
```

## Actions

- search_files: telegram @ . — Check whether any Telegram bot code remains in the engine repository.
- list_files — Understand the control-layer artifact layout to record the scope mismatch.
- bash: ls docs/program && ls docs/program/tasks 2>/dev/null | tail -20 && ls docs/program/specs | tail -10 — Find where task and release records are stored in the control layer.
- search_files: 20261220155441 @ . — Locate existing records for this task.
- list_files — Check the specs directory for this task's specification file.
- list_files — List control-layer directories.
- run: ['ls', 'docs/program'] — List the control-layer directory contents.
- run: ['ls', 'docs/program/specs'] — See spec files present in the control layer.
- run: ['ls', 'docs/program/tasks'] — See task records present in the control layer.
- read_files: 4 file(s) — Read the task record, its spec, and control state to see what artifact this task must produce.
- run: ['ls', 'docs/program/agent'] — Check recent agent report files for the current release tasks.
- search_files: undelivered @ docs — Find whether any existing artifact records undelivered outcomes.
- run: ['ls', 'docs/program/releases'] — Inspect release records to see if roadmap/undelivered state is recorded there.
- run: ['ls', 'docs/program/requests'] — Inspect request records for the Telegram bot scope.
- run: ["ls", "docs/program/releases/20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the"] — Inspect the current release record layout.
- read_file: docs/program/requests/20261220104158649596_documented-daemon-api-contract-sdk-forgel-code-on-the-sdk-a-.md — Read the owner request that includes the Telegram bot roadmap item.
- search_files: New Telegram bot in its own new repository over the SDK @ . — Locate where the roadmap records the standalone Telegram bot item.
- run: ['ls', 'docs/program/releases/20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the'] — List the current release record files.
- search_files: Telegram @ docs/program — Find all control-layer references to Telegram.
- read_file: .gitignore — Check whether docs/program is ignored, explaining search gaps.
- read_file: docs/program/releases/20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the/release.json — Read the current release record for tasks and status.
- read_file: docs/program/product.md — Check the product description and roadmap for the standalone bot item.
- read_file: docs/program/product.json — Inspect roadmap structure in the machine-readable product record.
- run: ['ls', 'docs/program/plans'] — Find the release plan record for this task.
- read_file: docs/program/releases/20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the/plan.md — Read the release plan to see the recorded scope of the Telegram bot task.
- read_files: 3 file(s) — Confirm the existing guard tests prove the legacy bot stays absent.
- run: ['ls', 'src/forgel'] — Verify no Telegram bot module exists in the engine source.
- search_files: docs/ @ tests — Check whether any existing test enumerates docs files before adding a doc.
- search_files: docs/daemon-api.md|docs/install.md @ . *.md — Check documentation index locations for a new document.
- read_file: environment.yaml — Check the declared repository test gate command and wrapper usage.
- run: ['cat', 'Makefile'] — See the repository's make targets and test wrapper invocation.
- write_file: docs/program/telegram-bot-scope.md — Record the scope mismatch and undelivered standalone Telegram bot as the task's documentation artifact.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'unittest', '--', 'python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_cli_entry.py', '-v'] — Run the existing CLI guard test that proves the removed Telegram operation stays absent.
