# Task Review: Release audit: User-observable behaviour changes are delivered without a reviewed specification

- Task: `20261129032428_release-audit-user-observable-behaviour-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-11-29T05:10:53+00:00

## Summary

The attributed change is documentation-only: a new `docs/engine-behaviour.md` containing the four-area user-observable behaviour specification with a stated acceptance section for each area, plus a README link making it reachable from the repository's documentation entry point. Reading the document against the acceptance criteria and the release's own account (CHANGELOG) shows every required element is present: task states from submission to final, non-blocking finished/cancelled tasks, completion through checks + independent review + acceptance; interruption effects and resume/retry/restart in any state; unattended progress, dormancy, queue continuation, pause, held reason with window close and override, scheduled retries with visible next attempt, blocked work awaiting a decision; one-request/one-answer model communication with choice of endpoint or local driver, retry before give-up, give-up as infrastructure interruption recovered from recorded state, and recorded cost including cache share; and release advance with whole-change-set audit before publication, computed patch/minor/major versions from 1.0.0, immutability, and critical/major findings sending work back while a failing non-blocking audit still publishes with findings kept. The document maps each area to the release's named additional changes, states it introduces no process step or approval, keeps model access, sandbox, independent QA, review and release approval in the engine, and contains a dedicated no-open-questions section. No test reads documentation, and no unrelated or generated file was committed; the uncommitted worktree entries are process bookkeeping under docs/program.

## Requirements

- AC-1: Specification states observable task states from submission to final, that finished/cancelled tasks do not block later tasks, and completion requires checks, independent review and acceptance.: pass — Section 1 'Task run lifecycle' lists waiting/running/review/blocked and final accepted/failed/cancelled, states a finished task does not hold a later task back, and states completion requires own checks then independent review then acceptance (automatic by default or taken by the person).
- AC-2: Specification states interruption effects (stop, out of working list, cancelled marker at top of its requirements, refused on all later work paths, produced work kept and counted for release audit) and resume/retry/restart in any state including running, review and finished.: pass — Section 1 'Interruption' enumerates each effect exactly; 'Resume, retry and restart' states availability in any state including running, review and finished with engine not locking it.
- AC-3: Specification states unattended progress, dormancy, continuation through the queue, effect of pausing, stated reason for held work, scheduled retries with visible next attempt, and blocked work awaiting a decision with project state saying so.: pass — Section 2 covers Progress, Dormancy, Pausing, Held paid work (reason, window close time, override), Retries (increasing waits, next-attempt visible) and Held work awaiting a decision with project state.
- AC-4: Specification states one-answer request worked from as text, choice of where the model is reached including a local run without paid budget, retry before give-up, give-up as infrastructure interruption recovered from recorded state, and recorded cost including cache share.: pass — Section 3 covers 'One request, one answer', 'Where the model is reached' (deployment choice or outside driver at no paid budget), 'Retry and give-up' (infrastructure interruption to controlling agent, state retains stop point), and 'Recorded cost' (model calls, reported tokens and cache share).
- AC-5: Specification states no publication before whole-change-set audit after all tasks accepted, computed version with patch/minor/major rules and start at 1.0.0, immutability of published versions, and that only critical/major findings send work back while a failing non-blocking audit publishes with findings kept.: pass — Section 4 covers 'Nothing publishes unaudited', 'The computed version' (history + change description, patch for fixes, minor for new behaviour, major from 1.0.0, pre-1.0 breaking changes advance minor), 'Immutable versions', and 'Audit findings' matching the recorded policy.
- AC-6: Specification is reachable from where the repository's documentation begins and names the current release's user-observable change set it covers.: pass — README gains a link to docs/engine-behaviour.md alongside the existing docs list; the document's 'What this document covers' names the four user-observable additional changes and excludes the installation/version-compatibility work, matching the CHANGELOG's admitted additional changes.
- AC-7: Specification states an acceptance criterion for each of the four areas and contains no open choice, placeholder, unanswered question or deferred alternative.: pass — Each of the four sections ends with an explicit 'Acceptance' list; the closing 'No open questions' section states every choice is decided and no alternative is deferred; no TBD/placeholder markers are present.
- AC-8: Specification states behaviour and outcomes without implementation instructions or implementation-varying detail, consistent with the release's own account and with recorded decisions keeping model access, independent QA, review and release approval in the engine.: pass — Text describes observable outcomes (states, holds, retries, cost report, version rules) without prescribing how; it explicitly keeps model access, sandbox, independent QA, review and release approval in the engine, introduces no new step/gate/approval, and matches the CHANGELOG's account and the recorded release policy on version assignment and audit findings.

## Blocking

- none

## Test Removals

- none


