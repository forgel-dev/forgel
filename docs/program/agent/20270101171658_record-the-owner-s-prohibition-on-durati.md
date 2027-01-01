# Agent Run: Record the owner's prohibition on duration and time budgets as a recorded product decision

- Task: `20270101171658_record-the-owner-s-prohibition-on-durati`
- Status: `failed`
- Repository: `main`
- Steps: 1
- Finished: 2027-01-01T17:19:30+00:00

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
- Model calls: 0
- Estimated input tokens (all calls): 10692144
- Provider input/output tokens: 0 / 0
- Provider cache hit/miss tokens: 0 / 0
- Estimated prompt at the end: 10692144 tokens
- State: not needed

## Specification (`docs/program/specs/20270101171658_record-the-owner-s-prohibition-on-durati.md`)

# Task Spec: Record the owner's prohibition on duration and time budgets as a recorded product decision

## Document Information

| Field | Value |
|-------|-------|
| Feature | Record the owner's prohibition on duration and time budgets as a recorded product decision |
| Project | — |
| Task | `20270101171658_record-the-owner-s-prohibition-on-durati` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T17:17:01+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The project's recorded product decisions end before the owner's latest prohibition, so the rules, gates, specifications and checks written for this release have no binding recorded decision to cite when they forbid duration or time budgets, and a duration limit could later be reintroduced without contradicting anything recorded.

**Outcome:** The project's recorded product decisions carry one new entry, taken from the owner's replan request, stating that in addition to the existing prohibition on retry limits and retry counters that interrupt the development loop, no duration or time budget or limit may ever be introduced anywhere and that duration protection is already covered by the runtime's existing liveness protection; the entry names the owner's message as its source, every earlier decision is left exactly as it was, and the decision block delivered to the roles that plan, write requirements, implement, review, audit and gate work carries the new entry alongside all earlier decisions.

## Product Intent

The prohibition must exist as a binding recorded product decision rather than as an unrecorded understanding, so that any gate which rejects work contradicting a recorded decision can enforce it, and so later requirements, acceptance criteria, tasks and audit rules cite a real recorded decision instead of an owner message nobody wrote down.

## User Experience

The owner sees no interface change. The visible result is a record of product decisions that carries the prohibition with the owner's own message as its source, and later requirement documents, task specifications, review findings and audit findings that cite that recorded decision when a duration or time budget is removed or rejected.

## Roadmap

—

## Goals

- The owner's prohibition on duration and time budgets exists as a binding recorded product decision with the owner's message as its source.
- Every role and gate that receives the product decision block receives the prohibition, so work that introduces a duration limit can be rejected against a recorded decision.
- No earlier decision is changed, narrowed or removed by recording the new one.

## Non-Goals

- Deleting the existing duration budget, the reset-share limit or the duration-budget wording from behaviour, checks or gate documentation — that work belongs to the separate duration-budget task of this plan.
- Rewording, narrowing, correcting or removing any earlier recorded decision, or recording any prohibition beyond the one the owner stated.
- Adding a new gate, a new standing role instruction or any new runtime behaviour beyond what recording the decision itself produces.
- Adding any automated check that reads the recorded decision text to verify it.
- Reopening or changing any delivered behaviour of the configuration surfaces, the terminal client, typing responsiveness or the process-cleanup work of this plan.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | In addition to the rule that no retry limits or retry counters interrupting the development loop may be introduced, no duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, tests, gates or code; all duration protection is already covered by the watchdog and any new duration limit is redundant and harmful. This is the decision this task records. | Owner replan request, item 3 (not yet present in the recorded product decisions before this task) |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner message: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» (restated as D-087, D-094) |
| — | D-148: When the model returns an invalid answer without a valid verdict, the runtime re-asks the model until a correct verdict is obtained. | Owner message, watchdog fix request item 1 (restated as D-133) |
| — | D-149: When there is no answer from the model at all (unavailable or hanging), the existing attempt-counter logic applies: after 5 calls without an answer the runtime stops the process. | Owner message, watchdog fix request item 2 (restated as D-134) |
| — | D-150: The watchdog behaviour is identical, fully the same, on the command path and on the model path. | Owner message, watchdog fix request item 3 (restated as D-135) |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier owner messages on the rule prohibiting documentation tests (restated as D-143) |

## Functional Requirements

- **FR-1**: R1. The project's record of product decisions gains one new entry, placed after the last existing entry, stating that in addition to the prohibition on retry limits and retry counters that interrupt the development loop, no duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, tests, gates or code.
- **FR-2**: R2. The new entry states the reason the owner gave: duration protection is already covered by the runtime's existing liveness protection, and any new duration limit is redundant and harmful.
- **FR-3**: R3. The new entry names the owner's message that stated the prohibition as its source and is worded as the owner's instruction rather than as a model inference, a task statement or a technical detail, so the recording stays traceable to the owner's real conversation.
- **FR-4**: R4. The new entry is additive: it is recorded beside the existing prohibition on retry limits and retry counters, which stays recorded in its own words, and the new entry neither replaces, narrows nor supersedes it.
- **FR-5**: R5. Every earlier recorded decision keeps its recorded label, its exact wording and its recorded source unchanged.
- **FR-6**: R6. No earlier recorded decision is removed, reordered, merged or marked as replaced by the new entry.
- **FR-7**: R7. The record stays one continuous sequence with no duplicate or skipped label, and the human-readable rendering of the record shows the new entry after the last earlier entry together with its source.
- **FR-8**: R8. The product decision block delivered to the roles that plan, write requirements, implement, review, audit and gate work contains the new entry together with every previously active decision.
- **FR-9**: R9. The new entry is citable as a binding recorded decision: a requirement document, an acceptance criterion, a task specification, a review finding or an audit rule can point at it when it rejects a duration or time budget or limit.

## User Stories

- As the owner, I want my prohibition on duration and time budgets recorded as a binding product decision, so that any requirement, test, gate or change that introduces one is rejected against a recorded decision rather than against something nobody wrote down.
- As a reviewer or release auditor, I want the prohibition present in the decision block I receive, so that I can reject a duration limit without relying on memory or on an unrecorded instruction.
- As the owner, I want every earlier decision left exactly as it was, so that recording this prohibition does not silently change anything I decided before.

## Acceptance Criteria

- **AC-1**: AC1. Review of the record of product decisions finds one new entry stating that no duration or time budget or limit may be introduced anywhere — in requirements, acceptance criteria, specifications, tests, gates or code — in addition to the prohibition on retry limits and retry counters that interrupt the development loop.
- **AC-2**: AC2. Review of the new entry finds it states that duration protection is already covered by the runtime's existing liveness protection and that a new duration limit is redundant and harmful.
- **AC-3**: AC3. Review of the new entry finds its source names the owner's message that stated the prohibition and finds it worded as the owner's instruction rather than as a model inference or a task detail.
- **AC-4**: AC4. Review finds the new entry additive: the existing prohibition on retry limits and retry counters is still recorded in its own words, and the new entry neither replaces nor narrows it.
- **AC-5**: AC5. Review finds every earlier recorded decision unchanged in label, wording and source.
- **AC-6**: AC6. Review finds no earlier decision removed, reordered, merged or marked as replaced by the new entry.
- **AC-7**: AC7. Review of the human-readable rendering of the record finds the new entry placed after the last earlier entry in one continuous sequence, with its source shown.
- **AC-8**: AC8. Review of the decision block the planning, requirements-writing, implementation, review, audit and gate roles receive finds the new entry present alongside every previously active decision.

## Work Packages

### 1. The recorded prohibition
- R1. The project's record of product decisions gains one new entry, placed after the last existing entry, stating that in addition to the prohibition on retry limits and retry counters that interrupt the development loop, no duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, tests, gates or code.
- R2. The new entry states the reason the owner gave: duration protection is already covered by the runtime's existing liveness protection, and any new duration limit is redundant and harmful.
- R3. The new entry names the owner's message that stated the prohibition as its source and is worded as the owner's instruction rather than as a model inference, a task statement or a technical detail, so the recording stays traceable to the owner's real conversation.
- R4. The new entry is additive: it is recorded beside the existing prohibition on retry limits and retry counters, which stays recorded in its own words, and the new entry neither replaces, narrows nor supersedes it.
- AC1. Review of the record of product decisions finds one new entry stating that no duration or time budget or limit may be introduced anywhere — in requirements, acceptance criteria, specifications, tests, gates or code — in addition to the prohibition on retry limits and retry counters that interrupt the development loop.
- AC2. Review of the new entry finds it states that duration protection is already covered by the runtime's existing liveness protection and that a new duration limit is redundant and harmful.
- AC3. Review of the new entry finds its source names the owner's message that stated the prohibition and finds it worded as the owner's instruction rather than as a model inference or a task detail.
- AC4. Review finds the new entry additive: the existing prohibition on retry limits and retry counters is still recorded in its own words, and the new entry neither replaces nor narrows it.

### 2. Decision history preserved
- R5. Every earlier recorded decision keeps its recorded label, its exact wording and its recorded source unchanged.
- R6. No earlier recorded decision is removed, reordered, merged or marked as replaced by the new entry.
- R7. The record stays one continuous sequence with no duplicate or skipped label, and the human-readable rendering of the record shows the new entry after the last earlier entry together with its source.
- AC5. Review finds every earlier recorded decision unchanged in label, wording and source.
- AC6. Review finds no earlier decision removed, reordered, merged or marked as replaced by the new entry.
- AC7. Review of the human-readable rendering of the record finds the new entry placed after the last earlier entry in one continuous sequence, with its source shown.

### 3. The prohibition reaches the roles and gates
- R8. The product decision block delivered to the roles that plan, write requirements, implement, review, audit and gate work contains the new entry together with every previously active decision.
- R9. The new entry is citable as a binding recorded decision: a requirement document, an acceptance criterion, a task specification, a review finding or an audit rule can point at it when it rejects a duration or time budget or limit.
- AC8. Review of the decision block the planning, requirements-writing, implementation, review, audit and gate roles receive finds the new entry present alongside every previously active decision.

## End-to-end Scope

—

## Scope Boundaries

- Recording the owner's prohibition on duration and time budgets as one new entry in the project's record of product decisions.
- Naming the owner's message that stated the prohibition as the entry's source, so the record stays traceable to the owner's real conversation.
- Keeping every earlier recorded decision exactly as it was — same label, same wording, same source, same order, none removed.
- Making sure the new entry appears in the product decision block that the roles planning, writing requirements, implementing, reviewing, auditing and gating work receive, together with every previously active decision.
- Deleting the existing duration budget, the reset-share limit or the duration-budget wording from behaviour, checks or gate documentation — that work belongs to the separate duration-budget task of this plan.
- Rewording, narrowing, correcting or removing any earlier recorded decision, or recording any prohibition beyond the one the owner stated.
- Adding a new gate, a new standing role instruction or any new runtime behaviour beyond what recording the decision itself produces.
- Adding any automated check that reads the recorded decision text to verify it.
- Reopening or changing any delivered behaviour of the configuration surfaces, the terminal client, typing responsiveness or the process-cleanup work of this plan.

## Risks

- An entry worded too broadly could appear to forbid the runtime's own liveness protection or the owner's typing-latency responsiveness bound, and would then conflict with already recorded decisions; the wording must stay scoped to duration and time budgets protecting the development loop.
- The record is guarded against changes to an existing decision's wording, so a careless edit that reformats or re-wraps an earlier entry could be rejected or could silently alter binding history; earlier entries must stay exactly as they are.
- The decision block and the human-readable rendering come from the same record; updating only one of them would leave the roles that receive the decision block without the new entry.
- Because the recorded text is verified by review, a reviewer who checks only the record and not the block the roles receive would miss a delivery gap; both are judged.
- Until this task lands, the other tasks of this release cite the prohibition as the owner's replan request rather than as a recorded decision; if the recorded entry ends up narrower than the owner's message, those citations and the entry will not match.
- Adding an automated check over the recorded text would break the project rule that such text is judged by review; the verification must stay with review.

## Open Questions

- None.

## Assumptions

- The product decision block received by the roles and gates is produced from the same record that holds the decisions, so recording the entry in that record is enough for all of them to receive it without further change.
- The new entry takes the next label in the existing sequence after the last recorded entry, and the human-readable rendering is regenerated from the same record so the two never disagree.
- The existing recorded decisions are untouched by this task: one entry is added, none is retired or superseded.
- The recorded rules about retry limits and retry counters stay in force as their own entries; the new entry adds the duration prohibition beside them rather than folding both into one.
- The owner's prohibition is the content of the new entry; the separate duration-budget task of the same plan removes the existing budget, and this task neither performs nor depends on that removal.
- Because recording a decision is text, its content and its appearance in the delivered decision block are verified by review.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/product.md

## Revision History

- 1.2.0 — gave every work package a title, dropped the acceptance item that stood in for an automated check so the record stays verified by review, and kept implementation detail out of requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.0.0 — initial specification: record the owner's prohibition on duration and time budgets as one new binding product decision, sourced to the owner's message, with all earlier decisions unchanged and the new entry carried in the decision block delivered to the roles and gates.


## Summary

model call failed: model request failed after 1 attempt(s): HTTP 400

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `docs/daemon-api.md`
- `docs/engine-behaviour.md`
- `docs/engine-contract.md`
- `docs/install.md`
- `environment.yaml`
- `forgel_code/cli.py`
- `forgel_code/config.py`
- `forgel_code/daemon.py`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `forgel_code/transcript.py`
- `pyproject.toml`
- `sdk/client.py`
- `src/forgel/adopt.py`
- `src/forgel/api_settings.py`
- `src/forgel/chat.py`
- `src/forgel/cli.py`
- `src/forgel/client.py`
- `src/forgel/coding_agent.py`
- `src/forgel/config.py`
- `src/forgel/config_store.py`
- `src/forgel/daemon.py`
- `src/forgel/daemon_api.py`
- `src/forgel/daemon_config.py`
- `src/forgel/forwarding.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/model.py`
- `src/forgel/model_adapters.py`
- `src/forgel/project_config.py`
- `src/forgel/providers/github_auth.py`
- `src/forgel/release_train.py`
- `src/forgel/secrets.py`
- `src/forgel/settings.py`
- `src/forgel/task_review.py`
- `src/forgel/tokens.py`
- `src/forgel/toml_edit.py`
- `src/forgel/watchdog.py`
- `src/forgel/web_tools.py`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/run_daemon_api_e2e.py`
- `tests/fixtures/daemon_command_baseline.json`
- `tests/model_endpoint_stub.py`
- `tests/settings_engine.py`
- `tests/test_agent.py`
- `tests/test_cli.py`
- `tests/test_client_terminal_configuration.py`
- `tests/test_coding_agent.py`
- `tests/test_config.py`
- `tests/test_configuration_state.py`
- `tests/test_daemon_api.py`
- `tests/test_daemon_api_e2e.py`
- `tests/test_daemon_api_settings.py`
- `tests/test_doctor.py`
- `tests/test_extras.py`
- `tests/test_key_endpoint_failure.py`
- `tests/test_operations.py`
- `tests/test_packaging.py`
- `tests/test_session_commands.py`
- `tests/test_settings.py`
- `tests/test_settings_catalog.py`
- `tests/test_slash.py`
- `tests/test_sqlite_requirement.py`
- `tests/test_unconfigured.py`

## Commands

- none

## Final Test Output

```
not run
```

## Actions

- none
