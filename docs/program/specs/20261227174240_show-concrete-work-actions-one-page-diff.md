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
