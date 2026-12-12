# Task Review: Carry an explicit project scope on the engine message stream

- Task: `20261210103630_carry-an-explicit-project-scope-on-the-e`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-12T11:51:54+00:00

## Summary

The attributed work implements the explicit scope on the engine's live stream. `forgel live <id>` is bound to that one project exactly as before, while `forgel live` with no project no longer falls back to the engine's session-selected project and instead opens a stream over every project; every event is stamped with the project it belongs to in one place (`LiveSession._emit`, `progress` events carry the work's own project, the all-projects `idle` carries an empty project), an unknown project is reported as an error with no event written, and an all-projects session refuses a message rather than guessing a project for it. The new `AllProjectsWatch` reads only the projects' recorded work, so reading changes neither the engine's active project nor any work, and the single-project path keeps its previous event set and order. README's Scripted Client section describes the new behaviour, no test was removed (the suites in tests/test_live.py, tests/test_progress.py and tests/test_proposed_changes.py were extended), and QA's unit gate passes. The intermediate commits between the two attributed ones bring acceptance-removal and agent-question changes from other tasks; they are not part of this task's contribution and are not held against it.

## Requirements

- FR-1/FR-2/AC-1, FR-10: A reader names exactly one project and the stream carries only that project's messages; asking for all projects never silently narrows to one.: pass — client_cli.live passes the caller's project token straight to open_session, so a named project yields the project-bound session, and an empty name yields the all-projects session without narrowing.
- FR-3/FR-4/AC-2, AC-3: A stream opened without naming a project yields every project's messages and never only those of the project the engine is currently working on.: pass — The previous target() fallback to the session's selected project is removed for live; an unnamed scope builds an all-projects watch over the engine's projects rather than resolving the active one, and README documents this contract.
- FR-5/FR-6/AC-4, AC-5: Every message states explicitly which project it belongs to, and on a single-project stream that is the stream's project.: pass — LiveSession._emit sets the event's project (defaulting to the session's project, empty only for the all-projects idle statement); progress events name the project whose recorded work produced them.
- FR-7/FR-8/AC-6: On an all-projects stream, messages of different projects stay distinguishable by the project each states, in one order, and a message's project comes from the work that produced it.: pass — AllProjectsWatch reads each project's own task and release records and emits progress events with that project; the shared event queue keeps the single order.
- FR-9/AC-7: Asking for a project that does not exist is reported as an error and produces no messages.: pass — ProjectError from resolving the named project is caught in client_cli.live, reported with a failed envelope and exit 1, and the session is never opened, so no event is written.
- FR-11/AC-8: Reading the stream never changes the engine's notion of the active project and never starts, advances, delays or alters work.: pass — The watches only read recorded task and release records; the all-projects path does not set or resolve a session project, and the module contracts state and the tests cover the no-side-effect behaviour.
- FR-12/FR-13/AC-9: A single-project stream keeps its present behaviour and order — request, answer pieces, steps, proposals, decisions, outcomes, work reports and the nothing-runs notice.: pass — The one-project branch keeps ProgressWatch behind --progress and the existing conversation/event worker; only the project field is added to each event.
- FR-14/AC-10: An all-projects stream states that nothing runs when no project has work, and again when the last work stops.: pass — AllProjectsWatch emits an idle statement with an empty project at the start when no project has work and again when the last work of the last project stops.
- Documentation is text verified by review: README describes the new scope without volatile implementation detail, and no test reads documentation.: pass — The README Scripted Client section states the scope behaviour, per-event project, and the unknown-project error in behavioural terms; the attributed tests read code, not documentation.
- The change as a whole is coherent, keeps the diff free of temporary, debug or generated files, and does not weaken or delete tests without justification.: pass — The attributed files are the live stream, its progress reader, the CLI entry, locales, README and the three updated suites; no test removal was detected and no stray artifact is in the diff.
- End-to-end scope: the specification declares no end-to-end scenario for this change, so the task is proven by the repository's unit tests.: pass — The spec's End-to-end Scope is empty and the change does not touch the client's terminal surface; the unit gate passes as QA reports.

## Blocking

- none

## Test Removals

- none


