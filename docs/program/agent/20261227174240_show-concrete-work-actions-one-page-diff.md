# Agent Run: Show concrete work actions, one-page diffs with a truncation marker and release history in the main area

- Task: `20261227174240_show-concrete-work-actions-one-page-diff`
- Status: `done`
- Repository: `code`
- Steps: 145
- Finished: 2026-12-27T21:27:17+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- One page means the rows the main area can show above the input window after the live regions (working state, working-state section, in-flight indicator, framed input window and the block under it) keep their place; a taller window therefore shows more of the same diff.
- The one-page shortening applies to each file's diff, so every changed file is still named while its own diff is bounded and marked when shortened.
- The work feed may report recent history under common history/recent/activity list fields; reported entries are shown once and the current release stage is emitted as the starting entry when it is not already covered.
- Actions already shown by the owner's own request stream are not shown a second time by matching activity events from the live feed.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 145
- Estimated input tokens (all calls): 29732360
- Provider input/output tokens: 37566698 / 133504
- Provider cache hit/miss tokens: 37249664 / 317034
- Estimated prompt at the end: 336153 tokens
- State: not needed

## Specification (`docs/program/specs/20261227174240_show-concrete-work-actions-one-page-diff.md`)

# Task Spec: Show concrete work actions, one-page diffs with a truncation marker and release history in the main area

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show concrete work actions, one-page diffs with a truncation marker and release history in the main area |
| Project | — |
| Task | `20261227174240_show-concrete-work-actions-one-page-diff` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T17:42:41+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The owner of Forgel Code cannot follow the real work from the screen: the main area shows almost nothing of the concrete things the work is actually doing, a code change is cut to a fixed few rows that has nothing to do with the size of the window, and the history of the work on the release is not visible at all. The window therefore is not a live account of the work, and the owner has to ask instead of reading the screen.

**Outcome:** The main area of Forgel Code shows the concrete work as it happens — each model step, tool or command call and runtime operation, with what was done, what it acted on, the role or runtime that did it, its state and its result — for the work of the session's project, whether the owner started that work or not; code changes are shown as diffs, and a diff that would take more than one visible page of the main area is shown as at most one page with a clear marker that it is shortened, the rest reachable on the owner's request without anything being run again; and the history of the work on the release — the release's stages, its tasks' stages and the actions taken — is kept in the main area in the order it happened. The input window, scrolling, selection, copying, resizing and typing latency keep behaving exactly as they do today, and the already delivered real-terminal scenarios that exercise the client screen keep every check they carry and hold with the new entries on screen.

## Product Intent

The owner wants Forgel Code to be a trustworthy live window into the work: the screen always shows where the work really stands — the actual actions being taken, the code changes being made and the history of the release — in shapes the owner can follow, instead of a list of task handovers that has to be interrogated to learn anything.

## User Experience

The owner works in Forgel Code in a real terminal. While a release and its tasks are being worked on — even when the owner only watches — each concrete action appears in the main area as it happens, named for what it did and on what, showing whether it is still running, finished or failed and its result; an action that runs long keeps showing that it is alive. When the work changes code, the owner sees the change as a diff naming the file and marking the added and removed lines; a diff too large for the screen is shortened to at most one page and clearly says so, and the owner can bring up the rest without anything being run again. Looking back through the terminal, the owner sees the history of the work on the release — its stages, the stages of its tasks and the actions — rather than only the handover from one task to the next. The owner keeps typing while all of this arrives; the input window, its frame, scrolling, selection, copying and the speed of typing stay unaffected.

## Roadmap

—

## Goals

- The concrete actions of the work appear in the main area as they happen, with their targets, states and results, for the work of the session's project whether or not this session started it.
- Code changes are shown as diffs, and a diff larger than one visible page is shown as at most one page with a clear marker that it is shortened and the rest reachable on request.
- The history of the work on the release — its stages, its tasks' stages and the actions — is visible in the main area instead of only transitions between tasks.
- None of this disturbs the input window, scrolling, selection, copying, resizing or typing latency, and the already delivered real-terminal checks of the client screen keep every check they carry and hold with the new entries on screen.

## Non-Goals

- Changing what the work itself reports or how it reports it: this task shows the work as reported, and any further truthfulness of the release's stage, the task's stage and their counts belongs to another task of this release.
- The two-line block under the input window carrying the current project, release and task with their live stages and task counts — a separate task.
- Keeping a sent message continuously visible until its work output appears, and taking a queued owner message between individual steps of every agent — separate tasks.
- The chat agent's answers about the current state of the work and their wording — a separate task.
- Extending the declared real-terminal scenario set to prove these behaviours across the whole product — the release's end-to-end task.
- Changing the screen's regions, their colours, the frame around the input window, or the existing layouts of the task list and the working-state section.
- Re-opening the typing-latency requirement already delivered for the input window; it stays in force and is not the subject of this task.
- Changing the stages, gates or release policy of the work itself; this task reports them, it does not change them.
- Adding a new repository, a new client surface, a new messaging channel or a new third-party component.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-160: The main area shows concrete actions (model steps, runtime operations), code diffs limited to at most one page with a truncation marker, and the history of work on the release, not only transitions between tasks. | Owner message, item 4 of the current request; recorded decision log D-160 |
| — | D-066: The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | Recorded decision log D-066 (owner's earlier message, item 1) |
| — | D-039: The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | Recorded decision log D-039 (owner's earlier remark 3) |
| — | D-047 and D-052: Exactly two project modes — an explicitly set project (by command or from the folder), where only its messages are shown and everything is attributed to it, or no project, where every message is shown unfiltered; inheriting the project from the work is removed. | Recorded decision log D-047 and D-052 |
| — | D-031 and D-035: The screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border. | Recorded decision log D-031 and D-035 |
| — | D-042 and D-067: Window resize must leave no frame artifacts; the input border must redraw cleanly. | Recorded decision log D-042 and D-067 |
| — | D-068 and D-069: On start the displayed history is limited and must not fill the terminal; the task list shows a structured colour-coded list of the current release's tasks with the active task marked, and detailed information only for a selected task. | Recorded decision log D-068 and D-069 |
| — | D-070: The client must show a persistent, live-updating indicator of the current action while a request is processed so it never looks frozen. | Recorded decision log D-070 |
| — | D-018, D-019, D-020 and D-051: Verification in a real terminal is mandatory and accepts no stand-in; the client must not reprint its status on scroll or selection, must keep selections copyable and must stay responsive to typing. | Recorded decision log D-018, D-019, D-020 and D-051 |
| — | D-162: Changes concern Forgel Code mainly, and changes on the work's side are permitted where they are needed. | Owner message, opening paragraph of the current request; recorded decision log D-162 |
| — | D-122 and D-142: Every end-to-end scenario has a deterministic verifiable outcome with full state reset between scenarios; D-123 and D-143: written guidance is judged by reading it, never by an automated check. | Recorded decision log D-122, D-142, D-123 and D-143 |

## Functional Requirements

- **FR-1**: A1. While the session follows the work of its project — a release being worked on and the tasks it works on, whether this session started that work or not — the main area shows each concrete action of that work as it happens: the model step, tool or command call or runtime operation taken, what it acted on, which role or the runtime took it, the stage of the work it belongs to, and its state — running, finished or failed — with its outcome or the reason it failed.
- **FR-2**: A2. An action reported as running and later as finished or failed is shown as one entry whose state changes in place, never as several entries for the same action; an action reported as a retry appears as its own entry that names the earlier action it repeats.
- **FR-3**: A3. While an action runs for a long time, on-going progress reported for it updates that same running entry, so a slow action is told apart from one that stopped reporting.
- **FR-4**: A4. Work that moves and actions that happen while the owner sits at the prompt appear on their own, in the order they happened, without the owner sending anything or asking for a refresh; a report that nothing is running adds no action entry of its own.
- **FR-5**: A5. The actions shown belong to the session's project: with a project set, an action of another project never appears; with no project set, actions of every project appear, each labelled with the project it belongs to.
- **FR-6**: B1. When the work changes code, the main area shows the change as a diff: the file it changes and the lines it adds and removes, with additions and removals distinguishable without colour.
- **FR-7**: B2. A diff that would take more rows than one visible page of the main area is shown as at most one page, followed by a clear marker that the shown diff is shortened and that the change continues beyond what is shown.
- **FR-8**: B3. The owner can ask to see the rest of a shortened change, and the rest is then shown without the change being worked out or made a second time.
- **FR-9**: B4. The amount shown as one page follows the terminal window's current height: in a taller window more of the same change is shown, and at no window height is more than one page of a diff shown at once.
- **FR-10**: C1. The main area shows the history of the work on the release, and not only the change from one task to the next: the stages the release passed through, the stages its tasks passed through and the actions taken on it, in the order they happened, each entry naming the release or task it belongs to.
- **FR-11**: C2. When the session starts following work that is already under way, the main area first shows the recent history reported for that work together with its current stage as the starting point, and from then on every further stage and action appears as it happens.
- **FR-12**: C3. The history stays in the main area as ordinary output written once, so the terminal's own scrolling, selection and copying work over it and nothing already shown is written again.
- **FR-13**: C4. The history of the release belongs to the session's project: with a project set it holds nothing from another project; with no project set each entry names the project it belongs to.
- **FR-14**: D1. Entries appearing in the main area never disturb the input window: the text being composed, the cursor position and the frame around the input window stay intact, and arriving entries write nothing again above themselves.
- **FR-15**: D2. Scrolling through the output and selecting text change nothing on the screen; a selection stays and can be copied.
- **FR-16**: D3. Typing stays responsive while entries arrive: a typed character appears within the bound the owner set for typing latency, 100 milliseconds.
- **FR-17**: D4. Changing the window size with entries and a shortened diff on screen redraws them without leftover frame fragments or misplaced border characters.
- **FR-18**: E1. The already delivered real-terminal checks of the client screen — the concrete actions of the work and live work during a request, diff presentation, scrolling, selection and copying, typing latency, resize cleanliness with content on screen, and the limited history at session start — keep every check they carry, unremoved and unweakened, and hold with the live entries, the shortened diff and the release history present on the screen.

## User Stories

- As the owner, I want to see in the main area what the agents and the runtime are actually doing while the release work proceeds, so that I follow the real work instead of guessing from task changes.
- As the owner, I want a code change to be shown to me as a diff, with an oversized change shortened to one page and clearly marked as shortened, so that I can read it without my screen being flooded.
- As the owner, I want the history of the work on the release to stay in front of me, so that I can see how the release got where it is and not only which task is next.
- As the owner, I want all of this to arrive while I am typing without disturbing my input, my scrollback, my selection or the speed of my typing, so that the client remains usable.
- As the owner, I want the real-terminal checks that already protect the client screen to keep working and to keep catching regressions now that the main area carries live entries, shortened diffs and release history.

## Acceptance Criteria

- **AC-1**: AC-A1. With a release's work running and work the owner did not start from this session, the main area shows each reported action as its own entry carrying what was done, what it acted on, its state and its result, in the order the actions were reported.
- **AC-2**: AC-A2. An action reported running and then finished or failed ends as a single entry reading finished or failed with its reason and leaves no second entry for the same action; a retried action appears as its own entry naming the earlier one.
- **AC-3**: AC-A3. With a project active, actions of another project do not appear at all; with no project active, actions of every project appear, each carrying the project it belongs to.
- **AC-4**: AC-A4. A report that nothing is running adds no action entry, and on-going progress of a long-running action updates its running entry instead of adding new entries.
- **AC-5**: AC-B1. A code change shown in the main area reads as a diff that names the file and marks added and removed lines distinguishably without colour.
- **AC-6**: AC-B2. A diff larger than the visible page is shown as no more than one page and is followed by a visible marker that the diff is shortened.
- **AC-7**: AC-B3. The same oversized change in a taller window shows more of it, at no window height is more than one page of a diff shown at once, and the rest of a shortened change is shown on the owner's request without the change being made a second time.
- **AC-8**: AC-C1. Over a release that moves through its stages, the main area holds entries for the release's stages, its tasks' stages and the actions taken, in the order they happened, each naming the release or task it belongs to.
- **AC-9**: AC-C2. A session opened while work on a release already runs shows the recent history reported for that work and its current stage, and every later stage and action appears as it happens without the owner asking.
- **AC-10**: AC-C3. History entries behave as ordinary terminal output: they stay in the scrollback, can be selected and copied, and are never written a second time.
- **AC-11**: AC-C4. With a project set, no history entry of another project appears; with no project set, every entry names the project it belongs to.
- **AC-12**: AC-D1. Entries arriving while the owner types leave the input window's text, cursor and frame intact and write nothing again above themselves.
- **AC-13**: AC-D2. Scrolling and selecting over the output leave the screen unchanged, and the copied selection equals the selected text.
- **AC-14**: AC-D3. While entries arrive, a typed character appears within 100 milliseconds of the keystroke.
- **AC-15**: AC-D4. Resizing the window with entries and a shortened diff on screen leaves no leftover border or frame fragments in misplaced rows.
- **AC-16**: AC-E1. In the declared real-terminal run covering the client screen, the scenarios for the concrete actions of the work, live work during a request, diff presentation, scrolling, selection and copying, typing latency, resize cleanliness with content on screen and the limited history at session start pass with every check they already carry, with the live entries, the shortened diff and the release history on screen.

## Work Packages

### 1. Concrete actions of the work in the main area
- A1. While the session follows the work of its project — a release being worked on and the tasks it works on, whether this session started that work or not — the main area shows each concrete action of that work as it happens: the model step, tool or command call or runtime operation taken, what it acted on, which role or the runtime took it, the stage of the work it belongs to, and its state — running, finished or failed — with its outcome or the reason it failed.
- A2. An action reported as running and later as finished or failed is shown as one entry whose state changes in place, never as several entries for the same action; an action reported as a retry appears as its own entry that names the earlier action it repeats.
- A3. While an action runs for a long time, on-going progress reported for it updates that same running entry, so a slow action is told apart from one that stopped reporting.
- A4. Work that moves and actions that happen while the owner sits at the prompt appear on their own, in the order they happened, without the owner sending anything or asking for a refresh; a report that nothing is running adds no action entry of its own.
- A5. The actions shown belong to the session's project: with a project set, an action of another project never appears; with no project set, actions of every project appear, each labelled with the project it belongs to.
- AC-A1. With a release's work running and work the owner did not start from this session, the main area shows each reported action as its own entry carrying what was done, what it acted on, its state and its result, in the order the actions were reported.
- AC-A2. An action reported running and then finished or failed ends as a single entry reading finished or failed with its reason and leaves no second entry for the same action; a retried action appears as its own entry naming the earlier one.
- AC-A3. With a project active, actions of another project do not appear at all; with no project active, actions of every project appear, each carrying the project it belongs to.
- AC-A4. A report that nothing is running adds no action entry, and on-going progress of a long-running action updates its running entry instead of adding new entries.

### 2. Code changes as diffs, shortened to one page with a marker
- B1. When the work changes code, the main area shows the change as a diff: the file it changes and the lines it adds and removes, with additions and removals distinguishable without colour.
- B2. A diff that would take more rows than one visible page of the main area is shown as at most one page, followed by a clear marker that the shown diff is shortened and that the change continues beyond what is shown.
- B3. The owner can ask to see the rest of a shortened change, and the rest is then shown without the change being worked out or made a second time.
- B4. The amount shown as one page follows the terminal window's current height: in a taller window more of the same change is shown, and at no window height is more than one page of a diff shown at once.
- AC-B1. A code change shown in the main area reads as a diff that names the file and marks added and removed lines distinguishably without colour.
- AC-B2. A diff larger than the visible page is shown as no more than one page and is followed by a visible marker that the diff is shortened.
- AC-B3. The same oversized change in a taller window shows more of it, at no window height is more than one page of a diff shown at once, and the rest of a shortened change is shown on the owner's request without the change being made a second time.

### 3. History of the work on the release
- C1. The main area shows the history of the work on the release, and not only the change from one task to the next: the stages the release passed through, the stages its tasks passed through and the actions taken on it, in the order they happened, each entry naming the release or task it belongs to.
- C2. When the session starts following work that is already under way, the main area first shows the recent history reported for that work together with its current stage as the starting point, and from then on every further stage and action appears as it happens.
- C3. The history stays in the main area as ordinary output written once, so the terminal's own scrolling, selection and copying work over it and nothing already shown is written again.
- C4. The history of the release belongs to the session's project: with a project set it holds nothing from another project; with no project set each entry names the project it belongs to.
- AC-C1. Over a release that moves through its stages, the main area holds entries for the release's stages, its tasks' stages and the actions taken, in the order they happened, each naming the release or task it belongs to.
- AC-C2. A session opened while work on a release already runs shows the recent history reported for that work and its current stage, and every later stage and action appears as it happens without the owner asking.
- AC-C3. History entries behave as ordinary terminal output: they stay in the scrollback, can be selected and copied, and are never written a second time.
- AC-C4. With a project set, no history entry of another project appears; with no project set, every entry names the project it belongs to.

### 4. Terminal behaviour preserved while live entries arrive
- D1. Entries appearing in the main area never disturb the input window: the text being composed, the cursor position and the frame around the input window stay intact, and arriving entries write nothing again above themselves.
- D2. Scrolling through the output and selecting text change nothing on the screen; a selection stays and can be copied.
- D3. Typing stays responsive while entries arrive: a typed character appears within the bound the owner set for typing latency, 100 milliseconds.
- D4. Changing the window size with entries and a shortened diff on screen redraws them without leftover frame fragments or misplaced border characters.
- AC-D1. Entries arriving while the owner types leave the input window's text, cursor and frame intact and write nothing again above themselves.
- AC-D2. Scrolling and selecting over the output leave the screen unchanged, and the copied selection equals the selected text.
- AC-D3. While entries arrive, a typed character appears within 100 milliseconds of the keystroke.
- AC-D4. Resizing the window with entries and a shortened diff on screen leaves no leftover border or frame fragments in misplaced rows.

### 5. The existing real-terminal checks of the client screen hold with the new entries
- E1. The already delivered real-terminal checks of the client screen — the concrete actions of the work and live work during a request, diff presentation, scrolling, selection and copying, typing latency, resize cleanliness with content on screen, and the limited history at session start — keep every check they carry, unremoved and unweakened, and hold with the live entries, the shortened diff and the release history present on the screen.
- AC-E1. In the declared real-terminal run covering the client screen, the scenarios for the concrete actions of the work, live work during a request, diff presentation, scrolling, selection and copying, typing latency, resize cleanliness with content on screen and the limited history at session start pass with every check they already carry, with the live entries, the shortened diff and the release history on screen.

## End-to-end Scope

—

## Scope Boundaries

- The main area of the Forgel Code terminal client shows the concrete actions of the work as they are reported: model steps, tool and command calls and runtime operations, with what was done, what it was done on, the role or runtime that did it, the stage it belongs to, its state and its outcome or failure reason.
- An action first reported running and later finished or failed is one entry whose state changes in place; a retried action is its own entry naming the one it repeats; on-going progress of a long-running action updates its running entry.
- Actions and history are scoped to the session's project the way messages already are: with a project set, another project's work never appears; with no project set, every project's work appears, each entry naming its project.
- Code changes are shown as diffs naming the file and marking added and removed lines, with additions and removals distinguishable without colour.
- A diff that would take more than one visible page of the main area is shown as at most one page, with a clear marker that it is shortened, the page following the current height of the window, and the rest reachable on the owner's request without the work being run again.
- The history of the work on the release is kept in the main area — the release's stages, its tasks' stages and the actions taken — in the order they happened, including the recent history reported when the session starts following work already under way.
- All of this arrives on its own, in the order it happened, without the owner sending anything or asking for a refresh, and without disturbing the input window, scrolling, selection, copying, resizing or typing latency.
- The already delivered real-terminal scenarios that exercise the client screen keep every check they carry, with their screen expectations brought in line where the new live entries, the shortened diff and the release history change what the screen holds.
- Changing what the work itself reports or how it reports it: this task shows the work as reported, and any further truthfulness of the release's stage, the task's stage and their counts belongs to another task of this release.
- The two-line block under the input window carrying the current project, release and task with their live stages and task counts — a separate task.
- Keeping a sent message continuously visible until its work output appears, and taking a queued owner message between individual steps of every agent — separate tasks.
- The chat agent's answers about the current state of the work and their wording — a separate task.
- Extending the declared real-terminal scenario set to prove these behaviours across the whole product — the release's end-to-end task.
- Changing the screen's regions, their colours, the frame around the input window, or the existing layouts of the task list and the working-state section.
- Re-opening the typing-latency requirement already delivered for the input window; it stays in force and is not the subject of this task.
- Changing the stages, gates or release policy of the work itself; this task reports them, it does not change them.
- Adding a new repository, a new client surface, a new messaging channel or a new third-party component.

## Risks

- Writing live entries into the terminal can reprint rows or disturb selection and scrolling, which the owner has already rejected once; if the entries do not follow the write-once way the rest of the screen does, the client becomes unusable again.
- A high rate of reported actions can flood the terminal and compete with the input window's responsiveness, while hiding actions that happened would defeat the purpose; the presentation has to bound a burst without dropping what happened.
- The same action is reported as it starts, progresses and ends; showing each report as a new entry would show one action many times instead of updating one entry.
- Page-sized shortening depends on the current window height; a fixed row count would either overflow a short window or waste a tall one, and must not bring back a constant-length cut.
- Shortening a diff can hide the part of the change the owner actually needs; if the marker or the way to reach the rest is missing, the owner reads a partial change as the whole change.
- Entries arriving before the session knows which project or release the work belongs to can be attributed wrongly, especially in the mode where every project's work is shown.
- The already delivered real-terminal checks of the client screen were written against a main area holding only task transitions and a constant-size diff; the new entries, the shortened diff and the release history change what those screens hold, so a check whose screen expectation encodes the old screen would fail — it must be brought in line by keeping the check and correcting only the expectation, never by deleting or weakening it.
- The full-stack real-terminal proof of these behaviours across the whole product is owned by another task of the same release; until it lands, the behaviour rests on the client's own checks plus the named scenarios, so a reviewer may see the broad real-terminal evidence as still pending.
- The two-line block under the input window and the work on message visibility change the same screen in the same release; overlapping changes to the screen layout can conflict and must keep the regions and the input frame intact.

## Open Questions

- None.

## Assumptions

- One page means one visible page of the main area — the rows the terminal window shows above the input window — as recorded in the request notes under 'one page for a diff means one visible page of the main area'.
- The work already reports the concrete actions of model roles and of the runtime with their states and results, the transitions of a task's status and of a release's stage, and the recent history a session receives when it starts following work under way; this task shows what is reported and adds no new reporting of its own.
- Where only the current stage of work already under way is reported, that stage is the starting point of the history shown and the history accumulates from then on; the client never reconstructs stage transitions that were not reported.
- Actions already shown for the owner's own request remain part of the same main-area behaviour and are neither removed nor shown twice by the entries for the work.
- The already delivered requirements for the working-state section, the task list, the in-flight indicator, the limited history on start, the screen regions and typing latency stay in force alongside these entries.
- The full-stack real-terminal proof of these behaviours across the whole product belongs to the release's real-terminal task; this task is judged by the repository's own checks together with the named real-terminal scenarios it affects.
- Any further truthfulness of a release's stage, a task's stage and the task counts belongs to the other tasks of this release, so this task does not depend on them.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-27 — Initial request recorded; specification for the release task 'Show concrete work actions, one-page diffs with a truncation marker and release history in the main area' in Forgel Code, derived from the owner's request items 1-5 and the recorded owner decisions.
- 1.1.0 — 2026-12-27 — Reworked: requirements and acceptance grouped into cohesive work packages, each carrying at most four acceptance criteria; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — 2026-12-27 — Each work package now carries its title, and decision references in constraints and risks are expressed as the binding decisions they are.
- 1.3.0 — 2026-12-27 — End-to-end scope corrected: the declared real-terminal command and only the scenarios this change affects are named; requirement E1, acceptance AC-E1, a scope item, a constraint and a risk added so those existing checks are kept and only their screen expectations are brought in line.
- 1.4.0 — 2026-12-27 — Work packages restored with integer index lists covering every requirement and acceptance criterion exactly once, split into five cohesive packages of at most four acceptance criteria each; remaining implementation wording removed from assumptions and constraints.


## Summary

Implemented live concrete work actions, release history and page-sized diffs in the Forgel Code main area.

Changes:
- forgel_code/screen.py: replaced the fixed diff preview cut with a page that follows the terminal window's visible main-area height (screen.diff_page_rows), keeps the shortened marker, and still exposes the whole change through the existing details entry. Action entries now render actor, stage, release, task, progress, retry reference and result; feed-style work items can be added as complete activity entries, and details also cover live-work blocks.
- forgel_code/interactive.py: the live work feed now turns activity/activity_progress events into concrete action entries (updating one entry in place by id, showing progress, handling retries that name the earlier action, ignoring idle/quiet reports and filtering by project); code-change events (diff/proposal) are shown as diffs; snapshots show reported recent history plus the current release stage as the starting point without repeating it; release/task/action history entries carry release, task and (with no project selected) project attribution; starting release stages are shown when joining ongoing work; owner-request actions and feed actions are deduplicated. Added localized wording for the new screen labels.
- tests/test_work_history_and_diffs.py: new tests for in-place running/progress/retry actions, idle/project scoping, no-project project labels, snapshot history and current stage ordering, height-following shortened diffs, and reaching the rest without re-running work.
- Updated existing tests that encoded the old fixed diff cut, silent snapshot baseline and stage wording (tests/test_proposal.py, tests/test_work_feed.py, tests/test_live_activity.py, tests/test_live_order.py).
- README.md and CHANGELOG.md: documented the delivered behavior.

Verification: ran the new and affected unit suites — test_work_history_and_diffs, test_proposal, test_work_feed, test_live_activity, test_live_order, test_actions, test_work_as_it_moves, test_work_section, test_startup_history, test_idle_session, test_live_work, test_typing_delay, test_resize_redraw, test_regions, test_screen, test_markup, test_in_flight_indicator, test_work_block, test_session_stream, test_minimum_engine, test_conversation, test_localization — all passed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `CHANGELOG.md`
- `README.md`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/test_live_activity.py`
- `tests/test_live_order.py`
- `tests/test_proposal.py`
- `tests/test_work_feed.py`
- `tests/test_work_history_and_diffs.py`

## Commands

- `["grep", "-rn", "-E", "PROPOSAL_PREVIEW_ROWS|shorten|truncat|history|one page", "forgel_code/screen.py", "forgel_code/interactive.py", "forgel_code/session.py", "forgel_code/stream.py"]` → exit 0
- `["grep", "-rn", "-E", "shortened|one page|whole diff|rest|history", "tests/test_proposal.py", "tests/test_startup_history.py", "tests/test_work_feed.py", "tests/test_live_activity.py"]` → exit 0
- `["grep", "-n", "-E", "work_feed|WorkFeed|report_action|ACTIVITY|PROPOSAL|ACTION|snapshot|history|stage|activity|event", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "-E", "def .*feed|def .*activity|report_activity|observe_|apply_feed|drain|ACTIVITY_EVENT|feed_action|activity_progress|idle", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_feed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_activity"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposal"]` → exit 0
- `["grep", "-rn", "-E", "def work_events|WorkEvent|ProjectState|activity|history|recent", "forgel_code/daemon.py", "forgel_code/work_feed.py", "tests/test_work_feed.py", "tests/fake_daemon.py"]` → exit 0
- `["python3", "-c", "import sdk; print(sdk.__file__)"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print('WorkEvent', getattr(sdk.WorkEvent,'__slots__',None)); print(inspect.signature(sdk.WorkEvent.__init__)); print('ProjectState', getattr(sdk.ProjectState,'__slots__',None)); print(inspect.signature(sdk.ProjectState.__init__)); print('WorkEventStream', [m for m in dir(sdk.WorkEventStream) if not m.startswith('_')])"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(inspect.getsource(sdk.WorkEvent)); print(inspect.getsource(sdk.ProjectState))"]` → exit 0
- `["grep", "-rn", "proposal_file_lines", "tests", "forgel_code"]` → exit 0
- `["grep", "-n", "ACTION_", "forgel_code/interactive.py"]` → exit 1
- `["grep", "-n", "^import re\\|^from re\\| re\\.", "forgel_code/interactive.py"]` → exit 1
- `["grep", "-rn", "PROPOSAL_PREVIEW_ROWS", "forgel_code", "tests"]` → exit 0
- `["grep", "-n", "feed_projects\\|feed_failure\\|work_feed\\|def feed_task_key", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "observe_tasks\\|observe_stage", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "def speak\\|def process_queued\\|def switch_project\\|def clear_project", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "self.feed_action_items = {}\\|self.feed_history_seen = set()", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "py_compile", "forgel_code/screen.py", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_feed"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_proposal"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_actions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_activity"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_proposal"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_feed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_activity"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_order"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_proposal"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_startup_history"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_order"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_history_and_diffs"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposal"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_history_and_diffs", "tests.test_work_feed", "tests.test_live_activity", "tests.test_proposal"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_regions", "tests.test_screen", "tests.test_markup"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_typing_delay"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_in_flight_indicator", "tests.test_work_block", "tests.test_session_stream"]` → exit 0
- `["grep", "-n", "class \\|def test_", "tests/test_release_audit_session.py"]` → exit 0
- `["grep", "-n", "class \\|def test_", "tests/test_minimum_engine.py", "tests/test_work_feed.py", "tests/test_idle_session.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_minimum_engine", "tests.test_conversation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_history_and_diffs", "tests.test_actions", "tests.test_proposal", "tests.test_live_activity", "tests.test_work_feed", "tests.test_live_order"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization"]` → exit 0
- `["python3", "-m", "py_compile", "forgel_code/screen.py", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_history_and_diffs"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_history_and_diffs", "tests.test_proposal", "tests.test_work_feed", "tests.test_live_activity", "tests.test_live_order"]` → exit 0

## Final Test Output

```
running tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry", "type": "test_start"}
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry (0.212s)
FORGEL_TEST_EVENT {"duration": 0.211619, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds", "type": "test_start"}
running tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds (0.616s)
FORGEL_TEST_EVENT {"duration": 0.615926, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project", "type": "test_start"}
running tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104946, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project", "type": "test_finish"}
running tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff", "type": "test_start"}
passed tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002419, "status": "passed", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work", "type": "test_start"}
running tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work
passed tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001008, "status": "passed", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request", "type": "test_start"}
running tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request
passed tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05257, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order", "type": "test_start"}
running tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order
passed tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051884, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing", "type": "test_start"}
running tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing
passed tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing (0.448s)
FORGEL_TEST_EVENT {"duration": 0.448325, "status": "passed", "test": "tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing", "type": "test_finish"}
running tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given", "type": "test_start"}
passed tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given (0.092s)
FORGEL_TEST_EVENT {"duration": 0.092052, "status": "passed", "test": "tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown", "type": "test_start"}
running tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown
passed tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown (0.168s)
FORGEL_TEST_EVENT {"duration": 0.167998, "status": "passed", "test": "tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown", "type": "test_finish"}
running tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently", "type": "test_start"}
passed tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently (0.092s)
FORGEL_TEST_EVENT {"duration": 0.091613, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen
passed tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086818, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for
passed tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for (0.099s)
FORGEL_TEST_EVENT {"duration": 0.098523, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues
passed tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089329, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart
passed tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart (0.107s)
FORGEL_TEST_EVENT {"duration": 0.107014, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away
passed tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095417, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits
passed tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits (0.092s)
FORGEL_TEST_EVENT {"duration": 0.092348, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so", "type": "test_start"}
running tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so
passed tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so (0.000s)
running tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden
FORGEL_TEST_EVENT {"duration": 0.000207, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden (0.000s)
running tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show
FORGEL_TEST_EVENT {"duration": 0.000188, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000605, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour", "type": "test_start"}
running tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour
passed tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour (0.000s)
running tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff
FORGEL_TEST_EVENT {"duration": 0.000138, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff (0.000s)
running tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it (0.000s)
running tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000232, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language", "type": "test_finish"}
running tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing
passed tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing", "type": "test_start"}
running tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own
FORGEL_TEST_EVENT {"duration": 0.000192, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines", "type": "test_start"}
passed tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines", "type": "test_finish"}
running tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event
passed tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event (0.000s)
running tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines
passed tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines (0.000s)
running tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action
passed tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action (0.000s)
running tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action", "type": "test_start"}
passed tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in (0.000s)
running tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide", "type": "test_start"}
passed tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide (0.465s)
FORGEL_TEST_EVENT {"duration": 0.464841, "status": "passed", "test": "tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide", "type": "test_finish"}
running tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance", "type": "test_start"}
passed tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052933, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing", "type": "test_start"}
running tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing
passed tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065857, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted", "type": "test_start"}
running tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted
passed tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100178, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted", "type": "test_finish"}
running tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided", "type": "test_start"}
passed tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided (0.068s)
FORGEL_TEST_EVENT {"duration": 0.0679, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session", "type": "test_start"}
running tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session
passed tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session (0.110s)
FORGEL_TEST_EVENT {"duration": 0.110436, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing", "type": "test_start"}
running tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing
passed tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing (0.085s)
FORGEL_TEST_EVENT {"duration": 0.085211, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated", "type": "test_start"}
running tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated
passed tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088915, "status": "passed", "test": "tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running", "type": "test_start"}
running tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running
passed tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054522, "status": "passed", "test": "tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted", "type": "test_start"}
running tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted
passed tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062716, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged", "type": "test_start"}
running tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged
passed tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged (0.052s)
running tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text
FORGEL_TEST_EVENT {"duration": 0.052179, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text", "type": "test_start"}
passed tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text (0.091s)
FORGEL_TEST_EVENT {"duration": 0.091211, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only", "type": "test_start"}
running tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only
passed tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only (0.565s)
FORGEL_TEST_EVENT {"duration": 0.564689, "status": "passed", "test": "tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only", "type": "test_finish"}
running tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered", "type": "test_start"}
passed tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered (0.562s)
FORGEL_TEST_EVENT {"duration": 0.562248, "status": "passed", "test": "tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues", "type": "test_start"}
running tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues
passed tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070717, "status": "passed", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues", "type": "test_start"}
running tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues
passed tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues (0.126s)
FORGEL_TEST_EVENT {"duration": 0.126279, "status": "passed", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues", "type": "test_finish"}
running tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot", "type": "test_start"}
passed tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot (0.387s)
FORGEL_TEST_EVENT {"duration": 0.387351, "status": "passed", "test": "tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot", "type": "test_finish"}
running tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion", "type": "test_start"}
passed tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000341, "status": "passed", "test": "tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion", "type": "test_finish"}
running tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed", "type": "test_start"}
passed tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000393, "status": "passed", "test": "tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it", "type": "test_start"}
running tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it
passed tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105664, "status": "passed", "test": "tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues", "type": "test_start"}
running tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues
passed tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070953, "status": "passed", "test": "tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues", "type": "test_start"}
running tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues
passed tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071316, "status": "passed", "test": "tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage", "type": "test_start"}
running tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage
passed tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage (0.824s)
FORGEL_TEST_EVENT {"duration": 0.824268, "status": "passed", "test": "tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task", "type": "test_start"}
running tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task
passed tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056468, "status": "passed", "test": "tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task", "type": "test_finish"}
running tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_start"}
passed tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068579, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean
passed tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062648, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity
passed tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071848, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_start"}
running tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry
passed tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry (0.077s)
FORGEL_TEST_EVENT {"duration": 0.076774, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_finish"}
running tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_start"}
passed tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing (2.639s)
FORGEL_TEST_EVENT {"duration": 2.639402, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_finish"}
running tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_start"}
passed tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay (2.503s)
FORGEL_TEST_EVENT {"duration": 2.502928, "status": "passed", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first", "type": "test_start"}
running tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first
passed tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first (3.394s)
FORGEL_TEST_EVENT {"duration": 3.393571, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive", "type": "test_start"}
running tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive
passed tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive (3.193s)
FORGEL_TEST_EVENT {"duration": 3.19302, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive", "type": "test_finish"}
running tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order", "type": "test_start"}
passed tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order (3.096s)
FORGEL_TEST_EVENT {"duration": 3.095811, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries", "type": "test_start"}
running tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries
passed tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries (2.782s)
FORGEL_TEST_EVENT {"duration": 2.781913, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries", "type": "test_finish"}

----------------------------------------------------------------------
Ran 64 tests in 24.443s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 64, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- bash: wc -l forgel_code/*.py tests/test_work_feed.py tests/test_work_as_it_moves.py tests/test_live_activity.py tests/test_live_work.py tests/test_live_order.py tests/test_render*.py 2>/dev/null — survey file sizes before reading
- read_file: forgel_code/work_feed.py
- read_file: forgel_code/screen.py
- bash: ls -la && wc -l forgel_code/*.py tests/test_work_feed.py tests/test_work_as_it_moves.py tests/test_live_activity.py tests/test_live_work.py tests/test_live_order.py tests/test_proposal.py tests/test_startup_history.py 2>&1 | tail -40 — list repository and file sizes
- search_files: PROPOSAL_PREVIEW_ROWS|PROPOSAL|ACTIVITY|concrete|action|diff @ forgel_code/screen.py
- bash: wc -l forgel_code/screen.py forgel_code/interactive.py forgel_code/session.py forgel_code/render.py tests/test_work_feed.py tests/test_work_as_it_moves.py tests/test_live_activity.py tests/test_live_work.py tests/test_live_order.py tests/test_proposal.py tests/test_startup_history.py tests/test_work_block.py tests/test_work_section.py tests/test_sent_message_visible.py — see file sizes
- read_file: tests/test_work_as_it_moves.py
- read_file: tests/test_live_activity.py
- read_file: tests/test_proposal.py
- bash: grep -rn "PROPOSAL_PREVIEW_ROWS\|page\|shorten\|truncat\|history" forgel_code/screen.py | head -80 — search diff page/history code
- bash: ls tests && grep -rn "shortened\|one page\|full diff\|whole diff\|rest of" tests/test_proposal.py tests/test_startup_history.py tests/test_work_feed.py tests/test_live_activity.py | head -60 — find related tests
- run: ['grep', '-rn', '-E', 'PROPOSAL_PREVIEW_ROWS|shorten|truncat|history|one page', 'forgel_code/screen.py', 'forgel_code/interactive.py', 'forgel_code/session.py', 'forgel_code/stream.py'] — search relevant symbols
- run: ['grep', '-rn', '-E', 'shortened|one page|whole diff|rest|history', 'tests/test_proposal.py', 'tests/test_startup_history.py', 'tests/test_work_feed.py', 'tests/test_live_activity.py'] — search tests for expected behaviors
- read_file: CHANGELOG.md
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/interactive.py
- run: ['grep', '-n', '-E', 'work_feed|WorkFeed|report_action|ACTIVITY|PROPOSAL|ACTION|snapshot|history|stage|activity|event', 'forgel_code/interactive.py'] — locate live work handling in interactive
- run: ["grep", "-rn", "-E", "class |def test_", "tests/test_work_feed.py", "tests/test_work_as_it_moves.py", "tests/test_live_activity.py"] — inventory tests
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- run: ['grep', '-n', '-E', 'def .*feed|def .*activity|report_activity|observe_|apply_feed|drain|ACTIVITY_EVENT|feed_action|activity_progress|idle', 'forgel_code/interactive.py'] — find feed application functions
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed'] — check current work feed test status
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity'] — check current live activity test status
- run: ['python3', '-m', 'unittest', 'tests.test_proposal'] — check current proposal test status
- read_file: docs/engine-contract.md
- read_file: tests/fake_daemon.py
- read_file: forgel_code/stream.py
- read_file: docs/engine-contract.md
- read_file: tests/test_work_feed.py
- run: ['grep', '-rn', '-E', 'def work_events|WorkEvent|ProjectState|activity|history|recent', 'forgel_code/daemon.py', 'forgel_code/work_feed.py', 'tests/test_work_feed.py', 'tests/fake_daemon.py'] — locate work events contract fields
- read_file: tests/test_work_feed.py
- read_file: tests/test_work_feed.py
- run: ["grep", "-n", "-E", "work_events|work-events|push_event|ProjectState|history|recent|def _work|snapshot", "tests/fake_daemon.py"] — locate fake daemon work-event endpoint
- read_file: forgel_code/daemon.py
- run: ['python3', '-c', 'import sdk; print(sdk.__file__)'] — locate SDK package to read contract
- search_files: push_event|work_events|ProjectState|history @ tests/fake_daemon.py
- search_files: activity_progress|recent|history|WorkEvent|ProjectState @ .
- read_file: tests/fake_daemon.py
- read_file: tests/fake_daemon.py
- read_file: tests/fake_daemon.py
- read_file: tests/test_work_feed.py
- search_files: activity_progress|activity|work event|work-event|snapshot|recent @ forgel_code
- search_files: action_progress|activity|work_feed|concrete action|release history|one page|diff @ CHANGELOG.md
- read_file: tests/test_live_activity.py
- read_file: tests/test_work_feed.py
- search_files: action-details @ forgel_code
- read_file: tests/test_live_activity.py
- read_file: tests/test_actions.py
- read_file: tests/test_live_order.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: tests/test_actions.py
- read_file: tests/test_live_activity.py
- read_file: tests/test_actions.py
- read_file: forgel_code/screen.py
- search_files: add_answer|finish\(|add_activity|report_action|report_activity|abandon_actions @ forgel_code/interactive.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: activity_progress|activity_event|retry_of|retry|attempt|elapsed|actor|work_id|history_reported|recent_history|stage_history|events @ .
- search_files: work_events|work-events|WorkEvent|ProjectState|SubscriptionAcknowledgement @ tests
- search_files: work.event|activity|snapshot|history @ README.md
- read_file: tests/test_typing_delay.py
- read_file: README.md
- read_file: README.md
- run: ['python3', '-c', "import sdk, inspect; print('WorkEvent', getattr(sdk.WorkEvent,'__slots__',None)); print(inspect.signature(sdk.WorkEvent.__init__)); print('ProjectState', getattr(sdk.ProjectState,'__slots__',None)); print(inspect.signature(sdk.ProjectState.__init__)); print('WorkEventStream', [m for m in dir(sdk.WorkEventStream) if not m.startswith('_')])"] — inspect SDK work-event public contract
- run: ['python3', '-c', 'import sdk, inspect; print(inspect.getsource(sdk.WorkEvent)); print(inspect.getsource(sdk.ProjectState))'] — read SDK work-event contract documentation
- read_file: forgel_code/interactive.py
- search_files: proposal_hidden|proposal_all_shown|action_target|result|action_outcome_|activity_task_change @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: def frame|composition.frame|\.frame\( @ forgel_code
- search_files: def frame|\.frame\( @ tests
- run: ["grep", "-rn", "-E", "task t-1|release stage:|ACTIVITY_MARKER|→", "tests"] — find existing assertions on activity entries
- search_files: task t-1|release stage:|ACTIVITY_MARKER|→ @ tests
- read_file: tests/test_work_section.py
- read_file: tests/test_work_as_it_moves.py
- read_file: tests/test_idle_session.py
- read_file: tests/test_proposal.py
- read_file: forgel_code/stream.py
- read_file: forgel_code/stream.py
- read_file: forgel_code/stream.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: def task_state|def task_name|def task_key|TASK_WORKING_STATES @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: tests/test_proposal.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- run: ['grep', '-rn', 'proposal_file_lines', 'tests', 'forgel_code'] — find direct uses of proposal file renderer
- search_files: def _field\( @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- run: ['grep', '-n', 'ACTION_', 'forgel_code/interactive.py'] — check imported action constants
- run: ['grep', '-n', '^import re\\|^from re\\| re\\.', 'forgel_code/interactive.py'] — check re import availability
- run: ["grep", "-rn", "-E", "\\.item_lines\\(|\\.conversation\\(|\\.proposal_lines\\(|\\.proposal_file_lines\\(|\\.detail_lines\\(|\\.answer_lines\\(", "forgel_code", "tests"] — find all render call sites to thread height
- search_files: item_lines\(|conversation\(|proposal_lines\(|proposal_file_lines\(|detail_lines\(|answer_lines\( @ .
- edit_file: forgel_code/screen.py — replace fixed diff preview rows with a page that follows window height
- edit_file: forgel_code/screen.py — scope abandoned actions to requests and let details cover live work blocks
- edit_file: forgel_code/screen.py — render action attribution, progress, retry and result in compact and detail entries
- edit_file: forgel_code/screen.py — make proposal diff truncation follow window height and mark shortened content
- edit_file: forgel_code/screen.py — thread window height into answer rendering
- edit_file: forgel_code/screen.py — thread window height through conversation rendering
- edit_file: forgel_code/screen.py — render proposal diffs for the frame's current height
- edit_file: forgel_code/screen.py — let the journal painter know the window height for diff pages
- edit_file: forgel_code/screen.py — render held entries with the current window height
- edit_file: forgel_code/screen.py — render written entries with the current window height
- edit_file: forgel_code/screen.py — lay restored history diffs out for the opening window height
- edit_file: forgel_code/screen.py — lay the live tail diffs out for the opening window height
- edit_file: forgel_code/screen.py — pass opening window height to history rendering
- edit_file: forgel_code/screen.py — give the journal the window height on every paint
- run: ['grep', '-rn', 'PROPOSAL_PREVIEW_ROWS', 'forgel_code', 'tests'] — verify old fixed preview constant is gone from product code
- read_file: forgel_code/interactive.py
- search_files: SCREEN_WORDS|action_progress|missing|MESSAGES\[ @ tests
- read_file: tests/test_localization.py
- edit_file: forgel_code/interactive.py — add localized wording for reported task stage transitions
- edit_file: forgel_code/interactive.py — add localized wording for action attribution and progress
- edit_file: forgel_code/interactive.py — expose the new screen words to the composed screen labels
- edit_file: forgel_code/screen.py — localize action attribution words
- edit_file: forgel_code/screen.py — localize attribution words in action details
- edit_file: forgel_code/interactive.py — parse an action summary when the feed gives only its text
- edit_file: forgel_code/interactive.py — map reported work activity states to the screen's action states
- edit_file: forgel_code/interactive.py — parse concrete work actions, code changes and reported recent history from the work feed
- edit_file: forgel_code/interactive.py — keep each progress field formatted by its own kind
- run: ['grep', '-n', 'feed_projects\\|feed_failure\\|work_feed\\|def feed_task_key', 'forgel_code/interactive.py'] — locate session feed state initialization points
- edit_file: forgel_code/interactive.py — keep live action state and reported history identity in the session
- read_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py — show starting stage, task stage transitions and release/project attribution in history entries
- run: ['grep', '-n', 'observe_tasks\\|observe_stage', 'forgel_code/interactive.py'] — find every call site of task and stage observation
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py — let each project's history entries carry its readable name
- edit_file: forgel_code/interactive.py — attribute each project's observed history entries to its release and project
- edit_file: forgel_code/interactive.py — attribute the selected project's observed entries to its release
- read_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py — attribute followed work entries to the release
- edit_file: forgel_code/interactive.py — attribute work observed during a request to its release
- read_file: forgel_code/interactive.py
- run: ["grep", "-n", "def offer_proposal\\|PROPOSAL", "forgel_code/interactive.py"] — check how proposals are normalized and redacted
- search_files: def offer_proposal|Item\(PROPOSAL @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py — track feed action and change identity across events
- read_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py — apply concrete actions, code changes and reported recent history from the live work feed
- read_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py — record owner-request action identities and settle a live-feed entry once
- run: ['grep', '-n', 'def speak\\|def process_queued\\|def switch_project\\|def clear_project', 'forgel_code/interactive.py'] — locate request start and project reset methods
- run: ["grep", "-n", "def .*worker\\|def .*intent\\|def .*queued", "forgel_code/interactive.py"] — locate queued request processing entry
- search_files: def .*intent|def .*worker|def process|self\.queued\.pop @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py — start each request with fresh action identity tracking
- edit_file: forgel_code/interactive.py — start each request with fresh action identity tracking
- edit_file: forgel_code/interactive.py — reset feed action and history tracking on project switch
- edit_file: forgel_code/interactive.py — reset feed action and history tracking when the project is cleared
- edit_file: forgel_code/interactive.py — start each request with fresh action identity tracking
- run: ['grep', '-n', 'self.feed_action_items = {}\\|self.feed_history_seen = set()', 'forgel_code/interactive.py'] — verify project reset paths clear feed history state
- edit_file: forgel_code/interactive.py — persist settled live actions while avoiding a write per progress report
- run: ['python3', '-m', 'py_compile', 'forgel_code/screen.py', 'forgel_code/interactive.py'] — catch syntax errors before running tests
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed'] — check feed tests after adding action and history handling
- run: ['python3', '-m', 'unittest', 'tests.test_proposal'] — check proposal tests after page-sized truncation
- run: ['python3', '-m', 'unittest', 'tests.test_actions'] — check action rendering regressions
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity'] — check live activity behavior with starting stage
- read_file: tests/test_proposal.py
- edit_file: forgel_code/screen.py — reserve the whole live region so one diff page fits the visible main area
- edit_file: forgel_code/screen.py — shorten each file's diff to one page while still naming every changed file
- run: ['python3', '-m', 'unittest', 'tests.test_proposal'] — verify per-file page truncation restores large proposal and tall proposal behavior
- edit_file: forgel_code/interactive.py — keep task transition entries naming their task without an unneeded release suffix
- edit_file: tests/test_proposal.py — update the diff truncation test to the page that follows window height
- edit_file: tests/test_work_feed.py — align the snapshot test with the release history starting point requirement
- edit_file: tests/test_work_feed.py — prepare to assert the action entries appear while work state stays put
- edit_file: tests/test_work_feed.py — assert concrete action entries appear without moving task or release state
- edit_file: tests/test_live_activity.py — match history rows that also name the release they belong to
- edit_file: tests/test_live_activity.py — keep the no-repeat check while accepting the starting stage shown on join
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed'] — verify feed actions and starting stage history pass
- run: ["python3", "-m", "unittest", "tests.test_proposal"] — verify proposal tests pass after test update
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity'] — verify live activity tests pass with new history attribution
- run: ['python3', '-m', 'unittest', 'tests.test_work_section'] — check work section tests for history attribution regressions
- run: ['python3', '-m', 'unittest', 'tests.test_live_work'] — check live work progress tests
- run: ['python3', '-m', 'unittest', 'tests.test_live_order'] — check live ordering tests
- run: ['python3', '-m', 'unittest', 'tests.test_proposal'] — re-run proposal tests after retry
- read_file: tests/test_live_order.py
- edit_file: tests/test_live_order.py — locate the stage history row that now also names its release
- edit_file: tests/test_proposal.py — assert the diff block itself fits one page while the proposal keeps its title and totals
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves'] — check real-terminal work movement tests with release history in main area
- run: ['python3', '-m', 'unittest', 'tests.test_startup_history'] — check limited startup history with new history entries
- run: ['python3', '-m', 'unittest', 'tests.test_idle_session'] — check no-project history attribution tests
- run: ['python3', '-m', 'unittest', 'tests.test_live_order'] — verify live order test fix
- read_file: tests/test_proposal.py
- write_file: tests/test_work_history_and_diffs.py — add tests for concrete feed actions, release history and page-sized diffs
- run: ['python3', '-m', 'unittest', 'tests.test_work_history_and_diffs'] — run the new requirement tests
- run: ['python3', '-m', 'unittest', 'tests.test_proposal'] — verify proposal tests now pass
- run: ["grep", "-n", "def indicator_action_text\\|def update_indicator\\|def begin_indicator\\|def clear_indicator", "forgel_code/interactive.py"] — see how the in-flight indicator shows a concrete action
- search_files: def indicator_action_text|def update_indicator|def begin_indicator|def clear_indicator @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- run: ["grep", "-n", "Ctrl+O\\|proposed change\\|activity entry\\|diff", "README.md"] — find user documentation sections to update for new behavior
- read_file: README.md
- read_file: forgel_code/interactive.py
- search_files: def feed_release_name @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py — accept the common field names a snapshot may use for reported recent history
- edit_file: forgel_code/interactive.py — a report that nothing is running never adds an action entry
- edit_file: forgel_code/interactive.py — recognise a numbered retry attempt as repeating an earlier action
- edit_file: forgel_code/interactive.py — name the earlier action a retry repeats even when the retry names only an attempt
- edit_file: forgel_code/interactive.py — avoid repeating the current stage when the history text already names it
- edit_file: forgel_code/interactive.py — avoid repeating the current stage named by a reported history entry
- edit_file: README.md — document the concrete actions and release history shown in the main area
- edit_file: README.md — document live work actions and the corrected Ctrl+O behavior
- edit_file: README.md — document page-sized diff shortening and requesting the rest
- edit_file: CHANGELOG.md — record the delivered behavior in the changelog
- edit_file: forgel_code/interactive.py — remove an unused field list
- edit_file: forgel_code/interactive.py — remove an unused local after task entries stopped carrying a release suffix
- run: ['python3', '-m', 'unittest', 'tests.test_work_history_and_diffs', 'tests.test_work_feed', 'tests.test_live_activity', 'tests.test_proposal'] — run the new tests together with the directly affected suites
- run: ["python3", "-m", "unittest", "tests.test_typing_delay"] — verify typing latency with live entries and history
- run: ['python3', '-m', 'unittest', 'tests.test_resize_redraw', 'tests.test_regions', 'tests.test_screen', 'tests.test_markup'] — verify screen, regions, resize and markup rendering remain intact
- run: ["python3", "-m", "unittest", "tests.test_in_flight_indicator", "tests.test_work_block", "tests.test_session_stream"] — verify indicator, block and session stream behavior remain intact
- run: ['python3', '-m', 'unittest', 'tests.test_typing_delay'] — verify typing latency bound still holds with live entries
- run: ['python3', '-m', 'unittest', 'tests.test_in_flight_indicator', 'tests.test_work_block', 'tests.test_session_stream'] — verify indicator, block and session stream tests still pass
- run: ['grep', '-n', 'class \\|def test_', 'tests/test_release_audit_session.py'] — inventory release audit real-terminal scenarios affected by the screen
- run: ['grep', '-n', 'class \\|def test_', 'tests/test_minimum_engine.py', 'tests/test_work_feed.py', 'tests/test_idle_session.py'] — check other session scenarios that may assert history or stage wording
- read_file: tests/test_release_audit_session.py
- read_file: forgel_code/interactive.py
- run: ['python3', '-m', 'unittest', 'tests.test_minimum_engine', 'tests.test_conversation'] — verify session conversation and minimum-engine behavior remain intact
- run: ["python3", "-m", "unittest", "tests.test_work_history_and_diffs", "tests.test_work_as_it_moves", "tests.test_work_section"] — verify new tests and real-terminal work display after refinements
- run: ["python3", "-m", "unittest", "tests.test_actions", "tests.test_proposal", "tests.test_live_activity", "tests.test_work_feed", "tests.test_live_order"] — verify all action, proposal and live feed suites after final edits
- run: ['python3', '-m', 'unittest', 'tests.test_work_history_and_diffs', 'tests.test_actions', 'tests.test_proposal', 'tests.test_live_activity', 'tests.test_work_feed', 'tests.test_live_order'] — confirm refined behavior passes the new and affected suites
- run: ['python3', '-m', 'unittest', 'tests.test_localization'] — verify the new localized screen wording stays complete and language-correct
- edit_file: tests/test_work_history_and_diffs.py — keep the new test classes consistent with the shared feed test case
- edit_file: forgel_code/interactive.py — mark a retry that names no earlier id for matching to the earlier action
- edit_file: forgel_code/interactive.py — name the earlier action when a retry literally repeats it
- edit_file: forgel_code/interactive.py — resolve a retry that names no earlier id by the action it repeats
- run: ['python3', '-m', 'py_compile', 'forgel_code/screen.py', 'forgel_code/interactive.py'] — verify final source compiles
- run: ['python3', '-m', 'unittest', 'tests.test_work_history_and_diffs'] — final verification of the new tests
