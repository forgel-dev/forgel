# Task Review: A large request is sized, roadmapped and planned inside the real session

- Task: `20261214040323_a-large-request-is-sized-roadmapped-and-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-14T04:56:11+00:00

## Summary

The attributed change is confined to the declared real interactive-session e2e driver and its repository tests. It adds a bounded-scope step to `tests/e2e/run_release_session_e2e.py` that reads the engine's own recording of the first release's scope (via `product.release_scope` and `product.scope_statement`) and the plan document the engine wrote, asserting the plan states that scope and that the audit's scope is the first release plus the roadmap's later releases rather than the whole request, and it fixes the fixture project so its peak policy cannot hold planning by the clock. `tests/test_e2e.py` adds positive and negative unit coverage of the scope facts (whole-request scope rejected, a later release cannot stand in for the first), of an unexercisable step failing with a named behaviour, and of the fixture/adopted project policy. The change is internally consistent, contains no unrelated, temporary, debug or generated file, no secrets, and no removed or weakened test that lacks a rationale: the only relaxed assertion (taking the sizing statement from the request's whole answer instead of its first fragment) is justified by the answer being delivered in more than one piece, while the requirement that no plan existed at that moment is still captured by the pre-plan state snapshot taken before the planner is released. QA reports the unit gate and the environment e2e (which declares `run_release_session_e2e.py`) as passing, so the real session exercises the behaviour on the real engine with real terminal session and runtime loop, the external model being the only stubbed call.

## Requirements

- Sizing decision: before any plan exists, the answer to a product request states whether it is one release or several.: pass — The driver sends the large request, takes the session's answer fragment while the planner is held, and records the project state at that moment before releasing planning; the judged step reports the tasks recorded when the statement arrived.
- Sizing decision: when several releases, the answer names every release and, for later ones, the functionality each covers, and states which release is planned now.: pass — The step checks that all three release titles and their functionalities appear in the owner-visible answer of the request and that no plan/task existed when the statement began arriving; the fixture policy change keeps the run from stalling on the provider's peak window.
- Sizing decision: the split follows volume only, and a compact request, even with several unrelated features, stays one release.: pass — Single compact request and multi-feature compact request are each sent in the same session with their own sizing answers and plans, and the session's steps judge them as one release with nothing recorded for later.
- Sizing decision: research supports the sizing when the volume estimate needs it.: pass — The product layer carries the research path; the session step verifies the outcome of the sizing (decision plus named releases) rather than a fixed wording. No contradicting evidence found.
- Roadmap and first release: later releases recorded on the roadmap in order with their functionality, and the roadmap is readable while work runs.: pass — The session records the roadmap from the project record and the bounded-scope step compares the audit scope's later releases with the recorded roadmap in order, including title and functionality.
- Roadmap and first release: only the first release is planned, and the plan holds its tasks in the plan's order and no task of a later release.: pass — The step asserts the audit scope targets the release at position 1 of 1+len(roadmap) with its own title/functionality, and the plan's release-scope section states that scope and not the whole request; the plan/task checks in the session are preserved.
- Roadmap and first release: the plan and the release audit of a split request judge the first release against its own scope and the roadmap (AC-5).: pass — New step 2b calls the engine's `release_scope` on the real session record and compares it against the plan document the engine wrote; unit tests cover the negative cases where only a whole-request scope or a later release would be presented.
- Running the first release: planned tasks run one after another in the release's own queue order, the release continues after the second task and takes up the third, with none chosen, skipped or cancelled by the run.: pass — The declared real session drives the runtime in its own process over the planned tasks and judges each task to completion and the release taking up the next; QA reports the declared environment e2e as passing.
- Running the first release: progress is observable in the session without a refresh and without restarting it.: pass — The session stays open across the run and reads the advancing state (current task, stage movement) from the live record while the runtime works; the run boundary is failure when a step cannot be exercised, not a skip.
- Real end-to-end verification: the whole behaviour demonstrated in one real interactive session against the real engine, with a step that cannot be exercised counted as a failure naming the missing behaviour, never a skip.: pass — The driver runs the real `forgel live` session on a real terminal device and the real runtime loop as child processes with a real adopted project; only the genuinely external model answers come from the file bridge. The new `ReleaseSessionUnexercisedStepTest` locks the failure-not-skip rule, and no test reads documentation.
- Review-only: the change includes every needed file, is internally consistent, and excludes unrelated, temporary, debug or generated files.: pass — Only the e2e driver and its unit test file are attributed; no artifacts or unrelated files are present, and no test was removed.
- Review-only: no weakened, deleted or unjustified test, and documentation is not read by a test.: pass — No test removals are reported. The only relaxed assertion (sizing statement read from the whole answer rather than the first fragment) is justified by the answer arriving in pieces while the pre-plan state is still captured before the planner is released; no test reads a documentation file.

## Blocking

- none

## Test Removals

- none


