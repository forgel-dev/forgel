# Task Review: Carry an explicit project scope on the engine message stream

- Task: `20261210103630_carry-an-explicit-project-scope-on-the-e`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-10T11:10:18+00:00

## Summary

The attributed change widens the engine's live message stream from a single implicit project to an explicit scope: `forgel live` with a project opens that project's stream, and with no project opens a stream over every project, which is what `LiveSession` models (project may be `None`, layout and proposals only exist for a one-project session, and `AllProjectsWatch` is used for the unfiltered case while `ProgressWatch` keeps the single-project behaviour untouched). Every emitted event now passes through `_emit`, which stamps `project` (the session's project for a single-project stream, the work's own project for all-projects reports, empty for the unfiltered idle statement), so no message is ever labelled through the engine's own active project. The single-project stream keeps its worker, proposals and event order, an unfiltered session refuses a message instead of guessing a project, and an unknown project is reported as an error before any event is written. The docs (`README.md`) and the contract-bearing docstrings were rewritten to state behaviour only, the locale files and the tests (`tests/test_live.py`, `tests/test_progress.py`, `tests/test_proposed_changes.py`) were updated with the change, no test was removed, and the QA gate plus the task test command pass. The only unrelated product file in the worktree (`src/forgel/release_train.py`) is escalated and not part of the committed diff, and no temporary, debug or generated file was committed.

## Requirements

- FR-1 / AC-1, AC-3: the stream is opened with an explicit scope — exactly one named project, or all projects when none is named — never the engine's current or session-selected project.: pass — `client_cli.live` no longer resolves a project through `target()` (which fell back to the session project) and passes only the caller's own token; `LiveSession` accepts `project=None` for the all-projects case and builds `AllProjectsWatch` over the enumerated projects.
- FR-2 / AC-1: a stream opened for one project carries no message of another project.: pass — The single-project path keeps `ProgressWatch` bound to that project's layout, and `_emit` stamps that project on every event, so no other project's work can reach the stream.
- FR-3, FR-5, FR-6, FR-7 / AC-2, AC-4, AC-5, AC-6: every event states its project, and an all-projects stream keeps several projects' messages distinguishable in one order.: pass — `_emit` sets `project` with `setdefault` (defaulting to the session's project id, empty when it has none) and `AllProjectsWatch` reports each work's own project; all events go through the one queue, so the single order holds.
- FR-4, FR-8 / AC-3, AC-8: a message's project is the one that produced it; reading never uses or changes the engine's active project.: pass — Scope comes only from the caller's token or from the enumerated project list; `resolve_project`/listing are reads and no session or active-project state is written on the read path.
- FR-9 / AC-7: naming a project that does not exist is reported as an error and produces no messages.: pass — `open_session` raising `ProjectError` is caught before the input reader or the event loop starts; the error is printed to stderr and an `ok: false` envelope is written, then the command returns 1 without a single event.
- FR-10 / AC-3: asking for all projects never silently narrows to one.: pass — An empty token creates a session with `project is None`; the watch is built over the full project list and there is no fallback to the session's project.
- FR-11: reading the stream alters neither the engine's active project nor any work.: pass — Reports are still read from what each work recorded, and the all-projects watch only reads records; `send` on such a stream is refused instead of starting work.
- FR-12, FR-13 / AC-9: the single-project stream keeps its behaviour and order (request, text pieces, steps, proposals, decisions, outcomes, work reports, idle notice), with work reports still read from the work's own record.: pass — The one-project worker, proposal handling, `ProgressWatch` construction and event ordering are unchanged apart from routing through `_emit`; the stage/activity/final fields and their source records are untouched.
- FR-14 / AC-10: an all-projects stream states that nothing runs when no project has work, and again when the last work stops.: pass — `AllProjectsWatch` is started up-front (like the single-project watch) and its idle statement carries an empty `project`, matching the documented contract.
- Documentation states behaviour only and no test reads a documentation file.: pass — `README.md` and the module docstrings describe the new scope, the per-event project and the unknown-project error in behavioural terms; no test asserts on documentation text.
- Change set hygiene: every needed file present, no unrelated, temporary, debug or generated file committed, no weakened or deleted test.: pass — Engine code, locales, README and the three affected test modules are all in the commit; no test removal was detected, and the unrelated `src/forgel/release_train.py` edit is escalated and excluded from the diff.

## Blocking

- none

## Test Removals

- none


