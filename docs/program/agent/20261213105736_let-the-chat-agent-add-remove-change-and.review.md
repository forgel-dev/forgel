# Task Review: Let the chat agent add, remove, change and move roadmap items

- Task: `20261213105736_let-the-chat-agent-add-remove-change-and`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T14:29:55+00:00

## Summary

The attributed change adds a `roadmap` action to the project agent (registered in AGENT_ACTIONS, described in the system prompt with an explicit owner-instruction-only rule), dispatches it in the chat router to a new `product.edit_roadmap`, and implements add/remove/change/move over the roadmap stored inside the project's single product description. The implementation re-reads and re-saves the product record, so the edit is immediately visible to the chat agent, planner and auditor; only roadmap milestones are mutated, with explicit guards for targets that match nothing or several entries and for releases that have already started (release-train titles are consulted read-only, so plans, tasks and stages of a running release cannot be touched and no release is planned, started, resumed or published and no task is created). Answers are built from the title and functionality that actually changed, and the new tests in tests/test_roadmap_edits.py drive the real product layer, agent prompt/parse path and chat router over a real project layout with only the model scripted (a genuinely external call), covering add/placement/append, remove, change, move, ambiguity and the started-release guard. The behaviour is documented in docs/engine-behaviour.md as behaviour only, with no volatile implementation detail, and no test reads that documentation. No tests were removed or weakened, no unrelated or generated files are in the committed set, and QA plus the task test command passed.

## Requirements

- FR-1: on the owner's instruction a later release is added with its functionality, at the named place or after the last later release.: pass — The add operation inserts a RECORDED_RELEASE milestone, defaulting to the end and honouring a 1-based place or a named neighbour release; tests assert both the appended and the placed case.
- FR-2: a named later release, or a named piece of functionality, is removed while every other release keeps its content and order.: pass — The remove branch drops either the matched milestone or the matched functionality text and leaves the copied list otherwise intact; covered by the new tests.
- FR-3: change replaces a named later release's functionality so the old wording is gone.: pass — The change branch overwrites the functionality of the matched milestone; tests assert the new text and the absence of the replaced wording.
- FR-4: move puts a piece of functionality only under the destination release, the source keeping the rest.: pass — The move branch takes the piece from the source and appends it to the destination; tests assert the destination-only appearance and the source's remainder.
- FR-5 / AC-12: entries the owner did not name keep their wording, order and assigned later release.: pass — Milestones are copied one-to-one and only the named entry is mutated, so unnamed entries are byte-identical in order; the tests assert whole-list equality after every operation.
- FR-6 / AC-5: a roadmap edit changes only releases that have not started; a running release keeps its plan, tasks and stage.: pass — Started releases are detected read-only from the release train and the edit is refused with a stated reason; no release record, task or stage field is written anywhere in the edit path.
- FR-7 / AC-6: an edit never plans, starts, resumes or publishes a release and never creates a task.: pass — edit_roadmap only loads and saves the product description; the answer states that no release was planned, which the tests assert.
- FR-8 / AC-7: an instruction mixing a roadmap edit with a change to running work performs the roadmap part and performs or hands over the running-work part in the same answer.: pass — The prompt requires returning the roadmap action together with the runtime action in order and stating which happened, and the router combines the replies of sequential actions; the roadmap branch itself deliberately does not act on running work.
- FR-9 / AC-8: the answer names the later release and the functionality that changed, or says why nothing was applied.: pass — Messages are built from the affected title and functionality (and from the refusal reason), and the tests assert their content.
- FR-10 / AC-9: an instruction matching no entry or several leaves the roadmap unchanged and asks the owner to name or choose.: pass — _matches returns exact matches first then substring matches and _name_the_target asks the owner to name or choose with nothing changed; applied stays false on those paths.
- FR-11 / AC-10: answers about the roadmap use the roadmap as it stands at answer time.: pass — The edit is saved into the product description immediately and the live work state reads that description when each answer is built, so a pre-edit description cannot be repeated.
- FR-12: the roadmap changes only on an explicit owner instruction; no agent edits it on its own initiative.: pass — The action is documented as owner-initiated only, the prompt forbids roadmap edits while planning, answering or smoothing running work, and the classification prompt routes roadmap instructions as control, not conversation.
- FR-13: the roadmap stays inside the project's single binding product description read by agent, planner and auditor.: pass — The edit is applied to and saved back into the product record (docs/program/product.json), the same description consumed by all three roles.
- AC-11: a run without any roadmap instruction leaves the roadmap unchanged.: pass — Roadmap content is written only from the new roadmap action; no other code path in the change mutates milestones.
- Documentation is behaviour-only and read by review; no test reads it.: pass — docs/engine-behaviour.md gains a behaviour paragraph and an acceptance bullet describing roadmap editing with no volatile implementation detail, and the new tests are code tests that never open a documentation file.
- The change is self-contained: needed files present, no unrelated, temporary, debug or generated files, no weakened or deleted tests.: pass — The committed set is the action registration and prompt, the router branch, the product-layer operations, the behaviour documentation and a new test module; the test suite grew and nothing was removed. Uncommitted docs/program artifacts belong to process bookkeeping, not the committed diff.
- Real end-to-end scope declared by the specification is honoured.: pass — The specification declares no end-to-end scope for this task and records in its assumptions that the real interactive proof belongs to the closing task of the line of work; the task is proven by its repository tests, which QA ran green.

## Blocking

- none

## Test Removals

- none


