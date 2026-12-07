# Agent Run: Stream the live progress of the running task and release from the engine

- Task: `20261207111152_stream-the-live-progress-of-the-running-`
- Status: `done`
- Repository: `main`
- Steps: 104
- Finished: 2026-12-07T16:09:40+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Following progress is an explicit mode of the session stream (the live command's progress flag); a caller that does not follow keeps exactly its previous events and closing answer, as the specification's assumption allows.
- Reported stages are the states the engine already records: a task's own recorded state history (running, review, done, failed, cancelled, blocked, ...) and a release's recorded status. The release record now keeps its state history the way a task record does, so no release stage is lost and no new state vocabulary is introduced.
- A release ends in the engine's existing terminal release statuses (released, tagged, cancelled); a stopped release the train can still carry on is reported as a stage, and idleness follows once nothing runs.
- Progress covers work recorded for the session's project whether it was started from this session or in the background, and is limited to that project.
- Progress report text is written in English, the project's artifact language; the machine-readable fields (work, id, stage, activity, final, project) are what a client renders.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 104
- Estimated input tokens (all calls): 16173521
- Provider input/output tokens: 15966164 / 86852
- Provider cache hit/miss tokens: 15806720 / 159444
- Estimated prompt at the end: 231497 tokens
- State: not needed

## Specification (`docs/program/specs/20261207111152_stream-the-live-progress-of-the-running-.md`)

# Task Spec: Stream the live progress of the running task and release from the engine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream the live progress of the running task and release from the engine |
| Project | — |
| Task | `20261207111152_stream-the-live-progress-of-the-running-` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-07T11:11:52+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When the owner sends work to the engine, the engine accepts it and then reports nothing until the whole job is done. A caller that follows the session's work learns only the closing answer, never which stage the work reached or what happened on the way there, so a client has nothing to show while the engine works and the owner sits in front of a silent wait (D-039). The engine therefore has to report the progress of the task it is working on, and of a release while one runs, as ordered updating reports that accompany the work itself.

**Outcome:** While a task or a release is worked on for the session's active project, anyone following the session's work receives ordered, updating progress: the stage the work is in, what the work is doing there, every move into the next stage, and one report of the recorded final state. A reader is told plainly when nothing is running and again when the last work stops. A reader that attaches after the work has begun is first shown the stage already reached. Stopping to read neither stalls the work nor changes its recorded result, and no other project's work is ever reported as this session's progress.

## Product Intent

Forgel Code should feel like a normal session in the right project, and while work runs the owner must see it progressing rather than a silent wait. This task delivers the engine side of that: true, ordered progress that a client can display while the engine works, without inventing a second source of truth or a second notification channel.

## User Experience

The owner sends a task and, while the engine works on it, watches the stage the work is in and what is happening there appear and update, instead of an empty screen until the answer arrives. When the run moves on to a release, the release and its stages appear in the same place in the same order, and when everything has finished the owner is told that the work has stopped. Nothing the owner sees during the work contradicts the result that is finally recorded.

## Roadmap

—

## Goals

- Remove the silent wait: the engine reports what it is doing while the work happens, not only when it is done.
- Make the current task's and release's stage and activity visible to anyone following the session.
- Keep a single source of truth, so reported progress never contradicts the recorded result.
- Let a reader that attaches late, or stalls, still see the true current state without stalling the work.

## Non-Goals

- Changing the engine's own project selection rules
- Changing the stage order, gates, approvals, review or acceptance rules of task and release work
- Rendering, layout, colours or keyboard behaviour of the terminal client — the client's own change owns that
- A second notification channel outside the session the work belongs to
- Streaming the agent's own output token by token, or a transcript of the work as it runs
- Prescribing how a client must draw the progress it receives

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | D-039, owner's remark 3 of the current remarks |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | D-041, the conversation about the client screen plus this message |
| — | The client is a thin UI over the engine's operations; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent quality review, code review and release approval stay in the engine. | D-002 |
| — | The base parameterized command surface stays in the engine; the separate client replaces the interactive chat mode. | D-003 |
| — | Every client-facing operation is an engine operation, and the active project is an engine-side session with the default local key. | D-007 |
| — | The engine may be changed when that is required to reach the agreed experience. | D-017, D-022, D-026 |
| — | Verification on stubs or simulated input does not count; the client's real terminal handling must be exercised. | D-019, D-020 |

## Functional Requirements

- **FR-1**: Task progress: while the engine works a task for the session's active project, a caller following the session's work receives progress reports before the work finishes, rather than only a closing answer at the end.
- **FR-2**: Task progress: each report names the stage the task work is in and what the work is doing in that stage, using the states the project already records for tasks.
- **FR-3**: Task progress: every move into a new stage produces a new report, and the reports keep the order in which the work happened relative to the session's other events.
- **FR-4**: Task progress: a caller that starts following while a task is already in progress is first told the stage already reached, then the following transitions.
- **FR-5**: Task progress: when the task reaches its recorded final state — accepted, failed, cancelled or blocked — that state is reported once and no further stage for that task follows.
- **FR-6**: Release progress: while a release runs for the session's active project, the release and the stage it is in are reported, and every stage change is reported as it happens.
- **FR-7**: Release progress: the release's recorded final state — published, or not published — is reported once, and no further release stage follows it.
- **FR-8**: Release progress: task reports and release reports share one order that matches the work, so a reader can tell that a task finished and a release started, or the reverse.
- **FR-9**: Faithfulness: a reported stage or state is always one actually recorded for that task or release at the moment it is reported; nothing is reported before it begins and no final state before it is recorded.
- **FR-10**: Faithfulness: following progress, or not following it, never changes the recorded outcome — the same work ends in the same recorded state and with the same evidence either way.
- **FR-11**: Idleness: when a caller starts following the work and nothing is running for the session's active project, it is told plainly that the work is idle.
- **FR-12**: Idleness: when the last running work finishes, idleness is stated again so a reader knows the work has stopped.
- **FR-13**: Independence: a caller that stops following progress does not stall or fail the work; the work reaches the same recorded end state and evidence.
- **FR-14**: Independence: a message sent while work runs is accepted, starts after the running work's outcome, and does not reorder the running work's progress reports.
- **FR-15**: Independence: progress concerns only the session's active project; another project's work is never reported as this session's progress.

## User Stories

- As the owner, I want the engine to report the stage and activity of the task it is working on while it works, so that I see movement instead of a silent wait.
- As the owner, I want the running release's stages reported alongside the task's, so that I can follow the run through to publication without losing track between task work and release work.
- As a client author, I want to be told plainly when nothing is running, so that I can show idleness rather than an empty screen.
- As a client author, I want the current stage delivered when I start following mid-work, so that I can show the true state after a restart.

## Acceptance Criteria

- **AC-1**: Task progress: in a run that works a task, the task's stage reports arrive before the run finishes, and each of them names the stage and the activity.
- **AC-2**: Task progress: a caller that starts following after a task has begun is first told the stage already reached, then the later transitions.
- **AC-3**: Task progress: the task's recorded final state is reported exactly once, and no later stage for that task follows it.
- **AC-4**: Task progress: the task's reports and the session's other events appear in the order in which the work actually happened.
- **AC-5**: Release progress: a running release's stages are reported while it runs, and its recorded final state is reported exactly once.
- **AC-6**: Release progress: task reports and release reports share one order across the changeover from task work to release work.
- **AC-7**: Release progress: no release stage is reported for a project that has no release running.
- **AC-8**: Faithfulness: every reported stage matches the state recorded for that task or release at that moment, as the recorded evidence shows.
- **AC-9**: Faithfulness: the same work ends with identical recorded task and release states and evidence whether or not a caller followed the progress.
- **AC-10**: Idleness: a caller that starts with nothing running is told the work is idle, and is told so again after the last work ends.
- **AC-11**: Independence: a run in which the caller stops following mid-work still finishes and records the same final state and evidence as one in which it kept following.
- **AC-12**: Independence: a message sent while work runs is accepted, starts after the running work's outcome, and does not reorder the running work's reports.
- **AC-13**: Independence: no report carries a task or a release of a project other than the session's active project.

## Work Packages

### 1. Task lifecycle progress
- Task progress: while the engine works a task for the session's active project, a caller following the session's work receives progress reports before the work finishes, rather than only a closing answer at the end.
- Task progress: each report names the stage the task work is in and what the work is doing in that stage, using the states the project already records for tasks.
- Task progress: every move into a new stage produces a new report, and the reports keep the order in which the work happened relative to the session's other events.
- Task progress: a caller that starts following while a task is already in progress is first told the stage already reached, then the following transitions.
- Task progress: when the task reaches its recorded final state — accepted, failed, cancelled or blocked — that state is reported once and no further stage for that task follows.
- Task progress: in a run that works a task, the task's stage reports arrive before the run finishes, and each of them names the stage and the activity.
- Task progress: a caller that starts following after a task has begun is first told the stage already reached, then the later transitions.
- Task progress: the task's recorded final state is reported exactly once, and no later stage for that task follows it.
- Task progress: the task's reports and the session's other events appear in the order in which the work actually happened.

### 2. Release progress and the changeover from task work
- Release progress: while a release runs for the session's active project, the release and the stage it is in are reported, and every stage change is reported as it happens.
- Release progress: the release's recorded final state — published, or not published — is reported once, and no further release stage follows it.
- Release progress: task reports and release reports share one order that matches the work, so a reader can tell that a task finished and a release started, or the reverse.
- Release progress: a running release's stages are reported while it runs, and its recorded final state is reported exactly once.
- Release progress: task reports and release reports share one order across the changeover from task work to release work.
- Release progress: no release stage is reported for a project that has no release running.

### 3. Faithful reporting with no side effects on the work
- Faithfulness: a reported stage or state is always one actually recorded for that task or release at the moment it is reported; nothing is reported before it begins and no final state before it is recorded.
- Faithfulness: following progress, or not following it, never changes the recorded outcome — the same work ends in the same recorded state and with the same evidence either way.
- Faithfulness: every reported stage matches the state recorded for that task or release at that moment, as the recorded evidence shows.
- Faithfulness: the same work ends with identical recorded task and release states and evidence whether or not a caller followed the progress.

### 4. Idle state
- Idleness: when a caller starts following the work and nothing is running for the session's active project, it is told plainly that the work is idle.
- Idleness: when the last running work finishes, idleness is stated again so a reader knows the work has stopped.
- Idleness: a caller that starts with nothing running is told the work is idle, and is told so again after the last work ends.

### 5. Reader independence and project scope
- Independence: a caller that stops following progress does not stall or fail the work; the work reaches the same recorded end state and evidence.
- Independence: a message sent while work runs is accepted, starts after the running work's outcome, and does not reorder the running work's progress reports.
- Independence: progress concerns only the session's active project; another project's work is never reported as this session's progress.
- Independence: a run in which the caller stops following mid-work still finishes and records the same final state and evidence as one in which it kept following.
- Independence: a message sent while work runs is accepted, starts after the running work's outcome, and does not reorder the running work's reports.
- Independence: no report carries a task or a release of a project other than the session's active project.

## End-to-end Scope

—

## Scope Boundaries

- Progress for the lifecycle of the task the engine is working on for the session's active project, delivered while the work happens
- Progress for a running release of the same project, including the changeover between task work and release work
- The stage, the activity within the stage, every transition, and one report of the recorded final state for both the task and the release
- The current stage delivered to a reader that starts following after the work has already begun
- A plain statement of idleness when nothing is running, and its return once the last work stops
- Reported stages that always match what has been recorded for the work, with no change to the work's outcome or evidence
- Progress limited to the session's active project
- A message sent while work runs being accepted and started after the running work's outcome, without reordering the running work's reports
- Changing the engine's own project selection rules
- Changing the stage order, gates, approvals, review or acceptance rules of task and release work
- Rendering, layout, colours or keyboard behaviour of the terminal client — the client's own change owns that
- A second notification channel outside the session the work belongs to
- Streaming the agent's own output token by token, or a transcript of the work as it runs
- Prescribing how a client must draw the progress it receives

## Risks

- Progress that forces a client to reprint its screen could reintroduce the repeated-output and lost-selection defects the owner reported (D-018); the client change owns that, and the engine must not require it.
- If the engine waits for its reader before continuing, a stalled reader could hang the work indefinitely.
- Release work runs separately from task work, so the changeover could report a release before it has actually started, or lose the order between the two.
- Reading progress from state that is still being written risks reporting a stage or a final state that is not yet true.
- An imprecise project determination could report another project's work as this session's progress.
- If reported progress drifts from the recorded states, a client would show progress that contradicts the work's own evidence.
- The owner's expectation of visible progress end to end is met only together with the client change that displays it and its real-terminal verification; this task alone cannot satisfy that whole experience, and the gap must not be papered over here.

## Open Questions

- None.

## Assumptions

- 'Live progress' means stage-level reporting — the stage, the activity within it, every transition and one final report — not token-level streaming of the agent's output.
- Progress covers the task the engine is currently working on for the session's active project, whether that work was started from this session or in the background for the same project.
- The final states named in the reports are the states already recorded for tasks and for releases; no new state vocabulary is invented.
- Progress accompanies the work inside the session the work belongs to, so its order relative to the conversation's own events is meaningful.
- The real-terminal proof that a client displays this progress belongs to the client change; this task's evidence is the progress the engine reports.
- The existing behaviour of a caller that does not follow progress is unchanged, including the answer it receives at the end.

## Related Documents

- PLAN.md
- AGENTS.md
- FORGEL.md
- docs/engine-behaviour.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of engine-side live progress for the running task and release
- 1.1.0 — grouped requirements and acceptance criteria into cohesive work packages, restated the behaviour without implementation detail, and removed the documentation check
- 1.2.0 — gave every work package an explicit title
- 1.3.0 — removed the remaining implementation detail from the non-goals
- 2.0.0 — rewrote the document from a clean source and restored the complete requirement and acceptance set for the live progress of the running task and release
- 2.1.0 — grouped every requirement and acceptance criterion into five titled work packages with integer indices, removed the end-to-end declaration so the task is proven by unit tests only, and stripped the remaining non-behavioural wording from risks and assumptions


## Summary

The engine now streams the live progress of the running task and release for the session's project.

- A new progress reader reports, from the project's own records only, every state the work passed through: the task the engine is working on and, while one runs, the release. Each report names the work (`task`/`release`), its id, title and project, the recorded `stage`, a short `activity` for that stage, and whether that state ends the work. A caller that attaches mid-work is first told the stage already reached; every later recorded state follows in the order the work recorded it; the state that ends the work is reported once.
- With nothing running, the caller is told plainly that the work is idle — when it starts following and again when the last work stops. Only the session's own project is ever reported.
- The session's event stream carries these reports in the same queue as its own events, so task reports, release reports and request events keep one order. Following never waits for its reader and writes nothing to the work, so a caller that stalls, stops reading or never arrives changes neither the work nor its recorded outcome.
- Following is an explicit mode of the session (`live --progress`); a caller that does not follow keeps exactly its previous events and answer.
- Release records now keep the states they passed through the way task records already do, so no release stage can be silently missed and no new state vocabulary is invented.

Tests: 17 new tests in `tests/test_progress.py` cover each acceptance criterion (reports before the work finishes, stage-and-activity naming, late attach at the reached stage, one final report with no later stage, recorded-state faithfulness, release stages and the task/release changeover, no release report without a running release, idleness at attach and after the last work, identical recorded state and evidence with and without a follower, a follower that stops, a message sent while work runs, and project scope), plus the `live --progress` and plain `live` surfaces. Repository gate: `python3 -m unittest discover -s tests` — 1181 tests OK; `python3 -m compileall` clean.

## Files Changed

- `src/forgel/client.py`
- `src/forgel/client_cli.py`
- `src/forgel/live.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/progress.py`
- `src/forgel/release_train.py`
- `tests/test_progress.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["wc", "-l", "src/forgel/tasks.py", "src/forgel/state.py", "src/forgel/ledger.py", "src/forgel/daemon.py", "src/forgel/release.py", "src/forgel/release_train.py", "src/forgel/client.py", "src/forgel/client_cli.py", "src/forgel/session.py", "src/forgel/runtime_ops.py", "src/forgel/project_resolution.py", "src/forgel/orchestrator.py"]` → exit 0
- `["head", "-60", "src/forgel/tasks.py"]` → exit 0
- `["head", "-80", "src/forgel/protocol.py"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["grep", "-n", "\"running\"", "src/forgel/locales/en.json"]` → exit 0
- `["grep", "-rn", "state_history", "--include=*.py", "src", "tests"]` → exit 0
- `["grep", "-rn", "== release\\|release ==\\|assertEqual(release", "--include=*.py", "tests"]` → exit 0
- `["grep", "-rn", "release_path(", "--include=*.py", "src"]` → exit 0
- `["grep", "-rn", "\"status\"\\] = ", "--include=*.py", "src/forgel/release_train.py", "src/forgel/prerelease.py", "src/forgel/release.py"]` → exit 0
- `["grep", "-rn", "live", "--include=*.py", "tests/test_client.py"]` → exit 0
- `["grep", "-rn", "\"live\"", "--include=*.py", "tests"]` → exit 0
- `["grep", "-rn", "from tests\\.\\|from .test_\\|import test_", "--include=*.py", "tests"]` → exit 0
- `["grep", "-n", "^from\\|^import", "src/forgel/chat.py", "src/forgel/release_train.py", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "RELEASES_DIR", "src/forgel/release_train.py", "src/forgel/console.py", "src/forgel/release.py"]` → exit 0
- `["grep", "-n", "def artifact\\|def repo_path\\|def detect", "src/forgel/layout.py"]` → exit 0
- `["tail", "-6", "src/forgel/locales/en.json"]` → exit 0
- `["tail", "-6", "src/forgel/locales/ru.json"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_i18n", "tests.test_live", "tests.test_release_train", "tests.test_client", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_progress", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_progress", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_progress", "-v"]` → exit 0
- `["grep", "-rn", "json.dumps(release\\|str(release)\\|{release}", "--include=*.py", "src/forgel"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "task_path(", "--include=*.py", "src/forgel"]` → exit 0
- `["grep", "-n", "def test_\\|def _run\\|def _task\\|run_once", "tests/test_daemon.py"]` → exit 0
- `["cat", "Makefile"]` → exit 0
- `["ls", "-a"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_progress", "tests.test_live", "tests.test_i18n"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "LiveSession(", "--include=*.py", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
......................................................................................error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpjap3w2tk/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpjap3w2tk/model-script.json does not exist
.......[spec] task 1/1: writing
[plan] client-1d02bec5: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
...............................................................................................................................................................................[agent] 20261207160449_inspect-and-finish: context handoff to session 2 (~17840/3072 tokens)
[agent] 20261207160456_record-the-handoff: context handoff to session 2 (~7844/3072 tokens)
[agent] 20261207160456_record-the-handoff: context handoff to session 3 (~18430/3072 tokens)
........................................................................................................................................................................................................................................................................................../usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 405: 'Pull Request is not mergeable'>
  _warnings.warn(self.warn_message, ResourceWarning)
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 405: 'bad secret-token value'>
  _warnings.warn(self.warn_message, ResourceWarning)
..................../usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 503: 'Unavailable'>
  _warnings.warn(self.warn_message, ResourceWarning)
.../usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 401: 'Unauthorized'>
  _warnings.warn(self.warn_message, ResourceWarning)
.........................................................................................................error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpe2yh4t2g/no-such-folder does not exist or cannot be read: [Errno 2] No such file or directory: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpe2yh4t2g/no-such-folder'
....error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpaizynmn_/private cannot be read: [Errno 13] Permission denied: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpaizynmn_/private'
.................................[spec] task 1/1: writing
[plan] proposals-878252eb: 1 task(s) recorded and queued
...........................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 1181 tests in 308.315s

OK
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-9717142f: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request

```

## Actions

- list_files — Locate engine modules related to sessions, tasks and releases
- list_files — See existing test layout and naming
- bash: ls src/forgel && echo --- && ls tests | head -80 — Enumerate engine modules and test files
- run: ['ls', 'src/forgel'] — Enumerate engine modules
- run: ['ls', 'tests'] — Enumerate test files
- read_file: src/forgel/live.py — Understand existing live progress implementation
- read_file: tests/test_live.py — See existing live progress tests
- search_files: progress @ src/forgel — Find any existing progress reporting
- search_files: idle|IDLE @ src/forgel/live.py — Check for idle reporting in live session
- run: ['wc', '-l', 'src/forgel/tasks.py', 'src/forgel/state.py', 'src/forgel/ledger.py', 'src/forgel/daemon.py', 'src/forgel/release.py', 'src/forgel/release_train.py', 'src/forgel/client.py', 'src/forgel/client_cli.py', 'src/forgel/session.py', 'src/forgel/runtime_ops.py', 'src/forgel/project_resolution.py', 'src/forgel/orchestrator.py'] — Gauge file sizes before targeted reads
- read_file: src/forgel/state.py — Task/release state vocabulary
- read_file: src/forgel/client.py — The engine's machine-readable client surface
- read_file: src/forgel/session.py — Session-to-project binding and ledger key
- read_file: src/forgel/project_resolution.py — How the active project and work in progress are resolved
- search_files: ^(STATUS|STATES|FINAL|STAGE)|status ==|\"status\"|stage @ src/forgel/tasks.py — Task status vocabulary and stage fields
- run: ['head', '-60', 'src/forgel/tasks.py'] — Module docstring for tasks
- search_files: append_event\( @ src/forgel — Find what the engine records as events while work runs
- read_file: src/forgel/protocol.py — See the stage/task event record the engine writes
- run: ['head', '-80', 'src/forgel/protocol.py'] — Protocol module docstring
- read_file: src/forgel/ledger.py — Ledger event schema and listing
- read_file: src/forgel/ledger.py — More ledger query helpers (events listing)
- run: ['ls', 'docs/program/specs'] — Find sibling specs of the same plan
- run: ['ls', 'docs/program/tasks'] — See the task records in this repo
- read_file: docs/program/specs/20261207111152_show-the-running-work-and-its-progress-l.md — Client-side spec of the same plan defines the expected engine progress contract
- read_file: docs/program/specs/20261207111152_report-the-active-project-and-the-projec.md — Sibling engine task spec shows the engine's client surface style
- search_files: live|progress|stream @ docs/engine-behaviour.md — Documented engine behaviour for the live session
- search_files: ^def live|^def status|^def tasks|^def active|^def session @ src/forgel/client_cli.py — Locate the client command implementations
- read_file: src/forgel/client_cli.py — Read live/active/session/tasks command implementations
- read_file: docs/program/tasks/20261207111152_stream-the-live-progress-of-the-running-.json — See the task record schema and its recorded states
- read_file: src/forgel/task_review.py — Acceptance recording for a task
- search_files: status=\"(accepted|done|blocked)\"|\"accepted\" @ src/forgel — Where accepted final state is recorded
- search_files: ^(STAGES|RELEASE_|STATUS)|stage =|"stage"|def release_record|def read_release|def list_releases @ src/forgel/release_train.py — Release stage vocabulary and record helpers
- read_file: src/forgel/release_train.py — Release record structure and stage field
- read_file: src/forgel/release_train.py — Release records reader
- run: ['ls', 'docs/program/releases'] — List release records
- search_files: release\[\"status\"\] = |release\[\"stage\"\]|status=\[\" @ src/forgel/release_train.py — Release status transitions in the train
- read_file: docs/program/releases/20261207103830172322_make-the-forgel-code-terminal-client-choose-its-/release.json — See a real release record's fields
- search_files: stages|STAGES|\"audit\"\]|stage=|_stage @ src/forgel/release_train.py — Find the release stage sequence
- read_file: src/forgel/runtime_ops.py — Check if runtime operations journal already records running work stages
- search_files: ^def _run_task @ src/forgel/daemon.py — What the daemon records while it works a task
- read_file: src/forgel/daemon.py — Read the task run loop
- read_file: src/forgel/coding_agent.py — What the coding agent records while working
- read_file: src/forgel/coding_agent.py — Agent run event record
- search_files: update_task\( @ src/forgel/coding_agent.py — Progressively recorded task fields during a run
- read_file: src/forgel/coding_agent.py — What is recorded mid-run
- read_file: src/forgel/coding_agent.py — Checkpoint record content
- read_file: src/forgel/release_train.py — Release publish/final statuses and stage flow
- read_file: src/forgel/release_train.py — Release stage flow: audit, finalize, publish
- read_file: src/forgel/release_train.py — Audit stage recorded state
- read_file: src/forgel/release_train.py — Finalize stage recorded state
- read_file: src/forgel/release_train.py — Release train main loop: audit, finalize, publish states
- search_files: "status_|"task_status|console_work @ src/forgel/locales/en.json — Existing status wording in the project's language files
- read_file: src/forgel/console.py — How the console already reports the work in progress
- search_files: def _status_name|def _work_line @ src/forgel/console.py — Status wording helper
- search_files: "status_|"state_|"work_ @ src/forgel/locales/en.json — Look for existing status wording keys
- read_file: src/forgel/console.py — Status name helper implementation
- search_files: task_status_|_status_" @ src/forgel/locales/en.json — Status wording keys
- run: ['grep', '-n', '"running"', 'src/forgel/locales/en.json'] — Find existing status label for running
- read_file: src/forgel/locales/en.json — Top-level status wording keys
- read_file: src/forgel/client_cli.py — Client CLI conventions: envelope, task_view, project_state
- read_file: src/forgel/client_cli.py — task_view and work state shape
- read_file: src/forgel/client_cli.py — status command including work state
- read_file: src/forgel/client_cli.py — project_view content used by the client
- read_file: src/forgel/i18n.py — Translation lookup and fallback
- read_file: src/forgel/artifacts.py — Whether JSON writes are atomic for a reader thread
- read_file: src/forgel/tasks.py — Task read/list helpers
- run: ['grep', '-rn', 'state_history', '--include=*.py', 'src', 'tests'] — Check current use of task state history
- run: ['grep', '-rn', '== release\\|release ==\\|assertEqual(release', '--include=*.py', 'tests'] — Check tests comparing release records
- run: ['grep', '-rn', 'release_path(', '--include=*.py', 'src'] — Confirm every release record write goes through save_release
- run: ['grep', '-rn', '"status"\\] = ', '--include=*.py', 'src/forgel/release_train.py', 'src/forgel/prerelease.py', 'src/forgel/release.py'] — Enumerate release status assignments
- read_file: tests/test_i18n.py — Locale parity rules in tests
- run: ['grep', '-rn', 'live', '--include=*.py', 'tests/test_client.py'] — Check client parser tests around live
- run: ['grep', '-rn', '"live"', '--include=*.py', 'tests'] — Find tests invoking the live command
- read_file: tests/e2e/run_session_e2e.py — Confirm the e2e live invocation uses no progress flag
- read_file: tests/test_proposed_changes.py — Confirm the other live invocation
- run: ['grep', '-rn', 'from tests\\.\\|from .test_\\|import test_', '--include=*.py', 'tests'] — See whether test modules share helpers
- read_file: src/forgel/release_train.py — Release path and directory constants
- read_file: src/forgel/release_train.py — Release constants and helper visibility
- read_file: src/forgel/release_train.py — How a release record is created and saved
- run: ['grep', '-n', '^from\\|^import', 'src/forgel/chat.py', 'src/forgel/release_train.py', 'src/forgel/agent.py'] — Check import graph for a cycle with progress
- run: ['grep', '-n', 'RELEASES_DIR', 'src/forgel/release_train.py', 'src/forgel/console.py', 'src/forgel/release.py'] — Confirm the releases directory constant
- run: ['grep', '-n', 'def artifact\\|def repo_path\\|def detect', 'src/forgel/layout.py'] — Layout helpers
- write_file: src/forgel/progress.py — Add the engine-side progress reports read from the project's own records
- edit_file: src/forgel/live.py — Let a caller follow the project's work while it happens
- edit_file: src/forgel/live.py — Hold the progress watcher of this session
- edit_file: src/forgel/live.py — Import the progress watcher
- edit_file: src/forgel/live.py — Attach the progress stream before any work event
- edit_file: src/forgel/live.py — Stop the watcher before the stream ends
- read_file: src/forgel/live.py — Verify the worker loop nesting after the edit
- edit_file: src/forgel/live.py — Fix the worker loop nesting
- read_file: src/forgel/live.py — Read open_session to add the progress parameter
- edit_file: src/forgel/live.py — Pass following-progress through the session opener
- edit_file: src/forgel/client.py — Let the caller of the live stream follow the project's work
- edit_file: src/forgel/client_cli.py — Wire the follow flag into the live command
- edit_file: src/forgel/release_train.py — Record the release's states the way a task records its own
- run: ['tail', '-6', 'src/forgel/locales/en.json'] — Tail of the English locale
- run: ['tail', '-6', 'src/forgel/locales/ru.json'] — Tail of the Russian locale
- edit_file: src/forgel/locales/en.json — Wording for the progress reports
- edit_file: src/forgel/locales/ru.json — Russian wording for the progress reports
- read_file: src/forgel/locales/ru.json — Get the ru locale sha for the edit
- edit_file: src/forgel/locales/ru.json — Russian wording for the progress reports
- run: ['python3', '-m', 'unittest', 'tests.test_i18n', 'tests.test_live', 'tests.test_release_train', 'tests.test_client', '-v'] — Check the touched modules still pass their existing tests
- write_file: tests/test_progress.py — Cover the new progress reports against the specification's acceptance
- write_file: tests/test_progress.py — Rewrite the tests with the fixes to accumulation and session keys
- run: ['python3', '-m', 'unittest', 'tests.test_progress', '-v'] — Run the new progress tests
- edit_file: tests/test_progress.py — Count the reports already read, not only the rest of the stream
- edit_file: tests/test_progress.py — Include the report that was read before the stream drained
- edit_file: tests/test_progress.py — Fix session isolation and the progress order test
- run: ['python3', '-m', 'unittest', 'tests.test_progress', '-v'] — Re-run the progress tests
- edit_file: tests/test_progress.py — Keep every read event so order assertions see the whole stream
- edit_file: tests/test_progress.py — Accumulate the whole stream of one followed run
- edit_file: tests/test_progress.py — Keep the progress reports read before the outcomes
- edit_file: tests/test_progress.py — Assert the full task progress order
- run: ['python3', '-m', 'unittest', 'tests.test_progress', '-v'] — Re-run the progress tests
- run: ['grep', '-rn', 'json.dumps(release\\|str(release)\\|{release}', '--include=*.py', 'src/forgel'] — Check whether the release record is embedded whole in reports or prompts
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate
- read_file: src/forgel/progress.py — Review the watcher implementation as written
- run: ['grep', '-rn', 'task_path(', '--include=*.py', 'src/forgel'] — Find direct task record writes that may bypass the state history
- read_file: src/forgel/coding_agent.py — Check the direct use of the task path
- edit_file: src/forgel/live.py — Document the new events in the stream's own description
- edit_file: src/forgel/live.py — Document the new events in the stream's own description
- edit_file: src/forgel/live.py — Describe the following-progress mode on the session
- read_file: src/forgel/live.py — Read the end of the module docstring
- edit_file: src/forgel/live.py — Describe the following-progress mode on the session
- read_file: src/forgel/live.py — Verify the docstring edit
- run: ['grep', '-n', 'def test_\\|def _run\\|def _task\\|run_once', 'tests/test_daemon.py'] — Look for a compact real daemon task run to reuse
- read_file: tests/test_daemon.py — Read the daemon test harness for a real task run
- run: ['cat', 'Makefile'] — Check the repository gates and lint commands
- run: ['ls', '-a'] — Look for lint configuration files
- bash: echo unused — noop
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint gate
- run: ['python3', '-c', "import sys\nfor p in ('src/forgel/progress.py','src/forgel/live.py','src/forgel/release_train.py','src/forgel/client.py','src/forgel/client_cli.py','tests/test_progress.py'):\n    for i, line in enumerate(open(p, encoding='utf-8'), 1):\n        if len(line.rstrip('\\n')) > 79:\n            print(p, i, len(line.rstrip('\\n')))\n"] — Check line lengths against the project's wrapping style
- search_files: ^.{80,}$ @ src/forgel/progress.py — Find over-long lines in the new module
- search_files: ^.{80,}$ @ tests/test_progress.py — Find over-long lines in the new tests
- edit_file: src/forgel/progress.py — Keep the module within the project's line width
- edit_file: src/forgel/progress.py — Keep the module within the project's line width
- edit_file: tests/test_progress.py — Keep the tests within the project's line width
- run: ['python3', '-m', 'unittest', 'tests.test_progress', 'tests.test_live', 'tests.test_i18n'] — Re-verify the touched behaviour after the cleanups
- search_files: outcome event|event the|``live`` @ docs/engine-behaviour.md — Check whether the documented event list would be stale
- read_file: docs/engine-behaviour.md — Read the documented live-session behaviour
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Final repository gate after all edits
- run: ['grep', '-rn', 'LiveSession(', '--include=*.py', 'src', 'tests'] — Confirm every construction still matches the signature
- read_file: src/forgel/client.py — Verify the live parser flag
- read_file: src/forgel/live.py — Verify the session start wiring
