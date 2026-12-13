# Task Review: Record the later releases of a split request on a living roadmap

- Task: `20261213105736_record-the-later-releases-of-a-split-req`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T12:58:12+00:00

## Summary

The attributed change implements the task cleanly and consistently. `product.py` gains a dedicated record for later releases of a split request: `_record_releases` takes the sizing of a `several_releases` request, drops the first release (the one under planning) and appends the rest to the roadmap in order, each with its functionality and a digest of the owning request; a `one_release` request records nothing and clears only its own digest. Re-sizing the same request replaces its items instead of duplicating them, and the early-return path for an already-recorded sizing back-fills the roadmap once, so the state reads back identically after repeated sizing and reopening. The product description rendered for the owner (`_render_doc`) now shows each roadmap item with its functionality, and the agent-facing context does the same. Protection against agents adding, renaming, reordering or removing a recorded release is enforced in `refresh` by a `_roadmap_change` guard plus an explicit prompt rule, so a proposal that touches the runtime's record of the owner's sizing is rejected and re-asked. The documentation in `docs/engine-behaviour.md` is updated to state the new observable behaviour accurately, with no volatile implementation detail. Tests were added (roadmap recording, one-release silence, no duplicates, doc display, and planning staying on the first release only) and none were removed. The change is one coherent edit in the `main` repository, contains only files it needs, and introduces no unrelated or generated file.

## Requirements

- FR-1: Every release after the first of a several-release request is recorded on the roadmap in sequence, each naming its functionality.: pass — `_record_releases` appends `sizing['releases'][1:]` in order with `title` and `functionality` for `kind == 'several_releases'`.
- FR-2: A single-release request gains no roadmap entry.: pass — Recording is gated on `kind == 'several_releases'`; nothing is appended for `one_release`.
- FR-3: Every part of a split request belongs to exactly one release, none dropped or duplicated.: pass — The code records all releases after the first verbatim from the sizing; the first stays in `sizing.releases`, so nothing the sizing produced is dropped or listed twice.
- FR-4: Only the first release is handed to planning; later releases are neither planned nor started.: pass — The recorded items are roadmap records only; no plan, task or spec is created for them, and `test_planning_keeps_the_recorded_later_releases_out_of_the_plan` asserts the plan document contains only the first release.
- FR-5: The recorded later releases appear in the product description the owner reads, in sequence with their functionality.: pass — `_render_doc` renders each milestone as `- **title**: functionality — status` under `## Roadmap`, and the doc is committed with the product file.
- FR-6: Records are durable across re-sizing, planning and reopening, with no duplicate.: pass — Items are keyed by `request_digest`; re-recording filters out the same digest before appending, and the early-return path records once when no item for the digest exists.
- FR-7: No agent adds, renames, reorders or removes a recorded later release on its own initiative.: pass — `refresh` rejects a proposal whose recorded items differ from the stored ones, re-asks with an explicit instruction, and the product prompt states the rule.
- AC-5/AC-6 are observable in the rendered product description and across reloads.: pass — The rendered document shows the recorded sequence with functionality; load/normalize round-trips the `functionality` and `request_digest` fields.
- AC-7: Independent review confirms no recorded release is added, renamed or removed other than from the owner's sizing.: pass — Only `size()` writes these items (directly or via the one-time back-fill) and `refresh` is guarded against changing them; no other writer touches digest-tagged milestones.
- Documentation accuracy: `docs/engine-behaviour.md` describes the delivered behaviour in text without volatile implementation detail.: pass — The revised paragraphs state recording order, functionality, owner visibility, stability across re-sizing and reopening, and the no-agent-change rule; no file paths, timings or internal structure are introduced.
- Scope and repository hygiene: one coherent change in `main`, only needed files, no weakened or removed tests.: pass — The commit touches `src/forgel/product.py`, `docs/engine-behaviour.md`, `tests/test_product.py` and `tests/test_planner.py`; tests are added, none removed, and no temporary or generated file is committed.

## Blocking

- none

## Test Removals

- none


