# Task Review: Activate a selected roadmap entry as the active release

- Task: `20261217191009_activate-a-selected-roadmap-entry-as-the`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T19:36:01+00:00

## Summary

The attributed change implements the task: when the next-release selection picks a roadmap entry, src/forgel/selection.py now plans the entry with its recorded description as the request, records the release with its entry provenance, activates it (status running, single active release) and removes the entry from the product roadmap, while other entries and candidates keep their recorded order. The daemon no longer skips the iteration after such a selection and now supplies settings/client so the entry can be planned; durability comes from persisting the release before the roadmap removal plus a reconciliation step in _activate_release that removes a leftover entry if the transition was interrupted. Candidate filtering also drops a roadmap entry whose description already belongs to an existing release, which reinforces the never-in-two-places rule. The only removed tests are the two that asserted the old handed-on-without-consumption behaviour, and both are replaced by named tests present in the change (test_single_roadmap_entry_is_activated_and_consumed, test_daemon_activates_a_single_roadmap_entry_on_start, test_activation_happens_once_and_survives_a_restart). No hard limit or retry counter is introduced, no unrequested user-facing feature appears, and no unrelated or temporary file is committed. QA and the task test command pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/daemon.py`
- `src/forgel/selection.py`
- `tests/test_next_release_selection.py`

## Requirements

- FR-1 / AC-1: a roadmap entry selected as the next release ceases to be a roadmap item and becomes the active release: pass — _activate_roadmap_entry in src/forgel/selection.py plans and records the release, removes the roadmap entry and calls _activate_release, which sets the release to running; run_once no longer skips the iteration for a chosen roadmap entry.
- FR-2 / AC-2: the planner receives the entry's recorded description as the release's request, substance preserved: pass — plan_project is called with the entry's functionality (falling back to the title) and the release request is set to that same description, not to a title or a restatement.
- FR-3 / AC-3: the entry is consumed exactly once, never both on the roadmap and as the active release, and not lost: pass — The release is written before the roadmap entry is popped, so a failure leaves the entry in place; _activate_release reconciles a leftover entry, and candidates() filters a roadmap entry whose description already exists as a release request.
- FR-4 / AC-4: the remaining roadmap entries and other candidates are unchanged and keep their recorded order: pass — Only the matched entry is popped from the milestones list; no other entry or candidate is reordered or rewritten.
- FR-5 / AC-5: consumption and activation survive a restart of the running system: pass — Both the product roadmap and the release record are written to the project's persisted artifacts on disk, and the reconciliation in _activate_release covers an interrupted transition; the change includes a restart scenario test.
- FR-6: the activated release continues through the ordinary release process: pass — The created release is an ordinary planned release that is then set active; the only addition is a roadmap_entry provenance field used for reconciliation, with no later-stage special casing.
- FR-7 / AC-6: existing tasks of the current release are unchanged: pass — The diff does not touch tasks or the task list of the current release; selection only activates a release when no release is active.
- FR-8: no hard limit or counter of repeated attempts is introduced: pass — The change adds no retry counter or attempt bound; a failed activation leaves the entry on the roadmap and reports the error.
- Removed tests are justified and their replacements exist in the attributed change: pass — test_single_roadmap_entry_is_selected_and_handed_on_without_consuming_it and test_daemon_does_not_repeat_an_identical_handed_on_roadmap_choice encoded the superseded behaviour; the replacements named in the justification are present in tests/test_next_release_selection.py.
- Scope: only the requested behaviour, no unrelated, temporary, debug or generated files: pass — The attribution covers src/forgel/selection.py, src/forgel/daemon.py and tests/test_next_release_selection.py only; the roadmap-position lookup and description deduplication directly serve the activation and never-in-two-places requirements.

## Blocking

- none

## Test Removals

- line:def test_single_roadmap_entry_is_selected_and_handed_on_without_consuming_it(
- line:def test_daemon_does_not_repeat_an_identical_handed_on_roadmap_choice(

- tests/test_next_release_selection.py::NextReleaseSelectionTest.test_single_roadmap_entry_is_selected_and_handed_on_without_consuming_it: replaced -> test_single_roadmap_entry_is_activated_and_consumed
- tests/test_next_release_selection.py::NextReleaseSelectionTest.test_daemon_does_not_repeat_an_identical_handed_on_roadmap_choice: replaced -> test_daemon_activates_a_single_roadmap_entry_on_start and test_activation_happens_once_and_survives_a_restart
