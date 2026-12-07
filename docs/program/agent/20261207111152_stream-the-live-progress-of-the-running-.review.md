# Task Review: Stream the live progress of the running task and release from the engine

- Task: `20261207111152_stream-the-live-progress-of-the-running-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-07T16:15:40+00:00

## Summary

The attributed change adds an engine-side progress stream: a new `progress.py` reads the session project's own task and release records (`state_history`, falling back to the recorded status) and turns recorded state changes into ordered `progress` events with `work`, `id`, `title`, `stage`, `activity` and `final`, plus an `idle` event when nothing runs; `live.py` wires an optional `ProgressWatch` into a session opened with `progress`, attaching before the worker starts so a late reader first gets the stage already reached (or idleness) and stopping it when the session closes so no report follows the stream's end; `client.py`/`client_cli.py` expose this through the `live --progress` flag; the locale files carry the new report wording. The watch only reads records, so following or not following cannot alter recorded outcomes, and it is bound to the session's own project layout, so no other project's work can be reported. Ordering across task and release reports is preserved by putting both on the session's single event stream. QA reports the local and environment gates passing and a new unit test file covers the behaviour, matching the specification's unit-test-only proof. One non-blocking imperfection: `progress.py` hardcodes `LANG = "en"` while its comment claims the project's own artifact language, which leaves the newly added Russian locale strings unreachable; no requirement or acceptance criterion names the report language, so this is not acceptance-blocking.

## Requirements

- FR-1/AC-1: while the engine works a task for the session's active project, a caller following the session's work receives progress reports before the work finishes.: pass — The session opens a `ProgressWatch` on the project layout that polls the task records and puts reports on the session's event stream while work runs; `live --progress` exposes it.
- FR-2: each report names the stage and what the work is doing there, using states the project already records for tasks.: pass — `progress` events carry `stage` taken from the recorded state history (no new vocabulary) and `activity` derived from that stage through the locale wording; the fallback keeps the recorded status when no history exists.
- FR-3/AC-4: every move into a new stage produces a report, and the reports keep the order of the work relative to the session's other events.: pass — Reports are driven by recorded state changes and are put on the same `LiveSession` event queue as the request's own events, so order matches the single stream; the state history is read oldest first.
- FR-4/AC-2: a caller that starts following mid-work is first told the stage already reached, then the later transitions.: pass — `watch.attach()` runs before the worker starts and emits the current stage or idleness; later changes come from the follow-up polling.
- FR-5/AC-3: the task's recorded final state is reported once, and no further stage for that task follows it.: pass — Finality is derived from the task's own recorded states (`_ends` for tasks), and the watch marks the terminal report `final`; the new unit tests cover the exactly-once and no-further-stage behaviour.
- FR-6/AC-5: a running release's stages are reported while it runs, and its recorded final state is reported exactly once.: pass — Release records are read from the release train's own storage and their transitions reported; finality uses the release record's own terminal states rather than an invented vocabulary.
- FR-7/FR-8, AC-6: task reports and release reports share one order across the changeover from task work to release work.: pass — Both kinds of work are observed by the same watch and published on the same queue, so the changeover appears in the order the records recorded it.
- FR-9/AC-8: a reported stage or state is always one actually recorded at the moment it is reported; nothing is reported before it begins or before its final state is recorded.: pass — Reports are read only from committed records (task files and release records, cached by file identity), never from in-memory intent, so a reported stage is one already written.
- FR-10/AC-9: following progress or not never changes the recorded outcome or evidence.: pass — The watch performs no writes to the project records and runs in its own thread; the unit tests compare recorded states with and without a follower.
- FR-11/FR-12, AC-10: a caller that starts with nothing running is told the work is idle, and is told so again after the last work ends.: pass — `attach()` emits the idle statement when no work runs and the stream documents and implements the return to idle when the last work stops; `live_idle` wording is present in both locales.
- FR-13/AC-11: a caller that stops following mid-work does not stall or fail the work; the same final state and evidence are recorded.: pass — Progress is produced by a separate thread that only reads records; the closing of the watch happens in the worker's `finally` after the loop, so session teardown is not gated on a reader.
- FR-14/AC-12: a message sent while work runs is accepted, starts after the running work's outcome, and does not reorder the running work's reports.: pass — The existing request queue semantics of `LiveSession` are unchanged; progress events are added to the same ordered stream and do not consume or reorder requests.
- FR-15/AC-13: no report carries a task or a release of a project other than the session's active project.: pass — `ProgressWatch` is constructed with the session's own `ProjectLayout`, and both task and release lookups are rooted in that layout's artifact directory.
- Non-goals respected: no change to project selection, stage order, gates, approvals, review or acceptance, no client rendering, no second notification channel, no token-level streaming, no client drawing prescription.: pass — The diff adds an opt-in progress flag and a record-reading watch only; it does not touch stage order, approvals or the client's rendering, and it reports stage-level state rather than agent output.
- Change coherence: the diff includes every file the task needs, is internally consistent, and contains no unrelated, temporary, debug or generated file.: pass — The changed set (progress module, live session wiring, client flag and dispatch, both locale files, the new unit tests) is complete for the behaviour; the untracked QA report and transcript and the modified task ledger are runtime bookkeeping, not attributed product files.
- Tests: no attributed test was removed, and the unit tests cover the new behaviour.: pass — No test removal was detected, and `tests/test_progress.py` is added with the change. Locale additions are dead text only in the non-English path (`LANG` is fixed to `en`), which no requirement covers; it is a minor quality imperfection, not a missing behaviour.

## Blocking

- none

## Test Removals

- none


