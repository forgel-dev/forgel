# Agent Run: Stream real model and runtime activity plus state transitions to the client

- Task: `20261214190835_stream-real-model-and-runtime-activity-p`
- Status: `failed`
- Repository: `main`
- Steps: 11
- Finished: 2026-12-14T19:09:20+00:00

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
- Model calls: 11
- Estimated input tokens (all calls): 538227
- Provider input/output tokens: 591513 / 4985
- Provider cache hit/miss tokens: 522240 / 69273
- Estimated prompt at the end: 76066 tokens
- State: not needed

## Specification (`docs/program/specs/20261214190835_stream-real-model-and-runtime-activity-p.md`)

# Task Spec: Stream real model and runtime activity plus state transitions to the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream real model and runtime activity plus state transitions to the client |
| Project | — |
| Task | `20261214190835_stream-real-model-and-runtime-activity-p` |
| Plan | `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T19:08:35+00:00 |
| Source | Plan `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine continuously emits, for an active request and release, the actual actions taken by the models and runtime at every stage together with task status changes and release stage transitions, attributed to the project scope when one is set, so the client can show them without polling. Needed because the client cannot display actions the engine never reports.

**Outcome:** The owner decides this task's scope before it can be implemented.

## Product Intent

—

## User Experience

—

## Roadmap

—

## Goals

- None stated.

## Non-Goals

- None stated.

## User Decisions

| — | No explicit user decisions were recorded in this conversation. | — |

## Functional Requirements

- None stated.

## User Stories

- None stated.

## Acceptance Criteria

- None stated.

## Work Packages

- None stated.

## End-to-end Scope

—

## Scope Boundaries

- None stated.

## Risks

- the dependency scout failed: the watchdog stopped the call: The tracked model call's transport counters have not moved for the entire 600-second window (bytes_read 0, bytes_written fixed at 36391), and the process tree is static apart from the judge's own ps sampling, with the worker thread parked in a socket poll that is delivering no data.

## Open Questions

- None.

## Assumptions

- None stated.

## Related Documents

- `docs/program/decisions.md`

## Revision History

- 1.0.0 — blocked: the specification needs a decision


## Summary

The task specification docs/program/specs/20261214190835_stream-real-model-and-runtime-activity-p.md is a placeholder, not a contract: Functional Requirements, Acceptance Criteria, Constraints, Work Packages, Non-Goals and End-to-end Scope are all "None stated", and its Outcome explicitly says "The owner decides this task's scope before it can be implemented." The task record confirms the same (requirements: [], acceptance: []), and its recorded blocker is a failed dependency-scout model call ("the watchdog stopped the call ... parked in a socket poll") — a tooling/watchdog failure, not an owner product question. The release review of plan 20261214184801_deliver-live-uninterrupted-visibility-of already recorded this exact defect: task 0 must be re-specified because tasks 1 and 6 depend on the engine-side emission of real model/runtime actions plus task status and release stage transitions (D-066). No code was changed; guessing the engine-side event protocol without requirements would invent scope and risk a wrong full-cycle implementation. Exact decision needed: retry the requirements writer for this task so it produces real functional requirements, acceptance criteria, constraints and its declared end-to-end scope in repository main; then the coding agent can implement the engine-side activity stream to that contract.

## Files Changed

- none

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0

## Final Test Output

```
not run
```

## Actions

- bash: ls docs/program/specs | tail -40; echo ---; ls docs/program/plans 2>/dev/null | tail -20 — Find the plan and sibling specs for this release.
- bash: ls src/forgel; echo ---; ls tests | head -80 — Inspect engine and test layout.
- list_files — Locate the release plan for this task.
- list_files — Inspect engine module layout.
- run: ['ls', 'src/forgel'] — List engine modules.
- run: ['ls', 'docs/program/specs'] — List task specs in the current release.
- run: ['ls', 'tests'] — List test modules.
- run: ['ls', 'docs/program'] — Locate plan documents and program files.
- read_file: docs/program/specs/20261214190835_render-the-live-activity-stream-continuo.md
- read_file: docs/program/specs/20261214190835_stream-real-model-and-runtime-activity-p.md
- run: ['ls', 'docs/program/plans'] — Find the release plan document.
- read_file: docs/program/specs/20261214190835_show-a-persistent-live-indicator-of-the-.md
- read_file: docs/program/specs/20261214190835_verify-live-progress-in-flight-indicator.md
- run: ['ls', 'docs/program/tasks'] — Find task records for this task.
- run: ["ls", "docs/program/agent"] — List agent artifacts for this release.
- read_file: docs/program/plans/20261214184801_deliver-live-uninterrupted-visibility-of.md
- read_file: src/forgel/live.py
- read_file: src/forgel/progress.py
- search_files: 20261214190835_stream-real-model-and-runtime-activity-p @ docs/program *.json* — Find task records and transcripts for this task.
- read_file: docs/program/tasks/20261214190835_stream-real-model-and-runtime-activity-p.json
- search_files: Stream real model and runtime activity @ docs — Check for any full specification of this task elsewhere.
- search_files: stream-real-model-and-runtime-activity-p @ docs/program — Find every record referencing this task.
- search_files: Stream real model and runtime activity @ . — Verify search tool behavior across the repository.
