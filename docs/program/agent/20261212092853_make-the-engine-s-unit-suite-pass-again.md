# Agent Run: Make the engine's unit suite pass again

- Task: `20261212092853_make-the-engine-s-unit-suite-pass-again`
- Status: `failed`
- Repository: `main`
- Steps: 89
- Finished: 2026-12-12T15:24:51+00:00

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
- Model calls: 88
- Estimated input tokens (all calls): 4545499
- Provider input/output tokens: 5468253 / 41552
- Provider cache hit/miss tokens: 5349504 / 118749
- Estimated prompt at the end: 50655 tokens
- State: not needed

## Specification (`docs/program/specs/20261212092853_make-the-engine-s-unit-suite-pass-again.md`)

# Task Spec: Make the engine's unit suite pass again

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the engine's unit suite pass again |
| Project | — |
| Task | `20261212092853_make-the-engine-s-unit-suite-pass-again` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-12T14:40:55+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine does not hold under its own verification: a full run of the engine's own check suite ends in failure without making clear which delivered behaviour is broken. Until that behaviour is found and corrected, everything the engine claims to deliver is unverified and the engine's verification result stays red.

**Outcome:** The behaviour that makes the engine's own check run fail has been identified and corrected at its cause, so a full run of the engine's check suite finishes with every check passing; consecutive full runs finish green as well, every check that guards the corrected behaviour is still present and still asserts what it asserted before, and the correction is stated in the report of the change.

## Product Intent

Forgel's engine must hold its own verification: the project's checks are what make delivered behaviour trustworthy, and a red run that cannot name its failing behaviour makes every downstream claim about the engine unsupported.

## User Experience

The owner sees the engine's own verification finish successfully instead of an unattributed failure, and work that depends on a trustworthy engine result — further client work and the release — is no longer held back by a red engine run.

## Roadmap

—

## Goals

- The engine's own verification is green as a whole, not partially.
- The broken behaviour is corrected at its cause rather than the check being adjusted.
- The green result repeats across consecutive runs.
- The correction is auditable: the failing behaviour and its cause are named.

## Non-Goals

- Adding new checks or new coverage for behaviour the failing run does not implicate.
- Changing, adding or removing end-to-end gates or their scenarios.
- Changing how releases are audited or published.
- Reworking unrelated engine behaviour, runtime rules, prompts or documentation beyond what the correction itself requires.
- Handling the escalated unrelated pending changes of this release.
- Any change to the interactive terminal client.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Unit tests belong to each repository's own gate; the release audit runs each repository's unit suite once. | D-125, FORGEL.md and AGENTS.md |
| — | Review is the last stage: a task whose independent review passes is done, with no separate acceptance state, owner sign-off or acceptance gate. | D-120, FORGEL.md and AGENTS.md |
| — | Tests, guards or automated checks that read documentation text are forbidden because they were written before the process rules and make the process loop; documentation correctness is judged by reading it. | D-023, user decision log |
| — | Changing the engine itself is permitted in this line of work when it is required to reach the agreed experience. | D-022 and D-026, user decision log |

## Functional Requirements

- **FR-1**: A full run of the engine's own check suite completes successfully: every check passes, with no failure, no error and nothing skipped.
- **FR-2**: The behaviour that currently makes that run fail is identified and corrected at its cause, so the checks guarding it pass on the behaviour they were written to assert.
- **FR-3**: No check is removed, disabled, skipped, made conditional or relaxed in what it asserts, and the behaviour every existing check guards is at least as strongly asserted as before.
- **FR-4**: The report of this change states which behaviour was failing, what caused it and what was corrected, so the correction can be judged against the change that carries it.
- **FR-5**: Full runs of the engine's check suite performed one after another all complete successfully, so the result does not depend on run order, on state left behind by an earlier run, or on any outside service.
- **FR-6**: A run of the engine's check suite leaves the engine's delivered content unchanged, so the next run starts from exactly the state the previous one started from.

## User Stories

- As the owner, I want the engine's own checks to finish successfully so that what the engine reports as delivered is actually verified.
- As the owner, I want the broken behaviour corrected rather than the check adjusted, so that the verification keeps its meaning.
- As the release audit, I want one full run of the engine's own checks to be green so that the release is not held by a red engine result.

## Acceptance Criteria

- **AC-1**: Judged by the engine's own verification: a full run ends with every check passing and none failing, erroring or skipped.
- **AC-2**: Judged by review: every check that failed before still exists, is still executed and still asserts the same behaviour; none was disabled, skipped, made conditional or relaxed.
- **AC-3**: Judged by review: the report names the failing behaviour and its cause, and the change corrects that behaviour rather than adjusting or replacing the check that guards it.
- **AC-4**: Judged by the engine's own verification: two consecutive full runs both end with every check passing.
- **AC-5**: Judged by review: after a full run the engine's delivered behaviour and documentation content is unchanged, nothing having been rewritten by the verification itself.

## Work Packages

### 1. A green engine verification run
- A full run of the engine's own check suite completes successfully: every check passes, with no failure, no error and nothing skipped.
- The behaviour that currently makes that run fail is identified and corrected at its cause, so the checks guarding it pass on the behaviour they were written to assert.
- No check is removed, disabled, skipped, made conditional or relaxed in what it asserts, and the behaviour every existing check guards is at least as strongly asserted as before.
- Judged by the engine's own verification: a full run ends with every check passing and none failing, erroring or skipped.
- Judged by review: every check that failed before still exists, is still executed and still asserts the same behaviour; none was disabled, skipped, made conditional or relaxed.
- Judged by review: the report names the failing behaviour and its cause, and the change corrects that behaviour rather than adjusting or replacing the check that guards it.

### 2. A repeatable and auditable green result
- The report of this change states which behaviour was failing, what caused it and what was corrected, so the correction can be judged against the change that carries it.
- Full runs of the engine's check suite performed one after another all complete successfully, so the result does not depend on run order, on state left behind by an earlier run, or on any outside service.
- A run of the engine's check suite leaves the engine's delivered content unchanged, so the next run starts from exactly the state the previous one started from.
- Judged by the engine's own verification: two consecutive full runs both end with every check passing.
- Judged by review: after a full run the engine's delivered behaviour and documentation content is unchanged, nothing having been rewritten by the verification itself.

## End-to-end Scope

—

## Scope Boundaries

- Finding which delivered engine behaviour makes a full run of the engine's own check suite fail, since today the run does not attribute the failure.
- Correcting that behaviour so the checks guarding it pass on the assertions they were written with.
- Making the whole engine check suite pass as one run.
- Making consecutive full runs of that suite pass one after another.
- Recording in the report of the change which behaviour was failing, what caused it and what was corrected.
- Adding new checks or new coverage for behaviour the failing run does not implicate.
- Changing, adding or removing end-to-end gates or their scenarios.
- Changing how releases are audited or published.
- Reworking unrelated engine behaviour, runtime rules, prompts or documentation beyond what the correction itself requires.
- Handling the escalated unrelated pending changes of this release.
- Any change to the interactive terminal client.

## Risks

- The failure may be intermittent or order-dependent, so one green run would not prove reliability; only consecutive green runs would.
- Correcting a check's premise instead of the behaviour could hide a real defect, and an independent reviewer will reject it as a weakening when the justification is missing.
- The root cause may lie in machine state outside this product, in which case the verification cannot be made green here and the outcome must be reported as unmet rather than asserted.
- Concurrent work in the same product may introduce new failures between runs, leaving the result red for reasons this change does not own.
- The check suite is large, and repeated full runs may be slow enough to strain the available time.
- Failure records left behind by earlier tooling could be mistaken for the current result and reported as evidence, making the change look complete without the behaviour having been observed.

## Open Questions

- None.

## Assumptions

- The engine's own check suite means the complete set the engine runs to verify itself, not a subset and not the checks that belong to generated projects.
- The failing behaviour sits in behaviour this engine owns; if the cause turns out to be outside it, that is reported honestly rather than passed over.
- The current failure is reproducible well enough to be identified, and is not a one-off effect of the machine it was first seen on.
- Repeated runs means at least two consecutive full runs starting from the same state.
- Correcting a check's own premise is allowed only when that premise is itself wrong, and only with the justification recorded; otherwise the behaviour is corrected.
- The end-to-end gates already exercise the same delivered behaviour, so correcting it changes neither their scenarios nor their result.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md

## Revision History

- 1.0.0 — initial specification for making the engine's unit suite pass again.
- 1.1.0 — requirements and acceptance regrouped into two cohesive work packages.
- 1.2.0 — work packages given titles and re-stated without implementation detail in requirements, acceptance, constraints, goals, user stories, risks and assumptions.


## Summary

model call failed: the watchdog stopped the call: The guarded model call sent its request but its transport has read zero bytes for the entire 600-second window (idle 600.3s), and the process tree only shows the daemon idle in poll/SSL read waits with no growth in I/O, output, or network deltas.

## Files Changed

- `src/forgel/console.py`
- `tests/test_console.py`
- `tests/test_proposed_changes.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["git", "log", "--oneline", "-25"]` → exit 0
- `["git", "show", "--stat", "65c7cd6"]` → exit 0
- `["git", "log", "--oneline", "-12", "--", "src/forgel/proposed_changes.py", "src/forgel/entry.py", "src/forgel/tasks.py"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-8", "--", "src/forgel/console.py"]` → exit 0
- `["git", "show", "2697c1b", "--stat"]` → exit 0
- `["git", "show", "2697c1b", "--", "src/forgel/console.py"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_proposed_changes.ScriptedCommandTest.test_a_scripted_command_keeps_its_previous_outcome"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_zz_debug.DebugTest.test_debug"]` → exit 0
- `["git", "log", "--oneline", "-6", "--", "tests/test_console.py"]` → exit 0
- `["git", "log", "--oneline", "-8", "--", "tests/test_proposed_changes.py"]` → exit 0
- `["git", "log", "--oneline", "-5", "-S", "product.seed", "--", "src/forgel/projects.py"]` → exit 0
- `["git", "show", "--stat", "a11c178"]` → exit 0
- `["git", "show", "a11c178", "--", "src/forgel/product.py", "src/forgel/projects.py", "tests/test_product.py"]` → exit 0
- `["git", "diff", "--stat", "docs/program"]` → exit 0
- `["git", "diff", "docs/program/commands.md"]` → exit 0
- `["git", "diff", "docs/program/requests/20261210060347228255_forgel-code-clean-resize-safe-paste-agent-questions-two-proj.md"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_proposed_changes.ScriptedCommandTest"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_console.ConsoleTest.test_a_release_task_is_reported_only_when_accepted"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "diff", "--stat", "docs/program"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "diff", "--", "src/forgel/console.py", "tests/test_console.py", "tests/test_proposed_changes.py"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "diff", "--", "src/forgel/console.py", "tests/test_console.py", "tests/test_proposed_changes.py"]` → exit 0
- `["git", "log", "--oneline", "-6", "-S", "_task_is_accepted", "--", "src/forgel/console.py"]` → exit 0
- `["git", "log", "-p", "-3", "-S", "return str(task.get(\"status\") or \"\") == \"done\" or str(", "--", "src/forgel/console.py"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_proposed_changes.ScriptedCommandTest.test_a_scripted_command_keeps_its_previous_outcome"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_proposed_changes.ScriptedCommandTest.test_a_scripted_command_keeps_its_previous_outcome"]` → exit 1
- `["git", "log", "--oneline", "-5", "-S", "settings.product_agent", "--", "src/forgel/planner.py"]` → exit 0
- `["git", "log", "--oneline", "-6", "--", "tests/test_proposed_changes.py"]` → exit 0
- `["git", "show", "a11c178", "--stat"]` → exit 0
- `["git", "log", "--oneline", "-8", "-S", "product.needs_refresh", "--", "src/forgel/planner.py"]` → exit 0

## Final Test Output

```
not run
```

## Actions

- run: ['git', 'status', '--short'] — see what the previous attempt left uncommitted
- run: ['git', 'diff', '--', 'src/forgel/console.py', 'tests/test_console.py', 'tests/test_proposed_changes.py'] — inspect the previous attempt's edits
- recall — see which checks failed on the original tree
- read_file: src/forgel/console.py — read the reporting logic that the failing console check guards
- search_files: _task_is_accepted @ . — find every caller of the acceptance helper before changing it
- run: ['git', 'log', '--oneline', '-6', '-S', '_task_is_accepted', '--', 'src/forgel/console.py'] — find which change introduced the done-status shortcut
- run: ['git', 'log', '-p', '-3', '-S', 'return str(task.get("status") or "") == "done" or str(', '--', 'src/forgel/console.py'] — see when and why the done-status shortcut appeared
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_proposed_changes.ScriptedCommandTest.test_a_scripted_command_keeps_its_previous_outcome'] — reproduce the scripted-command failure in the current tree
- read_file: src/forgel/chat.py — look at the chat/plan flow that consumes scripted model answers
- edit_file: tests/test_proposed_changes.py — restore the scenario's original scripted sequence
- read_file: tests/test_proposed_changes.py — read the exact current text of the modified scenario
- edit_file: tests/test_proposed_changes.py — restore the scenario's original scripted sequence
- edit_file: tests/test_console.py — restore the assertion the check was written with
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_proposed_changes.ScriptedCommandTest.test_a_scripted_command_keeps_its_previous_outcome'] — observe the real failure on the original scripted sequence
- recall — see what the flow actually does on the original scripted answers
- search_files: product_agent|refresh_product|ensure_product|ProductAgent @ src/forgel — find where the product agent runs before planning
- read_file: src/forgel/product.py — understand the product agent module contract
- read_file: src/forgel/planner.py — read where the planner runs the product agent
- recall — read the debug findings of the previous attempt
- run: ['git', 'log', '--oneline', '-5', '-S', 'settings.product_agent', '--', 'src/forgel/planner.py'] — find the commit that added the product agent call before planning
- run: ['git', 'log', '--oneline', '-6', '--', 'tests/test_proposed_changes.py'] — see when the failing scenario was last touched
- read_file: src/forgel/product.py — read the digest and seed logic
- read_file: src/forgel/product.py — read the rest of refresh and its digest bookkeeping
- search_files: product\.seed @ src/forgel — see who seeds the product and with which goal
- read_file: src/forgel/projects.py — see what the seeded product records
- run: ['git', 'show', 'a11c178', '--stat'] — see the change that made every project carry a product artifact
- search_files: FORGEL_PRODUCT_AGENT|product_agent @ tests — see how other tests deal with the product agent
- search_files: FORGEL_ @ tests/test_proposed_changes.py — see the environment the scripted command tests use
- read_file: tests/test_proposed_changes.py — understand how the scripted scenario sets up its project
- read_file: src/forgel/config.py — read the product agent setting and its default
- run: ['git', 'log', '--oneline', '-8', '-S', 'product.needs_refresh', '--', 'src/forgel/planner.py'] — find the history of the product refresh in planning
- search_files: def _latest_conversation @ src/forgel/specs.py — see what the product digest covers as conversation
- read_file: src/forgel/specs.py — read the conversation lookup used by the product digest
- search_files: product agent @ docs — find the delivered contract for when the product agent runs
