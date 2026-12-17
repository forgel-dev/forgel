# Task Review: Add the next-release selection stage when no release is active

- Task: `20261217191009_add-the-next-release-selection-stage-whe`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T19:25:01+00:00

## Summary

The change adds a next-release selection stage that runs when no release is active: it inspects pending planned releases and never-planned roadmap entries, selects nothing when empty, selects a single candidate without a model, and asks a model-backed selection agent when several candidates exist, matching the agent's answer only against the offered candidates and recording the chosen candidate together with the criterion. The daemon wires the stage after the release train in each iteration, refuses to start unrelated work when a roadmap entry was chosen or when a choice could not be made, and the runtime process model gained the new stage, its owner and the selection agent role and handoffs. The attributed change is coherent, limited to the files the task needs, introduces no retry counters or task-ordering graph, and stays inside the recorded non-goals (the selection agent still asks the model the existing way, roadmap consumption and planned-version timing are untouched). QA and the declared task checks pass and no tests were removed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/daemon.py`
- `src/forgel/runtime_model.py`
- `src/forgel/selection.py`
- `tests/test_next_release_selection.py`

## Requirements

- FR-1 / AC-2: the selection stage runs when no release is active, on daemon start and after an active release ends, and does not run while a release is active, including a paused one: pass — The daemon invokes the stage after the release train on each iteration; the stage returns skipped when an active or paused release exists, so an active release is never pre-empted.
- FR-2 / AC-3: candidates are exactly pending planned releases and roadmap entries that were never planned; active, paused, released, cancelled releases and already-planned roadmap entries are excluded: pass — Candidate collection filters release status, skips releases whose tasks have already been worked on, drops roadmap entries that carry a planned release, and drops roadmap titles already matching a release title.
- FR-3 / AC-1: with no candidates the stage selects nothing and no work starts: pass — An empty candidate set produces no choice and no change; the daemon then falls through to the existing pending-task path, which finds nothing to run.
- FR-4 / AC-4: with exactly one candidate the stage selects it without asking a model: pass — The daemon only resolves a model client when more than one candidate is offered; the single-candidate path records the choice with the 'only candidate' criterion.
- FR-5 / AC-5: with several candidates a model-backed selection agent makes the choice and its named candidate is the one selected: pass — Several candidates trigger the selection agent call and the answer it names is applied to the offered set.
- FR-6 / AC-6: the selection agent receives the candidates in queue order, the criteria in the declared priority and the candidate information the criteria need: pass — The agent prompt states the four criteria in the owner's priority order with the absent-signal fallthrough rule, and the user message carries the full candidate records in queue order with their recorded fields.
- FR-7 / AC-7: a named candidate that is not among those offered is never selected and the stage never substitutes a candidate of its own: pass — The answer is matched only against the offered list (id, title, release id or position within range); no match yields no choice, and the daemon refuses to start other work in that case instead of picking arbitrarily.
- FR-8 / AC-8: the selection is recorded with the chosen candidate and the criterion that decided it: pass — Each selection is written as a control artifact under the program's selections directory carrying the chosen candidate, its kind and the deciding criterion.
- FR-9 / AC-9: a chosen pending planned release becomes the work continued on without re-planning; a chosen roadmap entry is handed on as the chosen next piece of work and is not consumed here: pass — The chosen planned release is applied as the active release for continued work; a chosen roadmap entry is recorded and handed on, and the daemon deliberately starts no other work so the entry is not consumed in this stage.
- FR-10 / AC-10: the runtime process model states the next-release selection stage, when it runs and its owner, and matches what actually runs: pass — PROCESS gained the stage with its owner and trigger conditions, ROLES gained the selection agent boundary, and HANDOFFS carry the runtime/selection-agent handoffs; the existing model checks continue to pass.
- FR-11 / AC-11: no hard limit or retry counter that interrupts the loop, no task-level dependency or ordering graph, controlling agent still owns task order: pass — The selection path contains no attempt counter or limit; the only loop is the existing runtime iteration, and no dependency or ordering graph was introduced.
- FR-12 / AC-12: existing release-train, task-ordering and release-acceptance behaviour and their checks are otherwise unchanged: pass — The release train, task ordering and acceptance logic are not modified; the reported QA and task checks pass and no test removals were detected.
- Non-goals and constraints: roadmap consumption, planned-version timing, model-calling convention conversion for model-using roles, pipeline stages/owners/gates, client repo left untouched; no unrelated, temporary or debug files committed: pass — The attributed change is limited to the daemon, the process model, the new selection module and its tests; the selection agent uses the existing plain-text model interface, no roadmap item is removed, and planned-version timing is untouched.

## Blocking

- none

## Test Removals

- none


