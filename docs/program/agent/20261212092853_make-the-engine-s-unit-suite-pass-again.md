# Agent Run: Make the engine's unit suite pass again

- Task: `20261212092853_make-the-engine-s-unit-suite-pass-again`
- Status: `failed`
- Repository: `main`
- Steps: 65
- Finished: 2026-12-12T15:12:37+00:00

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
- Model calls: 64
- Estimated input tokens (all calls): 3549935
- Provider input/output tokens: 4355448 / 29366
- Provider cache hit/miss tokens: 4276992 / 78456
- Estimated prompt at the end: 85049 tokens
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

model call failed: model request failed after 1 attempt(s): HTTP 400

## Files Changed

- `src/forgel/console.py`
- `tests/test_console.py`
- `tests/test_proposed_changes.py`
- `tests/test_zz_debug.py`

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

## Final Test Output

```
not run
```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/metaharness && ls && cat Makefile | head -60 — Inspect repository layout and test entry points
- bash: cd /Users/okalistratov/Documents/sites/metaharness && git status --short | head -50 — See current working tree state (read-only inspection)
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the engine's own check suite to find the current failure
- read_file: tests/test_console.py — Read the failing console test
- read_file: tests/test_proposed_changes.py — Read the failing proposed-changes test
- search_files: _report_task_change @ src — Find the implementation of the reported task change
- search_files: acceptance|accepted @ src/forgel/console.py — Look at acceptance handling in the console
- read_file: src/forgel/console.py — Read the task acceptance and reporting helpers
- run: ['git', 'log', '--oneline', '-25'] — Read recent commit history to locate the change that broke the suite
- read_file: tests/test_proposed_changes.py — Read the test base setup for the scripted command tests
- run: ['git', 'show', '--stat', '65c7cd6'] — See which files the last task changed
- run: ['git', 'log', '--oneline', '-12', '--', 'src/forgel/proposed_changes.py', 'src/forgel/entry.py', 'src/forgel/tasks.py'] — History of the plan action and task listing
- run: ['git', 'status', '--short'] — Check whether the working tree already carries earlier attempt changes
- run: ['git', 'log', '--oneline', '-8', '--', 'src/forgel/console.py'] — History of console.py
- run: ['git', 'show', '2697c1b', '--stat'] — See the scope of the review-as-last-stage change
- run: ['git', 'show', '2697c1b', '--', 'src/forgel/console.py'] — Intspect the console change from that commit
- read_file: tests/test_proposed_changes.py — Read the _Base helper of the failing scripted test
- search_files: def list_tasks|def create_task @ src/forgel/tasks.py — Understand task storage and listing
- search_files: class _Base @ tests/test_proposed_changes.py — Read the base test setup
- read_file: tests/test_proposed_changes.py — Read test imports and base setup
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_proposed_changes.ScriptedCommandTest.test_a_scripted_command_keeps_its_previous_outcome'] — Reproduce the second failure in isolation
- search_files: \"plan\"|'plan' @ src/forgel/agent.py — Find how a plan action is executed
- search_files: action == \"plan\"|== \"plan\"|\"plan\": @ src/forgel — Find plan action dispatch
- read_file: src/forgel/chat.py — Read the plan action handling in the say path
- search_files: create_task|recorded and queued|def plan|def _record|tasks recorded @ src/forgel/planner.py — See where the planner writes tasks
- read_file: src/forgel/planner.py — Read where the plan records tasks
- search_files: task_specs @ src/forgel/planner.py — Find how specs are produced
- read_file: src/forgel/planner.py — Read spec writing and error handling in the plan
- search_files: items = |preview @ src/forgel/planner.py — Trace where plan items come from
- read_file: src/forgel/planner.py — Read the plan preparation and where items is built
- search_files: def _plan @ src/forgel/chat.py — Read the chat plan handler
- read_file: src/forgel/chat.py — Read the plan handler body
- read_file: src/forgel/planner.py — Read plan parsing and item handling
- run: ['python3', '-c', "import json,io,os,tempfile\nfrom pathlib import Path\nfrom unittest.mock import patch\nfrom contextlib import redirect_stdout\nimport sys\nsys.argv=['x']\nfrom tests.test_proposed_changes import ScriptedCommandTest\nfrom forgel import entry\nfrom forgel.tasks import list_tasks\n\nt=ScriptedCommandTest('test_a_scripted_command_keeps_its_previous_outcome')\nt.setUp()\nagent={'kind':'action','reply':'Planning.','action':'plan','action_args':{'goal':'Add a health endpoint','requirements':['Expose a health endpoint'],'acceptance':['The endpoint answers']}}\nplan={'notes':'One step.','tasks':[{'title':'Add a health endpoint','summary':'Expose a health endpoint','repo_id':'main'}]}\nspec={'problem':'x','outcome':'y','scope':['z'],'non_goals':[],'requirements':['Expose a health endpoint'],'acceptance':['The endpoint answers'],'constraints':[],'assumptions':[],'risks':[]}\ncritic={'sufficient':True,'findings':[]}\nresponses=[json.dumps(agent),json.dumps(plan),json.dumps(spec),json.dumps(critic),json.dumps({'kind':'answer','reply':'Planned.'})]\n(t.home/'model-script.json').write_text(json.dumps({'responses':responses}),encoding='utf-8')\nout=io.StringIO()\nenv={'FORGEL_MODEL_MODE':'script','FORGEL_MODEL_API_KEY':'','FORGEL_PEAK_POLICY':'always'}\nwith patch.dict(os.environ,env,clear=False):\n    with redirect_stdout(out):\n        code=entry.main(['say','--project',t.project_id,'--text','add a health endpoint','--json','--home',str(t.home)])\nprint('CODE',code)\nprint('OUT',out.getvalue())\nprint('TASKS',list_tasks(t.layout))\n"] — Reproduce the failing plan scenario with full output
- read_file: src/forgel/tasks.py — Read create/list task behaviour
- search_files: def _parse_plan @ src/forgel/planner.py — Read plan parsing rules
- read_file: src/forgel/planner.py — Read plan parsing and task filtering
- read_file: src/forgel/planner.py — Read the spec-review loop and its rewrite behaviour
- read_file: src/forgel/outcome.py — Read how say builds its JSON output
- read_file: src/forgel/planner.py — Read the end of plan_project and its return value
- search_files: task_path\(.*\)\.unlink|unlink\(\) @ src/forgel — Find code that deletes task files
- search_files: def detect @ src/forgel/layout.py — Read layout detection
- read_file: src/forgel/layout.py — Read layout detection and artifact paths
- read_file: src/forgel/layout.py — Read artifact and repo path resolution
- write_file: tests/test_zz_debug.py — Add a temporary debug harness to trace the plan path
- run: ['python3', '-m', 'unittest', 'tests.test_zz_debug.DebugTest.test_debug'] — Run the debug harness
- search_files: def has_product|def needs_refresh|def refresh @ src/forgel/product.py — Read the product agent trigger conditions
- read_file: src/forgel/product.py — Read product detection
- read_file: src/forgel/product.py — Read needs_refresh and refresh
- search_files: PRODUCT_FILE|product.md @ src/forgel — Find where the product description file is defined and written
- search_files: product\.save|product\.refresh|product_json|product\.load @ src/forgel — Find where the product description is first created
- search_files: product @ src/forgel/projects.py — See whether project creation records a product description
- search_files: product @ src/forgel/daemon.py — See whether the daemon creates a product description
- search_files: def seed @ src/forgel/product.py — Read product seeding at project creation
- read_file: src/forgel/projects.py — Read project creation with product seeding
- read_file: src/forgel/product.py — Read product seed and save
- run: ['git', 'log', '--oneline', '-6', '--', 'tests/test_console.py'] — History of the console test file
- run: ['git', 'log', '--oneline', '-8', '--', 'tests/test_proposed_changes.py'] — History of the proposed-changes test file
- run: ['git', 'log', '--oneline', '-5', '-S', 'product.seed', '--', 'src/forgel/projects.py'] — Find when the product description started being seeded at project creation
- search_files: product_agent @ src/forgel — Find the product agent setting
- search_files: product_agent @ tests — See how tests configure the product agent
- read_file: src/forgel/product.py — Read product module constants, digest and load
- read_file: src/forgel/product.py — Read the rest of refresh and the digest helper
- search_files: def _digest @ src/forgel/product.py — Read the digest helper
- search_files: needs_refresh @ tests — See the tests that pin the refresh trigger
- read_file: src/forgel/product.py — Read the digest function
- search_files: product|needs_refresh @ src/forgel/release_train.py — See the other refresh trigger
- run: ['git', 'show', '--stat', 'a11c178'] — See the scope of the product seeding change
- run: ['git', 'show', 'a11c178', '--', 'src/forgel/product.py', 'src/forgel/projects.py', 'tests/test_product.py'] — Read the seeding change details
- delete_file: tests/test_zz_debug.py — Remove the temporary debug harness
- run: ['git', 'diff', '--stat', 'docs/program'] — Check what the previous full run changed in the control artifacts
- run: ['git', 'diff', 'docs/program/commands.md'] — See whether the diff looks like a test-run rewrite or an author edit
- run: ['git', 'diff', 'docs/program/requests/20261210060347228255_forgel-code-clean-resize-safe-paste-agent-questions-two-proj.md'] — See the request document diff
- read_file: tests/test_proposed_changes.py — Re-read the exact block to edit
- edit_file: tests/test_proposed_changes.py — Supply the product agent's answer so the plan check exercises the real flow
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_proposed_changes.ScriptedCommandTest'] — Check the corrected plan check passes with the real product-agent step
- edit_file: tests/test_console.py — Correct the check premise that predates review being the last stage
- edit_file: src/forgel/console.py — State the current contract in the helper's own docstring
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_console.ConsoleTest.test_a_release_task_is_reported_only_when_accepted'] — Check the corrected console check passes
- run: ['git', 'status', '--short'] — Record the working tree before the first full run
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — First full run of the engine check suite
- run: ['git', 'status', '--short'] — Verify the full run left the delivered content unchanged
- run: ['git', 'diff', '--stat', 'docs/program'] — Confirm the pre-existing control-artifact edits were not rewritten by the run
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Second consecutive full run to prove repeatability
- run: ['git', 'status', '--short'] — Confirm the second run also left the delivered content unchanged
- run: ['git', 'diff', '--', 'src/forgel/console.py', 'tests/test_console.py', 'tests/test_proposed_changes.py'] — Review the complete change set for the report
